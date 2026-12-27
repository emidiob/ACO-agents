#!/usr/bin/env python3
"""Preview or apply a managed ACO skills update for Claude Code."""
import argparse
import json
from pathlib import Path

from aco.common import ACOError
from aco.install import Installer


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', type=Path, help='Use PROJECT/.claude/skills')
    parser.add_argument('--apply', action='store_true', help='Commit the previewed changes')
    parser.add_argument('--adopt-from', type=Path, metavar='OLD_RELEASE',
                        help='One-time migration using a trusted extracted ACO release')
    parser.add_argument('--backup-modified', action='store_true',
                        help='Allow replacement/removal of locally edited managed files after backup')
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--status', action='store_true', help='Inspect the inventory and local changes')
    actions.add_argument('--recover', action='store_true', help='Roll back an interrupted transaction')
    actions.add_argument('--uninstall', action='store_true', help='Preview managed removal, use --apply to commit')
    args = parser.parse_args()
    if (args.status or args.recover) and (args.apply or args.adopt_from or args.backup_modified):
        parser.error('Run --status or --recover separately')
    if args.adopt_from and (args.uninstall or args.backup_modified):
        parser.error('Only matching files may be adopted, without overwrite or uninstall options')
    try:
        installer = Installer(project=args.project, host='claude')
        if args.status:
            result = installer.status()
        elif args.recover:
            result = installer.recover()
        elif args.uninstall:
            result = installer.uninstall(args.apply, args.backup_modified)
        else:
            result = installer.install(apply=args.apply, backup_modified=args.backup_modified,
                                       adopt_from=args.adopt_from)
        if 'changes' in result:
            changes = result['changes']
            result['counts'] = {kind: sum(item['action'] == kind for item in changes)
                                for kind in ('create', 'replace', 'remove')}
            if args.apply:
                del result['changes']
        print(json.dumps(result, indent=2, ensure_ascii=False))
    except (ACOError, OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f'ERROR: {exc}\n')


if __name__ == '__main__':
    main()
