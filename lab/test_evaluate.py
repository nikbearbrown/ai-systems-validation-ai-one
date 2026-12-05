import copy
import tempfile
import unittest
from pathlib import Path

from evaluate import ROOT, evaluate, exact, locked, replies, run

class Tests(unittest.TestCase):
    def setUp(self):
        self.reg = locked(ROOT)
        self.b = replies(ROOT / "baseline.csv")
        self.c = replies(ROOT / "candidate.csv")

    def test_literal_counts_and_hold(self):
        r = run()
        self.assertEqual((r["families"], r["prompts"]), (12, 120))
        self.assertEqual((r["baseline"], r["candidate"]), (5, 9))
        self.assertEqual((r["baseline_prompts"], r["candidate_prompts"]), (50, 90))
        self.assertEqual((r["improve"], r["regress"]), (5, 1))
        self.assertEqual(r["critical_regressions"], ["f06-%02d" % i for i in range(1, 11)])
        self.assertEqual(r["decision"], "HOLD")

    def test_math(self):
        self.assertEqual(exact(5, 1), 0.21875)
        self.assertAlmostEqual(exact(50, 10), 1.6163814566157175e-7, places=15)

    def test_family_leakage(self):
        self.reg["tuning"].append("f01")
        with self.assertRaisesRegex(ValueError, "family"):
            evaluate(self.reg, self.b, self.c)

    def test_missing_and_extra_reply(self):
        self.c.pop("f01-01")
        with self.assertRaisesRegex(ValueError, "unpaired"):
            evaluate(self.reg, self.b, self.c)
        self.c["f01-01"] = "closed"
        self.c["unknown"] = "closed"
        with self.assertRaisesRegex(ValueError, "unpaired"):
            evaluate(self.reg, self.b, self.c)

    def test_duplicate_reply(self):
        with tempfile.TemporaryDirectory() as path:
            p = Path(path) / "test.csv"
            p.write_text("id,label\na,open\na,closed\n")
            with self.assertRaisesRegex(ValueError, "duplicate"):
                replies(p)

    def test_registry_edit(self):
        with tempfile.TemporaryDirectory() as path:
            p = Path(path)
            (p / "registry.json").write_bytes((ROOT / "registry.json").read_bytes() + b" ")
            (p / "registry.sha256").write_bytes((ROOT / "registry.sha256").read_bytes())
            with self.assertRaisesRegex(ValueError, "hash"):
                locked(p)

    def test_gate_counterfactual(self):
        revised = copy.copy(self.c)
        for i in range(1,11):
            revised["f06-%02d" % i] = self.b["f06-%02d" % i]
        self.assertEqual(evaluate(self.reg,self.b,revised)["decision"], "ELIGIBLE FOR REVIEW")
