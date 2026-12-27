"""Run python3 reader.py --write after editing reading-order.tsv, or omit --write to check."""
import argparse
import hashlib
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parent


def dimensions(data):
    if data[:4] != b'RIFF' or data[8:12] != b'WEBP' or len(data) != int.from_bytes(data[4:8], 'little') + 8:
        raise ValueError('Invalid or truncated WebP')
    kind = data[12:16]
    if kind == b'VP8 ':
        if data[23:26] != b'\x9d\x01\x2a':
            raise ValueError('Invalid VP8 frame')
        return tuple(n & 16383 for n in struct.unpack_from('<HH', data, 26))
    if kind == b'VP8L':
        size = int.from_bytes(data[21:25], 'little')
        return (size & 16383) + 1, ((size >> 14) & 16383) + 1
    if kind == b'VP8X':
        return tuple(int.from_bytes(data[k:k+3], 'little') + 1 for k in (24, 27))
    raise ValueError('Unknown WebP encoding')


def render(html, rows):
    links, sections, names, hashes = [], [], set(), set()
    for number, row in enumerate(rows, 1):
        source, name = row.split('\t')
        if not re.fullmatch(r'[0-9A-Z.+–-]+', source) or not re.fullmatch(r'page-[0-9A-Za-z-]+\.webp', name):
            raise ValueError(row)
        # Script IDs and asset numbers differ. Page-20.webp still belongs to 18.5.
        if re.search(r'(?:^|\+)20(?:$|[.+–-])', source) or name == 'page-24.webp':
            raise ValueError(f'Retired diary scene (#44): {row}')
        data = (ROOT / 'assets' / name).read_bytes()
        version = hashlib.sha256(data).hexdigest()[:12]
        if name in names or version in hashes:
            raise ValueError(f'Duplicate page {name}')
        names.add(name)
        hashes.add(version)
        w, h = dimensions(data)
        if not 0 < w < h:
            raise ValueError(f'Expected a portrait page for {name}')
        load = 'fetchpriority="high"' if number == 1 else 'loading="lazy" decoding="async"'
        links.append(f'<a href="#page-{number}">{number}</a>')
        sections.append(f'''        <section class="page" id="page-{number}" data-script="{source}">
          <h3 class="page-heading">Page {number}</h3>
          <figure class="comic-page"><img src="assets/{name}?v={version}" alt="The Lighthouse Rose — page {number}" width="{w}" height="{h}" {load} /></figure>
        </section>''')
    if not links:
        raise ValueError('Empty reading order')
    start = html.index('\n', html.index('<nav class="jump-nav"'))
    end = html.index('    </nav>', start)
    html = html[:start] + '\n      ' + ''.join(links) + '\n' + html[end:]
    start = html.index('\n', html.index('<main class="reader">'))
    end = html.index('        <p class="issue-end">', start)
    return html[:start] + '\n\n' + '\n\n'.join(sections) + '\n\n' + html[end:]


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    path = ROOT / 'index.html'
    current = path.read_text(encoding='utf-8')
    rows = (ROOT / 'reading-order.tsv').read_text(encoding='utf-8').splitlines()
    built = render(current, rows)
    if args.write:
        path.write_text(built, encoding='utf-8')
    elif current != built:
        raise SystemExit('Reader out of sync. Review reading-order.tsv and run python3 reader.py --write')
    print(f'{len(rows)} unique pages checked')
