import hashlib
import tempfile
import unittest
from pathlib import Path

from scripts.aco.common import ACOError
from scripts.aco.compact import CompactMemory
from scripts.aco.work import work_plan, review


class WorkTests(unittest.TestCase):
    def setUp(self):
        self.flags = dict(delegated=True, within_role=True, reversible=True,
                          evidence_sufficient=True, consequential_authorization=False)
        self.source = dict(id='brief', required=True, token_estimate=800,
                           relevance=1, content_sha256='a'*64)
        self.packet = dict(project_id='one', task=dict(id='cut', text='montaggio video'),
                           skill_limit=0, delegation=self.flags, sources=[self.source])

    def test_italian_routes(self):
        for text, role in [('prepara un preventivo per un cliente', 'sales_proposal_specialist'),
                           ('montaggio video', 'video_editor'),
                           ('sottotitoli', 'localization_subtitles_editor'),
                           ('fatture scadute', 'billing_receivables_coordinator')]:
            self.packet['task']['text'] = text
            self.assertEqual(work_plan(self.packet)['roles'], [role])

    def test_decisions(self):
        self.assertEqual(work_plan(self.packet)['decision'], 'DECIDE_AND_ACT')
        self.flags['consequential_authorization'] = True
        self.assertEqual(work_plan(self.packet)['decision'], 'RECOMMEND_AND_REQUEST_APPROVAL')
        self.flags['consequential_authorization'] = 'false'
        with self.assertRaises(ACOError):
            work_plan(self.packet)

    def test_missing(self):
        self.source['available'] = False
        self.assertEqual(work_plan(self.packet)['decision'], 'ASK_DECISIVE_FACT')

    def test_ambiguous(self):
        self.packet['task']['text'] = 'vai fai tutti'
        self.assertEqual(work_plan(self.packet)['decision'], 'CLARIFY_SCOPE')

    def test_cache(self):
        plan = work_plan(self.packet)
        self.packet['previous_snapshot'] = plan['snapshot']
        self.assertEqual(work_plan(self.packet)['token_metrics']['cached_tokens_estimate'], 0)
        self.packet['cache_resident'] = True
        self.assertEqual(work_plan(self.packet)['token_metrics']['cached_tokens_estimate'], 800)
        for field in ('project_id', 'goal_ref', 'program_ref'):
            changed = dict(self.packet, **{field: 'different'})
            self.assertEqual(work_plan(changed)['task_capsule']['delta_context_refs'], ['brief'])
        for value in ('b'*64, None):
            self.source['content_sha256'] = value
            self.assertEqual(work_plan(self.packet)['task_capsule']['delta_context_refs'], ['brief'])

    def test_private(self):
        self.source.update(private=True, scope_relation='other_private_entity', scope_id='b')
        plan = work_plan(self.packet)
        self.assertFalse(plan['task_capsule']['context_refs'])
        self.assertEqual(plan['decision'], 'ASK_DECISIVE_FACT')

    def test_duplicates(self):
        self.packet['sources'].append(dict(self.source))
        self.assertEqual(work_plan(self.packet)['task_capsule']['context_refs'], ['brief'])
        self.source['token_estimate'] = 1
        with self.assertRaises(ACOError):
            work_plan(self.packet)

    def test_resume(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            m = CompactMemory(root/'knowledge', root/'state')
            m.init()
            eid = m.add_entity('organization', 'studio', 'Studio', commitment='existing_entity',
                               approval_ref='test')['entity']['id']
            project = root/'project'
            project.mkdir()
            sid = m.start(eid, 'brief', project, 'LIGHT')['session']['id']
            m.checkpoint(sid, dict(id='e1', kind='work', state='executed',
                                   summary='draft', evidence=['fixture']))
            self.assertEqual(m.resume(sid, eid, project)['latest_summary'], 'draft')
            for other, path in [('other', project), (eid, root)]:
                with self.assertRaises(ACOError):
                    m.resume(sid, other, path)
            m.close(sid)
            with self.assertRaises(ACOError):
                m.resume(sid, eid, project)

    def test_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            artifact = Path(tmp)/'output'
            artifact.write_bytes(b'example')
            handoff = dict(task='cut', owner='editor', status='checked', decisions=[],
                           unknowns=[], evidence=['test log'], next_action='deliver')
            packet = dict(handoff=handoff, sha256=hashlib.sha256(b'example').hexdigest(),
                          requirements=['duration'], checks={})
            self.assertEqual(review(packet, artifact)['status'], 'blocked')
            packet['checks']['duration'] = dict(passed=True, evidence='test log')
            self.assertEqual(review(packet, artifact)['status'], 'checked')
            artifact.write_bytes(b'changed')
            self.assertEqual(review(packet, artifact)['status'], 'blocked')

    def test_portable(self):
        import json
        import subprocess
        import sys
        cli = Path(__file__).resolve().parents[1]/'skills/aco-office-concierge/runtime/scripts/aco_cli.py'
        with tempfile.TemporaryDirectory() as tmp:
            packet = Path(tmp)/'packet.json'
            packet.write_text(json.dumps(self.packet))
            result = subprocess.check_output([sys.executable, cli, 'work-plan', '--input', packet])
            self.assertEqual(json.loads(result)['roles'], ['video_editor'])
