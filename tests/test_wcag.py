import unittest
from wcag_audit import contrast_ratio, grade_contrast, audit_palette


class TestWcagAudit(unittest.TestCase):
    def test_black_white_contrast(self):
        self.assertEqual(contrast_ratio("#000000", "#ffffff"), 21.0)
        self.assertEqual(grade_contrast(21.0), "AAA")

    def test_obsidian_palette(self):
        rep = audit_palette({"abyss": "#06090e", "ivory": "#f6f1e7", "brass": "#e8b86d"})
        self.assertEqual(rep["total_pairs"], 6)
        self.assertGreaterEqual(rep["passing_pairs"], 4)


if __name__ == "__main__":
    unittest.main()
