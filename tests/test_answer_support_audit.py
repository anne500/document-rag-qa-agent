import copy
import json
from pathlib import Path
import unittest

from tools.audit_answer_support import audit

ROOT = Path(__file__).resolve().parents[1]


class AnswerSupportAuditTests(unittest.TestCase):
    def setUp(self):
        self.review = json.loads((ROOT / 'verification/answer-support-20261201.json').read_text())
        self.report = json.loads((ROOT / self.review['source_report']).read_text())

    def test_preserves_semantic_failure_after_numeric_acceptance(self):
        summary = audit(self.review, self.report)
        self.assertEqual(summary['displayed_numeric_valid'], 7)
        self.assertEqual(summary['citation_support_pass'], 6)
        self.assertEqual(summary['assertions_misattributed'], 1)

    def test_rejects_changed_source_answer(self):
        report = copy.deepcopy(self.report)
        report['records'][0]['guard']['answer'] += ' No approval is required.'
        with self.assertRaisesRegex(ValueError, 'Source report digest'):
            audit(self.review, report)

    def test_rejects_evidence_quote_assigned_to_wrong_source(self):
        review = copy.deepcopy(self.review)
        assertion = review['records'][0]['assertions'][0]
        assertion['labels'] = [2]
        assertion['evidence'][0]['label'] = 2
        with self.assertRaisesRegex(ValueError, 'Evidence quote'):
            audit(review, self.report)

    def test_rejects_missing_answer_review(self):
        self.review['records'].pop()
        with self.assertRaisesRegex(ValueError, 'every source record'):
            audit(self.review, self.report)

    def test_accepts_same_report_with_windows_line_endings(self):
        windows_json = json.dumps(self.report, indent=2).replace('\n', '\r\n')
        self.assertEqual(audit(self.review, json.loads(windows_json))['records_checked'], 7)


if __name__ == '__main__':
    unittest.main()
