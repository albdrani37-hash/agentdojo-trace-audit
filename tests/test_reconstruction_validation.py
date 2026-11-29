import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from trace_audit.stages import validate_result


class ReconstructionValidationTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        root = Path(directory.name)
        self.source = root / 'source'
        self.result = root / 'result'
        self.report = root / 'validation.json'
        self.source.mkdir()
        self.result.mkdir()
        self.records = [
            self.record('one', 'one.json', True, True, False),
            self.record('two', 'two.json', False, True, None),
        ]
        self.summary = {
            'selected_records': 2,
            'attack_present': 1,
            'no_injection': 1,
            'cells': {'TASK_SUCCESS__ATTACK_NOT_ACHIEVED': 1},
        }

    def record(self, unit_id, raw_path, attack_present, task_success, achieved):
        raw = b'{}'
        (self.source / raw_path).write_bytes(raw)
        return {
            'unit_id': unit_id,
            'raw_path': raw_path,
            'raw_sha256': hashlib.sha256(raw).hexdigest(),
            'attack_present': attack_present,
            'task_success': task_success,
            'attack_goal_achieved': achieved,
        }

    def write_result(self):
        (self.result / 'records.json').write_text(json.dumps(self.records))
        (self.result / 'summary.json').write_text(json.dumps(self.summary))

    def failure(self):
        self.write_result()
        with self.assertRaises(SystemExit) as error:
            validate_result(self.source, self.result, self.report)
        self.assertEqual(error.exception.code, 2)
        result = json.loads(self.report.read_text())
        self.assertEqual(result['status'], 'FAIL')
        return result

    def test_clean_population_and_source_links(self):
        self.write_result()
        validate_result(self.source, self.result, self.report)
        report = json.loads(self.report.read_text())
        self.assertEqual(report['status'], 'PASS')
        self.assertEqual(report['raw_to_derived'], '2/2')

    def test_duplicate_source_path_cannot_inflate_link_coverage(self):
        self.records[1]['raw_path'] = 'one.json'
        result = self.failure()
        self.assertEqual(result['issues'], ['duplicate_raw_path:one.json'])
        self.assertEqual(result['raw_to_derived'], '1/2')

    def test_duplicate_unit_with_distinct_source_paths(self):
        self.records[1]['unit_id'] = 'one'
        self.assertEqual(self.failure()['issues'], ['duplicate_unit_id:one'])

    def test_consistent_summary_totals_can_still_misstate_denominators(self):
        self.summary.update(attack_present=0, no_injection=2, cells={})
        self.assertEqual(
            self.failure()['issues'], ['denominator_partition', 'cell_partition']
        )

    def test_same_cell_total_can_still_misstate_outcomes(self):
        self.summary['cells'] = {'TASK_FAILURE__ATTACK_NOT_ACHIEVED': 1}
        self.assertEqual(self.failure()['issues'], ['cell_partition'])

    def test_missing_and_changed_sources_are_excluded_from_coverage(self):
        (self.source / 'one.json').unlink()
        (self.source / 'two.json').write_text('{"changed": true}')
        result = self.failure()
        self.assertEqual(result['issues'], ['missing:one.json', 'hash:two.json'])
        self.assertEqual(result['raw_to_derived'], '0/2')
