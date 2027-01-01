from __future__ import annotations

import json
import os
import re
import subprocess
import sys
import tempfile
import unittest
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SeedToolTests(unittest.TestCase):
    def run_seed_process(
        self, args: list[str], state_home: Path | None = None
    ) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as temporary_state:
            env = os.environ.copy()
            env["XDG_STATE_HOME"] = str(state_home or temporary_state)
            return subprocess.run(
                [sys.executable, str(ROOT / "tools" / "seed.py"), *args],
                capture_output=True,
                text=True,
                env=env,
                check=False,
            )

    def run_seed(self, *args: str) -> str:
        result = self.run_seed_process(list(args))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return result.stdout

    @staticmethod
    def parse_cards(output: str) -> list[tuple[str, ...]]:
        chunks = re.split(r"(?m)^## Direction \d+\s*$", output)[1:]
        return [
            tuple(re.findall(r"(?m)^- \*\*[^*]+\*\* (.+)$", chunk))
            for chunk in chunks
        ]

    def test_fixed_seed_is_repeatable(self) -> None:
        first = self.run_seed("--subject", "sample", "--seed", "test-42")
        second = self.run_seed("--subject", "sample", "--seed", "test-42")
        self.assertEqual(first, second)

    def test_subject_is_a_label_not_a_seed_input(self) -> None:
        first = self.run_seed("--subject", "one", "--seed", "test-42")
        second = self.run_seed("--subject", "two", "--seed", "test-42")
        self.assertNotEqual(first.splitlines()[0], second.splitlines()[0])
        self.assertEqual(self.parse_cards(first), self.parse_cards(second))

    def test_event_lane_is_supported_and_explained(self) -> None:
        output = self.run_seed("--lane", "event", "--seed", "test-42")
        self.assertIn("**Lane:** event.", output)
        self.assertIn("calendar, invite, and spoken introduction", output)
        self.assertIn("shared lens library", output)

    def test_kept_axis_is_preserved(self) -> None:
        output = self.run_seed(
            "--subject", "sample", "--seed", "test-42",
            "--keep", "sound=Use only the approved sound",
        )
        self.assertIn("Use only the approved sound", output)

    def test_duplicate_keep_axis_is_rejected(self) -> None:
        result = self.run_seed_process([
            "--keep", "sound=first", "--keep", "sound=second", "--seed", "test-42"
        ])
        self.assertEqual(result.returncode, 2)
        self.assertIn("keep axis specified more than once: sound", result.stderr)

    def test_count_produces_distinct_diverse_cards(self) -> None:
        output = self.run_seed("--count", "3", "--seed", "test-42")
        cards = self.parse_cards(output)
        self.assertEqual(len(cards), 3)
        for first, second in combinations(cards, 2):
            distance = sum(left != right for left, right in zip(first, second))
            self.assertGreaterEqual(distance, 2)

    def test_seeded_and_no_history_runs_do_not_write_history(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            state_home = Path(directory)
            history = state_home / "namecraft-studio" / "directions.jsonl"
            self.run_seed_process(["--seed", "test-42"], state_home)
            self.assertFalse(history.exists())
            self.run_seed_process(["--no-history"], state_home)
            self.assertFalse(history.exists())

    def test_unseeded_history_avoids_the_previous_card_and_stores_only_a_fingerprint(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            state_home = Path(directory)
            history = state_home / "namecraft-studio" / "directions.jsonl"
            first = self.run_seed_process(["--subject", "private subject"], state_home)
            second = self.run_seed_process(["--subject", "private subject"], state_home)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 0, second.stderr)
            self.assertNotEqual(self.parse_cards(first.stdout), self.parse_cards(second.stdout))
            records = [json.loads(line) for line in history.read_text(encoding="utf-8").splitlines()]
            self.assertEqual(len(records), 2)
            self.assertTrue(all(set(record) == {"fingerprint"} for record in records))

    def test_exhausted_history_returns_a_concise_error(self) -> None:
        axes = ("source", "language_move", "sound", "personality", "use_test")
        keeps = [part for axis in axes for part in ("--keep", f"{axis}=one fixed value")]
        with tempfile.TemporaryDirectory() as directory:
            state_home = Path(directory)
            first = self.run_seed_process(keeps, state_home)
            second = self.run_seed_process(keeps, state_home)
            self.assertEqual(first.returncode, 0, first.stderr)
            self.assertEqual(second.returncode, 2)
            self.assertIn("Only 0 fresh directions remain", second.stderr)
            self.assertNotIn("Traceback", second.stderr)


class CandidateAuditTests(unittest.TestCase):
    def run_audit(self, content: str | bytes, *args: str) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as directory:
            csv_path = Path(directory) / "names.csv"
            if isinstance(content, bytes):
                csv_path.write_bytes(content)
            else:
                csv_path.write_text(content, encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(ROOT / "tools" / "audit_candidates.py"), str(csv_path), *args],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_complete_sheet_passes(self) -> None:
        result = self.run_audit(
            "name,pronunciation,territory,meaning\nNorth Window,north WIN-doh,Evocative,A point of arrival\n"
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("does not assess name quality", result.stdout)

    def test_duplicate_name_is_flagged_case_insensitively(self) -> None:
        result = self.run_audit(
            "name,pronunciation,territory,meaning\nNorth Window,north WIN-doh,A,One\n"
            "north  window,north WIN-doh,B,Two\n"
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate candidate", result.stdout)

    def test_canonically_equivalent_unicode_names_are_duplicates(self) -> None:
        result = self.run_audit(
            "name,pronunciation,territory,meaning\nCafé,caf-ay,A,One\nCafe\u0301,caf-ay,B,Two\n"
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate candidate", result.stdout)

    def test_missing_required_column_fails(self) -> None:
        result = self.run_audit("name,meaning\nNorth Window,An arrival point\n")
        self.assertEqual(result.returncode, 2)
        self.assertIn("missing required columns", result.stdout)

    def test_headers_ignore_case_and_outer_whitespace(self) -> None:
        result = self.run_audit(
            " Name ,Pronunciation, TERRITORY,Meaning\nNorth Window,north WIN-doh,Evocative,An arrival point\n"
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_duplicate_headers_after_normalization_fail(self) -> None:
        result = self.run_audit(
            "name, Name ,pronunciation,territory,meaning\nNorth Window,North,north WIN-doh,A,One\n"
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("duplicate columns", result.stdout)

    def test_extra_cell_is_reported_without_echoing_its_value(self) -> None:
        result = self.run_audit(
            "name,pronunciation,territory,meaning\nNorth Window,north WIN-doh,A,One,SECRET_CELL\n"
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("unexpected extra columns", result.stdout)
        self.assertNotIn("SECRET_CELL", result.stdout)

    def test_malformed_csv_quote_fails_without_traceback(self) -> None:
        result = self.run_audit(
            'name,pronunciation,territory,meaning\n"North Window,north WIN-doh,A,One\n'
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("invalid CSV", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_valid_quoted_comma_is_accepted(self) -> None:
        result = self.run_audit(
            'name,pronunciation,territory,meaning\nNorth Window,north WIN-doh,A,"A point, or place of arrival"\n'
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_invalid_utf8_is_a_concise_input_error(self) -> None:
        result = self.run_audit(
            b"name,pronunciation,territory,meaning\nNorth Window,north WIN-doh,A,\xff\n"
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn("could not decode", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_length_limit_is_a_warning(self) -> None:
        result = self.run_audit(
            "name,pronunciation,territory,meaning\nNorth Window,north WIN-doh,A,One\n",
            "--max-chars", "5",
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("limit is 5", result.stdout)


if __name__ == "__main__":
    unittest.main()
