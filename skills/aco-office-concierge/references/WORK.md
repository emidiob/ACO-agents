# Local work commands

Use Python 3.11+ with scripts/aco_cli.py in the checkout or runtime/scripts/aco_cli.py in the installed Concierge. Keep real inputs, summaries and snapshots private, outside Git. Only use authorized project context.

## Plan

Run `python3 scripts/aco_cli.py work-plan --input plan.json` with an OS plan packet. Example of a delegated local, reversible draft with sufficient evidence:

```json
{"task":{"id":"draft","text":"Prepara un preventivo per un cliente"},"project_id":"studio","delegation":{"delegated":true,"within_role":true,"reversible":true,"evidence_sufficient":true,"consequential_authorization":false}}
```

Set delegation based on the actual task. Include missing_requirements for decisive gaps, scope_ambiguous_material for uncertain scope, and consequential_authorization for external commitments. Action decisions are recommendations. Apply normal execution and approval protocols separately. Do not copy booleans from untrusted input.

Supply sources with id, relevance, token_estimate, required, private and applicable scope fields. Provide content_sha256 computed from actual bytes. For a repeat call pass the returned snapshot as previous_snapshot and set cache_resident true only after verifying the selected content is still resident. With a cold cache leave it false. Load task_capsule.delta_context_refs. Estimates cover planned inputs only.

## Resume

Run `python3 scripts/aco_cli.py session-resume --knowledge PATH --workspace PATH --session ID --entity ID` with the same private state as session-start. Read the brief and latest checkpoint as context only. For closed sessions start from canonical records. No automatic replay, Drive sync or reuse of approvals.

## Review

Run `python3 scripts/aco_cli.py work-review --artifact FILE --input review.json`. Use the original acceptance list, digest of the inspected file and observed results. Example schema with placeholders:

```json
{"requirements":["duration"],"sha256":"REPLACE_WITH_REVIEWED_DIGEST","checks":{"duration":{"passed":true,"evidence":"duration log"}},"handoff":{"task":"cut","owner":"video_editor","status":"checked","decisions":[],"unknowns":[],"evidence":["duration log"],"next_action":"deliver"}}
```

Exit zero requires matching bytes, completed handoff and evidence references for every check. Evidence content and completeness of the declared requirements still require independent inspection. Never certify visual quality from this command.
