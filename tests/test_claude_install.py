"""Managed Claude upgrades with isolated homes and real transaction writes."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from scripts.aco.common import ACOError, Conflict, ROOT, VERSION, atomic_write, digest, read_json
from scripts.aco.install import Installer


class ClaudeInstallTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.home = Path(tmp.name)
        self.i = Installer(self.home, host='claude')
        self.root = self.home/'.claude/skills'
        self.file = self.root/'aco/SKILL.md'
        self.obsolete = self.root/'aco/old.md'
        self.desired = {str(self.file): (b'updated', 0o644)}
        mock = patch.object(self.i, 'desired', return_value=self.desired)
        mock.start()
        self.addCleanup(mock.stop)

    def legacy(self):
        source = self.home/'old'
        (source/'release').mkdir(parents=True)
        (source/'VERSION').write_text('1.0.9')
        self.file.parent.mkdir(parents=True)
        self.file.write_bytes(b'old')
        self.obsolete.write_bytes(b'outdated')
        files = {'skills/' + str(p.relative_to(self.root)): {'sha256': digest(p.read_bytes())}
                 for p in (self.file, self.obsolete)}
        (source/'release/manifest.json').write_text(json.dumps({'aco_version': '1.0.9', 'files': files}))
        return source

    def test_adopt_update_and_remove_only_matches(self):
        source = self.legacy()
        other = self.root/'aco/mine.txt'
        other.write_bytes(b'mine')
        result = self.i.install(adopt_from=source)
        self.assertEqual(result['adopted_files'], 2)
        self.assertFalse(self.i.state_root.exists())
        self.assertEqual(self.file.read_bytes(), b'old')
        result = self.i.install(apply=True, adopt_from=source)
        self.assertEqual(result['previous_version'], '1.0.9')
        self.assertEqual(self.file.read_bytes(), b'updated')
        self.assertFalse(self.obsolete.exists())
        self.assertEqual(other.read_bytes(), b'mine')
        tx = read_json(Path(result['backup_dir'])/'transaction.json')
        for record in tx['records']:
            self.assertEqual(digest(Path(record['backup']).read_bytes()), record['old_sha256'])
        self.assertEqual(self.i.status()['version'], VERSION)
        with self.assertRaises(Conflict):
            self.i.install(apply=True, adopt_from=source)

    def test_no_claim_by_name(self):
        source = self.legacy()
        self.file.write_bytes(b'mine')
        with self.assertRaises(Conflict):
            self.i.install(apply=True, backup_modified=True)
        with self.assertRaises(Conflict):
            self.i.install(apply=True, adopt_from=source)
        self.assertEqual(self.file.read_bytes(), b'mine')
        self.assertTrue(self.obsolete.exists())
        self.assertFalse(self.i.state_file.exists())

    def test_preserve_edited_obsolete_legacy(self):
        source = self.legacy()
        self.obsolete.write_bytes(b'user')
        result = self.i.install(apply=True, adopt_from=source)
        self.assertEqual(result['preserved_legacy'], [str(self.obsolete)])
        self.i.uninstall(True)
        self.assertEqual(self.obsolete.read_bytes(), b'user')

    def test_modified_managed_and_backup(self):
        self.i.install(apply=True)
        self.file.write_bytes(b'user')
        with self.assertRaises(Conflict):
            self.i.install(apply=True)
        r = self.i.install(apply=True, backup_modified=True)
        self.assertEqual((Path(r['backup_dir'])/'0').read_bytes(), b'user')
        self.assertEqual(self.file.read_bytes(), b'updated')
        self.assertEqual(self.i.install(apply=True)['changes'], [])
        self.desired.clear()
        self.file.write_bytes(b'edited obsolete')
        with self.assertRaises(Conflict):
            self.i.install(apply=True)
        self.file.write_bytes(b'updated')
        self.i.install(apply=True)
        self.assertFalse(self.file.exists())

    def test_migration_rollback(self):
        source = self.legacy()
        with patch('scripts.aco.install.write_json', wraps=self.write_or_fail):
            with self.assertRaises(OSError):
                self.i.install(apply=True, adopt_from=source)
        self.assertFalse(self.i.state_file.exists())
        self.assertFalse(self.i.journal.exists())
        self.assertEqual(self.file.read_bytes(), b'old')
        self.assertEqual(self.obsolete.read_bytes(), b'outdated')

    def write_or_fail(self, path, value):
        if path == self.i.state_file:
            raise OSError('simulated registry failure')
        atomic_write(path, json.dumps(value).encode())

    def test_interruption_and_recovery(self):
        self.i.install(apply=True)
        before = self.i.state_file.read_bytes()
        self.desired[str(self.file)] = (b'next', 0o644)
        with patch('scripts.aco.install.write_json', side_effect=self.interrupt):
            with self.assertRaises(SystemExit):
                self.i.install(apply=True)
        self.assertEqual(self.file.read_bytes(), b'next')
        self.assertTrue(self.i.status()['recovery_required'])
        with self.assertRaises(Conflict):
            self.i.install(apply=True)
        self.assertEqual(self.i.recover()['status'], 'rolled_back')
        self.assertEqual(before, self.i.state_file.read_bytes())
        self.assertEqual(self.file.read_bytes(), b'updated')

    def interrupt(self, path, value):
        if path == self.i.state_file:
            raise SystemExit()
        atomic_write(path, json.dumps(value).encode())

    def test_isolation(self):
        codex = Installer(self.home)
        codex.skill_root.mkdir(parents=True)
        marker = codex.skill_root/'user'
        marker.write_bytes(b'custom')
        self.assertNotEqual(codex.state_root, self.i.state_root)
        self.i.install(apply=True)
        self.i.uninstall(True)
        self.assertEqual(marker.read_bytes(), b'custom')
        self.assertFalse(codex.state_root.exists())
        self.assertFalse(codex.agent_root.exists())

    def test_symlink_refused(self):
        self.root.mkdir(parents=True)
        (self.root/'aco').symlink_to(self.home)
        with self.assertRaises(ACOError):
            self.i.install(apply=True)

    def test_real_project_cli(self):
        project = self.home/'project'
        project.mkdir()
        cmd = [sys.executable, ROOT/'scripts/install_aco_claude_shortcuts.py', '--project', project]
        def call(*args):
            return json.loads(subprocess.check_output([*cmd, *args], env=dict(os.environ, HOME=str(self.home))))
        self.assertEqual(call()['status'], 'dry_run')
        self.assertFalse((project/'.claude').exists())
        self.assertEqual(call('--apply')['status'], 'installed_verified')
        self.assertTrue((project/'.claude/skills/aco/SKILL.md').is_file())
        self.assertFalse(self.root.exists())
        self.assertFalse((project/'.codex').exists())
        self.assertEqual(call('--status')['modified_or_missing'], [])
        self.assertEqual(call('--uninstall', '--apply')['status'], 'uninstalled_verified')

    def test_missing_retired_file_leaves_inventory(self):
        self.i.install(apply=True)
        self.file.unlink()
        self.desired.clear()
        self.i.install(apply=True)
        self.assertEqual(self.i.status()['managed_files'], 0)

    def test_other_directories_untouched(self):
        self.i.install(apply=True)
        folder = self.root/'aco-personal/empty'
        folder.mkdir(parents=True)
        self.i.uninstall(True)
        self.assertTrue(folder.is_dir())
