# The Lighthouse Rose · Behind the story

**Editorial plan, not finished essays.** Every published comic sheet should eventually have a 500–1,500-word companion, which can be read independently without spoiling later pages. Author suggestions are marked confirmed; other topics are provisional. No article copy or art is approved by this plan.

## Reader experience

Keep the comic the star. On desktop, place a small “Behind the story” card alongside each sheet with a title, ~35–70-word teaser, reading time and an accessible “Read more” link. On narrow screens, put the card immediately under the page; default to collapsed. Open the full essay in a separate anchored article view or expandable section, not a permanent 1,500-word sidebar. Preserve next/previous, zoom, scroll position and keyboard/touch accessibility. Links to essays should be independently shareable. Do not print essay text in the art or illustrator script.

Use stable script sheet IDs (including letter-suffixed inserts and split ranges) rather than mutable reader ordinal or filename as the article key. Reading-order.tsv is the source of reader position. For example, sheet `4.1-3` is different from `4.4-5`. If no essay is approved, omit the card rather than displaying filler. Separate essay Markdown from script.md so it can be edited without changing art instructions. Each essay should have a title, one-sentence/short teaser, word count, author/reviewer, related sheet ID, status (idea / research / draft / reviewed / approved / published), and a short linked bibliography. Proposed technical convention: `background/<sheet-id>.md` with metadata, generated into the static reader; implement only after first sample essay and accessibility check.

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
2. Draft in Markdown, with sources and claims verified (primary records and scholarship for history; medical authority and research for physiology). Use illustrations only with clear rights. Review for actual history vs fictional worldbuilding, spoilers, exact personal facts, and the author's style. No filler or invented personal anecdotes.
3. Get author approval before publication of personal or drafted reflective material. Keep private source notes outside the public repository.
4. Add only approved articles to the reader; test a phone and desktop, direct links, expanded/collapsed state, navigation, zoom and scroll return. Verify deployed HTML and the actual article.
