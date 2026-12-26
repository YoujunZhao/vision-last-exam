"""Run from any directory with python3 authoring/test_verifier.py."""

import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

TASK = Path(__file__).resolve().parents[1]


class TestTask(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        root = Path(temp.name)
        self.workspace = root / "workspace"
        self.workspace.mkdir()
        self.path = self.workspace / "answer.json"
        self.logs = root / "logs"
        self.env = {
            **os.environ,
            "VLE_WORKSPACE_DIR": str(self.workspace),
            "VLE_LOG_DIR": str(self.logs),
        }

    def check(self, expected, payload=None):
        if payload is not None:
            self.path.write_bytes(
                payload if isinstance(payload, bytes) else payload.encode()
            )
        subprocess.run(["bash", TASK / "tests/test.sh"], env=self.env, check=True)
        report = json.loads((self.logs / "report.json").read_text())
        self.assertEqual(report["reward"], expected)
        self.assertEqual((self.logs / "reward.txt").read_text().strip(), str(expected))
        return report["questions"]

    def test_oracle_and_missing_file(self):
        subprocess.run(["bash", TASK / "solution/solve.sh"], env=self.env, check=True)
        self.check(1)
        self.path.unlink()
        self.check(0)

    def test_inclusive_bounds(self):
        self.check(1, '{"q1_m":70.70,"q2_m":88.34,"q3_m":66.23}')
        self.check(1, '{"q3_m":70.23,"q2_m":84.34,"q1_m":7.47e1}')

    def test_no_rounding(self):
        for value in (
            "70.6999999999999999999999999999999",
            "74.7000000000000000000000000000001",
        ):
            self.check(0, '{"q1_m":' + value + ',"q2_m":86.34,"q3_m":68.23}')

    def test_all_three_required(self):
        for payload in (
            '{"q1_m":72.7,"q2_m":86.34}',
            '{"q1_m":72.7,"q2_m":86.34,"q3_m":68.23,"x":0}',
            '{"q1_m":72.7,"q2_m":86.34,"q3_m":55,"q3_m":68.23}',
            '{"q1_m":68.23,"q2_m":86.34,"q3_m":72.7}',
        ):
            self.check(0, payload)
        report = self.check(0, '{"q1_m":72.7,"q2_m":86.34,"q3_m":70.24}')
        self.assertTrue(report["q1_m"]["pass"] and report["q2_m"]["pass"])
        self.assertFalse(report["q3_m"]["pass"])
        self.assertEqual(report["q3_m"]["absolute_error_m"], "2.01")

    def test_types_and_malformed(self):
        for bad in (
            '"72.70"',
            "true",
            "null",
            "[]",
            "{}",
            "NaN",
            "Infinity",
            "-1",
            "1e999999999",
        ):
            self.check(0, '{"q1_m":' + bad + ',"q2_m":86.34,"q3_m":68.23}')
        for raw in (b"\xff", "[]", "{", "[" * 1100 + "]" * 1100):
            self.check(0, raw)

    def test_files(self):
        good = '{"q1_m":72.7,"q2_m":86.34,"q3_m":68.23}'
        self.check(1, good.ljust(4096))
        self.check(0, good.ljust(4097))
        self.path.unlink()
        self.path.symlink_to(TASK / "tests/gt.json")
        self.check(0)

    def test_pilot_replay(self):
        results = self.check(0, '{"q1_m":73.8,"q2_m":60.8,"q3_m":57.8}')
        self.assertEqual([r["pass"] for r in results.values()], [True, False, False])


if __name__ == "__main__":
    unittest.main()
