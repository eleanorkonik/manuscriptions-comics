"""Fixture tests for companion gating, layout markup, and the RSS feed."""
import tempfile
import unittest
from pathlib import Path
import shutil
import xml.etree.ElementTree as ET

import reader

ROOT = Path(__file__).resolve().parent
PAGE = ROOT / 'assets' / 'page-01.webp'
INDEX = (ROOT / 'index.html').read_text(encoding='utf-8')

PUBLISHED = '''---
title: Fixture alum essay
teaser: Pale alum looks dull beside dyed silk, yet dyers needed it to bind color to cloth, and this one-line teaser is deliberately long enough to truncate on a phone.
word_count: 40
author: Test
reviewer: Test
sheet: "1"
status: published
audience: public
word_target: 500-1500
---

# Fixture alum essay

Alum was a mordant. See [Britannica](https://www.britannica.com/science/alum).

## Further reading

A short museum essay.

## Sources

- Britannica Editors, [Alum](https://www.britannica.com/science/alum).
'''

DRAFT = '''---
title: Secret draft essay
teaser: This draft teaser must never appear on the live site.
sheet: "1"
status: draft
audience: Eleanor review only, do not publish
---

# Secret draft essay

Unpublished draft body.
'''

APPROVED_BLOCKED = '''---
title: Approved but blocked
teaser: Audience still says do not publish.
sheet: "1"
status: approved
audience: Eleanor review only, do not publish
---

# Approved but blocked

Should stay hidden.
'''


class ReaderCompanionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / 'assets').mkdir()
        shutil.copy(PAGE, self.tmp / 'assets' / 'page-01.webp')
        (self.tmp / 'reading-order.tsv').write_text('1\tpage-01.webp\n', encoding='utf-8')
        (self.tmp / 'index.html').write_text(INDEX, encoding='utf-8')
        (self.tmp / 'background').mkdir()

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def write_essay(self, text, name='1.md'):
        (self.tmp / 'background' / name).write_text(text, encoding='utf-8')

    def test_drafts_stay_out_of_live_html_and_feed(self):
        self.write_essay(DRAFT)
        html, feed, rows, essays = reader.build(self.tmp, include_drafts=False)
        self.assertEqual(essays, {})
        self.assertNotIn('Secret draft essay', html)
        self.assertNotIn('Secret draft essay', feed)
        self.assertNotIn('class="page has-companion"', html)
        self.assertNotIn('<span class="companion-teaser-line">', html)
        self.assertNotIn('class="has-companion-pages"', html)
        reader.validate_feed(feed)
        self.assertEqual(ET.fromstring(feed).find('channel').findall('item'), [])

    def test_blocked_audience_stays_unpublished(self):
        self.write_essay(APPROVED_BLOCKED)
        html, feed, rows, essays = reader.build(self.tmp, include_drafts=False)
        self.assertEqual(essays, {})
        self.assertNotIn('Approved but blocked', html)
        self.assertNotIn('Approved but blocked', feed)

    def test_published_essay_layout_and_rss(self):
        self.write_essay(PUBLISHED)
        html, feed, rows, essays = reader.build(self.tmp, include_drafts=False)
        self.assertIn('1', essays)
        self.assertIn('has-companion', html)
        self.assertIn('companion-teaser-line', html)
        self.assertIn('Pale alum looks dull beside dyed silk', html)
        self.assertIn('id="behind-1"', html)
        self.assertIn('<details class="companion-panel">', html)
        self.assertIn('Further reading', html)
        self.assertIn('href="https://www.britannica.com/science/alum"', html)
        channel = reader.validate_feed(feed).find('channel')
        items = channel.findall('item')
        self.assertEqual(len(items), 1)
        encoded = items[0].find('{http://purl.org/rss/1.0/modules/content/}encoded').text
        self.assertTrue(encoded.strip().startswith('<p><img '))
        self.assertIn('Fixture alum essay', encoded)
        self.assertIn('Further reading', encoded)
        self.assertIn('Sources', encoded)
        enclosure = items[0].find('enclosure').get('url')
        self.assertIn('assets/page-01.webp', enclosure)

    def test_featured_image_convention(self):
        self.write_essay(PUBLISHED)
        featured = self.tmp / 'assets' / 'featured'
        featured.mkdir()
        shutil.copy(PAGE, featured / '1.webp')
        html, feed, rows, essays = reader.build(self.tmp, include_drafts=False)
        enclosure = reader.validate_feed(feed).find('channel').find('item').find('enclosure').get('url')
        self.assertIn('assets/featured/1.webp', enclosure)
        encoded = reader.validate_feed(feed).find('channel').find('item').find(
            '{http://purl.org/rss/1.0/modules/content/}encoded'
        ).text
        self.assertIn('assets/page-01.webp', encoded)

    def test_include_drafts_preview_only(self):
        self.write_essay(DRAFT)
        preview = self.tmp / 'preview'
        rows, essays = reader.write_preview(self.tmp, preview, include_drafts=True)
        preview_html = (preview / 'index.html').read_text(encoding='utf-8')
        live_html = (self.tmp / 'index.html').read_text(encoding='utf-8')
        self.assertIn('Secret draft essay', preview_html)
        self.assertIn('companion-teaser-line', preview_html)
        self.assertIn('This draft teaser must never appear', preview_html)
        self.assertEqual(live_html, INDEX)
        self.assertFalse((self.tmp / 'feed.xml').exists())

    def test_teaser_fallback_uses_opening_line(self):
        essay = PUBLISHED.replace(
            'teaser: Pale alum looks dull beside dyed silk, yet dyers needed it to bind color to cloth, and this one-line teaser is deliberately long enough to truncate on a phone.\n',
            '',
        )
        self.write_essay(essay)
        html, feed, rows, essays = reader.build(self.tmp, include_drafts=False)
        self.assertIn('Alum was a mordant.', html)
        self.assertEqual(reader.teaser_line(essays['1']), 'Alum was a mordant. See Britannica.')

    def test_markdown_headings_and_lists(self):
        html = reader.markdown_to_html(PUBLISHED.split('---\n', 2)[-1], skip_title='Fixture alum essay')
        self.assertIn('<h2>Further reading</h2>', html)
        self.assertIn('<ul>', html)
        self.assertNotIn('<h1>Fixture alum essay</h1>', html)


if __name__ == '__main__':
    unittest.main()
