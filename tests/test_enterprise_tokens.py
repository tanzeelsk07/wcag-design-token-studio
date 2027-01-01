import unittest
from token_studio.engine import contrast_ratio, export_tokens, simulate_cvd, suggest_passing_fg


class TestEnterpriseTokens(unittest.TestCase):
    def test_auto_fixer_reaches_aa(self):
        fixed = suggest_passing_fg("#444444", "#06090e", 4.5)
        self.assertGreaterEqual(contrast_ratio(fixed, "#06090e"), 4.5)

    def test_exports_all_formats(self):
        toks = {"abyss": "#06090e", "ivory": "#f6f1e7"}
        self.assertIn("--color-abyss", export_tokens(toks, "css"))
        self.assertIn("$color-abyss", export_tokens(toks, "scss"))
        self.assertIn("@theme", export_tokens(toks, "tailwind"))
        self.assertIn("<resources>", export_tokens(toks, "android_xml"))
        self.assertIn('"$value"', export_tokens(toks, "w3c"))

    def test_cvd_simulation(self):
        self.assertTrue(simulate_cvd("#ff6b35", "deuteranopia").startswith("#"))
