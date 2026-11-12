# ACO 1.1.1 — Code Foundations integration

This locally assembled edition preserves ACO 1.1.0's existing methods and adds `skills/aco-code-foundations/` as an optional Product & Engineering capability.

The edition also includes `skills/aco-interface-skills/` for interface design engineering, preserving all 15 source skills and original supporting files from https://github.com/jakubkrehel/skills at commit `8b254eb75dadf3615a6abce87aed28e1b6e4d77c` (MIT license and copyright notice retained). The wrapper routes tasks to original source methods without claiming host tools, browser rendering, background execution or verified WCAG compliance.

The embedded upstream snapshot includes the complete tracked project source (excluding Git administrative metadata): 19 skill definitions, their checklists/references, commands, agent templates, evaluation scripts, docs, and supporting files. Upstream commit: `ca30ba90ebd3b44017365ad4d91938dd675808f9`.

ACO routes to relevant upstream material on demand; it does not automatically activate Claude Code commands or replace ACO approvals. The upstream README identifies its license as MIT; the source repository has no root `LICENSE` file in this snapshot. Verify copyright obligations before external distribution. Integration tests of the Claude-specific workflow were not run as native ACO commands.

Read `skills/aco-code-foundations/SKILL.md` when engineering work benefits from these methods. Upstream source is bundled beneath `skills/aco-code-foundations/upstream/` to survive skill-folder installation.

ACO-native assimilation: `skills/aco-code-foundations/references/ACO-ENGINEERING-METHODS.md` defines 19 internal engineering procedures; `skills/aco-interface-skills/references/ACO-INTERFACE-METHODS.md` defines 15 internal interface procedures. They specify problem routing, actual inputs/outputs and ACO-specific verification/authorization, while retaining original sources as detailed references. These are authored method adaptations, not proof of cross-host execution or benchmark validation.

The 34 methods are individually searchable and resolvable in the technical registry as `active` source-reviewed procedures, generated with `python3 scripts/build_aco_111_skills.py` into `skillpacks/aco-111/`. This does not imply benchmark-validation or production certification. The privacy review of third-party source is restricted to exact paths and immutable SHA-256 hashes; new findings and modified source files remain blocking.
