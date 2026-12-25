import io
import unittest
from contextlib import redirect_stderr, redirect_stdout
from unittest import mock

from roman import RomanError, convert, from_roman, main, to_roman

KNOWN = {
    1: "I", 3: "III", 4: "IV", 9: "IX", 14: "XIV", 40: "XL", 44: "XLIV",
    90: "XC", 400: "CD", 1994: "MCMXCIV", 2026: "MMXXVI", 3999: "MMMCMXCIX",
}


class ToRomanTests(unittest.TestCase):
    def test_known_values(self):
        for number, numeral in KNOWN.items():
            self.assertEqual(to_roman(number), numeral)

    def test_out_of_range(self):
        for bad in (0, -5, 4000):
            with self.assertRaises(RomanError):
                to_roman(bad)

    def test_rejects_non_integers(self):
        for bad in (1.5, "10", True, None):
            with self.assertRaises(RomanError):
                to_roman(bad)


class FromRomanTests(unittest.TestCase):
    def test_known_values(self):
        for number, numeral in KNOWN.items():
            self.assertEqual(from_roman(numeral), number)

    def test_case_and_whitespace(self):
        self.assertEqual(from_roman("  mcmxciv "), 1994)

    def test_invalid_numerals(self):
        for bad in ("", "IIII", "VV", "IC", "MMMM", "ABC", "IL", "XM"):
            with self.assertRaises(RomanError):
                from_roman(bad)

    def test_round_trip_full_range(self):
        for n in range(1, 4000):
            self.assertEqual(from_roman(to_roman(n)), n)


class CliTests(unittest.TestCase):
    def run_cli(self, argv, stdin=""):
        out, err = io.StringIO(), io.StringIO()
        with mock.patch("sys.stdin", io.StringIO(stdin)), \
                redirect_stdout(out), redirect_stderr(err):
            code = main(argv)
        return code, out.getvalue(), err.getvalue()

    def test_convert_both_directions(self):
        self.assertEqual(convert("2026"), "MMXXVI")
        self.assertEqual(convert("xlii"), "42")

    def test_multiple_values(self):
        code, out, _ = self.run_cli(["4", "IX"])
        self.assertEqual(code, 0)
        self.assertEqual(out.split(), ["IV", "9"])

    def test_verbose(self):
        _, out, _ = self.run_cli(["-v", "14"])
        self.assertEqual(out.strip(), "14 = XIV")

    def test_stdin(self):
        _, out, _ = self.run_cli(["-"], stdin="XIV 88\n")
        self.assertEqual(out.split(), ["14", "LXXXVIII"])

    def test_error_sets_exit_code(self):
        code, out, err = self.run_cli(["5000", "V"])
        self.assertEqual(code, 1)
        self.assertEqual(out.strip(), "5")
        self.assertIn("out of range", err)


if __name__ == "__main__":
    unittest.main()
