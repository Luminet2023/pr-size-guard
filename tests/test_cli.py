import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from pr_size_guard.cli import classify

class PrSizeGuardTest(unittest.TestCase):
    def test_large_generated_change_is_risky(self):
        report = classify(files=10, additions=900, deletions=20, generated=5)
        self.assertEqual(report["size"], "large")
        self.assertTrue(report["risky"])

if __name__ == "__main__":
    unittest.main()
