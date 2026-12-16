import unittest

from main import LINE


class EntryTest(unittest.TestCase):
    def test_gate_and_brief(self) -> None:
        self.assertGreaterEqual(len(LINE), 1)
        self.assertLessEqual(len(LINE), 140)
        self.assertIn("3 A.M.", LINE)
        self.assertIn("production is down", LINE)
        self.assertIn("data is safe", LINE)
        self.assertIn("not yet", LINE)


if __name__ == "__main__":
    unittest.main()
