# roman-numeral-cli

A tiny, dependency-free Python CLI that converts integers to Roman numerals and back.

## Features

- Converts in both directions automatically: `2026` → `MMXXVI`, `MCMXCIV` → `1994`
- Strict validation: rejects malformed numerals such as `IIII`, `IC` or `VV`
- Supports the standard range 1–3999
- Convert many values at once, or pipe them in through stdin with `-`
- `--verbose` mode prints `input = output`
- Non-zero exit code when any value fails, so it plays well in scripts
- Importable: `from roman import to_roman, from_roman`

## How to run

Requires Python 3.8+ and nothing else.

```bash
python roman.py 2026            # MMXXVI
python roman.py MCMXCIV         # 1994
python roman.py -v 4 9 XLII     # 4 = IV, 9 = IX, XLII = 42
echo "XIV 88" | python roman.py -
```

Run the tests:

```bash
python -m unittest -v
```

## Tech used

- Python 3 standard library (`argparse`, `re`, `unittest`)
