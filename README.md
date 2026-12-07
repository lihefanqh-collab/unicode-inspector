# Unicode Inspector

Inspect text at the code-point level. Reveal formatting controls, combining marks, whitespace and compatibility variants.

## Quick start

Requires Python 3.9+; no third-party dependencies. Clone or download this repository, then run:

```sh
python unicode_inspector.py "６⑦"
python unicode_inspector.py --file sample.txt --json
```

## Tests

```sh
python -m unittest discover -v
```

## Notes

Uses Python’s Unicode database. NFKC detects compatibility variants, not every visually confusable character. No comprehensive confusable detection is claimed.
