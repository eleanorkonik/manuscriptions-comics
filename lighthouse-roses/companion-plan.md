# The Lighthouse Rose · Behind the story

**Editorial plan, not finished essays.** Every published comic sheet should eventually have a companion note, which can be read independently without spoiling later pages. Author suggestions are marked confirmed; other topics are provisional. No article copy or art is approved by this plan.

Write each essay as flowing standalone prose of about 600 words, in the manner of a Substack Note. Do not use `##` headers, a bulleted Sources list, or a comic/plot recap. The strip plus the note should work as a ready-to-post social unit. Keep a short linked bibliography in the Markdown if useful for review; the published note itself stays continuous prose.

## Reader experience

Keep the comic the star. The same approved essay appears on three surfaces, generated from `background/<sheet-id>.md`. Do not print essay text in the art or illustrator script.

**RSS.** Each feed item is laid out for RSS readers: the full comic page image at the top, then the companion essay HTML underneath. Do not repeat the essay title as an `<h1>` in the item body; the item `<title>` already carries it. Each item has a `<pubDate>` in RFC 2822 form. The item thumbnail / featured image is a single panel when one exists (`featured_image` in the essay front matter, or `assets/featured/<sheet-id>.webp`). If no panel crop is available, the full page image is the fallback. The feed lists only pages whose companion is approved or published.

**Mobile.** Show just the comic by default. Directly under the page, a collapsed disclosure bar holds a one-line teaser, truncated with an ellipsis. The teaser comes from the essay’s `teaser` front matter, or from the title / opening line if `teaser` is missing. Tapping the bar expands the full companion essay; tapping again collapses it. Zoom, reading position, next/previous, and last-page return stay intact.

**Desktop.** When the current sheet has an approved companion, use a 2:1 split: comic on the left (~2 parts width), companion essay text on the right (~1 part width). The essay column uses readable type and can scroll without breaking comic zoom or page navigation. Pages without an approved essay keep the ordinary single-column comic layout, with no empty sidebar.

Use stable script sheet IDs (including letter-suffixed inserts and split ranges) rather than mutable reader ordinal or filename as the article key. Reading-order.tsv is the source of reader position. For example, sheet `4.1-3` is different from `4.4-5`. If no essay is approved, omit the companion chrome rather than displaying filler. Separate essay Markdown from script.md so it can be edited without changing art instructions. Each essay should have a title, one-sentence/short teaser, word count, author/reviewer, related sheet ID, status (idea / research / draft / reviewed / approved / published), optional `featured_image`, and optional `published_at` or `date` for the RSS `<pubDate>`.

Only `status: approved` or `status: published` essays appear in the committed reader and RSS feed. Never publish `status: draft`, or any file whose audience says Eleanor review only / do not publish. Preview drafts locally with `python3 reader.py --include-drafts --preview-dir /tmp/lighthouse-preview`; that flag must not write `index.html` or `feed.xml`.

Links to essays should be independently shareable (`#behind-<sheet-id>`). Preserve next/previous, zoom, scroll position and keyboard/touch accessibility.

## Featured image convention

RSS readers pick a thumbnail from `<media:thumbnail>`, `<media:content>`, and `<enclosure>`. Prefer a single-panel crop:

1. `featured_image` in the essay front matter, as a path under `assets/` (for example `featured/2.webp`).
2. Otherwise `assets/featured/<sheet-id>.webp` when that file exists.
3. Otherwise the full comic page image for that sheet.

Eleanor’s rule for `assets/featured/<sheet-id>.webp`: pick a silent, wordless panel or a clean bubble-free crop so dialogue balloons are never clipped in RSS thumbnails. Do not invent panel crops in the reader. Add a featured file only after the crop is chosen and checked.

## RSS publication date

Optional front matter `published_at` or `date` sets the item `<pubDate>`. Accept an ISO date such as `2026-12-27` or a full ISO-8601 timestamp. If neither field is set, the reader falls back to the essay file’s git commit date, then to the file modification time, and still writes a valid RFC 2822 `<pubDate>`.

## Initial queue

| Reader now | Stable script sheet | Topic / working title | Status | Research/draft brief |
| --- | --- | --- | --- | --- |
| 1 | 1 | What did a merchant's household look like? | Provisional | Books, music/dance, horsemanship, domestic education in an affluent maritime household; actual historical examples, avoid treating every city alike. |
| 2 | 2 | The white mineral that made silk fortunes | Eleanor-confirmed | Real alum: mineral and processing, mordants and dyers, extraction and trade, sources such as Tolfa and Mediterranean networks; distinguish fictional Corvara’s route from documented trade. |
| 3 | 3 | Dismasted at sea | Eleanor-confirmed | Author's personal family rescue story, details to be supplied/approved by author before publication. Research sail-rig failure and rescue context only as useful to the narrative; do not invent dates, conditions, dialogue or vessel identity. |
| 4 | 4.1-3 | When a bill comes due on a feast day | Eleanor-confirmed | Historic liturgical and civil reckoning, feast-day deadlines, lunar/solar cycles and intercalation. Explain why Corvara’s temple-declared Longest Night is fictional but inspired by real calendar reconciliation. |
| 5 | 4.4-5 | Marriage and merchant fortunes | Provisional | Marriage alliances, dowries and their commercial uses; no reduction of people to transactions. Historical regional differences. |
| 6 | 5 | Shipwreck, salvage and marine insurance | Provisional | Explain hull versus cargo, proof of loss, salvage value and lighterage; historical marine-insurance records from Genoa and other maritime cities. |
| 7 | 6 | Can sleeping on wet planks give you a cold? | Eleanor-confirmed | Distinguish cold exposure, hypothermia, respiratory infection and the historical language of “chills”; reliable medical/scientific sources. Explain what cold and wetness can do and what they cannot directly cause. No plot spoilers. |
| 8 | 7 | Who ran the business while the merchant was at sea? | Provisional (strong recommendation) | Proxies, procuration, partners’ authority, death/estate arrangements, real versus fictional guild rules. Sources: [merchant agents](https://www.cambridge.org/core/journals/urban-history/article/merchants-agents-and-the-process-of-bottomup-harmonization-between-european-towns-fourteenth-to-sixteenth-centuries/0F8F7701FA80AD3083F65C0AD92E5D53), [Florentine guild offices](https://sepoltuario.iath.virginia.edu/individuals/539), [Venetian merchant estate administration](https://www.tandfonline.com/doi/full/10.1080/14780038.2022.2089077). The actual Corvara bond requirement is fictional. |
| 9 | 8 | Reading a coastal chart before setting out | Provisional | Historical portolans, coastlines and landmarks vs modern navigation, walking routes and maps; use a dated public-domain exemplar with provenance. |

## Workflow

1. Extend the queue in bounded batches as the script/art advances. Every published sheet, including inserts, gets its own stable topic; avoid duplicate subjects and save later reveals for later pages.
2. Draft in Markdown as flowing ~600-word standalone prose, with sources and claims verified (primary records and scholarship for history; medical authority and research for physiology). No `##` headers, no bulleted Sources list, and no comic/plot recap. Use illustrations only with clear rights. Review for actual history vs fictional worldbuilding, spoilers, exact personal facts, and the author's style. No filler or invented personal anecdotes.
3. Get author approval before publication of personal or drafted reflective material. Keep private source notes outside the public repository.
4. Add only approved articles to the reader; test a phone and desktop, direct links, expanded/collapsed state, the mobile teaser bar, navigation, zoom and scroll return. Verify deployed HTML, the RSS item, and the actual article.
