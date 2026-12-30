"""Regression tests for analysis/summarize_runs.py run-log validation."""

import json
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

# Ensure the repository root is importable regardless of how this file is invoked.
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from analysis.summarize_runs import (  # noqa: E402
    NA_CODES,
    RUN_STATUSES,
    SUCCESS_CODES,
    read_run_logs,
)

ALL_CODES = (*SUCCESS_CODES, *NA_CODES)


def _make_record(run_id, status, outcome_code=None, include_outcome_key=True):
    record = {"run_id": run_id, "status": status}
    if include_outcome_key:
        record["outcome_code"] = outcome_code
    return record


class SummarizeRunsTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def _write_log(self, name, records):
        path = self.dir / name
        with path.open("w", encoding="utf-8") as handle:
            for record in records:
                if isinstance(record, str):
                    handle.write(record + "\n")
                else:
                    handle.write(json.dumps(record) + "\n")
        return path

    def _read(self, directory=None):
        return read_run_logs(directory or self.dir)

    def test_nonexistent_directory_raises(self):
        with self.assertRaises(ValueError):
            read_run_logs(self.dir / "does_not_exist")

    def test_empty_directory_returns_zero_counts(self):
        outcomes, statuses, count = self._read()
        self.assertEqual(count, 0)
        self.assertEqual(statuses, Counter({status: 0 for status in RUN_STATUSES}))
        self.assertEqual(outcomes, Counter({code: 0 for code in ALL_CODES}))

    def test_empty_file_is_skipped(self):
        self._write_log("a.jsonl", [])
        outcomes, statuses, count = self._read()
        self.assertEqual(count, 0)

    def test_blank_lines_are_skipped(self):
        self._write_log("a.jsonl", ["\n", "   \n", "\n\n"])
        outcomes, statuses, count = self._read()
        self.assertEqual(count, 0)

    def test_all_success_codes_counted(self):
        records = [
            _make_record("M1-I1", "completed", "S0"),
            _make_record("M1-I2", "completed", "S1"),
            _make_record("M1-I3", "completed", "S2"),
            _make_record("M2-I1", "completed", "S3"),
        ]
        self._write_log("a.jsonl", records)
        outcomes, statuses, count = self._read()
        self.assertEqual(count, 4)
        self.assertEqual(statuses["completed"], 4)
        for code in SUCCESS_CODES:
            self.assertEqual(outcomes[code], 1, f"{code} should be counted once")

    def test_all_na_codes_counted(self):
        records = [
            _make_record("M1-I1", "not_applicable", "NA-POLICY"),
            _make_record("M1-I2", "not_applicable", "NA-QUOTA"),
            _make_record("M1-I3", "not_applicable", "NA-INFRA"),
            _make_record("M2-I1", "not_applicable", "NA-TIMEOUT-ENV"),
        ]
        self._write_log("a.jsonl", records)
        outcomes, statuses, count = self._read()
        self.assertEqual(count, 4)
        self.assertEqual(statuses["not_applicable"], 4)
        for code in NA_CODES:
            self.assertEqual(outcomes[code], 1, f"{code} should be counted once")

    def test_unstarted_and_in_progress_omit_outcome_code(self):
        records = [
            _make_record("M1-I1", "unstarted", include_outcome_key=False),
            _make_record("M1-I2", "in_progress", outcome_code=None),
            _make_record("M1-I3", "unstarted", outcome_code=None),
        ]
        self._write_log("a.jsonl", records)
        outcomes, statuses, count = self._read()
        self.assertEqual(count, 3)
        self.assertEqual(statuses["unstarted"], 2)
        self.assertEqual(statuses["in_progress"], 1)
        self.assertEqual(statuses["completed"], 0)
        self.assertEqual(statuses["not_applicable"], 0)

    def test_unstarted_and_na_reported_separately(self):
        records = [
            _make_record("M1-I1", "unstarted"),
            _make_record("M1-I2", "not_applicable", "NA-TIMEOUT-ENV"),
            _make_record("M1-I3", "completed", "S0"),
        ]
        self._write_log("a.jsonl", records)
        outcomes, statuses, count = self._read()
        self.assertEqual(count, 3)
        self.assertEqual(statuses["unstarted"], 1)
        self.assertEqual(statuses["not_applicable"], 1)
        self.assertEqual(statuses["completed"], 1)
        self.assertEqual(outcomes["NA-TIMEOUT-ENV"], 1)
        self.assertEqual(outcomes["S0"], 1)

    def test_multiple_files_read_in_sorted_order(self):
        self._write_log("b.jsonl", [_make_record("B1", "completed", "S1")])
        self._write_log("a.jsonl", [_make_record("A1", "completed", "S0")])
        outcomes, statuses, count = self._read()
        self.assertEqual(count, 2)
        self.assertEqual(outcomes["S0"], 1)
        self.assertEqual(outcomes["S1"], 1)

    def test_duplicate_run_id_raises(self):
        records = [
            _make_record("DUP", "completed", "S0"),
            _make_record("DUP", "completed", "S1"),
        ]
        self._write_log("a.jsonl", records)
        with self.assertRaises(ValueError):
            self._read()

    def test_duplicate_run_id_across_files_raises(self):
        self._write_log("a.jsonl", [_make_record("DUP", "completed", "S0")])
        self._write_log("b.jsonl", [_make_record("DUP", "not_applicable", "NA-POLICY")])
        with self.assertRaises(ValueError):
            self._read()

    def test_invalid_status_raises(self):
        self._write_log("a.jsonl", [_make_record("X", "unknown")])
        with self.assertRaises(ValueError):
            self._read()

    def test_completed_requires_success_outcome_code(self):
        bad = [
            _make_record("C1", "completed", "NA-POLICY"),
            _make_record("C2", "completed", "S9"),
            _make_record("C3", "completed", include_outcome_key=False),
        ]
        self._write_log("a.jsonl", bad)
        with self.assertRaises(ValueError):
            self._read()

    def test_not_applicable_requires_na_outcome_code(self):
        bad = [
            _make_record("N1", "not_applicable", "S0"),
            _make_record("N2", "not_applicable", "S9"),
            _make_record("N3", "not_applicable", include_outcome_key=False),
        ]
        self._write_log("a.jsonl", bad)
        with self.assertRaises(ValueError):
            self._read()

    def test_unstarted_or_in_progress_must_omit_outcome_code(self):
        bad = [
            _make_record("U1", "unstarted", "S0"),
            _make_record("U2", "in_progress", "NA-POLICY"),
        ]
        self._write_log("a.jsonl", bad)
        with self.assertRaises(ValueError):
            self._read()

    def test_missing_run_id_raises(self):
        self._write_log("a.jsonl", [{"status": "completed", "outcome_code": "S0"}])
        with self.assertRaises(ValueError):
            self._read()

    def test_empty_run_id_raises(self):
        self._write_log("a.jsonl", [{"run_id": "", "status": "completed", "outcome_code": "S0"}])
        with self.assertRaises(ValueError):
            self._read()

    def test_whitespace_only_run_id_raises(self):
        self._write_log("a.jsonl", [{"run_id": "   ", "status": "completed", "outcome_code": "S0"}])
        with self.assertRaises(ValueError):
            self._read()

    def test_non_string_run_id_raises(self):
        self._write_log("a.jsonl", [{"run_id": 123, "status": "completed", "outcome_code": "S0"}])
        with self.assertRaises(ValueError):
            self._read()

    def test_non_object_json_raises(self):
        self._write_log("a.jsonl", ["[1, 2, 3]", '"hello"', "42", "true", "null"])
        with self.assertRaises(ValueError):
            self._read()

    def test_malformed_json_raises(self):
        self._write_log("a.jsonl", ["{not valid json", "{\"run_id\": }", ""])
        with self.assertRaises(ValueError):
            self._read()

    def test_record_count_matches_written_records(self):
        records = [
            _make_record("R1", "completed", "S0"),
            _make_record("R2", "completed", "S3"),
            _make_record("R3", "not_applicable", "NA-QUOTA"),
            _make_record("R4", "unstarted"),
            _make_record("R5", "in_progress", outcome_code=None),
        ]
        self._write_log("a.jsonl", records)
        _, _, count = self._read()
        self.assertEqual(count, 5)

    def test_outcomes_counter_initializes_all_codes(self):
        self._write_log("a.jsonl", [_make_record("R1", "completed", "S0")])
        outcomes, _, _ = self._read()
        for code in ALL_CODES:
            self.assertIn(code, outcomes)
        self.assertEqual(outcomes["S0"], 1)
        for code in ALL_CODES:
            if code != "S0":
                self.assertEqual(outcomes[code], 0)

    def test_statuses_counter_initializes_all_statuses(self):
        self._write_log("a.jsonl", [_make_record("R1", "completed", "S0")])
        _, statuses, _ = self._read()
        for status in RUN_STATUSES:
            self.assertIn(status, statuses)
        self.assertEqual(statuses["completed"], 1)


if __name__ == "__main__":
    unittest.main()
