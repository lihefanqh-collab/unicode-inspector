# Unicode Inspector

[![CI](https://github.com/lihefanqh-collab/unicode-inspector/actions/workflows/ci.yml/badge.svg)](https://github.com/lihefanqh-collab/unicode-inspector/actions/workflows/ci.yml)

[简体中文](README.zh-CN.md) · [MIT License](LICENSE) · [Changelog](CHANGELOG.md)

Inspect Unicode code points, normalization and hidden formatting characters.

![Illustrative terminal output](docs/demo.svg)

## Install

Python 3.9+ is required. No third-party runtime dependencies.

```sh
git clone https://github.com/lihefanqh-collab/unicode-inspector.git
cd unicode-inspector
python -m pip install .
```

The package can also be installed in a virtual environment with:

```sh
python -m pip install "git+https://github.com/lihefanqh-collab/unicode-inspector.git"
```

This project is not currently published to PyPI.

## Usage

```sh
unicode-inspector "６⑦"
unicode-inspector --file sample.txt --json
```

Without installation, run `python unicode_inspector.py --help`.

### Find hidden or unusual characters

```sh
unicode-inspector --file sample.txt --only-flagged --json
unicode-inspector --version
```

`--only-flagged` keeps original character positions and reports both total and displayed code-point counts. UTF-8 file input preserves CRLF line endings.

## Development and testing

```sh
python -m unittest discover -v
```

NFKC can reveal compatibility variants; it is not a comprehensive visual-confusable detector.

## Contributing

Bug reports and focused pull requests are welcome. Please include a reproducible example and a test when possible.

If this tool saves you time, consider starring the repository.

## License

[MIT](LICENSE).
