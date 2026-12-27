"""Managed, collision-safe installation and rollback for Claude Code and Codex."""
from __future__ import annotations
from contextlib import nullcontext
import shutil
from pathlib import Path
from typing import Any
from .common import (ACOError, Conflict, ROOT, VERSION, atomic_write, digest,
                     lock, no_symlinks, now, read_json,
                     safe_path, uid, write_json)


def catalog() -> dict:
    return read_json(ROOT / 'catalog.json')


def verify_release() -> dict:
    manifest = read_json(ROOT / 'release/manifest.json')
    for rel, meta in manifest['files'].items():
        p = safe_path(ROOT, rel)
        if not p.is_file() or digest(p.read_bytes()) != meta['sha256']:
            raise ACOError(f'Release integrity check failed: {rel}. Rebuild/download the complete release.')
    return manifest


def agent_set(offices: list[str]) -> set[str]:
    c = catalog()
    available = set(c['offices'])
    if offices == ['none']:
        return set()
    chosen = available if 'all' in offices else set(offices)
    if not chosen <= available:
        raise ACOError('Unknown office. Choose: ' + ', '.join(sorted(available)) + ', all, or none')
    selected = {key for key, a in c['agents'].items() if a['office'] in chosen or a['office'] == 'shared'}
    # Explicit office dependencies select reused roles without duplicating their source definitions.
    for office in chosen:
        selected.update(c['offices'][office].get('dependencies', []))
    return selected


class Installer:
    def __init__(self, home: Path | None = None, project: Path | None = None,
                 codex_home: Path | None = None, *, host: str = 'codex'):
        if host not in ('codex', 'claude') or (host == 'claude' and codex_home):
            raise ACOError('Choose a supported host and use codex_home only with Codex')
        self.host = host
        self.home = (home or Path.home()).expanduser().absolute()
        self.project = project.expanduser().absolute() if project else None
        if self.project and not self.project.is_dir():
            raise ACOError('Project installation requires an existing directory')
        if host == 'claude':
            self.skill_root = (self.project or self.home) / '.claude/skills'
            self.agent_root = None
            identity = 'claude\n' + str(self.skill_root)
        else:
            self.skill_root = (self.project or self.home) / '.agents/skills'
            self.agent_root = ((self.project / '.codex') if self.project else
                               (codex_home or (self.home / '.codex'))) / 'agents'
            identity = str(self.skill_root) + '\n' + str(self.agent_root)
        self.install_id = digest(identity.encode())[:16]
        # State is private even for project installations.
        self.state_root = self.home / '.local/share/aco/installations' / self.install_id
        self.state_file = self.state_root / 'state.json'
        self.journal = self.state_root / 'transaction.json'
        for path in (self.skill_root, self.agent_root, self.state_root):
            if path is not None:
                no_symlinks(path)

    def desired(self, offices: list[str]) -> dict[str, tuple[bytes, int]]:
        if self.host == 'claude' and offices != ['none']:
            raise ACOError('Claude Code installs skills only')
        release = verify_release()
        result = {}
        # Install only fingerprinted release files, never untracked local material
        # or Python caches found inside a source checkout's skills folder.
        for name, meta in release['files'].items():
            if name.startswith('skills/'):
                rel = Path(name).relative_to('skills')
                p = safe_path(ROOT, name)
                result[str(safe_path(self.skill_root, rel))] = (p.read_bytes(), meta.get('mode', 0o644))
        selected = agent_set(offices)
        for key in selected:
            source = safe_path(ROOT, catalog()['agents'][key]['codex_path'])
            dest = safe_path(self.agent_root, source.name)
            result[str(dest)] = (source.read_bytes(), 0o644)
        return result

    def _state(self) -> dict:
        if self.state_file.exists():
            state = read_json(self.state_file)
            if state.get('install_id') != self.install_id:
                raise Conflict('Installation state does not match the selected destination')
            for value in state['files']:
                self._owned_path(value)
            return state
        return {'install_id': self.install_id, 'files': {}}

    def _owned_path(self, value: str) -> Path:
        p = Path(value)
        if p.is_absolute() and '..' not in p.parts and str(p) == value:
            if p.is_relative_to(self.skill_root):
                rel = p.relative_to(self.skill_root).parts
                if len(rel) >= 2 and (rel[0] == 'aco' or rel[0].startswith('aco-')):
                    return p
            if (self.agent_root and p.parent == self.agent_root
                    and p.name.startswith('aco-') and p.suffix == '.toml'):
                return p
        raise Conflict('Inventory path is outside ACO installation ownership')

    def _legacy_files(self, source: Path, desired: dict) -> tuple[dict, list[str]]:
        """Only explicit, byte-matched adoption from a trusted distribution."""
        if self.host != 'claude' or self.state_file.exists():
            raise Conflict('Adoption is only for Claude installations without a registry')
        source = source.expanduser().absolute()
        no_symlinks(source)
        manifest = read_json(safe_path(source, 'release/manifest.json'))
        version = safe_path(source, 'VERSION').read_text().strip()
        if not version or manifest.get('aco_version') != version:
            raise Conflict('Legacy manifest and VERSION disagree')
        files = {}
        preserved = []
        for name, meta in manifest['files'].items():
            if not name.startswith('skills/'):
                continue
            path = safe_path(self.skill_root, Path(name).relative_to('skills'))
            key = str(self._owned_path(str(path)))
            if not path.exists():
                continue
            if not path.is_file() or digest(path.read_bytes()) != meta['sha256']:
                if key in desired:
                    raise Conflict(f'Unverified legacy file: {path}. Preserve it separately before adoption.')
                preserved.append(key)
                continue
            files[key] = {'sha256': meta['sha256'], 'mode': path.stat().st_mode & 0o777}
        if not files:
            raise Conflict('No matching legacy skills found. Check the original release and destination.')
        return {'install_id': self.install_id, 'version': version, 'files': files}, preserved

    def _preflight(self, desired: dict, old: dict, backup_modified: bool) -> list[dict]:
        changes = []
        for path in sorted(set(old['files']) | set(desired)):
            p = Path(path)
            no_symlinks(p)
            if p.exists() and not p.is_file():
                raise Conflict(f'A directory or special object blocks installation: {p}')
            current = digest(p.read_bytes()) if p.exists() else None
            previous = old['files'].get(path, {}).get('sha256')
            target = digest(desired[path][0]) if path in desired else None
            if previous is None and current is not None:
                hint = ''
                if self.host == 'claude' and not self.state_file.exists():
                    hint = ' For a legacy installation use --adopt-from OLD_RELEASE.'
                raise Conflict(f'Unmanaged file exists; it will NOT be overwritten: {p}{hint}')
            if previous and current not in (None, previous) and not backup_modified:
                raise Conflict(f'An installed ACO file was modified locally: {p}. Back it up or use --backup-modified explicitly.')
            if current != target:
                changes.append({'path': path, 'old_sha256': current, 'new_sha256': target,
                                'action': 'remove' if target is None else ('replace' if current else 'create')})
        return changes

    def install(self, offices: list[str] | None = None, apply: bool = False, backup_modified: bool = False,
                *, adopt_from: Path | None = None) -> dict:
        with lock(self.state_root / '.lock') if apply else nullcontext():
            if self.journal.exists():
                command = '--recover' if self.host == 'claude' else 'install-recover'
                raise Conflict(f'Interrupted installation detected. Run {command} for this destination first.')
            old = self._state()
            offices = offices if offices is not None else old.get('offices', ['none'])
            desired = self.desired(offices)
            baseline, preserved = self._legacy_files(adopt_from, desired) if adopt_from else (old, [])
            changes = self._preflight(desired, baseline, backup_modified and not adopt_from)
            plan = {'version': VERSION, 'install_id': self.install_id, 'offices': offices,
                    'host': self.host, 'previous_version': baseline.get('version'),
                    'adopted_files': len(baseline['files']) if adopt_from else 0,
                    'preserved_legacy': preserved, 'state_file': str(self.state_file),
                    'skill_root': str(self.skill_root), 'agent_root': str(self.agent_root) if self.agent_root else None,
                    'changes': changes, 'desired_files': len(desired)}
            if not apply:
                return {'status': 'dry_run', **plan}
            new = {'schema_version': 1, 'install_id': self.install_id, 'version': VERSION,
                   'host': self.host, 'offices': offices, 'updated_at': now(),
                   'files': {path: {'sha256': digest(data), 'mode': mode} for path, (data, mode) in desired.items()}}
            if (changes or old.get('version') != VERSION or old.get('offices') != offices
                    or old['files'] != new['files']):
                plan['backup_dir'] = str(self._transaction(changes, desired, old, new))
            return {'status': 'installed_verified', **plan, 'files_verified': len(desired)}

    def _transaction(self, changes: list[dict], desired: dict, old: dict, new: dict) -> Path:
        backup_dir = self.state_root / 'backups' / uid('transaction')
        no_symlinks(backup_dir)
        backup_dir.mkdir(parents=True, mode=0o700)
        records = []
        for i, change in enumerate(changes):
            p = self._owned_path(change['path'])
            no_symlinks(p)
            record = dict(change)
            record['backup'] = None
            record['old_mode'] = (p.stat().st_mode & 0o777) if p.exists() else None
            if not p.exists() and change['old_sha256'] is not None:
                raise Conflict(f'File disappeared before backup: {p}')
            if p.exists():
                backup = backup_dir / str(i)
                original = p.read_bytes()
                if digest(original) != change['old_sha256']:
                    raise Conflict(f'File changed before backup: {p}')
                atomic_write(backup, original)
                if digest(backup.read_bytes()) != change['old_sha256']:
                    raise ACOError(f'Backup verification failed: {p}')
                record['backup'] = str(backup)
            records.append(record)
        tx = {'records': records, 'old_state': old, 'new_state': new, 'created_at': now()}
        tx['had_state'] = self.state_file.exists()
        write_json(backup_dir / 'transaction.json', tx)
        write_json(self.journal, tx)
        try:
            for record in records:
                p = Path(record['path'])
                no_symlinks(p)
                # Refuse a race between planning/backups and the write.
                observed = digest(p.read_bytes()) if p.exists() else None
                if observed != record['old_sha256']:
                    raise Conflict(f'File changed during installation: {p}')
                if record['action'] == 'remove':
                    p.unlink(missing_ok=True)
                else:
                    data, mode = desired[str(p)]
                    atomic_write(p, data, mode)
            for record in records:
                if record['action'] == 'remove' and Path(record['path']).exists():
                    raise Conflict(f"Removed file reappeared: {record['path']}")
            for path, metadata in new['files'].items():
                p = Path(path)
                if not p.is_file() or digest(p.read_bytes()) != metadata['sha256']:
                    raise ACOError(f'Installation verification failed: {p}')
            write_json(self.state_file, new)
            self.journal.unlink()
            return backup_dir
        except (Exception, KeyboardInterrupt):
            self._recover_locked()
            raise

    def _recover_locked(self) -> dict:
        if not self.journal.exists():
            return {'status': 'nothing_to_recover'}
        tx = read_json(self.journal)
        # No broad directory removal; unknown third-party files survive.
        for record in reversed(tx['records']):
            p = self._owned_path(record['path'])
            no_symlinks(p)
            current = digest(p.read_bytes()) if p.exists() and p.is_file() else None
            if current not in (record['old_sha256'], record['new_sha256']):
                raise Conflict(f'Recovery stopped: externally modified {p}; backups retained at {self.state_root}')
            if current == record['old_sha256']:
                continue
            if record['old_sha256'] is not None:
                backup = Path(record['backup'])
                no_symlinks(backup)
                if not backup.is_relative_to(self.state_root / 'backups'):
                    raise Conflict('Invalid recovery backup path')
                data = backup.read_bytes()
                if digest(data) != record['old_sha256']:
                    raise Conflict(f'Invalid recovery backup for {p}')
                atomic_write(p, data, record['old_mode'])
            elif p.exists():
                p.unlink()
        if tx.get('had_state', True):
            write_json(self.state_file, tx['old_state'])
        else:
            self.state_file.unlink(missing_ok=True)
        self.journal.unlink()
        return {'status': 'rolled_back', 'install_id': self.install_id}

    def recover(self) -> dict:
        with lock(self.state_root / '.lock'):
            return self._recover_locked()

    def uninstall(self, apply: bool = False, backup_modified: bool = False) -> dict:
        with lock(self.state_root / '.lock') if apply else nullcontext():
            if self.journal.exists():
                raise Conflict('Recover interrupted installation before uninstalling')
            old = self._state()
            changes = self._preflight({}, old, backup_modified)
            if not apply:
                return {'status': 'dry_run', 'changes': changes}
            new = {'install_id': self.install_id, 'version': VERSION, 'files': {}}
            backup = self._transaction(changes, {}, old, new)
            # Limit cleanup to ancestors of files actually removed.
            parents = {p for change in changes for p in Path(change['path']).parents
                       if p != self.skill_root and p.is_relative_to(self.skill_root)}
            for path in sorted(parents, key=lambda x: len(x.parts), reverse=True):
                try:
                    no_symlinks(path)
                    path.rmdir()
                except OSError:
                    pass  # Nonempty or unavailable directories stay in place.
            return {'status': 'uninstalled_verified', 'removed_files': len(changes), 'backup_dir': str(backup), 'backups_preserved': str(self.state_root)}

    def status(self) -> dict:
        old = self._state()
        problems = []
        for path, meta in old['files'].items():
            p = Path(path)
            no_symlinks(p)
            if not p.is_file() or p.is_symlink() or digest(p.read_bytes()) != meta['sha256']:
                problems.append(path)
        return {'install_id': self.install_id, 'version': old.get('version'), 'state_file': str(self.state_file),
                'managed_files': len(old['files']), 'offices': old.get('offices', ['none']), 'modified_or_missing': problems,
                'recovery_required': self.journal.exists(), 'host': self.host, self.host + '_available': bool(shutil.which(self.host))}
