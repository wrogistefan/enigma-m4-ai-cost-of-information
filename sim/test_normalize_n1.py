import unittest

from sim.normalize_n1 import normalize_n1


class NormalizeN1Tests(unittest.TestCase):
    def test_diacritic_letters(self) -> None:
        self.assertEqual(normalize_n1("ZAŻÓŁĆ"), "ZAZOLC")

    def test_sharp_s_expansion(self) -> None:
        self.assertEqual(normalize_n1("STRAßE"), "STRASSE")

    def test_oe_ligature_expansion(self) -> None:
        self.assertEqual(normalize_n1("CŒUR"), "COEUR")

    def test_macron_decomposition(self) -> None:
        self.assertEqual(normalize_n1("TŌKYŌ"), "TOKYO")

    def test_removes_whitespace_punctuation_and_hyphens(self) -> None:
        self.assertEqual(normalize_n1("  Hello, world! It's a-test. "), "HELLOWORLDITSATEST")

    def test_rejects_ascii_digits(self) -> None:
        with self.assertRaisesRegex(ValueError, r"Digits are not allowed.*U\+0031"):
            normalize_n1("ABC1")

    def test_rejects_unsupported_symbols_and_scripts(self) -> None:
        for text in ("A😀", "AЖ", "A€"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                normalize_n1(text)

    def test_rejects_empty_result_after_stripping(self) -> None:
        with self.assertRaisesRegex(ValueError, "empty result"):
            normalize_n1(" \t—'!? ")


if __name__ == "__main__":
    unittest.main()
