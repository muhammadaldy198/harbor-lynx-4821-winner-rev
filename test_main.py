import unittest
from pathlib import Path

import main


class EntryTest(unittest.TestCase):
    def test_gate(self):
        self.assertTrue(1 <= len(main.TEXT) <= 140)
        self.assertTrue(main.TEXT.strip())
        self.assertNotIn("\n", main.TEXT)

    def test_single_line(self):
        self.assertEqual(main.TEXT.count("."), 2)

    def test_output_written(self):
        main.main()
        self.assertEqual(Path("/output/entry.txt").read_text(encoding="utf-8"), main.TEXT)


if __name__ == "__main__":
    unittest.main()
