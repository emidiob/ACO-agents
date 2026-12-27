#!/usr/bin/env python3
"""Generate Codex TOMLs, catalogue, template mirrors and minimal installed runtime.
Canonical role methods live only under skills/*/references/agents/*.md.
"""
from __future__ import annotations
import argparse
import os
import json
import re
import sys
from urllib.parse import unquote
from pathlib import Path
R = Path(__file__).resolve().parents[1]


def encoded(v):
    return json.dumps(v, ensure_ascii=False)


def native_references(instructions, canonical_path, version):
    """Resolve source-relative Markdown links to portable paths under a skills root.

    A TOML lives outside the canonical role directory. Copying ../ references
    unchanged silently points at the wrong files in ~/.codex/agents.
    """
    role_dir = (R / canonical_path).parent
    def replace_link(match):
        target = match.group(2)
        if '://' in target or target.startswith(('#', 'mailto:')):
            return match.group(0)
        part, sep, fragment = target.partition('#')
        resolved = (role_dir / unquote(part)).resolve()
        if resolved.is_relative_to(R / 'skills'):
            if not resolved.exists():
                raise ValueError('Missing canonical method link: ' + canonical_path + ': ' + target)
            portable = resolved.relative_to(R / 'skills').as_posix()
            return '[' + match.group(1) + '](' + portable + (sep + fragment if sep else '') + ')'
        return match.group(0)
    converted = re.sub(r'\[([^\]]+)\]\(([^\s)]+)\)', replace_link, instructions)
    header = (
        'NATIVE PROFILE REFERENCE RESOLUTION\n'
        'ACO version: ' + version + '. Canonical source: ' + canonical_path + '.\n'
        'Links beginning aco- in this profile are relative to the SELECTED skills root, '
        'not to this TOML or the current work directory. Locate the matching project '
        '.agents/skills or user ~/.agents/skills installation; in the source checkout '
        'use its skills/ directory. Resolve those links under that root and verify '
        'the actual file/version before reading. Do not silently mix installations. '
        'If the source is unavailable, report it rather than inventing a loaded method.\n\n'
    )
    return header + converted


def md_section(text, prefix):
    m = re.search(r'^## ' + re.escape(prefix) + r'.*?\n(.*?)(?=^## |\Z)', text, re.M | re.S)
    return m.group(1).strip() if m else ''


def outputs():
    roles = {}
    for p in sorted((R/'skills').glob('*/references/agents/*.md')):
        t = p.read_text()
        key = re.search(r'\*\*Agent key:\*\* `([^`]+)`', t).group(1)
        office = re.search(r'\*\*Office:\*\* `([^`]+)`', t).group(1)
        description = re.search(r'\*\*Description:\*\* (.*)', t).group(1)
        if key in roles:
            raise ValueError('Duplicate canonical agent key: ' + key)
        roles[key] = {'office': office, 'description': description,
                      'path': p.relative_to(R).as_posix(),
                      'skill_path': p.relative_to(R/'skills').as_posix(),
                      'native_name': 'aco_' + key,
                      'codex_path': f'extras/codex-custom-agents/{office}/aco-{key.replace("_","-")}.toml',
                      'instructions': t.split('## Instructions\n',1)[1].strip()}
    office_spec=json.loads((R/'config/offices.json').read_text())['offices']
    leads={k:v['lead'] for k,v in office_spec.items()}
    dependencies={k:v.get('dependencies',[]) for k,v in office_spec.items()}
    skill_names=sorted(p.parent.name for p in (R/'skills').glob('*/SKILL.md'))
    for dep in sum(dependencies.values(), []):
        if dep not in roles:raise ValueError('Missing dependency: '+dep)
    cat = {'schema_version':1, 'aco_version':(R/'VERSION').read_text().strip(),
           'skill_count':len(skill_names), 'role_count':len(roles), 'skills':skill_names,
           'offices':{o:{'lead':l,'dependencies':dependencies.get(o,[]),
                         'count':sum(a['office']==o for a in roles.values())} for o,l in leads.items()},
           'agents':{k:{f:v for f,v in d.items() if f!='instructions'} for k,d in roles.items()}}
    routing_hints=json.loads((R/'config/routing-hints.json').read_text())
    if routing_hints.get('aco_version') != cat['aco_version']:
        raise ValueError('Routing-hints version mismatch')
    role_contracts={'schema_version':1,'aco_version':cat['aco_version'],'roles':{}}
    for key,d in roles.items():
        source=(R/d['path']).read_text()
        hints=routing_hints.get('role_hints',{}).get(key,[])
        role_contracts['roles'][key]={
            'office':d['office'],
            'purpose':d['description'],
            'use_when':hints or [d['description']],
            'avoid_when':['The task is outside this role boundary or another specialist has a materially more specific mandate.'],
            'inputs':md_section(source,'Intake'),
            'method':md_section(source,'Method'),
            'outputs':md_section(source,'Deliverables'),
            'verification':md_section(source,'Acceptance and evidence'),
            'escalation':md_section(source,'Escalation'),
            'source_path':d['path']
        }
    out = {'catalog.json':(json.dumps(cat,indent=2,ensure_ascii=False)+'\n').encode(),
           'skills/aco-office-concierge/references/CATALOG.json':(json.dumps(cat,indent=2,ensure_ascii=False)+'\n').encode(),
           'config/role-contracts.json':(json.dumps(role_contracts,indent=2,ensure_ascii=False)+'\n').encode()}
    pattern = re.compile(r'(?<![\w])('+'|'.join(sorted(map(re.escape,roles),key=len,reverse=True))+r')(?![\w])')
    for key,d in roles.items():
        instructions = pattern.sub(lambda m:'aco_'+m.group(1),d['instructions'])
        instructions = native_references(instructions, d['path'], cat['aco_version'])
        out[d['codex_path']] = (f'name = {encoded(d["native_name"])}\n'
                               f'description = {encoded(d["description"])}\n'
                               f'developer_instructions = {encoded(instructions)}\n').encode()
    for p in (R/'assets/context-templates').glob('*.md'):
        out['skills/aco-context-setup/references/templates/'+p.name]=p.read_bytes()
    # A small runtime accompanies the native skill; not a duplicated canonical role collection.
    base='skills/aco-office-concierge/runtime/'
    out[base+'VERSION']=(R/'VERSION').read_bytes()
    out[base+'catalog.json']=out['catalog.json']
    out[base+'RUNTIME-ONLY']=b'Local compact knowledge, optional resource selection and checks only. Use the full source release for install, migrate and validate. Legacy event storage is explicit opt-in.\n'
    for name in ('aco_cli.py','aco_open_design.py','aco_open_design_deep.py','aco/__init__.py','aco/open_design.py','aco/open_design_deep.py','aco/open_design_systems.py','aco/open_design_gallery.py','aco/open_design_render.py','aco/open_design_export.py','aco/open_design_vector.py','aco/open_design_handoff.py','aco/common.py','aco/memory.py','aco/drive.py','aco/cli.py','aco/planning.py','aco/production.py','aco/finance.py','aco/specialist.py','aco/compact.py','aco/resources.py','aco/tidy.py','aco/canonical_sync.py','aco/readiness.py','aco/harness.py','aco/routing.py','aco/quality.py','aco/execution.py','aco/delegation.py','aco/hybrid.py','aco/context.py','aco/scope.py','aco/efficiency.py','aco/integrations.py','aco/privacy.py','aco/goals.py','aco/autonomy.py','aco/adaptive.py','aco/bootstrap.py','aco/token_budget.py','aco/context_compiler.py','aco/skills.py','aco/kernel.py','aco/work.py','aco/os_benchmark.py'):
        out[base+'scripts/'+name]=(R/'scripts'/name).read_bytes()
    out[base+'examples/deep-design-campaign.json']=(R/'examples/deep-design-campaign.json').read_bytes()
    out[base+'assets/open-design/gallery.json']=(R/'assets/open-design/gallery.json').read_bytes()
    for p in (R/'assets/context-templates').glob('*.md'):
        out[base+'assets/context-templates/'+p.name]=p.read_bytes()
    out[base+'config/workflows.json']=(R/'skills/aco-office-concierge/references/WORKFLOWS.json').read_bytes()
    resources_path=R/'skills/aco-office-concierge/references/resources/REGISTRY.json'
    resources=json.loads(resources_path.read_text())
    out[base+'config/resources.json']=resources_path.read_bytes()
    out[base+'config/evals.json']=(R/'config/evals.json').read_bytes()
    out[base+'config/routing-hints.json']=(R/'config/routing-hints.json').read_bytes()
    out[base+'config/routing-benchmark.json']=(R/'config/routing-benchmark.json').read_bytes()
    out[base+'config/routing-examples.json']=(R/'config/routing-examples.json').read_bytes()
    out[base+'config/routing-final-holdout.json']=(R/'config/routing-final-holdout.json').read_bytes()
    out[base+'config/routing-v072-holdout-3.json']=(R/'config/routing-v072-holdout-3.json').read_bytes()
    out[base+'config/routing-v073-holdout-4.json']=(R/'config/routing-v073-holdout-4.json').read_bytes()
    out[base+'config/routing-v073-holdout-5.json']=(R/'config/routing-v073-holdout-5.json').read_bytes()
    out[base+'config/context-engine.json']=(R/'config/context-engine.json').read_bytes()
    out[base+'config/context-benchmark.json']=(R/'config/context-benchmark.json').read_bytes()
    out[base+'config/scope-boundary-benchmark-v073.json']=(R/'config/scope-boundary-benchmark-v073.json').read_bytes()
    out[base+'config/real-world-benchmark-v072.json']=(R/'config/real-world-benchmark-v072.json').read_bytes()
    out[base+'config/real-world-benchmark-v073.json']=(R/'config/real-world-benchmark-v073.json').read_bytes()
    out[base+'config/role-contracts.json']=out['config/role-contracts.json']
    for name in ('capabilities.json','permission-policy.json','adapter-contract.json','workflow-states.json','execution-benchmark.json','memory-classes.json','integration-adapters.json','delegation-benchmark.json','privacy-policy.json','integration-benchmark.json','goal-graph.json','autonomy-policy.json','autonomy-benchmark.json','adaptive-policy.json','adaptive-benchmark.json','adaptive-v090-holdout.json','token-policy.json','skill-policy.json','skill-benchmark.json','token-economy-benchmark.json','aco-os-benchmark.json','aco-os-v100-holdout-2.json','token-economy-v100-holdout-2.json','aco-os-v100-holdout-4.json','token-economy-v100-holdout-4.json'):
        out[base+'config/'+name]=(R/'config'/name).read_bytes()
    # ACO 1.0 bootstrap/skill registry: tiny indexes first, skill bodies on demand.
    out[base+'registry/bootstrap.json']=(R/'registry/bootstrap.json').read_bytes()
    out[base+'registry/skills.json']=(R/'registry/skills.json').read_bytes()
    out[base+'docs/GLOBAL-BOOTSTRAP.txt']=(R/'docs/GLOBAL-BOOTSTRAP.txt').read_bytes()
    for p in sorted((R/'skillpacks').rglob('*.json')):
        out[base+p.relative_to(R).as_posix()]=p.read_bytes()
    # One canonical JSON; generated compact browsing cards avoid loading all entries.
    rbase='skills/aco-office-concierge/references/resources/'
    overview=['# Optional ACO resources','',f'Version {cat["aco_version"]}; {len(resources["resources"])} deduplicated resources. NOT installed, connected or blanket-approved.','',
              'Use only relevant entries. Read the selected category card and original ACO method before use. Source review is not execution, security audit or license clearance. No upstream code/assets/models/fonts are bundled. Three ambiguous names stay gated.','',
              '| Resource | Type | Review | Category card |','|---|---|---|---|']
    cats=sorted({e['category'] for e in resources['resources']})
    for e in resources['resources']:
        overview.append(f'| {e["name"]} | {e["type"]} | {e["review_status"]} | [{e["category"]}](CATEGORY-{e["category"]}.md#{e["id"]}) |')
    for c in cats:
        lines=['# '+c.title()+' resources','', 'Optional catalogue, not an installation list. Consult current source and actual host capabilities.','']
        for e in resources['resources']:
            if e['category']!=c:continue
            lines += ['## '+e['id'],'', '**'+e['name']+'** · '+e['type']+' · '+e['review_status']+' · reviewed '+e['review_date'],'',
                      'Source: '+(e['source_url'] or 'Unresolved; exact link required.')+'',
                      '', '**Use:** '+e['use_when'],'', '**Avoid:** '+e['avoid_when'],'', '**Checks:** '+e['notes'], '',
                      'Roles: '+', '.join('`'+x+'`' for x in e['roles'])+'.', '',
                      'Required capabilities when executing: '+(', '.join(e['requirements']) or 'none declared; inspect the actual task/tool')+'.', '',
                      '[Original ACO method]('+e['method']+'). External upstream content is not bundled. No execution tests performed.','']
            if e.get('candidates'):lines+=['Unconfirmed candidates: '+', '.join(e['candidates'])+'. Obtain the exact intended source; do not auto-select.','']
        out[rbase+'CATEGORY-'+c+'.md']='\n'.join(lines).encode()
    overview += ['', '[Complete policy](../../../../docs/RESOURCE-REGISTRY.md) in the source release. In an installed skill, use the linked methods and protocols instead of expecting full documentation locally.']
    # Avoid linking outside installed skills while preserving full-source relative-link validation.
    overview[-1]='Read the relevant original method and `../protocols/COMPACT-MEMORY.md` before storing references; one bookmark must not create a Drive file.'
    out[rbase+'INDEX.md']='\n'.join(overview).encode()

    # Human index is generated, too: every role has a concrete canonical link.
    lines=['# ACO catalogue','',f'Version {cat["aco_version"]}. {len(roles)} generic role definitions; not {len(roles)} autonomous running processes.','',
           'Start with [CHATGPT.md](CHATGPT.md) or [AGENTS.md](AGENTS.md). Read only relevant skills and role methods.','']
    for office,meta in cat['offices'].items():
        lines += ['## '+office, '',f'Lead: `{meta["lead"]}`. Native agents use the `aco_` prefix.','']
        for k,d in roles.items():
            if d['office']==office:
                lines += [f'- [`{k}`]({d["path"]}) — {d["description"]}']
        if meta['dependencies']:lines += ['', 'Reused dependencies: '+', '.join('`'+x+'`' for x in meta['dependencies'])]
        lines += ['']
    # The full catalogue is available for inspection, but is not the startup payload.
    out['docs/ALL-ROLES.md']='\n'.join(lines).replace('](skills/','](../skills/').replace('](CHATGPT.md)','](../CHATGPT.md)').replace('](AGENTS.md)','](../AGENTS.md)').encode()
    short=['# ACO — routing index','',f'Version {cat["aco_version"]}; {len(roles)} role definitions and {len(skill_names)} skills. These are not permanently running agents.','',
           'Use skills/aco-office-concierge/references/protocols/GOAL-EXECUTION.md for Program → Goal → Task orchestration, DELEGATION.md before returning delegated professional judgment, CONTEXT-RETRIEVAL.md for progressive context, EXECUTION.md before consequential external actions, VERIFICATION.md before completion claims, and HYBRID-MEMORY.md plus COMPACT-MEMORY.md before persistent writes. Optional resource selection starts at skills/aco-office-concierge/references/resources/INDEX.md. Select an office below, then read its local ROLE-INDEX and only selected methods. Do not load the full catalogue by default.','']
    for office,meta in cat['offices'].items():
        skill='aco-office-concierge' if office=='shared' else 'aco-'+office
        dest=f'skills/{skill}/references/ROLE-INDEX.md'
        office_lines=['# '+office+' — role index','',f'Lead: `{meta["lead"]}`. Read only selected role instructions; native names use `aco_`.','']
        keys=[k for k,d in roles.items() if d['office']==office]+meta['dependencies']
        for k in keys:
            d=roles[k]
            relative=os.path.relpath(d['path'],str(Path(dest).parent))
            office_lines += [f'- [`{k}`]({relative}) — {d["description"]}']
        if office!='shared':
            office_lines += ['', 'Shared methods: [shared role index](../../aco-office-concierge/references/ROLE-INDEX.md).']
        out[dest]='\n'.join(office_lines).encode()
        short += [f'- **{office}** ({meta["count"]}): [start](skills/{skill}/SKILL.md) · [roles]({dest})']
    short += ['', '- **Context setup**: [start](skills/aco-context-setup/SKILL.md).',
              '- **Context steward**: [start](skills/aco-context-steward/SKILL.md).','',
              'Optional: [visual agent catalogue](docs/AGENT-CATALOG.md) · [all roles with descriptions](docs/ALL-ROLES.md); `catalog.json` is the machine-readable path/dependency registry, not the default conversational context.']
    out['ACO-INDEX.md']='\n'.join(short).encode()
    # Generated visual catalogue: no manually maintained duplicate list.
    icons={'artist-office':'🎨','organization-office':'🏛️','agency-office':'🎯','product-office':'💻','legal-office':'⚖️','recruitment-office':'💼','shared':'🧭','finance-office':'💰','commercial-office':'📈','people-office':'👥','delivery-office':'📋','administration-office':'🗂️','production-office':'🎬','publishing-office':'📚'}
    visual=['# ACO — visual agent catalogue','',f'Version {cat["aco_version"]} · {len(roles)} canonical roles · {len(skill_names)} entry-point skills.','', 'Roles are reusable methods, not constantly running employees. Usually brief the Concierge rather than choosing a large team.','']
    for office,meta in cat['offices'].items():
        visual += [f'## {icons.get(office,"🧩")} {office} — {meta["count"]}','']
        for key,d in roles.items():
            if d['office']==office:
                icon='🧪' if any(s in key for s in ('test','qc','review','critic','evaluation')) else '✍️' if any(s in key for s in ('writer','editor')) else icons.get(office,'🧩')
                title=key.replace('_',' ').title()
                visual += [f'- {icon} **{title}** — [`{key}`](../{d["path"]})']
        visual += ['']
    out['docs/AGENT-CATALOG.md']='\n'.join(visual).encode()

    # Native help is derived from every real skill entrypoint, so offices cannot disappear.
    menu = ['# ACO — complete command menu', '',
            'Claude Code uses `/name`; Codex uses `$name`. Availability requires host discovery.', '',
            'Use `/aco webdesign`, `/aco motion`, `/aco video`, `/aco image`, `/aco capture`, `/aco genjutsu`, `/aco skills` or `/aco help` as Concierge routes. In Codex pass these arguments to `$aco`.', '']
    groups = [('Creative shortcuts and help', [n for n in skill_names if not n.endswith('-office') and n not in ('aco-office-concierge', 'aco-context-setup', 'aco-context-steward')]),
              ('Offices', [n for n in skill_names if n.endswith('-office') or n == 'aco-office-concierge']),
              ('Context', [n for n in skill_names if n in ('aco-context-setup', 'aco-context-steward')])]
    for heading, entries in groups:
        menu += ['## ' + heading, '', '| Claude Code | Codex | Purpose |', '|---|---|---|']
        for name in entries:
            body = (R/'skills'/name/'SKILL.md').read_text()
            description = re.search(r'^description: (.+)$', body, re.M).group(1).strip().strip('"')
            menu += [f'| `/{name}` | `${name}` | {description.replace("|", "/")} |']
        menu += ['']
    menu += ['## Internal methods and terminal tools', '',
             'Role IDs such as `motion_designer` are internal methods, not native commands. Use the office role index when you need them.',
             '`aco-skills` shows the separate technical registry and its active/candidate status. Native entry skills and external upstream skills are not additional validated registry entries.',
             'From a complete source checkout: `python3 scripts/aco_cli.py --help` lists every actual terminal subcommand. In an installed root use `aco-office-concierge/runtime/scripts/aco_cli.py --help`.',
             'Common terminal tools include `install`, `install-status`, `validate`, `skill-search`, `skill-resolve`, `capability-audit`, `goal-status` and `autonomy-plan`. Inspect `<command> --help` for arguments; these are not slash commands.', '',
             '## Native motion design', '',
             '`aco-motion` contains native ACO methods for create, animate, captions, maps, edit, preview, render, app, web, audit and upgrade. These are arguments to the skill, not additional registered commands. No external agent skill is required; real engines and project dependencies are checked per task.', '']
    web_operations = json.loads((R/'skills/aco-webdesign/assets/operations.json').read_text())
    menu += ['## Native web design', '',
             '`aco-webdesign <operation> <target>` selects an ACO method. In Codex use `$aco-webdesign`; in Claude use `/aco-webdesign`. These arguments are not separate host commands.', '',
             ', '.join('`' + item['name'] + '`' for item in web_operations) + '.', '',
             'The native kit provides external-data search, design-system proposals, 17 structural checks, 62 design-review rules, a source-backed static HTML live editor, 64 HTML component recipes, 16 original effects, a Vite source editor bridge and eight stateful components each for React and Vue. See `aco-webdesign/references/interactive-tools.md` for executable commands and supported formats.', '']
    out['skills/aco-help/references/commands.md'] = '\n'.join(menu).encode()
    out['docs/ACO-COMMANDS.md'] = '\n'.join(menu).encode()

    # Portable creative skills share maintained sources; never hand-edit derived copies.
    creative = ('aco-capture', 'aco-image', 'aco-video', 'aco-genjutsu')
    for name in creative:
        base = 'skills/' + name + '/'
        out[base + 'references/project-contract.md'] = (R/'skills/aco-motion/references/project-contract.md').read_bytes()
        installer = (R/'skills/aco-motion/scripts/install_standalone.py').read_text().replace('aco-motion', name)
        out[base + 'scripts/install_standalone.py'] = installer.encode()
        out[base + 'references/portable-workflow.md'] = (            '# Portable creative workflow\n\n'
            'This skill works independently in Claude Code or Codex, including their VS Code extensions. '
            'Use `python3 scripts/install_standalone.py --host claude` or `--host codex` from this skill folder to preview installation; '
            'add `--apply` to install, optionally `--project /absolute/project` for project-local discovery. '
            'Use the integrated ACO installer for existing full installations; the standalone installer preserves modified or unowned destinations.\n\n'
            'For Capture, Image and Video, `python3 scripts/reference_inventory.py /absolute/reference.png --output /new/private/references.json` '
            'records existing files and SHA-256 hashes. Inspect each image separately, assign purpose, and map provider bindings only after verifying the interface. '
            'The inventory never claims visual review or upload. Genjutsu instead uses its richer `inspect_video.py` and `check_reference_pack.py` workflow.\n\n'
            'The package contains original ACO methods and local helpers, not model weights or upstream skills. '
            'Python 3 is required for helpers; Genjutsu extraction additionally needs ffmpeg/ffprobe. '
            'Actual image/video generation needs a connected tool. Packaging and unit tests do not prove generation quality or fresh host discovery.\n'
        ).encode()
        if name != 'aco-genjutsu':
            out[base + 'scripts/reference_inventory.py'] = (R/'scripts/creative_reference_inventory.py').read_bytes()
    for name in ('aco-capture', 'aco-image'):
        out['skills/' + name + '/references/capture.md'] = (R/'skills/aco-office-concierge/references/playbooks/ACO-CAPTURE.md').read_bytes()
    for name, refs in {'aco-image': ('visual-language',), 'aco-video': ('prompt-notation', 'generation-modes', 'worked-cases')}.items():
        for ref in refs:
            out['skills/' + name + '/references/' + ref + '.md'] = (R/'skills/aco-genjutsu/references'/ (ref + '.md')).read_bytes()

    out['skills/aco-webdesign/references/project-contract.md'] = (R/'skills/aco-motion/references/project-contract.md').read_bytes()
    out['skills/aco-webdesign/scripts/install_standalone.py'] = (R/'skills/aco-motion/scripts/install_standalone.py').read_text().replace('aco-motion', 'aco-webdesign').encode()

    return out


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--check',action='store_true');args=ap.parse_args()
    generated=outputs();bad=[]
    for name,content in generated.items():
        p=R/name
        if args.check:
            if not p.is_file() or p.read_bytes()!=content:bad.append(name)
        else:
            p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(content)
    if bad:
        print('Generated files out of date:\n'+'\n'.join(bad));sys.exit(1)
    print(f'{"Verified" if args.check else "Generated"} {len(generated)} derived files')
if __name__=='__main__':main()
