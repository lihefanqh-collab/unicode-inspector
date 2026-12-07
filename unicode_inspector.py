"""Inspect Unicode code points, normalization and suspicious formatting."""
import argparse
import json
import sys
import unicodedata as ud
from pathlib import Path


def inspect(text):
    rows = []
    for index, char in enumerate(text):
        category = ud.category(char)
        flags = []
        if category in {'Cf', 'Cc', 'Cs'}:
            flags.append('control/format')
        if category.startswith('M'):
            flags.append('combining mark')
        if char.isspace():
            flags.append('whitespace')
        if ud.normalize('NFKC', char) != char:
            flags.append('compatibility variant')
        if ud.bidirectional(char) in {'RLO', 'LRO', 'RLE', 'LRE', 'PDF', 'RLI', 'LRI', 'FSI', 'PDI'}:
            flags.append('bidirectional control')
        rows.append({'index': index, 'character': char, 'codepoint': f'U+{ord(char):04X}',
                     'name': ud.name(char, '<unnamed>'), 'category': category,
                     'flags': flags})
    return {'length': len(text), 'unicode_version': ud.unidata_version,
            'normalization': {form: ud.normalize(form, text) for form in ('NFC', 'NFD', 'NFKC', 'NFKD')},
            'characters': rows}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('text', nargs='?')
    p.add_argument('--file', type=Path)
    p.add_argument('--json', action='store_true')
    a = p.parse_args()
    if a.file and a.text is not None:
        p.error('choose text or --file, not both')
    try:
        data = inspect(a.file.read_text(encoding='utf-8') if a.file else a.text if a.text is not None else sys.stdin.read())
    except (OSError, UnicodeError) as e:
        p.exit(2, f'{e}\n')
    if a.json:
        print(json.dumps(data, ensure_ascii=True, indent=2))
    else:
        for r in data['characters']:
            print(f"{r['index']:>4} {r['codepoint']:>9} {ascii(r['character']):>14} {r['name']} [{', '.join(r['flags'])}]")
        print('Code points:', data['length'])
        for k, v in data['normalization'].items():
            print(f'{k}: {ascii(v)}')


if __name__ == '__main__':
    main()
