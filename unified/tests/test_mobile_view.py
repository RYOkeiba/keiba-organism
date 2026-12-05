"""Check the presentation-only transform without touching research data."""
import unittest

from unified.mobile_view import CSS, SCRIPT, enhance


class MobilePresentationTests(unittest.TestCase):
    def test_original_content_is_preserved(self):
        page = '<!doctype html><html><main><h1>予想カード</h1><p>未計測</p><table><tr><td>◎1 &amp; 5%</td></tr></table></main></html>'
        actual = enhance(page)
        original = actual.replace('<style id="mobile-research-style">' + CSS + '</style>', '').replace('<script id="mobile-research-script">' + SCRIPT + '</script>', '')
        self.assertEqual(original, page)
        self.assertIn('id="mobile-research-style"', actual)
        self.assertIn('id="mobile-research-script"', actual)

    def test_reject_unexpected_structure(self):
        for page in ('<html></html>', '<main><main></main></html>', '<main></main>'):
            with self.subTest(page=page), self.assertRaises(ValueError):
                enhance(page)


if __name__ == "__main__":
    unittest.main()
