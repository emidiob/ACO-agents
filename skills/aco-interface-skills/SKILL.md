---
name: aco-interface-skills
description: Use the bundled Interfaces agent skills for UI and web design engineering, interface audits, accessibility, typography, color systems, layout, UI polish, product writing, Figma/image-to-code implementation, responsive state/variant testing, and interaction analysis. Load relevant original skills on demand; follow ACO taste and execution gates.
---

# ACO Interfaces — source-backed UI methods

**ACO-native method library:** [ACO interface competence](references/ACO-INTERFACE-METHODS.md). Apply this internal decision and verification workflow first, then consult the source skills for detailed domain criteria.

This optional ACO 1.1.1 competence embeds the complete source snapshot from [Jakub Krehel's skills](upstream/README.md). Read the ACO-native procedure, then the selected original `SKILL.md` and any linked scripts, references and assets. Do not preload every skill. The source snapshot includes its MIT [LICENSE](upstream/LICENSE).

## Source

- Repository: https://github.com/jakubkrehel/skills
- Pinned commit: `8b254eb75dadf3615a6abce87aed28e1b6e4d77c`.
- Attribution and original copyright remain with Jakub Krehel. Do not change bundled source or imply it was authored by ACO.

## Routing by task

| Task | Original skill |
|---|---|
| Full UI critique and ranked issues | [better-interface](upstream/skills/better-interface/SKILL.md) |
| Fine UI detail, icons, visual motion | [better-ui](upstream/skills/better-ui/SKILL.md) |
| Type systems and copy rendering | [better-typography](upstream/skills/better-typography/SKILL.md) |
| Color tokens and contrast | [better-colors](upstream/skills/better-colors/SKILL.md) |
| Keyboard, screen readers and WCAG | [better-accessibility](upstream/skills/better-accessibility/SKILL.md) |
| Responsive and multilingual layout | [better-layout](upstream/skills/better-layout/SKILL.md) |
| Product and interface copy | [better-writing](upstream/skills/better-writing/SKILL.md) |
| Code-change regressions | [interface-review](upstream/skills/interface-review/SKILL.md) |
| Explain visual implementation | [explain-interface](upstream/skills/explain-interface/SKILL.md) |
| Stress-test component scenarios | [break](upstream/skills/break/SKILL.md) |
| Build UI from reference | [build-design](upstream/skills/build-design/SKILL.md) |
| Technical object illustration | [teardown](upstream/skills/teardown/SKILL.md) |
| Render component states | [state-machine](upstream/skills/state-machine/SKILL.md) |
| Explore component options | [variant](upstream/skills/variant/SKILL.md) |
| Explore project improvements asynchronously | [afk](upstream/skills/afk/SKILL.md) |

## ACO operating rules

Before any persistent record, follow `skills/aco-office-concierge/references/protocols/COMPACT-MEMORY.md`; visual artifacts and private project state remain outside the generic ACO library unless expressly commissioned.

1. Resolve the current project and follow ACO's Concierge, scoped context, authorization and execution protocols. For every visual deliverable also load `skills/aco-office-concierge/references/protocols/VISUAL-TASTE-ROUTING.md` and `skills/aco-taste/SKILL.md`.
2. Treat original skills as detailed engineering references. The upstream repository's installation commands and host-specific tools do **not** imply those tools are installed, authorized, or accessible in the current session.
3. Check available inputs, frameworks, browser/Figma capabilities and user authorization. Use the smallest practical subset of methods. Keep UI reviews evidence-based; do not certify accessibility merely by following a checklist.
4. For `afk`, do not initiate background work, branches, commits or deployments without the required authorization and host support. For `break`, `state-machine`, `variant`, `teardown`, and `build-design`, use actual rendering/export tools only where available and permitted.
5. Verify the real resulting UI at relevant widths, states and interaction modes. Clearly distinguish a design recommendation, source inspection, static test and rendered verification.
