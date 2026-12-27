# Changelog

## ACO 1.1.3 — Managed updates for Claude Code

Claude Code and Codex now share the installer engine. Each destination keeps its own private file inventory, checksums and backups. Managed upgrades detect local edits, remove obsolete managed files and roll back failed writes.

For a **previous copy-only installation**, point the first run at the trusted extracted release you originally installed. Replace the example path with the folder containing its VERSION and release/manifest.json. Omit `--apply` to preview.

```bash
python3 scripts/install_aco_claude_shortcuts.py --adopt-from "/path/to/old/ACO-agents" --apply
```

For a **fresh install or subsequent managed update**, run from the new extracted release:

```bash
python3 scripts/install_aco_claude_shortcuts.py --apply
```

Use the same `--project PATH` throughout for project-local installs. Adoption only accepts matching files. Inspect conflicts before using `--backup-modified` on managed updates. Use `--status` to check the inventory and `--recover` after an interrupted transaction. Restart Claude Code to check discovery.

## ACO 1.1.2 — Work planning, continuity and review

- Use `work-plan` to select roles, assess delegated decisions and load only the required context. Reuse unchanged sources only when the host confirms they are still available in the same scope.
- Resolve short Italian requests about quotations, video editing, subtitles and overdue invoices when the standard router needs clarification.
- Use `session-resume` to recover the brief and latest checkpoint for an open session in the matching workspace and entity.
- Run `work-review` before delivery to check the artifact digest, handoff and evidence references. Review the actual work and evidence separately.
- Resolve the runtime version from the installed metadata and include the routing catalog in the portable Concierge.

These commands run locally. They grant no external permissions and require no background service.

## 1.1.0 — Deep Design Production (2026-11-02)

- Deliver an original, source-based Deep Design production engine on top of ACO Taste and Open Design: three structurally distinct concept layouts, bounded reference observations, and explicit adaptation controls.
- Add deterministic multiformat/multilocale HTML production with approved content only, local artifact SHA-256 manifests and conservative static checks; optional real Chromium screenshot and overflow checks require an installed browser.
- Add `deep-plan`, `deep-study`, and `campaign` routes to Open Design; mirror the executable into the compact Concierge runtime, including its example packet.
- Reuse the existing Taste Deepening project-local feedback and review-cycle checks; do not claim model training, inferred translations, visual certification, independent human review or third-party assets.
- Keep 26 native entry skills and existing technical-registry candidate statuses; this is not a new background agent or remote design provider.
- Require the entire canonical generator/manifest/validator/publication and Python/Node suites on the actual 1.0.9 checkout before release; local compatibility tests alone are not sufficient.

## 1.0.9 — Unified Taste and Open Design (2026-10-30)

- Combine automatic cross-office ACO Taste direction and review with Open Design planning, tokens, gallery, HTML, SVG and optional export.
- Preserve the native `aco-taste` skill and automatic visual review routing across creative offices.
- Include Open Design in the portable Concierge runtime; keep static checks distinct from actual rendered review and external handoff execution.

## 1.0.8 — ACO Taste global visual quality (release candidate)

- Add `aco-taste` as a native, original visual direction/review skill for graphics, photography, video, motion, web/UI, editorial documents and spatial outputs.
- Wire Taste into Concierge and existing creative offices automatically; no explicit `/aco-taste` required for visual work.
- Add 50 ACO-original direction materials, project-scoped references/feedback, compare board, media evidence gate, motion and HTML heuristics and evidence-based DESIGN.md.
- Record third-party attribution and bounded synthetic tests. No blanket third-party code copying, cloud integration or aesthetic quality certification.


## 1.0.7 — Validated Professional Skillpacks (2026-10-29)

- Integrate 20 original office-shared professional methods and matching selectable
  technical skill bodies, with 37 reference-only sources and 40 annotated examples.
- Label the 20 new skill bodies `validated` for *synthetic procedural contract* checks,
  based on a frozen 400-case set (20 per skill), 95% minimum and zero critical errors.
- Preserve all 14 original active and 30 original experimental technical skills,
  role/office definitions, private scope, authorization policies and frozen history.
- Require exact candidate-hash approval before GitHub publication; no independent
  professional-quality certification or live model/provider execution is claimed.


## Updates — Webdesign

- Add 33 scoped agent methods, native BM25 over explicitly supplied external datasets, checksum-pinned data retrieval, source-linked design-system proposals and a 17-category rendered-DOM audit.

- Research eight current design-skill/component repositories and add original, portable `aco-webdesign` methods, six searchable directions, two runnable examples and limited static HTML checks.
- Connect Concierge, Product Office and generated help; 25 native entry skills, with unchanged technical registry statuses. No upstream skill installation or component bundling.


## 1.0.6 — Creative methods, motion design and complete help (2026-10-28)

- Require observed subject/object/camera motion events, source-to-target action mapping and final-prompt coverage before declaring a reference packet consistent.
- Detect missing motion records, unreviewed intervals, unresolved actions, lost prompt excerpts and timing gaps; these are declared-consistency checks, not automatic visual recognition or generation-quality evidence.

- Make Capture, Image, Video and Genjutsu portable from the same canonical sources, with ownership-safe Claude/Codex installers and reference inventories that distinguish files from visual review and provider uploads.
- Add independent package/install/hash tests and explicit image/video execution and acceptance workflows.

- Add an original runnable Remotion/UI starter, collision-safe project scaffolding, export metadata checks and standalone skill packaging/install/update.
- Integrated and standalone ACO Motion now use the same source and self-contained project contract; document Claude/Codex and VS Code extension boundaries.

- Replace external-skill routing with original, self-contained ACO motion modules covering creation, composition, captions/audio, maps, editing, preview/export, video apps/media, interactive UI, review and upgrades.
- Native ACO motion no longer loads or installs third-party agent skills; preserve real software requirements and distinguish local review from proprietary hosted services.

- Add original `aco-motion` routing and reference-guided video/UI workflows, with official Remotion and Motion skill selection and explicit service limits.
- Generate the complete Claude/Codex command menu from all 24 native entry skills, including offices and context; distinguish roles and terminal tools.
- Preserve technical registry candidate states and existing third-party licensing.

### Original ACO prompt workflow

- Complete local reference preparation with overview sheets, heuristic cut candidates, true frame timestamps and endpoint coverage. Add a reference-packet checker and require file/time bindings in the final prompt.
- Specify sequential transformed-reference creation, reuse of verified appearance, source/result comparison and saved image prompts; local checks do not certify an untested video generation.

- Fix reference delivery: Genjutsu must create, inspect and show usable reference image files before the final prompt. Missing video-provider settings do not block source extraction; requested transformations include the necessary reference stills.

- Add original ACO authoring notation, operation selection, visual-anchor preparation, camera/appearance guidance, worked cases and render diagnosis.
- Connect Genjutsu, Video and Image entrypoints to the complete local method. Same-scene recreation uses source anchors without requiring replacement characters.
- Add a local frame-inspection helper that records sampling limits and refuses output collisions. Existing registry candidate states and third-party notices are unchanged.

## 1.0.5 — ACO Genjutsu and Quick Commands

- Repair build-kit compatibility with both installer ownership guards, retain frozen routing checks while allowing the seven command aliases, and align current metadata/docs/tests with 1.0.5.

- Add 7 thin native command skills: `/aco`, `/aco-genjutsu`, `/aco-video`, `/aco-image`, `/aco-capture`, `/aco-skills`, `/aco-help` (Codex `$skillname` equivalent).
- Add `video.seedance.reference-video-replica` candidate, independently adapted with attribution from JutsuHQ (MIT); this performs prompt-writing only.
- Existing 29 technical candidates plus new Genjutsu method are explicitly accessible on demand; all stay candidate/unverified until benchmarked release promotion (44 technical total, 14 active and 30 candidates).
- Preserve 363 roles; 23 native entry skills (up from 16), 61 workflows, access policies, safety/provenance and no automatic API installation.
- Patch ACO managed install ownership to support the `aco` root skill folder; add focused regressions and regenerate integrity manifest.

## 1.0.4

- Add ACO Capture as a reusable photo-realistic still-image prompt-writing playbook: Frame → Moment → Light → Matter, seven single-style viewpoints and Night Fisheye Flash.
- Route Concierge, Art Director and Production roles to the new method on demand.
- Preserve 363 roles, 16 entry skills, 61 workflows, existing permission policies and the 43 technical registry entries (14 active / 29 candidates). No image-model activation.
- Add playbook-routing tests and rebuild generated runtime plus integrity manifest. Live image-rendering performance remains untested.

## 1.0.3

- Consolidate the merged macOS fixes: allow only verified root-owned standard `/var`, `/tmp` and `/etc` aliases; preserve rejection of user-created symlinks and unsafe traversal.
- Canonicalize Git-backed memory and compact handoff paths after path safety checks, including nested workspaces.
- Refresh README, beginner setup, start page, CLI, upgrade and validation guides; distinguish current instructions from historical reports.
- Preserve role counts, technical candidate status, integration resolver and existing permission policies. No new provider access or model activation.

## 1.0.2

- Add 12 shared generative-image skill candidates and four provider-specific candidate adapters for Nano Banana 2/2.1 and Seedream 4.5/5.
- Distinguish source-guided method extraction from actual model output validation: all 16 remain non-selectable candidate skills.
- Preserve the 1.0.1 Seedance candidates, 363 roles, 16 canonical entry skills, and all OS, security and token-economy behavior.
- Add image-skill regression gate and release report.

## 1.0.1

- Add 12 attributed, independently distilled Seedance technical modules as non-active skill candidates.
- Preserve 14 active foundational technical skills and original Mimic candidate without changing the 1.0 kernel.
- Expand skill-registry and skill-benchmark contracts to 27 technical entries; hold original 15 entries byte-equivalent in semantic content.
- Require real provider testing, explicit approval and release gate before Seedance activation.


## 1.1.0 (candidate build)

- Add 12 Seedance technical skill candidates with upstream provenance and per-skill token estimates.
- Preserve fail-closed candidate selection: no production activation without real output evaluation and release gates.
- Separate video prompting techniques from the ACO kernel; active 1.0 roles and permissions remain unchanged.

## 1.0.0

- Promote Concierge into a token-aware ACO OS kernel over persistent Program, Goal, Task, Context, Policy, Execution, Receipt and Skill references.
- Add `aco://current`, `ACO_RUNTIME_ROOT` and host-aware authorized repository/project resolution while keeping private durable `ACO_HOME` state separate from versioned code.
- Add Context Compiler + Token Budget Manager with progressive L0/L1/L2 loading, exact private-scope authorization, soft token targets, required-evidence overflow and snapshot/delta reuse.
- Add a technical Skill Registry, on-demand skill resolution and structured Skill Learning lifecycle; unverified candidates remain fail-closed.
- Add private `ACO_HOME/skills/candidates.json` accumulation via dry-run-by-default, idempotent `skill-candidate-store`; candidate storage never activates a skill.
- Seed 14 verified visual-research/product-design/frontend-motion skills; retain the unverified LittleDavi/Mimic lead as a non-selectable candidate.
- Add deterministic 28-case skill, 31-case OS and 32-case token-economy development gates.
- Record recovery holdout #3 as development evidence after it exposed an overly strict natural-language skill-search threshold; final fresh holdout #4 passes 20/20 OS and 10/10 token cases with 94.25% median input reduction and zero critical failures.
- Preserve all v0.7.x routing/context/execution gates, v0.8 Goal Graph/Autonomy and v0.9 Adaptive ACO behavior.
- Full release suite: 578/578 tests pass.


## 0.9.0

- Add scope-bound structured feedback records and append-only SHA-256 feedback ledgers; reject hidden-reasoning/scratchpad fields.
- Add deterministic candidate proposal from repeated evidence with minimum support/consensus; one-off corrections cannot become policy.
- Add bounded `ranking_feature_delta` and scoped output-preference candidates in `shadow_only` state.
- Add `shadow-rank` to compare adaptive ranking with the unchanged 0.8 Goal Graph score; the graph and production ranking are never mutated.
- Add exact-hash `promotion-check` requiring frozen benchmark evidence, historical regressions, explicit approval and rollback reference; the check never activates a candidate.
- Add Adaptive ACO CLI commands, runtime packaging, deterministic 32-case development benchmark, tests and release validation gate.
- Preserve the 363-role catalogue, 16 entry skills, 61 workflows and all 0.7/0.8 routing, privacy, execution and autonomy contracts.

## 0.8.0

- Add a scoped Goal Graph with `Program → Goal → Task → Dependency`, structural/cycle validation, explicit state transitions and deterministic next-best-action ranking.
- Add an Autonomy Engine that selects bounded graph work and resolves task action DAGs through existing capability, permission, approval and receipt contracts without calling providers itself.
- Add `SIMULATE` and `HOST_EXECUTION` modes, exact approval propagation, receipt-based verification, unknown-outcome reconciliation and bounded idempotent retry/fallback decisions.
- Keep action dependencies locked until predecessor receipt evidence is sufficient; professional/model tasks remain distinct from host capability actions.
- Add `goal-check`, `goal-status`, `goal-transition`, `autonomy-plan` and a 29-case deterministic autonomy benchmark gated at 100/100 with zero critical failures.
- Preserve the frozen v0.7.3 routing holdout byte-for-byte and retain all prior routing, context, memory, integration, execution, privacy and behavioral regression gates.
- Keep 363 roles, 16 skills, 61 workflows, 99 optional resources and the proprietary LICENSE unchanged.

## 0.7.3

- Harden cross-scope private context so foreign sources require an exact `scope_id` match in `authorized_private_scope_ids`; reject wildcard/global authorization and keep unknown private scope blocked.
- Centralize the private-scope decision used by both Context Engine and Hybrid Memory so retrieval policy cannot drift between subsystems.
- Preserve relevance/source/character budgets, `BLIND-FIRST`, Compact Memory, and the no-proactive-Drive rule.
- Generalize routing boundaries for cross-client private-context requests, independent non-client brand foundations, and client campaign work without adding roles.
- Add a 28-case adversarial scope-boundary benchmark, preserve the 120-scenario real-world suite, retain prior routing holdouts, and add a frozen 40-case final fresh holdout scoring 98.0/100 with zero critical failures on first execution.
- Record the failed development holdout separately instead of reusing it as fresh evidence; freeze routing semantics after the final holdout.
- Keep 363 roles, 16 skills, 61 workflows, 99 optional resources and the proprietary LICENSE unchanged.

## 0.7.2

- Add a deterministic Context Engine for `NONE`, `BLIND`, `LIGHT`, `FULL` and `BLIND-FIRST` with explicit source/character budgets and relevance floors.
- Enforce same-entity/client private-context boundaries: another client or unknown private scope is blocked unless cross-scope access is explicitly authorized.
- Extend Hybrid Memory with mode-aware read resolution while keeping normal work independent of Drive/persistence availability.
- Harden routing for artist-residency, independent brand-strategy and cross-client context-boundary requests without adding roles.
- Add a frozen 36-case third routing holdout plus a 30-case context benchmark and a 120-scenario routing/context/memory regression benchmark.
- Add context-efficiency metrics so release validation measures how much candidate context is actually selected, not only correctness.
- Keep 363 roles, 16 skills, 61 workflows, 99 optional resources, Compact Memory and the proprietary LICENSE unchanged.

## 0.7.1

- Concierge now resolves delegated professional judgment by default instead of handing role-owned prioritization/tool/method choices back to the user.
- Removed proactive Drive-memory invitation; unavailable persistence no longer blocks normal work.
- Added Hybrid Memory routing for durable context, code architecture, rebuildable code intelligence, research corpora, task context, receipts and runtime state.
- Added provider-neutral integration adapter resolution and deterministic integration/delegation benchmarks.
- Added optional, non-bundled codebase-memory references for code decision recall and structural code intelligence.
- Added a privacy/PII release gate and blocked packaging on unreviewed likely personal/private/credential findings.
- Removed the version-specific Codex migration prompt from the repository; evergreen upgrade procedure remains in `docs/UPGRADING.md`, while release-specific prompts are distributed beside ZIPs.

## 0.7.0

- Add a formal execution/capability layer without adding canonical roles or mandatory third-party runtimes.
- Distinguish learned knowledge, references, optional tools, connected integrations, local runtimes, unavailable and blocked capabilities.
- Add permission levels for read/draft/preview/write/share/send/publish/apply/deploy/delete/purchase/sign actions with exact packet-bound approvals for consequential steps.
- Add host-adapter contracts, execution receipts, unknown-outcome reconciliation, workflow-state validation and operational summaries.
- Add deterministic execution-policy conformance benchmark and release validation gate; retain the frozen v0.6.2 routing regression gate.
- Keep Compact Memory and Pipeline ≠ Project: workflow state and receipts do not create permanent files or entities by default.
- Keep 363 roles, 16 skills, 61 workflows, 97 optional resources and the proprietary LICENSE unchanged.

## 0.6.2

- Add generated structured contracts for all 363 canonical roles without adding personas.
- Add an advisory deterministic office/role router with compact development examples, office boundaries and minimal-team defaults.
- Freeze routing before a fresh 28-case final holdout; final score 98.57/100, 100% office accuracy, 96.43% top-1 role accuracy, 100% top-3 recall, 0% overstaffing and zero critical failures.
- Add compact handoff validation, capability-state resolution and advisory role-overlap inspection.
- Add a 24-case structured behavioral simulation with an explicit same-model-review limitation; packaged score 97.83/100 with zero critical failures.
- Extend validation/tests to enforce holdout isolation, routing thresholds, role-contract coverage and simulation gates.
- Keep 363 roles, 16 skills, 61 workflows, 97 optional resources, Compact Memory and the proprietary LICENSE unchanged.

## 0.6.1

- Refactor all 363 canonical roles to a compact self-contained bootstrap plus shared on-demand operating protocols; preserve all role keys and specialist methods.
- Reduce canonical role Markdown from about 3.10M to 1.66M characters (~46% less duplicated role text).
- Add progressive context retrieval, verification/evidence, planning/approval, scoped-learning and role-maintenance protocols.
- Add read-only context-budget and role-stocktake utilities plus 10 behavioral regression cases with schema/display commands.
- Keep 16 skills, 61 workflows, 97 optional resources, Compact Memory schema 2 and the proprietary LICENSE unchanged.
- ECC was reviewed as an MIT-licensed architectural reference; no ECC runtime, agent library, memory vault or source files are bundled.

## 0.6.0

- Consolidate the supplied 0.5.2 baseline: 363 roles, 16 skills, 61 workflow recipes and 97 optional resources.
- Add 19 original task methods mapped to 114 existing roles, without persona inflation.
- Strengthen artist development, curatorial practice, relationship/residency strategy, brand identity/strategy, social operations and execution QA.
- Add side-effect-free practice/opportunity/brand/social checks and PATH-only capability audit.
- Gate reference-only material from execution/embedding suggestions; preserve prior unresolved identities.
- Fix dynamic macOS installer counts and the Python-version guard; preserve compact memory, safe migration and LICENSE.

## 0.5.2 — Resource expansion and learned methods

- Added 22 reviewed optional resources from the latest user intake (62 total), without bundling upstream software.
- Added 12 original ACO playbooks and mapped them to relevant agents.
- Added 9 optional workflows (47 total).
- Preserved Compact Memory, Pipeline ≠ Project and reviewed cleanup defaults from v0.5.1.
- No automatic installs, monitoring, scraping, downloads, secret migration or external agent execution.


## 0.5.1 — Optional resources and compact continuity
- 40 deduplicated external resource entries from both screenshot batches, six original integration/method playbooks and six operating recipes. No upstream installations or code/asset/model redistribution.
- Three ambiguous resources explicitly gated; partial source reviews and all execution limits recorded.
- Default CompactMemory backend: lazy canonical documents, inline pipelines and small active entity sections; no per-event/session memory files.
- Actual commitment required for activation; separate files additionally require independent scope/complexity/confidentiality. Requested deliverables preserved.
- One worktree handoff and private external local state, guarded context edits and reviewed recent-work compaction.
- Local inventory, approved content consolidation, external verified backup/quarantine and restoration; no automatic Drive cleanup or permanent file purge.
- Canonical remote update provider contract with explicit revision/read-back requirements; old event bridge opt-in legacy only.
- Global rules propagated into all 363 roles and 16 skill entry points; manuals/runtime/generated catalogues aligned.

## 0.5.0 — Specialist design, web and AI-video upgrade
- Compared all 349 baseline role records with 15 explicitly scoped source catalogues (313 observed entries/topics; 5,235 pairs).
- Added 14 distinct specialists; deepened 46 existing roles; updated three office routers.
- Added 12 on-demand operating playbooks and eight focused workflows.
- Fixed migration detection of executable-mode-only changes for managed files.
- Preserved all prior roles, 16 entry skills, scoped private memory schema, proprietary licence and safe migration/installation.
- Kept source material reference-only; no upstream runtimes, prompts, datasets or model weights bundled.
- Browser navigation smoke was blocked by environment policy; no runtime/visual or paid generation benchmark claimed.

## 0.4.3 — 2026-09-19

- Made the public release documentation English-only.
- Replaced the non-English quickstart with `BEGINNER-GUIDE.md`, a complete English beginner guide requiring no Git knowledge.
- Updated README, installer hints, upgrade documentation and cross-references so every public workflow and user-facing instruction is English-only.
- No role keys, office routing, private knowledge schema, licensing permissions, integration semantics or automation behavior changed from v0.4.2.

## 0.4.2 — 2026-09-19

- Replaced the MIT license for this release with the ACO Proprietary Source-Available License v1.0.
- Personal/internal use, private modification and commercial use of outputs remain permitted; redistribution, public forks, resale, sublicensing and distributed embedding are prohibited without written permission.
- Updated README, migration guidance, beginner documentation and agent instructions to describe the current license consistently.
- No role keys, office routing, private knowledge schema, account permissions or messaging/automation semantics changed from v0.4.1.
- Earlier releases lawfully distributed under another license remain governed by the license that accompanied those releases.

## 0.4.1 — 2026-09-19

- Added a visual icon-based catalogue of all 349 agent roles at `docs/AGENT-CATALOG.md`.
- Linked the visual and detailed agent directories from the README and ACO index.
- Packaging/documentation release only; no role keys, private registry schema, permissions, integrations or automation semantics changed from 0.4.0.

## 0.4.0 — 2026-09-19

- Added seven office entry points: Finance, Commercial, People & HR, Delivery, Administration, Production & Post and Publishing & Media.
- Added 103 canonical roles (96 specialists including two Product integration roles, plus seven office leads); 349 total. Existing 246 role keys retained.
- Reused existing producers, commercial strategists, project managers, publisher/editor roles and software engineers instead of duplicating them.
- Applied early-clarification/concise-action policy to all role methods and entry points.
- Added provider-aware email/WhatsApp/SMS/call/calendar/publication protocol with copy-ready fallback, exact scoped approval, and uncertain-outcome reconciliation. No messaging or telephony service bundled.
- Added 24 task playbooks, eight blank project templates, production/publishing manuals and beginner upgrade guide.
- Added offline intake, action-plan, Decimal budget and ComfyUI static-preflight helpers; no external action execution in these helpers.
- Made office/skill counts configuration-driven and updated generation, installation and validation.
- Private registry schema remains 1. No change to real accounts, cloud permissions, Drive contents or employment/payment decision authority.

## 0.3.0 — 2026-09-19

- Replaced plugin packaging with a plain skill-library architecture.
- Retained 246 generic roles; expanded 113 previously thin technical/legal/recruitment procedures.
- One canonical Markdown role definition per key; generated namespaced TOMLs/catalogue and explicit cross-office dependencies.
- Nine namespaced native skills and a generated minimal local record/event runtime.
- Added multi-organization/activity/client/brand/project scope rules and task-local sessions.
- Added repeatable local bootstrap, immutable checkpoint events, context proposals, revision/hash conflicts and pending/saved distinctions.
- Added collision-safe managed installation, backups, rollback/recovery and targeted uninstall.
- Added reviewed Git migration with legacy fingerprints, backup/work branches and preservation of unrelated/private files.
- Added optional explicitly authorized immutable Drive event transport; no bundled connection or background sync.
- Added beginner manual, quickstart, ChatGPT project instructions, migration prompt, security limits and tests.

This release does not claim a live end-to-end validation of every ChatGPT/Codex/VS Code environment or Google account. See docs/VALIDATION.md.
