# Comic production

## Track every outstanding task in GitHub Issues

Every unfinished production task must have an open issue in this repository. This includes defects found during review, follow-up work, blockers, pending merges and deployment checks. A chat message, PR comment or board summary alone is insufficient.

- Before starting, check existing issues, claims and open PRs. Update an existing ticket when it covers the same work. Give each independently claimable task its own issue.
- Name the affected scene, script page or file. State the scope, owner or **unclaimed** status, and testable acceptance criteria. Link relevant references and dependencies.
- Before ending a work session, file any newly discovered tasks and update the active ticket with results, commit or PR links, verification, deployment status where applicable, and the next action. After two failed attempts at a blocker, record both attempts and leave the issue open for handoff.
- Close a ticket only after verifying its acceptance criteria. If publication is required, verify the live result first.

## Lighthouse Rose print work

Follow the [paired print guide](lighthouse-roses/print/README.md) and #102 for Book I. Each claim delivers color and outline fronts with identical third-grade nonfiction backs. This supersedes older watercolor briefs. Keep the web reader intact.

## Roses of Corvana

Use **Lighthouse Rose** for Book I and **Forest Rose** for Book II. Keep the existing Book I reader paths. See the Fixed continuity section of the [Forest Rose outline](forest-rose/outline.md) for shared travel and spirit rules.

## Forest Rose

Use [Book II instructions](forest-rose/AGENTS.md) and [board #104](https://github.com/eleanorkonik/manuscriptions-comics/issues/104). Book I page and deployment rules below apply to Lighthouse Rose. The shared QA checklist applies to both.

## Lighthouse Rose

**The script is the prompt.** Use [canonical script.md](lighthouse-roses/script.md) on main for all human and AI illustration work, including LXR contributors. Each page (or designated split-sheet section) is independently usable with the approved visual references. Copy the entire section, not an older export or separate prompts; edit the canonical script first when the story, lettering, staging or continuity changes. Never maintain a redundant prompt collection. Pin the script commit in claims and compare against current main before accepting output. Use supporting continuity/style references for validation, not alternate instructions. Do not invent missing character details or change dialogue to fit art; flag substantive conflicts in the relevant issue.


The lighthouse is **two days on foot from Ellie's home in Corvana**. Check every window and background before accepting art. No tower, beacon or lighthouse silhouette is visible from the house or along the first day's walk. The green cord can disappear around a corner. A chart may show the destination. Ellie camps overnight and first sees the tower on the second morning (script 10, panel 1).

Follow the [production guide](lighthouse-roses/README.md). Claim one script page at a time on the [production board](https://github.com/eleanorkonik/manuscriptions-comics/issues/1) and link its issue. Keep the board current when claiming, releasing or handing off work. Use script page IDs, since reader positions and asset numbers can differ.

## Comic Page QA Checklist

Visually inspect every newly generated or edited comic page before accepting or committing it:

- **Speaker attribution & balloon tails:** Confirm every speech-bubble tail points unambiguously to the correct speaking head (or indicated off-panel edge) and never to a listener.
- **Reading order:** Verify balloons and captions read cleanly left-to-right, top-to-bottom in scripted order without overlapping faces or borders.
- **No leaked script metadata:** Check that zero scene sluglines (`INT.`/`EXT.`), panel headers, stage directions, or unscripted extra words appear in the artwork.
- **Visual & cast continuity:** Verify character likenesses, clothing colors, ages, curse state (e.g., cursed stone/bark vs. post-curse scarred human Haden), background geography (no lighthouse visible from Corvana), and that all speaking characters remain visible in multi-person scenes.
- **Lettering font standard:** All deterministic relettering and caption overlays must use **PatrickHandSC-Regular.ttf** (see lighthouse-roses/lettering-audit-cc1e034.md), matched to page-01.webp / page-05.webp: 16-20px cap height, tall narrow uppercase proportions (about 0.84x horizontal condense), crisp deep-black ink, centered lines, generous box margins. Never mix AI-rendered and TTF caption fonts on the same page.
- **Caption-box convention:** Neutral narrator/time captions use warm-white rectangles (#FDFCF9 fill, 2px #1A1A1A border). Spoken character voiceover over flashbacks uses tailless rounded bubbles (#F6FAF5 fill, speaker-colored 2px border such as #1F4A3C sea-green for Haden), alongside page-s42.webp's speaker-tinted caption boxes (pale sea-green for Haden; pale warm gold for Ellie).
