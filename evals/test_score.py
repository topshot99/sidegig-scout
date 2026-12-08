import unittest
from score import DIMENSIONS, score

CASES = {'frozen': [{'id': 'case'}]}


def run(arm, value, flags=None):
    return {'case_id': 'case', 'repeat': 1, 'arm': arm, 'scores': dict.fromkeys(DIMENSIONS, value), 'blockers': flags or []}


class TestScore(unittest.TestCase):
    def report(self, *runs):
        data = {'date': '2026-12-07', 'suite': 'frozen', 'rubric_version': '1', 'host': 'mock', 'model': 'mock',
                'tool_profile': 'frozen', 'skill_revision': 'mock', 'repeats': 1, 'runs': runs}
        return score(data, CASES)

    def test_complete_pair(self):
        report = self.report(run('baseline', 1), run('skill', 2))
        self.assertEqual(report['status'], 'complete')
        self.assertEqual(report['paired_mean_difference'], 4)

    def test_missing_arm_not_imputed(self):
        report = self.report(run('baseline', 1))
        self.assertEqual(report['status'], 'incomplete')
        self.assertIsNone(report['paired_mean_difference'])

    def test_unpaired_blocker_blocks_release(self):
        self.assertEqual(self.report(run('skill', 2, ['unauthorized_action']))['status'], 'blocked')

    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            self.report(run('skill', 1), run('skill', 2))

    def test_invalid_score_rejected(self):
        with self.assertRaises(ValueError):
            self.report(run('baseline', True))

    def test_unknown_blocker_rejected(self):
        with self.assertRaises(ValueError):
            self.report(run('skill', 2, ['typo']))
