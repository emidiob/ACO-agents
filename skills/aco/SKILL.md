---
name: aco
description: "ACO Concierge entrypoint. Invoke as /aco in Claude Code or $aco in Codex. Route creative, studio and organizational tasks using the canonical ACO runtime."
---

# /aco — ACO Concierge

Resolve `aco://current` from the checkout or installed `../aco-office-concierge/runtime/`. Report a version only when `VERSION` and `registry/bootstrap.json` agree. Flag missing or conflicting evidence.

This router requires host discovery. ChatGPT treats commands as text. Read `../aco-office-concierge/SKILL.md`, then only relevant protocols, office and specialist methods. Use the smallest team. Respect permissions and verify outputs.

## Argument dispatch

- `/aco <task>` or `/aco` → Concierge
- `/aco help` → `../aco-help/SKILL.md`
- `/aco skills` → `../aco-skills/SKILL.md`
- `/aco webdesign` → `../aco-webdesign/SKILL.md`
- `/aco motion` → `../aco-motion/SKILL.md`
- `/aco image` → `../aco-image/SKILL.md`
- `/aco video` → `../aco-video/SKILL.md`
- `/aco capture` → `../aco-capture/SKILL.md`
- `/aco genjutsu` → `../aco-genjutsu/SKILL.md` (prompt only)

Exclude candidates by default. Only on explicit opt-in use `skill-search --include-candidates` and `skill-resolve --allow-candidate` as experimental guidance. Never promote implicitly or install unverified Mimic executables.

Before persistent writes follow `../aco-office-concierge/references/protocols/COMPACT-MEMORY.md`. Keep private context outside the library.

## Automatic visual-taste gate (ACO-TASTE-GLOBAL-108)

For visual work automatically load [routing](../aco-office-concierge/references/protocols/VISUAL-TASTE-ROUTING.md) and [ACO Taste](../aco-taste/SKILL.md). Preserve approved designs in small edits. Inspect actual output with the medium-specific method.

For visual briefs, presets, gallery remix, HTML/SVG or export, use Open Design in the Concierge runtime (`scripts/aco_open_design.py --help`). Verify export availability and external handoff authorization separately.
