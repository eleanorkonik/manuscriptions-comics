# Lighthouse Rose — lettering consistency audit

Pinned live edition: [cc1e034](https://github.com/eleanorkonik/manuscriptions-comics/tree/cc1e0344428185a8acc7229721cd193d34918aa6/lighthouse-roses), 52 interior WebPs, separate title cover. Author request: match font across the approved book. No changes to art or dialogue in this audit.

## Named standard

**Patrick Hand SC Regular (400), PostScript name PatrickHandSC-Regular, file `PatrickHandSC-Regular.ttf`.** [Official Google Fonts distribution](https://github.com/google/fonts/tree/main/ofl/patrickhandsc). Confirmed family/style in the TTF's name table. This is the exact font previously used by Dot on the approved reader 5 caption and reader 17 reply ([#22](https://github.com/eleanorkonik/manuscriptions-comics/issues/22), [#25](https://github.com/eleanorkonik/manuscriptions-comics/issues/25)); the two prior raster crops were retrieved and compared to the same content in the current edition. The current copies preserve the appearance of those fixes, albeit resampled. The original generated page 1's narrow, tall hand is the visual reference, but its raster pixels cannot identify an exact typeface; no assertion that all generated text was rendered by that font. Use the actual TTF for lettering-only fixes, no generic sans or simulated generated text. Use the same family in captions and speech, black natural-looking ink, optical tracking and size fitting the reference, legible at phone width. A modest size shift is fine for long/short speech or emphasis, not a switch to gray or mechanically spaced lettering.

Compare [reader 1](https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/?rev=cc1e0344#page-1), [reader 17](https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/?rev=cc1e0344#page-17), [reader 30](https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/?rev=cc1e0344#page-30), [reader 43](https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/?rev=cc1e0344#page-43), and [reader 49](https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/?rev=cc1e0344#page-49). No need to change an already matching hand solely to make its pixels exactly match a mathematical font specimen.

## Method and decision

- Verified SHA-256 of all 52 live asset files in pinned repository against the approved proof page map.
- Screened every page in reading order on thirteen equal-scale four-up comparison sheets; 33 selected lettering crops inspected at or near original pixel size, plus the two historical deterministic lettering examples and the verified font sample. This is a visual comparison, not font metadata extraction from an AI-rendered WebP. The whole image on some sheets is softened; a softer stroke can be a raster effect, not evidence of a different font family.
- **9 pages clearly warrant relettering; 6 secondary optical-polish candidates.** The rest match visually well enough or contain no standard narration/dialogue. Do not change the title design, drawn handwritten letters/ledger/book inscriptions, or expressive slanted SFX merely because their type differs.
- Priority repair issues: [#55](https://github.com/eleanorkonik/manuscriptions-comics/issues/55) (29, 32–33), [#56](https://github.com/eleanorkonik/manuscriptions-comics/issues/56) (40–41), [#54](https://github.com/eleanorkonik/manuscriptions-comics/issues/54) (44–47), [#57](https://github.com/eleanorkonik/manuscriptions-comics/issues/57) (secondary). Use exact Patrick Hand SC Regular throughout. Bounded lettering-only draft with black strokes, original art/bubble borders/tails unchanged and verbatim current script. User approval is required before replacing the approved interiors. No image generation used or needed.

## Page-by-page finding

Reader number is the scroll position, not the script ID or filename. **Priority** is an observed visible inconsistency; **secondary** is a lesser size, tracking or softness concern requiring a side-by-side visual improvement check. **OK** means no actionable mismatch seen, not a forensic font identity claim.

| Reader | Script | Result | Observed lettering |
|---:|---|---|---|
|1|1|OK|Baseline: tall narrow handwritten capitals, black, white rectangular boxes.|
|2|2|OK|Narrow regular black speech; the long balloon is a little smaller.|
|3|3|OK|Dense lines but same upright narrow hand; opening time caption compatible.|
|4|4.1–3|OK|Black regular caps; differing ledger/contract writing is diegetic.|
|5|4.4–5|OK|Caption visually matches prior approved Patrick Hand SC deterministic correction; the speech remains taller/narrower like the baseline. Do not replace caption.|
|6|5|OK|Long final legal balloon slightly smaller and thinner for fit. CREAK and PAPA emphasis intentional.|
|7|6|OK|Regular black handwritten caps throughout, time box compatible.|
|8|7|OK|Slightly darker strokes, still the established narrow hand; consistent across firm/offer speech.|
|9|8|OK|Sole dialogue black narrow caps; bottle label and letter intentionally different hand.|
|10|9|N/A|Silent.|
|11|10|N/A|Only slanted knocking SFX, appropriate.|
|12|11|OK|Narrow caps and consistent stroke.|
|13|12|OK|Normal narrow caps; “FROM YOU?” has slanted emphasis, not a wholesale font change.|
|14|12A|OK|Black narrow speech in all three balloons.|
|15|13|OK|Narrow, regular dialogue even in small boxes.|
|16|14|OK|Black, narrow and well-spaced throughout.|
|17|14A|OK|“SO YOU DO HAVE ONE” retains visual appearance of prior approved Patrick Hand SC relettering; paired “STAY OUT OF MY LIBRARY” matches.|
|18|15|N/A|Books and handwritten vocabulary notes only; deliberately distinct diegetic types.|
|19|16.1–2|OK|Black, narrow compact lettering in the two long dispatch balloons.|
|20|16.3–5|OK|Black regular dialogue; warning matches adjacent sheet.|
|21|17|OK|Speech matches standard; titles and reading list diegetic.|
|22|17A|Secondary|Wider tracking and somewhat softened edges, notably “THE PILOTAGE AND QUAY ACCOUNTS…”; compare other speech and time caption.|
|23|17B|Secondary|All four speech balloons have unusually spaced letters, particularly “SET THE DREDGING ESTIMATE…”. Ink remains dark; don't change drawn estimate/dispatch.|
|24|18.1–4|OK|Small dense opening anecdote but same compact handwritten caps, not a distinct font family.|
|25|18.5|OK|Large narrow black lettering for Boots’s single full-page balloon; scale appropriate to splash panel/prophecy.|
|26|19.1–2|OK|Black compact hand; rounder but sufficiently consistent.|
|27|19.3–5|OK|Clear black narrow lettering, including time caption and tiny YES.|
|28|19A|OK|Both dialogue balloons use consistent regular hand.|
|29|21|Priority|Last panel (21.5): “ELLIE. STEP BACK FROM THE BASIN.” noticeably thin gray instead of black; compare next page.|
|30|22.1–3|OK|Strong crisp narrow black lettering in all three balloons; good later reference.|
|31|22.4–6|OK|Dense narrow caption hand; speech consistent.|
|32|23|Priority|All eight speech balloons look rounder/heavier and softened, conspicuous in the first four (“YOU STEERED…”, “YES.”, “BECAUSE…”, “I THOUGHT SO…”), notes offer and Vedast’s line. Whole sheet slightly soft.|
|33|24|Priority|All five spoken lines, including “PAPA!”, “CLARA SHOWED ME…”, “GET THE DOOR, ELLIE”, Vedast’s offer and Ellie’s reply are thin gray/soft compared with 32/34. Retain delivery/emphasis.|
|34|25|Secondary|First speech (“I GOT YOUR LETTER…”) has unusually loose tracking, vertical strokes; leave Tommaso’s cursive letter alone.|
|35|26|OK|Black narrow speech, yellow SNAP is expressive SFX.|
|36|27|OK|Black regular speech/captions; condensed for fit.|
|37|28|Secondary|The explanation in last panel is small and slightly soft, compared with crisp adjacent pages; legible. KRRRUMBLE deliberately different.|
|38|29|OK|Black regular hand; compact for the legal speech, time box matches.|
|39|30|OK|Clear narrow dialogue, actual script preserved.|
|40|31|Priority|All eight speech balloons noticeably heavier, more mechanically uniform, shorter/wider-looking than 39/42, notably “THE CRACK GIVES US A WAY…”. Normalize the whole sheet’s dialogue.|
|41|32|Priority|All six balloons heavier/bolder and crowded, especially “ANSA'S A DAUGHTER OF THE AIR…” and the 300-year explanation. Adjacent 42 returns to lighter tall hand.|
|42|33|Secondary|More spaced/less dark lettering (especially first and final speech); compare for optical correction, not a family identification.|
|43|34|OK|Black, tall regular dialogue in both balloons; useful pre-climax reference.|
|44|35|Priority|All three speech balloons gray, thin, spaced, especially “REMEMBER THE GREEN…” and “NOW, ELLIE!”; KRA-KOOM display effect intentional.|
|45|36|Priority|Only speech “GOT IT! SEND IT THROUGH!” follows the pale thin hand.|
|46|37|Priority|Two speech balloons “PAPA?” and “ELLIE! LOOK AT ME. I'M STILL HERE.” gray, thin, widely spaced; keep HSSSSS SFX.|
|47|38|Priority|Both opening balloons pale/gray and mechanically spaced (“IT'S ONLY THE MARK HE LEFT.” / “LET GO, ADEN! I HAVE YOU!”); keep FWHOOOOSH lettering.|
|48|39|N/A|Silent.|
|49|40|OK|Returns to tall, crisp black dialogue in both balloons.|
|50|41|Secondary|Crowded dialogue, slightly soft and less narrow in long legal motion and captions, no clear separate exact family. Preserve BANG and clerk signature.|
|51|42|OK|Same tall black captions; green/gold boxes intentional speaker distinction, notes and roadmap diegetic.|
|52|43|OK|Black narrow, legible time boxes, speech and ending caption.|
|Cover|—|Separate|Decorative engraved serif title/capital author line is intentional; hand anatomy tracked in #52, no font edit requested.|

## Handoff

Use script sheet IDs and asset mapping, not auto-renumbered filenames. Reletter in a non-destructive layer or new draft file. At native size verify exact script, letters and apostrophes, no overflow, crisp strokes, single tails, and readable phone-sized downsample. Show before/after snippets for approval. Re-run `reader.py` and update image hashes only when approved; title cover and already approved art remain unchanged.
