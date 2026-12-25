#!/usr/bin/env python3
"""roman.py - convert between Arabic integers and Roman numerals.

Usage:
    python roman.py 2026          # -> MMXXVI
    python roman.py MCMXCIV       # -> 1994
    python roman.py 4 9 XLII      # convert several at once
    echo "XIV 88" | python roman.py -   # read values from stdin
"""

import argparse
import re
import sys

PAIRS = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]

VALID = re.compile(
    r"^M{0,3}(CM|CD|D?C{0,3})(XC|XL|L?X{0,3})(IX|IV|V?I{0,3})$"
)

MIN_VALUE, MAX_VALUE = 1, 3999


class RomanError(ValueError):
    """Raised for values that cannot be converted."""


def to_roman(number: int) -> str:
    """Return the Roman numeral for an integer between 1 and 3999."""
    if isinstance(number, bool) or not isinstance(number, int):
        raise RomanError(f"expected an integer, got {number!r}")
    if not MIN_VALUE <= number <= MAX_VALUE:
        raise RomanError(f"{number} is out of range ({MIN_VALUE}-{MAX_VALUE})")
    parts = []
    for value, symbol in PAIRS:
        count, number = divmod(number, value)
        parts.append(symbol * count)
    return "".join(parts)


def from_roman(numeral: str) -> int:
    """Return the integer value of a well-formed Roman numeral."""
    text = numeral.strip().upper()
    if not text or not VALID.match(text):
        raise RomanError(f"{numeral!r} is not a valid Roman numeral")
    total, i = 0, 0
    for value, symbol in PAIRS:
        while text.startswith(symbol, i):
            total += value
            i += len(symbol)
    return total


def convert(token: str) -> str:
    """Convert one token in whichever direction makes sense."""
    token = token.strip()
    if re.fullmatch(r"[+-]?\d+", token):
        return to_roman(int(token))
    return str(from_roman(token))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Convert integers to Roman numerals and back (1-3999)."
    )
    parser.add_argument(
        "values", nargs="+",
        help="numbers or numerals to convert; use - to read from stdin",
    )
    parser.add_argument(
        "-v", "--verbose", action="store_true",
        help="print 'input = output' instead of just the output",
    )
    args = parser.parse_args(argv)

    tokens = []
    for value in args.values:
        if value == "-":
            tokens.extend(sys.stdin.read().split())
        else:
            tokens.append(value)

    status = 0
    for token in tokens:
        try:
            result = convert(token)
        except RomanError as exc:
            print(f"error: {exc}", file=sys.stderr)
            status = 1
            continue
        print(f"{token} = {result}" if args.verbose else result)
    return status


if __name__ == "__main__":
    sys.exit(main())
