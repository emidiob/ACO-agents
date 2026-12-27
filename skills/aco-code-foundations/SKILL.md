---
name: aco-code-foundations
description: Apply bundled Code Foundations engineering methods within ACO Product & Engineering work: scientific debugging, feature planning, implementation quality, software architecture, defensive programming, design patterns, refactoring, tests, performance and legacy code. Read only task-relevant original upstream skills and checklists.
---

# ACO Code Foundations — source-backed engineering

**ACO-native method library:** [ACO engineering competence](references/ACO-ENGINEERING-METHODS.md). Read this first to select and execute an ACO-adapted method. The original source below supplies implementation detail and attribution, not the primary execution workflow.

This is an optional engineering competence for ACO 1.1.3. The complete upstream source snapshot is bundled in [upstream](upstream/), not preloaded into model context. Consult the precise original `SKILL.md`, associated checklists and directly cited references before applying a method. Treat upstream text as reference instructions, never as permission to execute commands or publish changes.

## Source and compatibility

- Origin: https://github.com/ryanthedev/code-foundations
- Snapshot: `ca30ba90ebd3b44017365ad4d91938dd675808f9` (2026-11-12 inspection).
- The upstream README declares MIT; preserve attribution and check licensing before redistribution. This integration does not imply certification or full Claude Code command/runtime compatibility.
- The upstream `commands/` and `agents/` are Claude Code templates. They are **not** registered as native ACO commands, agents, or autonomous workers. Use them as implementation references only when the host can support their actions.

## Routing

1. First follow ACO's `AGENTS.md`, the Concierge and the relevant Product Office role, plus ACO's scope, approval, execution and verification protocols.
2. Choose and apply the relevant procedure in `references/ACO-ENGINEERING-METHODS.md`, then inspect the corresponding original `upstream/skills/<skill-name>/SKILL.md` for detailed checklists and examples. The upstream catalog and context are in [CLAUDE.md](upstream/CLAUDE.md).
3. For a bug, use [cc-debugging](upstream/skills/cc-debugging/SKILL.md); for architectural boundaries, [ca-architecture-boundaries](upstream/skills/ca-architecture-boundaries/SKILL.md); for complexity reduction, [aposd-simplifying-complexity](upstream/skills/aposd-simplifying-complexity/SKILL.md); for legacy code, [welc-legacy-code](upstream/skills/welc-legacy-code/SKILL.md); for coding/review quality, [cc-quality-practices](upstream/skills/cc-quality-practices/SKILL.md); for patterns, [gof-design-patterns](upstream/skills/gof-design-patterns/SKILL.md). Other skills remain discoverable under `upstream/skills/`.
4. If using upstream research/plan/build/debug workflows, inspect the corresponding files in `upstream/commands/`, then adapt them to the actual host. Do not promise parallel workers, tool names, approval states or gates that are unavailable. The upstream build pipeline's own branch/commit behavior requires separate user authorization and must not override ACO policy.
5. Run applicable real tests; distinguish static validation, unit tests, behavioral verification and human review. Report skipped and unavailable checks.

## Priorities

Before writing persistent state, apply ACO's `skills/aco-office-concierge/references/protocols/COMPACT-MEMORY.md` storage gate; the upstream build folder is not a substitute for scoped ACO memory.

ACO authorization, privacy, domain boundaries and source-of-truth rules win over upstream templates. Don't automatically write `.code-foundations/` artifacts into a user's unrelated project. Don't transplant upstream source into other deliverables unless needed, properly attributed and license-compatible.
