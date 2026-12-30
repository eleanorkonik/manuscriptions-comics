"""Build or check the static Lighthouse Rose reader and RSS feed.

Run from this directory:

    python3 reader.py --write    # regenerate index.html and feed.xml
    python3 reader.py            # check committed output is in sync

Draft preview (never writes the live files):

    python3 reader.py --include-drafts --preview-dir /tmp/lighthouse-preview
"""
import argparse
from datetime import datetime, timezone
from email.utils import format_datetime, parsedate_to_datetime
import hashlib
import html as html_lib
from pathlib import Path
import re
import shutil
import struct
import subprocess
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent
SITE_URL = 'https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/'
FEED_NAME = 'feed.xml'
PUBLISHABLE_STATUSES = frozenset({'approved', 'published'})
PREVIEW_STATUSES = frozenset({'draft', 'reviewed', 'approved', 'published'})
BLOCKED_AUDIENCE_MARKERS = ('do not publish', 'review only')
SHEET_ID = re.compile(r'[0-9A-Z.+–-]+')
PAGE_FILE = re.compile(r'page-[0-9A-Za-z-]+\.webp')
FEATURED_FILE = re.compile(r'[0-9A-Za-z.+–-]+\.webp')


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


def xml_escape(text):
    return html_lib.escape(text, quote=True)


def parse_essay_datetime(value):
    text = (value or '').strip()
    if not text:
        raise ValueError('Empty essay date')
    if re.fullmatch(r'\d{4}-\d{2}-\d{2}', text):
        parsed = datetime.fromisoformat(text).replace(tzinfo=timezone.utc)
    else:
        parsed = datetime.fromisoformat(text.replace('Z', '+00:00'))
        if parsed.tzinfo is None:
            parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed


def rfc2822(dt):
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    stamp = format_datetime(dt)
    parsedate_to_datetime(stamp)
    return stamp


def git_commit_datetime(path):
    try:
        output = subprocess.check_output(
            ['git', 'log', '-1', '--format=%cI', '--', str(path)],
            cwd=path.parent,
            stderr=subprocess.DEVNULL,
            text=True,
        ).strip()
    except (subprocess.CalledProcessError, FileNotFoundError, OSError):
        return None
    if not output:
        return None
    try:
        return parse_essay_datetime(output)
    except ValueError:
        return None


def essay_pubdate(meta, path):
    declared = (meta.get('published_at') or meta.get('date') or '').strip()
    if declared:
        try:
            return rfc2822(parse_essay_datetime(declared))
        except ValueError as exc:
            raise ValueError(f'{path.name} has an invalid published_at/date: {declared}') from exc
    fallback = git_commit_datetime(path)
    if fallback is None:
        fallback = datetime.fromtimestamp(path.stat().st_mtime, tz=timezone.utc)
    return rfc2822(fallback)


def parse_front_matter(text):
    text = text.replace('\r\n', '\n')
    if not text.startswith('---\n'):
        return {}, text
    end = text.find('\n---\n', 4)
    if end < 0:
        if text.endswith('\n---'):
            end = len(text) - 4
            body = ''
        else:
            raise ValueError('Unclosed YAML front matter')
    else:
        body = text[end + 5:]
    meta = {}
    for raw in text[4:end].splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        if ':' not in line:
            raise ValueError(f'Invalid front matter line: {raw}')
        key, value = line.split(':', 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in '"\'':
            value = value[1:-1]
        meta[key] = value
    return meta, body.lstrip('\n')


def audience_blocks_publication(audience):
    lowered = (audience or '').strip().lower()
    return any(marker in lowered for marker in BLOCKED_AUDIENCE_MARKERS)


def essay_is_visible(meta, include_drafts=False):
    status = (meta.get('status') or '').strip().lower()
    if include_drafts:
        return status in PREVIEW_STATUSES
    if audience_blocks_publication(meta.get('audience')):
        return False
    return status in PUBLISHABLE_STATUSES


def inline_markdown(text):
    holders = []

    def stash(fragment):
        holders.append(fragment)
        return f'\x00{len(holders) - 1}\x00'

    def take_code(match):
        return stash('<code>' + html_lib.escape(match.group(1)) + '</code>')

    def take_link(match):
        label = inline_markdown(match.group(1))
        url = html_lib.escape(match.group(2), quote=True)
        return stash(f'<a href="{url}">{label}</a>')

    text = re.sub(r'`([^`]+)`', take_code, text)
    text = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', take_link, text)
    text = html_lib.escape(text)
    text = re.sub(r'\*\*([^*]+)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<!\*)\*([^*]+)\*(?!\*)', r'<em>\1</em>', text)
    text = re.sub(r'(?<!_)_([^_]+)_(?!_)', r'<em>\1</em>', text)

    def restore(match):
        return holders[int(match.group(1))]

    return re.sub(r'\x00(\d+)\x00', restore, text)


def opening_line(markdown):
    for raw in markdown.replace('\r\n', '\n').splitlines():
        line = raw.strip()
        if not line or line.startswith('#'):
            continue
        line = re.sub(r'^[-*]\s+', '', line)
        line = re.sub(r'^\d+\.\s+', '', line)
        line = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', line)
        line = line.replace('**', '').replace('*', '').replace('_', '').replace('`', '')
        line = re.sub(r'\s+', ' ', line).strip()
        if line:
            return line
    return ''


def teaser_line(essay):
    return (essay.get('teaser') or '').strip() or (essay.get('opening') or '').strip() or essay['title']


def markdown_to_html(markdown, skip_title=None):
    lines = markdown.replace('\r\n', '\n').split('\n')
    blocks = []
    i = 0
    skipped_title = False
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        heading = re.match(r'^(#{1,6})\s+(.*)$', line)
        if heading:
            level = len(heading.group(1))
            title = heading.group(2).strip()
            if not skipped_title and skip_title and title == skip_title and level == 1:
                skipped_title = True
                i += 1
                continue
            blocks.append(f'<h{level}>{inline_markdown(title)}</h{level}>')
            i += 1
            continue
        if re.match(r'^[-*]\s+', line):
            items = []
            while i < len(lines) and re.match(r'^[-*]\s+', lines[i]):
                items.append('<li>' + inline_markdown(re.sub(r'^[-*]\s+', '', lines[i])) + '</li>')
                i += 1
            blocks.append('<ul>\n' + '\n'.join(items) + '\n</ul>')
            continue
        if re.match(r'^\d+\.\s+', line):
            items = []
            while i < len(lines) and re.match(r'^\d+\.\s+', lines[i]):
                items.append('<li>' + inline_markdown(re.sub(r'^\d+\.\s+', '', lines[i])) + '</li>')
                i += 1
            blocks.append('<ol>\n' + '\n'.join(items) + '\n</ol>')
            continue
        para = [line.strip()]
        i += 1
        while i < len(lines) and lines[i].strip() and not re.match(r'^(#{1,6}\s+|[-*]\s+|\d+\.\s+)', lines[i]):
            para.append(lines[i].strip())
            i += 1
        blocks.append('<p>' + inline_markdown(' '.join(para)) + '</p>')
    return '\n'.join(blocks)


def load_essays(root, rows, include_drafts=False):
    background = root / 'background'
    essays = {}
    if not background.is_dir():
        return essays
    known = {row.split('\t')[0] for row in rows}
    for path in sorted(background.glob('*.md')):
        sheet = path.stem
        if not SHEET_ID.fullmatch(sheet):
            raise ValueError(f'Companion filename is not a script sheet ID: {path.name}')
        meta, body = parse_front_matter(path.read_text(encoding='utf-8'))
        declared = (meta.get('sheet') or sheet).strip()
        if declared != sheet:
            raise ValueError(f'{path.name} sheet {declared!r} does not match filename')
        if sheet not in known:
            if essay_is_visible(meta, include_drafts=False):
                raise ValueError(f'Published companion {path.name} is not in reading-order.tsv')
            continue
        if not essay_is_visible(meta, include_drafts=include_drafts):
            continue
        title = (meta.get('title') or '').strip()
        if not title:
            raise ValueError(f'{path.name} is missing a title')
        essays[sheet] = {
            'sheet': sheet,
            'path': path,
            'meta': meta,
            'title': title,
            'teaser': (meta.get('teaser') or '').strip(),
            'opening': opening_line(body),
            'html': markdown_to_html(body, skip_title=title),
            'status': (meta.get('status') or '').strip().lower(),
            'pubdate': essay_pubdate(meta, path),
        }
    return essays


def featured_asset(root, sheet, meta, page_name, page_bytes):
    candidates = []
    declared = (meta.get('featured_image') or '').strip()
    if declared:
        candidates.append(declared)
    candidates.append(f'featured/{sheet}.webp')
    for relative in candidates:
        relative = relative.lstrip('/')
        if relative.startswith('assets/'):
            relative = relative[len('assets/'):]
        path = root / 'assets' / relative
        name = Path(relative).name
        if path.is_file() and (FEATURED_FILE.fullmatch(name) or PAGE_FILE.fullmatch(name)):
            data = path.read_bytes()
            version = hashlib.sha256(data).hexdigest()[:12]
            return f'assets/{relative}?v={version}', data
    version = hashlib.sha256(page_bytes).hexdigest()[:12]
    return f'assets/{page_name}?v={version}', page_bytes


def companion_markup(number, essay, preview=False):
    sheet = essay['sheet']
    sheet_attr = html_lib.escape(sheet, quote=True)
    title = html_lib.escape(essay['title'])
    teaser = html_lib.escape(essay['teaser']) if essay['teaser'] else ''
    bar = html_lib.escape(teaser_line(essay))
    draft_note = ''
    if preview and essay['status'] not in PUBLISHABLE_STATUSES:
        draft_note = '<p class="companion-draft-flag">Draft preview — not published.</p>'
    teaser_html = f'<p class="companion-teaser">{teaser}</p>' if teaser else ''
    return f'''          <aside class="companion" id="behind-{sheet_attr}" aria-labelledby="behind-{sheet_attr}-title">
            <details class="companion-panel">
              <summary class="companion-summary">
                <span class="companion-kicker">Behind the story</span>
                <span class="companion-title" id="behind-{sheet_attr}-title">{title}</span>
                <span class="companion-teaser-line">{bar}</span>
              </summary>
              <article class="companion-article">
                {draft_note}{teaser_html}
                {essay['html']}
              </article>
            </details>
          </aside>'''


def page_section(number, source, name, version, w, h, load, essay=None, preview=False):
    figure = (
        f'<figure class="comic-page"><img src="assets/{name}?v={version}" '
        f'alt="Lighthouse Rose — page {number}" width="{w}" height="{h}" {load} /></figure>'
    )
    heading = f'<h3 class="page-heading">Page {number}</h3>'
    if not essay:
        return f'''        <section class="page" id="page-{number}" data-script="{source}">
          {heading}
          {figure}
        </section>'''
    return f'''        <section class="page has-companion" id="page-{number}" data-script="{source}">
          {heading}
          <div class="page-spread">
          {figure}
{companion_markup(number, essay, preview=preview)}
          </div>
        </section>'''


def set_body_class(html, has_companions):
    def replace(match):
        attrs = match.group(1)
        attrs = re.sub(r'\sclass="[^"]*"', '', attrs)
        if has_companions:
            return f'<body{attrs} class="has-companion-pages">'
        return f'<body{attrs}>'
    updated, count = re.subn(r'<body([^>]*)>', replace, html, count=1)
    if count != 1:
        raise ValueError('Reader is missing a body tag')
    return updated


def render(html, rows, root=None, include_drafts=False):
    root = root or ROOT
    essays = load_essays(root, rows, include_drafts=include_drafts)
    links, sections, names, hashes = [], [], set(), set()
    pages = []
    for number, row in enumerate(rows, 1):
        source, name = row.split('\t')
        if not SHEET_ID.fullmatch(source) or not PAGE_FILE.fullmatch(name):
            raise ValueError(row)
        # Script IDs and asset numbers differ. Page-20.webp still belongs to 18.5.
        if re.search(r'(?:^|\+)20(?:$|[.+–-])', source) or name == 'page-24.webp':
            raise ValueError(f'Retired diary scene (#44): {row}')
        data = (root / 'assets' / name).read_bytes()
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
        essay = essays.get(source)
        sections.append(page_section(number, source, name, version, w, h, load, essay, preview=include_drafts))
        pages.append({
            'number': number,
            'source': source,
            'name': name,
            'version': version,
            'data': data,
            'essay': essay,
        })
    if not links:
        raise ValueError('Empty reading order')
    start = html.index('\n', html.index('<nav class="jump-nav"'))
    end = html.index('    </nav>', start)
    html = html[:start] + '\n      ' + ''.join(links) + '\n' + html[end:]
    start = html.index('\n', html.index('<main class="reader">'))
    end = html.index('        <p class="issue-end">', start)
    html = html[:start] + '\n\n' + '\n\n'.join(sections) + '\n\n' + html[end:]
    html = set_body_class(html, bool(essays))
    return html, pages, essays


def cdata(text):
    return '<![CDATA[' + text.replace(']]>', ']]]]><![CDATA[>') + ']]>'


def render_feed(pages, root=None, site_url=SITE_URL):
    root = root or ROOT
    items = []
    for page in pages:
        essay = page['essay']
        if not essay:
            continue
        featured_href, featured_bytes = featured_asset(
            root, page['source'], essay['meta'], page['name'], page['data']
        )
        page_href = f'assets/{page["name"]}?v={page["version"]}'
        page_url = site_url + page_href
        featured_url = site_url + featured_href
        item_link = f'{site_url}#page-{page["number"]}'
        guid = f'{site_url}#behind-{page["source"]}'
        title = f'Page {page["number"]}: {essay["title"]}'
        description = essay['teaser'] or essay['title']
        content = (
            f'<p><img src="{xml_escape(page_url)}" alt="Lighthouse Rose — page {page["number"]}" /></p>\n'
            f'{essay["html"]}'
        )
        items.append(f'''    <item>
      <title>{xml_escape(title)}</title>
      <link>{xml_escape(item_link)}</link>
      <guid isPermaLink="true">{xml_escape(guid)}</guid>
      <pubDate>{xml_escape(essay["pubdate"])}</pubDate>
      <description>{xml_escape(description)}</description>
      <content:encoded>{cdata(content)}</content:encoded>
      <enclosure url="{xml_escape(featured_url)}" length="{len(featured_bytes)}" type="image/webp" />
      <media:content url="{xml_escape(featured_url)}" medium="image" type="image/webp" />
      <media:thumbnail url="{xml_escape(featured_url)}" />
    </item>''')
    body = '\n'.join(items)
    if body:
        body = '\n' + body + '\n'
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:media="http://search.yahoo.com/mrss/">
  <channel>
    <title>Lighthouse Rose</title>
    <link>{xml_escape(site_url)}</link>
    <description>Behind the story companions for Lighthouse Rose by Eleanor Konik, Book I of Roses of Corvana.</description>
    <language>en</language>
    <atom:link href="{xml_escape(site_url + FEED_NAME)}" rel="self" type="application/rss+xml" />
{body}  </channel>
</rss>
'''


def validate_feed(xml_text):
    root = ET.fromstring(xml_text)
    if root.tag != 'rss' or root.get('version') != '2.0':
        raise ValueError('Feed is not RSS 2.0')
    channel = root.find('channel')
    if channel is None:
        raise ValueError('Feed is missing a channel')
    for item in channel.findall('item'):
        encoded = item.find('{http://purl.org/rss/1.0/modules/content/}encoded')
        if encoded is None or not (encoded.text or '').strip():
            raise ValueError('RSS item is missing content:encoded')
        if not encoded.text.lstrip().startswith('<p><img '):
            raise ValueError('RSS item content must start with the comic page image')
        if item.find('enclosure') is None:
            raise ValueError('RSS item is missing an enclosure')
        pub_date = item.find('pubDate')
        if pub_date is None or not (pub_date.text or '').strip():
            raise ValueError('RSS item is missing pubDate')
        try:
            parsedate_to_datetime(pub_date.text.strip())
        except (TypeError, ValueError) as exc:
            raise ValueError(f'RSS item pubDate is not RFC 2822: {pub_date.text}') from exc
        title = (item.findtext('title') or '')
        essay_title = title.split(': ', 1)[-1]
        if essay_title and f'<h1>{html_lib.escape(essay_title)}</h1>' in encoded.text:
            raise ValueError('RSS item content repeats the essay title as an h1')
    return root


def read_rows(root):
    return (root / 'reading-order.tsv').read_text(encoding='utf-8').splitlines()


def build(root, include_drafts=False):
    html = (root / 'index.html').read_text(encoding='utf-8')
    rows = read_rows(root)
    built, pages, essays = render(html, rows, root=root, include_drafts=include_drafts)
    feed = render_feed(pages, root=root)
    validate_feed(feed)
    return built, feed, rows, essays


def write_preview(source_root, preview_dir, include_drafts=True):
    preview_dir = Path(preview_dir)
    preview_dir.mkdir(parents=True, exist_ok=True)
    assets_link = preview_dir / 'assets'
    source_assets = (source_root / 'assets').resolve()
    if assets_link.is_symlink() or assets_link.exists():
        if assets_link.resolve() != source_assets:
            if assets_link.is_dir() and not assets_link.is_symlink():
                shutil.rmtree(assets_link)
            else:
                assets_link.unlink()
    if not assets_link.exists():
        assets_link.symlink_to(source_assets)
    html, feed, rows, essays = build(source_root, include_drafts=include_drafts)
    (preview_dir / 'index.html').write_text(html, encoding='utf-8')
    (preview_dir / FEED_NAME).write_text(feed, encoding='utf-8')
    return rows, essays


def assert_no_draft_leak(html, feed, root, rows):
    background = root / 'background'
    if not background.is_dir():
        return
    published_titles = set()
    hidden_markers = []
    for path in background.glob('*.md'):
        meta, _body = parse_front_matter(path.read_text(encoding='utf-8'))
        title = (meta.get('title') or '').strip()
        if essay_is_visible(meta, include_drafts=False):
            published_titles.add(title)
        elif title:
            hidden_markers.append(title)
        audience = (meta.get('audience') or '').strip()
        if audience_blocks_publication(audience):
            hidden_markers.append(audience)
        if (meta.get('status') or '').strip().lower() == 'draft':
            hidden_markers.append('Draft for Eleanor')
    combined = html + '\n' + feed
    for marker in hidden_markers:
        if marker and marker in combined and marker not in published_titles:
            raise SystemExit(f'Draft companion leaked into committed reader output: {marker}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--include-drafts', action='store_true',
                        help='Render draft/reviewed essays into a preview directory only')
    parser.add_argument('--preview-dir', type=Path,
                        help='Directory for --include-drafts output (required with --include-drafts)')
    parser.add_argument('--root', type=Path, default=ROOT,
                        help='Comic directory (defaults to this script’s folder)')
    args = parser.parse_args()
    root = args.root.resolve()
    if args.include_drafts:
        if args.write:
            raise SystemExit('--include-drafts cannot be combined with --write')
        if not args.preview_dir:
            raise SystemExit('--include-drafts requires --preview-dir so live files stay unpublished')
        rows, essays = write_preview(root, args.preview_dir, include_drafts=True)
        print(f'{len(rows)} unique pages checked')
        print(f'Preview wrote {len(essays)} companion essay(s) to {args.preview_dir}')
        raise SystemExit(0)
    built, feed, rows, essays = build(root, include_drafts=False)
    html_path = root / 'index.html'
    feed_path = root / FEED_NAME
    current = html_path.read_text(encoding='utf-8')
    current_feed = feed_path.read_text(encoding='utf-8') if feed_path.exists() else ''
    if args.write:
        html_path.write_text(built, encoding='utf-8')
        feed_path.write_text(feed, encoding='utf-8')
    else:
        if current != built:
            raise SystemExit('Reader out of sync. Review reading-order.tsv and run python3 reader.py --write')
        if current_feed != feed:
            raise SystemExit('RSS feed out of sync. Run python3 reader.py --write')
        assert_no_draft_leak(current, current_feed, root, rows)
        validate_feed(current_feed)
    print(f'{len(rows)} unique pages checked')
