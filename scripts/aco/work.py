"""Local planning, scoped reuse and evidence checks. No external actions."""
import hashlib
import re

from .common import ACOError, no_symlinks
from .delegation import resolve_delegation
from .kernel import os_plan
from .quality import handoff_check
from .routing import _phrase_in, suggest_route


def work_route(text):
    """Preserve established routes, resolve short Italian domain requests."""
    route = suggest_route(text)
    if route['status'] != 'needs_clarification' or len(text.split()) > 10:
        return route
    signals = {
        'sales_proposal_specialist': ('preventivo', 'preventivi', 'offerta commerciale'),
        'video_editor': ('montaggio video', 'montare il video', 'monta il video'),
        'localization_subtitles_editor': ('sottotitoli', 'sottotitola'),
        'billing_receivables_coordinator': ('fatture scadute', 'sollecito di pagamento'),
    }
    matches = [role for role, phrases in signals.items()
               if any(_phrase_in(text, phrase) for phrase in phrases)]
    if len(matches) == 1 and not re.search(r'\b(non|senza|privat[ioae]|escludi|not)\b', text, re.I):
        return dict(status='routed', selected_roles=matches, confidence='medium')
    return route


def work_plan(packet):
    task = packet['task']
    route = work_route(task['text'])
    inputs = dict(packet)
    inputs.setdefault('role_ref', route['selected_roles'][0])
    sources = {}
    for row in packet.get('sources', []):
        key = row['id']
        if key.startswith('skill-body:') or (key in sources and row != sources[key]):
            raise ACOError('Conflicting or reserved source id')
        sources[key] = row
    inputs['sources'] = list(sources.values())
    # Only reuse material the host confirms is resident in this task and scope.
    previous = inputs.pop('previous_snapshot', None)
    scope = {k: packet.get(k) for k in ('program_ref', 'goal_ref', 'project_id')}
    scope['task_id'] = task['id']
    scope['private_scopes'] = sorted(packet.get('authorized_private_scope_ids', []))
    if (previous and packet.get('cache_resident') is True and scope['project_id']
            and previous.get('scope') == scope):
        inputs['previous_snapshot'] = previous
    plan = os_plan(inputs)
    capsule = plan['task_capsule']
    snapshot = plan['snapshot']
    snapshot['scope'] = scope
    snapshot['content_hashes'] = {
        key: value for key, value in snapshot['content_hashes'].items()
        if re.fullmatch('[a-f0-9]{64}', value)
    }
    # Bind source identity to its visibility as well as the content digest.
    visibility = {key: [sources[key].get('private', False), sources[key].get('scope_id')]
                  for key in snapshot['content_hashes'] if key in sources}
    snapshot['visibility'] = visibility
    reused = [key for key in capsule['reused_context_refs']
              if key in visibility and previous.get('visibility', {}).get(key) == visibility[key]]
    capsule['reused_context_refs'] = reused
    capsule['delta_context_refs'] = [key for key in capsule['context_refs'] if key not in reused]
    metrics = plan['token_metrics']
    saved = sum(sources[key].get('token_estimate', 0) for key in reused)
    metrics['cached_tokens_estimate'] = saved
    metrics['fresh_input_estimate'] = metrics['selected_input_tokens'] - saved
    flags = dict(packet.get('delegation', {}))
    if any(type(value) is not bool for value in flags.values()):
        raise ACOError('Delegation flags must be booleans')
    if any((row.get('required') or row.get('decisive')) and key not in capsule['context_refs']
           for key, row in sources.items()):
        plan['status'] = 'needs_decisive_context'
    if plan['status'] in ('needs_decisive_context', 'needs_refine'):
        flags['missing_fact_decisive'] = True
    if route['status'] == 'needs_clarification' and not packet.get('role_ref'):
        flags['scope_ambiguous_material'] = True
    decision = resolve_delegation(flags)['action']
    if decision == 'DECIDE_AND_ACT' and flags.get('consequential_authorization') is not False:
        decision = 'RECOMMEND_AND_REQUEST_APPROVAL'
    if plan['status'] != 'planned' and decision == 'DECIDE_AND_ACT':
        decision = 'REFINE_CONTEXT'
    plan.update(roles=route['selected_roles'], confidence=route['confidence'],
                decision=decision, execution_authorized=False, review_required=True)
    return plan


def review(packet, artifact):
    handoff = packet['handoff']
    errors = handoff_check(handoff)['errors']
    no_symlinks(artifact.absolute())
    if not artifact.is_file() or not artifact.stat().st_size:
        raise ACOError('Expected a nonempty regular file')
    with artifact.open('rb') as stream:
        actual = hashlib.file_digest(stream, 'sha256').hexdigest()
    if actual != packet.get('sha256'):
        errors.append('Artifact changed or digest missing')
    if handoff.get('status') not in ('checked', 'reviewed') or handoff.get('unknowns'):
        errors.append('Review incomplete or unresolved issues')
    if not all(isinstance(handoff.get(k), str) and handoff[k].strip() for k in ('task', 'owner')):
        errors.append('Task and owner required')
    required = packet.get('requirements')
    if not isinstance(required, list) or not required:
        raise ACOError('List the acceptance requirements')
    evidence = handoff.get('evidence', [])
    if not isinstance(evidence, list):
        raise ACOError('Expected evidence list')
    checks = packet.get('checks', {})
    for key in required:
        if not isinstance(key, str) or not key.strip():
            raise ACOError('Invalid requirement')
        item = checks.get(key, {})
        ref = item.get('evidence')
        if (item.get('passed') is not True or not isinstance(ref, str)
                or not ref.strip() or ref not in evidence):
            errors.append('Missing or failed check: ' + key)
    return {'status': 'blocked' if errors else 'checked', 'errors': errors,
            'sha256': actual, 'execution_authorized': False,
            'limits': 'Local file integrity and declared evidence only.'}
