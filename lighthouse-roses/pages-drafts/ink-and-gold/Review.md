# Reviewing The Lighthouse Rose in ink and gold

[Begin](README.md) · [The basin](README.md#page-29) · [Continue on page 30](Continuation.md) · [Complete PDF](the-lighthouse-rose-ink-and-gold.pdf?raw=1) · [Try the style switch](Preview.zip?raw=1)

**Eleanor Konik** wrote the story, script and ending. This is a new illustrated draft of all 52 sheets, following the [script at 7e817a9](https://github.com/eleanorkonik/manuscriptions-comics/blob/7e817a901b131343d1162e8e29441605056163ac/lighthouse-roses/script.md) and the [current reading order](../../reading-order.tsv). The script is unchanged. All 227 panels are present. The cover comes before page 1.

## Comparing the drawings

Unzip the small preview and open the HTML file in your browser. Choose **Ink & gold** or **Color** on any page. The control is also available in the enlarged view. The preview loads the pictures from a fixed GitHub revision as you read, so it needs an internet connection. The PDF includes the ink cover and all 52 ink illustrations with bookmarks and searchable text.

| Where to look | In the drawing |
| --- | --- |
| [Pages 9–11](README.md#page-9) | The note, keys and coastal chart lead into a silent day on the road. The tower first comes into view the next morning. |
| [Pages 18–23](README.md#page-18) | Small lettering on the spines, the definitions and Aden’s reading list. The two customs figures and the estimate lead to supper. |
| [Pages 28–30](README.md#page-28) | Watch the single line at the wall divide. There are three cut roses in water. Ellie draws her own conclusion. |
| [Page 37](Continuation.md#page-37) and [pages 46–47](Continuation.md#page-46) | The forked mark left over the water returns at the third graft. Check how clearly the choice reads at normal size. |
| [Pages 48–52](Continuation.md#page-48) | The threshold, settlement and repaired gate. Watch the rattle in the final two panels. |

The new art uses OpenAI image generation with the project’s [original ink-and-gold drawings](https://github.com/eleanorkonik/manuscriptions-comics/tree/cadfa1a5b9459d1b853c27d2e22201c7a1afae53/lighthouse-roses/assets) and the [color proof](../reading-proof/README.md) as references. Compare the [opening harbor](https://github.com/eleanorkonik/manuscriptions-comics/blob/cadfa1a5b9459d1b853c27d2e22201c7a1afae53/lighthouse-roses/assets/page-01.webp) with [the new page 1](README.md#page-1). The newer drawings use closer hatching in the shadows. Black line, graphite and gold carry the figures. Small areas of green, blue and rose color carry story information. Lettering is part of the drawings, so its size and weight vary. The two styles share the same script and reader positions. Framing, gestures, folds and prop placement vary between them.

Both [the ink cover](cover.webp) and [the companion color cover](cover-color.webp) are proposals for [issue #52](https://github.com/eleanorkonik/manuscriptions-comics/issues/52). Ellie holds the lantern by the bail in one hand. The other hand is out of sight. The original proof, including its cover, remains intact. The site proposal keeps both new covers out of the published page sequence.

## Words and continuity

The transcript follows the color proof’s one copy edit in [19A.2](README.md#page-28). Aden’s line ends with “the Leviathan’s death curse.” The canonical script uses a lowercase “l” and omits the full stop. Speech in the drawings is set in capitals. The definitions on 15, the reading list on 17 and the dredging estimate totaling 530 on 17B are illustrative choices. Both customs figures of 100 are in the script. Descriptions in italics convey the action. The small inscriptions have their own text under the pictures.

The page numbers in this reader follow the approved edition. Split sheets stay together, the lettered inserts retain their IDs, and retired script 20 stays out. [The page map](page-map.tsv) gives the script ID, draft name, corresponding site filename, number of image attempts and SHA-256 for each ink sheet. Draft and site filenames can differ. For example, script 5 is on reader page 6. The [order file](proposed-order.tsv) matches the project’s reading order byte for byte.

## Drawing variations

The line of the cliffs, the angles of the gate and the shape of the pruning blade shift a little between views. The hall beyond the front door is deeper than it looks from the hearth. The map on the counting-house desk shows the road continuing along the coast past the beacon. On the close view before Ellie leaves, the marked route ends at the lighthouse. On page 23 the estimate is already beside the dispatch when Aden gives the order.

At the basin on page 37 the break leaves a black fork beneath the snapped cord. For the choice on pages 46–47 I placed the same mark on a root between white and yellow. The gold thread bends toward it, then follows the third graft down. The script leaves the exact position of the scar open.

## Audits

Neon reviewed the complete sequence, the dialogue and inscriptions, and the reader code. Corrections included the night departure, the door and boot marks, the titles on the primers, the three strands, Aden’s stone plates, the third graft and the release at the boundary. Neon also checked the revised covers and the website integration.

Opus then reviewed all 52 pages, the covers and both readers. I revised 29 sheets and had Opus check each one again. Changes include the second partner’s face, the green cord on the path, the dark sea outside the library, Tommaso’s last look at Aden, the order of the promise on page 40 and the scar at the third graft. The browser fixes keep the selection through page jumps, restore the reading position after zoom and check the color version before offering a paired page.

For [issue #14](https://github.com/eleanorkonik/manuscriptions-comics/issues/14), I tested the [published reader](https://eleanorkonik.github.io/manuscriptions-comics/lighthouse-roses/?rev=cc1e0344#page-28) and both styles on this branch in headless Chromium 145.0.7632.6, using a 390 × 844 touch viewport at 2× pixel density. After the jump settled I opened page 28, tapped back to 27, forward to 28 and closed zoom. Each time the top of the page image returned to the same screen position and the image regained focus. This was browser emulation. I ran the project’s [mobile zoom test](../../tests/check_mobile_zoom.py) unchanged with both style settings, including the jump to page 52 and the disabled Next button. I also verified switching in the enlarged and normal views and returning from the last page in Firefox 162 at 500 and 1,280 pixels wide.

## Website and offline copies

The last commit proposes the change to the [existing reader](../../index.html) separately for the [coordinator](../../README.md). The two small [script](site-switch.js) and [stylesheet](site-switch.css) files add a style menu to its page strip and zoom bar. A first visit defaults to color. The page images are paired by script ID. Navigation, zoom and page numbering stay in place. With JavaScript off the site still shows all 52 color pages.

This proof follows the approved 52-page story. The proposed [courtship revision](https://github.com/eleanorkonik/manuscriptions-comics/pull/67) has its own [review and reuse plan](https://github.com/eleanorkonik/manuscriptions-comics/issues/64). The website checks the color image version as well as the script ID. Adding, removing, duplicating or redrawing a sheet leaves the site in color until the pairs are checked again. This also applies to lettering changes. The separate proof always keeps the original pairings.

The [standalone review reader](index.html) in this folder starts in ink and includes both draft covers, a text view and its own zoom controls. Open the file locally from a checkout. Both readers remember a selection when storage is available. An explicit link such as `?style=ink#page-29` or `?style=color#page-29` takes precedence.

Run the following from this directory in a checkout. The first command checks both maps, illustrations and links. The second checks the optional website change, including the versions of the two linked files. The final two create a new offline HTML file or a new portable folder. Choose output paths that do not exist yet. These commands use only the Python 3 standard library.

```sh
python3 reader.py
python3 reader.py --check-site ../..
python3 reader.py --single "/path/to/The Lighthouse Rose.html"
python3 reader.py --export "/path/to/The Lighthouse Rose"
```

I also checked that all three changes to the main HTML apply cleanly to [the essay reader proposal at 27c0545](https://github.com/eleanorkonik/manuscriptions-comics/blob/27c054572eac7aa30621a050b873d98e0c33ed04/lighthouse-roses/index.html). Its 52 script IDs and image URLs matched. That was a comparison of files. The browser tests used main at 8ba323c.

The main reader still builds with the project’s existing generator. The standalone checker verifies the site switch against the same page pairs as the proof. The original color files, script, generator and reading order remain unchanged.

## Sheet checks

I made 139 ink-and-gold images, counting discarded takes and corrections, plus one new color cover. Each row links to the picture and its script heading. For a split sheet the panel range appears in the link label.

| Reader | Script | Attempts | Notes |
| --- | --- | ---: | --- |
| [Cover](cover.webp) | — | 2 | Checked title and author, one visible arm and hand gripping the free-hanging lantern, the cliff and three roses in order. |
| [Color cover](cover-color.webp) | — | 1 | Checked the title and credit, grip on the wire handle, lantern base and cloak folds. |
| [1](README.md#page-1) | [Script 1](../../script.md#page-1) | 2 | Checked the harbor, well, dance and horse. The three sisters have distinct hair and dress. The four captions preserve ‘middlest’. |
| [2](README.md#page-2) | [Script 2](../../script.md#page-2) | 1 | The whistle shows in the pocket before he pats it. Checked the sisters’ requests, gloves, provisions, two masts and uncolored sails. |
| [3](README.md#page-3) | [Script 3](../../script.md#page-3) | 1 | Moretti holds his hat and swears the ship will sink. Checked quotation marks, Clara’s concern over the firm and Ellie’s conviction at the window. |
| [4](README.md#page-4) | [Script 4.1–3](../../script.md#page-4) | 1 | Ellie keeps the document under her hand. Checked the departure, both credit terms, St. Lotne, sixty-two days and the interruption. |
| [5](README.md#page-5) | [Script 4.4–5](../../script.md#page-4) | 1 | Both creditors leave as Vedast lifts his one hat. Ellie shuts the ledger, then meets his eyes. All four speeches and the final dry observation read in order. |
| [6](README.md#page-6) | [Script 5](../../script.md#page-5) | 3 | The chart shows the dotted coast road. The balding, moustached partner in grey sits beside the older man in spectacles. Checked the scratched hand, door, green cord and instructions. |
| [7](README.md#page-7) | [Script 6](../../script.md#page-6) | 5 | Three scratches on Tommaso’s hand. Two green flickers at Ellie’s touch. Checked the surveyor, salvage, rent, lightermen, both dowries and the full stop after ‘soup’. |
| [8](README.md#page-8) | [Script 7](../../script.md#page-7) | 3 | Grey lapels, straight hair and a moustache distinguish the second partner. Vedast has dark curls, gold piping and one tall hat. Checked authority, succession, the dare, and his silent exit. |
| [9](README.md#page-9) | [Script 8](../../script.md#page-8) | 3 | The courtyard is dark, with a green cord disappearing around the corner. Checked the fever label, one balloon, both keys and the handwritten note. The folded chart is the only paper she packs. |
| [10](README.md#page-10) | [Script 9](../../script.md#page-9) | 3 | Five silent panels. The green line continues past her fingers and over the boulder. Satchel held high at the ford and tucked under her head at camp. No lighthouse on the first day. |
| [11](README.md#page-11) | [Script 10](../../script.md#page-10) | 2 | Ellie first sees the tower on the second morning. Checked the crooked gate, winter roses, three knocks and green boot marks continuing through the gap beside the cord. |
| [12](README.md#page-12) | [Script 11](../../script.md#page-11) | 2 | The door opens inward. Olive stains and the separate green line lead inside. Checked the rough water, brooch, plates, silk and explanation of how he knows Ellie’s name. |
| [13](README.md#page-13) | [Script 12](../../script.md#page-12) | 3 | The green line crosses the paving under the crooked gate. Checked Ellie’s joined balloons, Papa’s explanation and both halves of the curiosity exchange. |
| [14](README.md#page-14) | [Script 12A](../../script.md#page-12a) | 3 | His plated fingers loosen before the apology. Checked the storm clouds, satchel in the inward-swinging door, stained prints, green cord and final question. |
| [15](README.md#page-15) | [Script 13](../../script.md#page-13) | 1 | Checked the path beside the hearth, seal turned down, two hands at the clasp, satchel by the door and one pair of slippers. Ansa’s outline shows in the folds of the plaid blanket. |
| [16](README.md#page-16) | [Script 14](../../script.md#page-14) | 2 | Checked ‘A tidy housekeeper doesn’t scare me.’ Ansa is faint beside the blanket, the teapot pours on its own, and the last line lands on Ellie. |
| [17](README.md#page-17) | [Script 14A](../../script.md#page-14a) | 3 | The silver teapot returns. Aden stops at the butter dish. Checked six lines of dialogue, the slippers and the small candle Ellie shields on the stair. |
| [18](README.md#page-18) | [Script 15](../../script.md#page-15) | 2 | Verified all four spine titles and five definitions. The candle burns down to the saucer. Aden looks in from the dark stair as Ellie sleeps. |
| [19](README.md#page-19) | [Script 16.1–2](../../script.md#page-16) | 1 | Broken hinge and dispatch at the boundary. Checked both plated hands with the letter, two denari, Bellini and the instructions about the pumps. |
| [20](README.md#page-20) | [Script 16.3–5](../../script.md#page-16) | 2 | The offer and warning come from the road, the reply from the window. Checked the crooked hinge, pale roses, Ansa with the flatbread and Ellie looking at the arm across the table. |
| [21](README.md#page-21) | [Script 17](../../script.md#page-17) | 3 | Both titles and Aden’s five entries, including Chapters I–III, match. Ellie holds the open primer with its title on the front board facing us. Checked his reply and the larger saucer. |
| [22](README.md#page-22) | [Script 17A](../../script.md#page-17a) | 2 | The receipts exchange has separate tails. Four days later the return bears an anchor, and each paper reads 100 in both views. Checked Aden’s answer, duty and the two elevens. |
| [23](README.md#page-23) | [Script 17B](../../script.md#page-17b) | 2 | Read back Labor 280, Barges 160 and Gearing 90. Total 530. All shallow 3s fall inside the shoal. The dispatch is separate from the estimate. Her hair is tied back at supper. |
| [24](README.md#page-24) | [Script 18.1–4](../../script.md#page-18) | 2 | The windows look onto dark, empty water. Checked the anchor seals, both speakers’ tails, the fishbone, drops and wine level in Ellie’s glass, and the question about the temple. |
| [25](README.md#page-25) | [Script 18.5](../../script.md#page-18) | 2 | Sea beyond the rooftops. Checked the child and the old torbie, ripple under the fingers, spirit hand rising from the white paw, and the warning from Boots. |
| [26](README.md#page-26) | [Script 19.1–2](../../script.md#page-19) | 3 | The unlit seascape returns us to supper after the memory of Boots. Checked the account of Aden’s parents, six children apiece and the exception of a grandchild. |
| [27](README.md#page-27) | [Script 19.3–5](../../script.md#page-19) | 2 | An unfolded copy of the letter bears the anchor at its foot. The admission follows Ellie’s reaction. Three sails stand beyond the shoals. Their hands meet after she makes the connection. |
| [28](README.md#page-28) | [Script 19A](../../script.md#page-19a) | 1 | Checked the joined and parted hands over the rail, the broken gate and the revised text including ‘on your own’ and the period after ‘curse’. No diary intervenes. |
| [29](README.md#page-29) | [Script 21](../../script.md#page-21) | 5 | One green line divides at the crack in the wall. Three cut stems, pink, white and yellow. Her finger makes a ripple beside the pink rose. Checked the frost, shadow and warning. |
| [30](Continuation.md#page-30) | [Script 22.1–3](../../script.md#page-22) | 1 | Ten days and three daughters. Each cut rose connects to the crack. Checked the speaker order, admission of guilt and Ellie’s accusation of a trap. |
| [31](Continuation.md#page-31) | [Script 22.4–6](../../script.md#page-22) | 4 | One mast has snapped and the other stands. The gate looks out on open water. Pink and white are cut, yellow still on its cane. Checked the three scratches and single green cord. |
| [32](Continuation.md#page-32) | [Script 23](../../script.md#page-23) | 5 | Aden offers his notes. Checked the three roses, Tommaso’s temples and scratches, the paper in his hand, and the cord from behind his wrist back toward the beacon. |
| [33](Continuation.md#page-33) | [Script 24](../../script.md#page-24) | 4 | Three scratches remain as Tommaso collapses. The cord leads from his ribs into the hall. Aden’s hands support shoulders and knees. The latch glimmers after Vedast releases Ellie’s sleeve. |
| [34](Continuation.md#page-34) | [Script 25](../../script.md#page-25) | 3 | Three scratches on the hand offering the letter, stone on the hand taking it. The torn corner and rain spots persist. Checked the speech, seven handwritten lines and three knots at the ribs. |
| [35](Continuation.md#page-35) | [Script 26](../../script.md#page-26) | 4 | Aden reaches for her wrist. The green cord stays in place when the gold strand snaps. Checked the three cuts on Tommaso’s hand, the fall and the full promise. |
| [36](Continuation.md#page-36) | [Script 27](../../script.md#page-27) | 3 | Tommaso looks at Aden in both speaking panels. Younger Tommaso, Ellie and Boots mark the flashback. Checked the quotation marks and the taut cord as his eyes close. |
| [37](Continuation.md#page-37) | [Script 28](../../script.md#page-28) | 5 | A cord from the wall snaps over three roses, leaving three coils and a dark fork in the basin. The left wrist clears and hardens again. Checked the plated jaw, ‘KRRRUMBLE!’ and Aden’s explanation. |
| [38](Continuation.md#page-38) | [Script 29](../../script.md#page-29) | 2 | Scales distinguish the guild notice from the anchor on the port orders. Checked both horses, shrouded cart, fourteen days, the trustee’s fee, rent and Ellie’s question about Ferri. |
| [39](Continuation.md#page-39) | [Script 30](../../script.md#page-30) | 1 | Ellie names her talent in a separate beat. The ridged hand catches a tear before the forehead kiss, and the clock still has fourteen days. |
| [40](Continuation.md#page-40) | [Script 31](../../script.md#page-31) | 3 | Aden explains the broken cup before Ellie asks for his promise. Checked both diagrams, the practice guard, three rose marks, Ansa’s hovering book and Aden’s objection. |
| [41](Continuation.md#page-41) | [Script 32](../../script.md#page-32) | 5 | Ellie looks toward her fingers and the empty chair as she counts. Checked Boots, Ansa’s history, ‘good children’ and the years served. Chalk links the circles in the final silent panel. |
| [42](Continuation.md#page-42) | [Script 33](../../script.md#page-33) | 3 | Her left wrist bears the ribbon. Their hands meet at the ordinary green briar through light. His left hand lies stiff on his knee. Checked linen and fresh cut, ten days elapsed and two days left. |
| [43](Continuation.md#page-43) | [Script 34](../../script.md#page-34) | 2 | Three bare briars wait across the wall. Aden’s right palm opens while the left stays against his chest. Ellie lifts all three stems with the linen, knife at her belt. |
| [44](Continuation.md#page-44) | [Script 35](../../script.md#page-35) | 5 | Pink, white and yellow in the bundle. The gold mesh falls from her hand and a finer line meets blue. Checked the three briars and the strike before stone and bark bind his boots. |
| [45](Continuation.md#page-45) | [Script 36](../../script.md#page-36) | 1 | Three separate cuttings are laid out in the rain. Pink goes first. The linen binding, stream down the cliff and single cracked ankle band follow in sequence. |
| [46](Continuation.md#page-46) | [Script 37](../../script.md#page-37) | 5 | The white graft is bound. The hiss has five S letters. The gold line curls toward the black fork on the roots and stops short. Checked ‘Papa?’, the bare third stock and the yellow in her hand. |
| [47](Continuation.md#page-47) | [Script 38](../../script.md#page-38) | 4 | The thick black fork stays closed as the gold thread turns down into the third graft. Checked the three bindings, the release and the surge into the sea. The roots are quiet in the last panel. |
| [48](Continuation.md#page-48) | [Script 39](../../script.md#page-39) | 3 | His jaw and left hand remain plated until the bands at his boots split. Checked five spread fingers on his scarred left hand, the test at the sill and the first stride through. |
| [49](Continuation.md#page-49) | [Script 40](../../script.md#page-40) | 2 | Her boots lift clear of the ground. Aden kisses her scratched knuckles. Checked the crooked gate, courier’s cap and coat, kitchen light, two saddled mounts and the courier’s horse. |
| [50](Continuation.md#page-50) | [Script 41](../../script.md#page-41) | 2 | The sisters watch Bellini raise the gavel. Aden lays down the bond and the clerk writes his name. Ellie still has bandages. Checked the spring dance, dockside cargo and promise. |
| [51](Continuation.md#page-51) | [Script 42](../../script.md#page-42) | 2 | Straight gate and three mature grafts. Double black and thin gold rules distinguish the two remembered voices. Checked the whistle, book with two marginal hands and road plan. |
| [52](Continuation.md#page-52) | [Script 43](../../script.md#page-43) | 2 | Checked marriage, birth, both parents’ words and the scars in the lamplight. The beam sweeps across open sea. The rattle rests on the blanket, then hovers alone before the last caption. |
