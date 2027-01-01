# Lighthouse Rose

*Roses of Corvana · Book I* · [Forest Rose](../forest-rose/outline.md)

[Read on GitHub Pages](https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/) · [Claim work on issue 1](https://github.com/eleanorkonik/manuscriptions-comics/issues/1) · [Script](script.md) · [Continuity](continuity.md) · [Original audit](art-audit-87ccbd4.md)

## Approved reading edition

Eleanor approved the 52 interior sheets in [PR #51](https://github.com/eleanorkonik/manuscriptions-comics/pull/51). The [merged reading proof](pages-drafts/reading-proof/README.md), [page map](pages-drafts/reading-proof/page-map.tsv) and [review notes](pages-drafts/reading-proof/Review.md) are preserved. That proof is historical. The current reader has 82 interior sheets. Use [reading-order.tsv](reading-order.tsv) to match reader numbers to script IDs. The proof PDF includes the draft illustrated cover, whose hand anatomy still needs correction in [issue #52](https://github.com/eleanorkonik/manuscriptions-comics/issues/52). Do not present the cover as final until that issue is verified.

## The script is the prompt

[script.md](script.md) is the only canonical illustrator script, for humans and image models. Use the current main revision and attach the approved cast/style references (use the [watercolor brief](https://github.com/eleanorkonik/manuscriptions-comics/issues/102) and the accepted [pilot](https://github.com/eleanorkonik/manuscriptions-comics/issues/106) once available; asset 01 records the previous edition). Copy the complete `## PAGE` section for an ordinary page, or one `### SHEET` section for a split page. Each copy unit contains its own format, lettering, continuity and panel instructions; do not assemble another prompt or add unapproved text. The continuity guide is a supporting check, not a second script. Any change to a page's dialogue or staging belongs in script.md first.

## Behind the story

[Companion essay plan](companion-plan.md) tracks page-linked historical, scientific and personal background articles separately from the illustrator script. Drafts are 500–1,500 words, keyed by stable script sheet ID. [Issue #30](https://github.com/eleanorkonik/manuscriptions-comics/issues/30) covers the reader integration; initial article tasks are #31–35. Do not publish a personal anecdote or unreviewed draft. Approved essays appear as a desktop 2:1 text column, a mobile collapsed teaser bar, and an RSS item with the comic page above the essay.

## Which page?

Use the **script heading** in claims and draft names. The numbered script runs 1–43, with 12A, 14A, 17A, 17B and 19A inserted; script 20 is retired (do not reuse or renumber that ID). Some scenes need two sheets, including the new 16.1–2 and 16.3–5 split. Reader position, script heading and asset filename can all differ.

[reading-order.tsv](reading-order.tsv) has one row per published image. The first column is the script page or panel range. The second is the filename under assets. A plus marks a legacy composite awaiting replacement. Reader numbers come from row position. Never rename subsequent files to make room for an insert.

## For contributors

The lighthouse is **two days on foot from Ellie's home in Corvana**. Check every window and background before accepting art. No tower, beacon or lighthouse silhouette is visible from the house or along the first day's walk. The green cord can disappear around a corner. A chart may show the destination. Ellie camps overnight and first sees the tower on the second morning (script 10, panel 1).

1. Check current claims and pull requests. Comment on issue 1 with the script page, commit and expected handoff. Release the claim when done.
2. Read the adjacent pages. Use the canonical page/sheet from script.md on main, never a timestamped export or a separate prompt collection. Preserve exact dialogue and readable inscriptions; flag conflicts before drawing.
3. Draw the complete portrait page or designated sheet, using the provided visual references and its self-contained art direction. Preserve the published story beats and framing where consistent with the script. Draw the entire sheet in transparent watercolor with fine broken ink lines. Plan balloons at a consistent size in Patrick Hand SC Regular (400) before painting. No patches or pasted lettering. For the #102 batch, hold final rendering of subsequent sheets until the coordinator links the accepted pilot.
4. Check at full resolution. Read balloons in visual order, then trace each single tail back to the speaking head. Leave space between speakers. Show the action before the box that comments on it. Check ages, expressions, wardrobe, finger counts, right-hand scars, props, sightlines and the green cord against the sheet before and after.
5. Submit a draft under pages-drafts with a unique name such as `page-14A.webp`. Include the script revision, try count, audit results and any exceptions. Contributors leave the live assets and reader to the coordinator.

## For the publishing coordinator

Copy only inspected pages to assets. Edit reading-order.tsv in reading order, then run from this directory with Python 3.

```sh
python3 reader.py --write
python3 reader.py
python3 reader.py --include-drafts --preview-dir /tmp/lighthouse-preview
```

The script writes static HTML and `feed.xml`. It builds the jump links and page sections together, reads dimensions, detects duplicate and missing files, and changes the image URL when its bytes change. Companion essays in `background/<sheet-id>.md` are included only when `status` is `approved` or `published`. `--include-drafts` writes a local preview and must not be used to update the live `index.html` or RSS feed. The zoom viewer uses the same image list. No runtime build or Python on the web server is needed.

Review the diff. Commit the assets, order and index together. Check the Pages deployment and open the public reader. Verify actual image loads, previous/next, last-page zoom, close and return position. Update issue 1 with the live range, commit and any remaining issues. A successful build alone does not verify a page.
