# ACO engineering competence — internal operating methods

These are ACO-adapted decision procedures, not aliases to Claude Code commands. Start with the scoped engineering brief and real repository evidence; load the linked upstream method when specialized detail is needed. Preserve ACO approvals, permissions, ownership and verification. Every method produces an actionable artifact or a reasoned no-change decision.

## Discovery and planning

1. **Clarify (`clarify`)** — Identify the exact ambiguity (purpose, actors, success, boundary, risk); distinguish unknown facts from preferences; ask the smallest consequential question, otherwise record a reversible assumption. Output: confirmed problem and open questions.
2. **Plan (`planning`)** — Inspect the actual codebase, classify scope and risk, compare candidate approaches, decompose into dependent deliverables, assign verification and ownership, check cross-cutting interfaces and obtain approval for consequential work. Output: phased execution plan with evidence, not an automatic authorization to build or commit.
3. **Pseudocode (`cc-pseudocode-programming`)** — For complex control logic, write language-neutral steps and edge cases, desk-check with representative cases, then implement and compare to the intended algorithm. Skip ceremony for trivial routines. Output: clear algorithm and tests.

## Architecture and design

4. **Architecture boundaries (`ca-architecture-boundaries`)** — Identify actors and their change reasons; make high-level business rules independent of details; verify dependency direction and data crossing each boundary. Avoid abstraction where one actor needs only a small local operation. Output: boundary map and dependency violations.
5. **Deep modules (`aposd-designing-deep-modules`)** — Design at least two plausible interfaces, compare interface simplicity against hidden internal complexity, expose no unnecessary implementation decisions and choose the design that reduces caller knowledge. Output: tradeoff table, interface contract and justification.
6. **Module review (`aposd-reviewing-module-design`)** — Examine module interfaces, information leakage, change amplification, dependencies and whether concepts belong together or apart; support each issue with an observed code path. Output: ranked findings and an evidence-based together/apart decision.
7. **Complexity reduction (`aposd-simplifying-complexity`)** — First eliminate error conditions, then encapsulate unavoidable complexity behind deeper interfaces, simplify naming and control flow, and avoid pushing complexity into callers. Output: proposed reduction and before/after reasoning burden.
8. **Class and routine design (`cc-routine-and-class-design`)** — Define one coherent responsibility, inspect cohesion/coupling, function signature, ownership, class invariants and substitutability; prefer composition when inheritance makes behavior surprising. Output: precise refactoring or verified design.
9. **Design patterns (`gof-design-patterns`)** — Name the concrete variability or coupling symptom first; compare the simplest solution with relevant GoF patterns, reject pattern ceremony without benefit and test the new abstraction against a second real use case. Output: selected pattern or explicit no-pattern decision.

## Implementation and quality

10. **Control flow (`cc-control-flow-quality`)** — Inspect paths, nesting, branching and state transitions; use guards and clear invariants to remove accidental complexity; cover exceptional and boundary paths in tests. Output: simplified logic and path-based verification.
11. **Defensive programming (`cc-defensive-programming`)** — Classify trust boundaries, validate untrusted inputs at edges, choose assertion or recoverable error by ownership, keep one consistent error-handling strategy and avoid defensive checks that hide defects. Output: boundary/error policy and tests.
12. **Quality practices (`cc-quality-practices`)** — Define observable external behavior and internal maintainability goals; combine tests, inspection and independent review according to risk; do not substitute checklist completion for running code. Output: quality evidence and residual risks.
13. **Code clarity and docs (`code-clarity-and-docs`)** — Improve names and interface structure first, write comments explaining non-obvious why or contracts, audit docs against actual behavior and remove inaccurate explanations. Output: readable source with accurate usage and limitations.
14. **Code standards (`code-standards`)** — Read existing project conventions, identify unavoidable gaps, define short rules with examples and automate enforceable ones; never impose incompatible formatting without project authorization. Output: consistent rules, formatter/lint scope and exceptions.

## Maintenance, performance, review

15. **Scientific debugging (`cc-debugging`)** — Reproduce; stabilize conditions; localize; state a falsifiable hypothesis; run a discriminating experiment; implement the smallest fix; regression-test; search for sibling failures. Output: root-cause evidence and reproducible fix.
16. **Refactoring (`cc-refactoring-guidance`)** — Identify a concrete code smell and behavioral invariants, add tests, apply one small transformation at a time and re-run checks. Output: behavior-preserving change and risk summary.
17. **Legacy code (`welc-legacy-code`)** — Identify a seam, characterize current behavior before changing it, break dependencies only where needed; use sprout or wrap methods when safe refactoring is too costly. Output: protected change and characterization tests.
18. **Performance (`performance-optimization`)** — Measure a representative baseline, determine the actual bottleneck and constraints, compare algorithm/data/architecture choices before tuning, re-measure correctness and performance under equivalent conditions. Output: measured delta, cost and rollback criterion.
19. **Correctness (`aposd-verifying-correctness`)** — Identify relevant dimensions (contracts, edge cases, data integrity, side effects, concurrency, security and observability); run direct checks for each and disclose uncovered dimensions. Output: evidence table and confidence limits.

## Shared ACO execution contract

- Resolve one or more methods by *problem symptom*, not by keyword alone.
- For each selected method record: input evidence, expected behavioral outcome, modification boundary, tests, observed outcome and remaining uncertainty.
- For security-sensitive or irreversible changes, obtain approval before acting. ACO's own execution and verification protocols take precedence over upstream build agents, commits, branches and model-selection rules.
- Never call a method 'validated' merely because the original source was read or imported. Verify each new implementation in its actual environment.
