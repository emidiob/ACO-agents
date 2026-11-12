# ACO — Codex instructions

## Interfaces design-engineering methods (1.1.1)

For UI design/build/review, responsive layouts, typography, colors, accessibility, microinteractions, product copy and component state testing, also read `skills/aco-interface-skills/SKILL.md` and only the relevant original upstream files. All 15 original skill definitions and their supporting source are bundled. Apply ACO Taste routing and actual-artifact verification; upstream host-specific commands are not native ACO commands.

## Code Foundations — optional engineering competence (1.1.1)

For Product & Engineering tasks involving coding, debugging, architecture, refactoring or reviews, load `skills/aco-code-foundations/SKILL.md` and only the relevant original upstream files it identifies. The full source snapshot is bundled in its `upstream/` directory. Claude-specific agents and commands are reference-only, not native ACO capabilities; ACO authorization, verification and scope protocols take precedence.

## ACO Quick Commands — optional host skills

This distribution includes nine native skill entrypoints documented in [ACO-COMMANDS](docs/ACO-COMMANDS.md): `aco`, `aco-genjutsu`, `aco-video`, `aco-image`, `aco-capture`, `aco-skills`, `aco-motion`, `aco-webdesign`, and `aco-help`. In Claude Code invoke `/aco` or `/aco-genjutsu` after the local host discovers the skills; in Codex use `$aco` / `$aco-genjutsu` where supported. In ChatGPT these strings are plain text requests, not installed native slash commands. Follow the central Concierge and existing scope/permission/verification protocols. `aco-genjutsu` is **prompt-only**: do not render or send video without separate action authorization. Candidate technical methods can be explicitly inspected for experimental use but must not be called validated or silently promoted.


This checkout is the generic ACO library, NOT a client project or private knowledge store. Do not write filled contexts, client work, keys, session history or private provider IDs here. When asked to use ACO for another task, work in that task's own repository/folder.

Read `CHATGPT.md`, the relevant section of `ACO-INDEX.md` and only the relevant `skills/aco-*/SKILL.md` and canonical role methods. Native optional profiles are generated with `aco_` names. Do not assume a role file was spawned as an independent process; use actual delegation tools only when available.

Use the common protocols in `skills/aco-office-concierge/references/protocols/`. For durable dependent work start with `GOAL-EXECUTION.md`; keep one-step requests direct. Apply `DELEGATION.md` before asking the task owner to make a decision that belongs to the delegated role. Start with `CONTEXT-RETRIEVAL.md` for large/private context, `PLANNING-AND-APPROVAL.md` before consequential execution, `HYBRID-MEMORY.md` for persistence/code intelligence and `VERIFICATION.md` before completion claims. Resolve organization/activity/client/brand/project scope and create an independent session. Checkpoint substantial work with exact artifacts/tests/results; do not claim that local files updated Drive. Use connected tools for authorized Drive operations, or leave a pending packet. No secret collection, forced push or production deployment without explicit permission.

For library development, edit canonical Markdown or source scripts, then run:
```
python3 scripts/generate.py
python3 scripts/build_manifest.py
python3 scripts/aco_cli.py validate
python3 -m unittest discover -s tests -v
```
Preserve the supplied proprietary `LICENSE` and `.git/`. Do not silently change licensing. Use the reviewed migration script for old ACO repository content, not wholesale deletion. Never remove unrelated/untracked files or alter provider access controls to make tests pass.

The task owner and actual host approval/sandbox policies outrank ACO role preferences. Report partial failures, untested integrations and conflicts explicitly.

## Validated Competence Skillpacks — 1.0.7

For professional-method work, read `skills/aco-office-concierge/references/competencies/INDEX.md`,
then load only the selected method, decisions and output. The 20 corresponding
technical skillpacks are `validated` for structured procedural checks and load without
experimental opt-in; they are not additional slash commands or professional certification.
Existing 30 unrelated technical candidates remain non-selectable.

## Short actions and early questions
Read the relevant already-authorized material; resolve delegated professional judgment when evidence is sufficient, ask only decisive missing facts/preferences/scope/authorization, then execute. Use the `INTERACTION.md` and `COMMUNICATIONS.md` protocols under `skills/aco-office-concierge/references/protocols/`. Routine tasks need no office-by-office narration. Full commissioned deliverables remain complete. Finance, Commercial, People, Delivery, Administration, Production and Publishing offices are indexed in ACO-INDEX.md; engineering remains Product Office. WhatsApp via a user-connected MCP is optional and never presumed connected.


## Shared storage gate and optional tool registry
Before any persistent write, read `skills/aco-office-concierge/references/protocols/COMPACT-MEMORY.md`. It replaces prior per-session/event file instructions. Do not create files/folders/registry entities for proposals, ideas, leads, applications or rejections; retain worthwhile items as rows in the existing scoped ACO.md. Active small clients/activities/brands/projects may remain sections. Real requested deliverables are allowed. Separate documents require actual commitment/existence plus independence, size or confidentiality. Never delete existing records automatically.

Use `skills/aco-office-concierge/references/resources/INDEX.md` only when a tool/reference could improve the task, then read the relevant category entry and linked original ACO method. All resources are optional; listing is not installation, access, verified safety or license clearance. Three screenshot names remain identity-gated. Keep actions short, clarify decisive missing facts early, and never upload private material or install dependencies without applicable approval.

Default durable memory is compact schema 2 plus Hybrid Memory routing. Never ask to connect Drive merely to start a task. Use an already-authorized persistent store when material; otherwise continue and report a pending save only when relevant. Old layout support requires explicit --legacy-memory; never auto-fallback.

## Consolidated methods and harness rules — 0.7.1
Use the task-specific method links in the selected role/office, not every method at startup. Artist growth starts with work, inquiry and capacity; brand approval is not market validation; publication readiness is not tool authorization. `capability-audit` only finds local command paths and never discovers credentials/accounts. Protected standards and learning resources may be reference-only. Do not create new knowledge files for new methods, ideas, proposals or tool bookmarks.


## Execution boundary — 0.7.1

Resolve real actions through the shared `EXECUTION.md` protocol. A role or optional resource does not prove a tool is connected. External sends, publications, applications, deployments, deletions, purchases, signatures and access changes require the exact available capability plus scoped approval where defined. Preserve actual receipts and reconcile unknown outcomes before retrying.

## Public distribution boundary

Publish product usage, implemented capabilities, necessary limitations, executable source/tests and required dependency attribution. Keep research comparisons, competitor inventories, development plans, product deliberations and internal execution reports outside this repository and outside release archives. Do not publish private working paths or links to internal archives. Keep licenses and attribution intact. User-facing documentation describes the shipped behavior; it must not imply unsupported capabilities. Before pushing or packaging, run the publication-boundary check.

## Automatic cross-office visual taste (ACO-TASTE-GLOBAL-108)

When the user asks ACO to create/edit/review any visual deliverable (web/UI, graphics, image/photo, video/Genjutsu, motion, 3D, print/PDF or presentations), you MUST load `skills/aco-office-concierge/references/protocols/VISUAL-TASTE-ROUTING.md` and the selected `skills/aco-taste/SKILL.md` alongside the existing specialist, even when `/aco-taste` was not typed. Use the medium-specific actual-artifact quality gate before completion; do not pretend source lint or a prompt proves good taste.
