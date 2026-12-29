# Book Archive (book-archive)

Category: Books | Type: landing | Source: https://motionsites.ai/design/book-archive

# Folio™ Archive: twelve 3D books you can scroll, shelve, pull out, turn over and open

Build a single-page, full-screen, interactive archive of twelve invented books for an invented imprint, **Folio™**. The page is pure black. In the middle of it floats a row of real 3D hardback books (WebGL, three.js), arranged as a diagonal fan that runs from large and close at the top left to small and far at the bottom right. The visitor scrolls, drags or uses the arrow keys to travel along the row; a giant title at the bottom left scrambles into the next book's name, and a hand-written white label, a line of mono details, a short description and a year ruler all follow the active book. A toggle turns the whole row into a shelf of spines. Clicking the active book pulls it out: the other eleven fall away, the book flies to the centre, and it can be dragged round a full 360° and its cover opened on a hinge. Scrolling from there reveals a "reading sample" player, a details table with the book turning by itself, a giant fitted title and three big figures.

One HTML file, inline CSS and one inline ES module. The only library is three.js r160. No framework, no build step. Recreate it exactly as specified below.

## 1. Assets and libraries (use these exact URLs)

| # | Asset | URL |
|---|---|---|
| 1 | Cover, *Salt Year* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021922_132fed97-c23a-418f-8245-03caeaa36e1f.png |
| 2 | Cover, *The Quiet Engine* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021927_9b53ae71-271f-4293-9d5f-f70f1c6b87ff.png |
| 3 | Cover, *Paper Orchards* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021927_fb3e8f14-617b-487d-995d-d364c76d9e5b.png |
| 4 | Cover, *Night Ferry to Vasa* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021928_16ed2a1a-c6c8-4caa-baef-7783090a627a.png |
| 5 | Cover, *A Field Guide to Leaving* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021926_d7ec8e90-bbfe-4c62-9a67-5d02431f4ee7.png |
| 6 | Cover, *The Glass Almanac* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021926_6bd45ea4-cc12-4de4-b16f-fdd5db11b7e9.png |
| 7 | Cover, *Low Sun, Long Road* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021927_9d00dd3d-ece4-4fb8-99cf-f166d263f2cc.png |
| 8 | Cover, *The Cartographer's Daughter* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021928_89160bbf-b80f-4805-8eea-ac432740008e.png |
| 9 | Cover, *Static Bloom* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021943_4d192914-b1fd-4fd2-9a0b-7ceaedefd4c2.png |
| 10 | Cover, *Borrowed Weather* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021947_1963bf7e-9092-4b9d-9a19-6e2850aced6d.png |
| 11 | Cover, *Milk Teeth* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021947_9d8f9343-38e9-4999-8c71-8a07e4aec211.png |
| 12 | Cover, *Slow Machines* | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261227_021947_26dc2125-25e2-4826-a9dd-9c649f3641c4.png |
| 13 | three.js r160 ES module, loaded through an import map as the bare name `three` | https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js |
| 14 | Google Fonts stylesheet (Caveat 700; Inter Tight 400, 500, 600; JetBrains Mono 400, 500; display swap), with a preconnect to https://fonts.gstatic.com | https://fonts.googleapis.com/css2?family=Caveat:wght@700&family=Inter+Tight:wght@400;500;600&family=JetBrains+Mono:wght@400;500&display=swap |

Each cover is a flat, full-bleed, portrait 2:3 PNG (1024 × 1536) with its own title and author lettering drawn in. Never load a cover directly: every cover goes through the image resizer `https://images.higgs.ai/?default=1&output=webp&url=<encodeURIComponent(cover URL)>&w=900&q=88`, loaded as a three.js texture with cross-origin set to anonymous, sRGB colour space and anisotropy 8.

What the covers show, so they can be told apart: (1) layered paper-cut waves in navy and pale blue with a white serif title; (2) a huge vermilion sun on cream with thin orbit lines and a stacked black condensed title; (3) a dense green and cream linocut of fruit branches with an italic serif title; (4) a near-black sea at night, a ferry silhouette and one yellow beam, tall thin yellow title; (5) torn raspberry, red and blush paper with a small bird cut-out; (6) deep teal with a symmetrical gold ornament of moons, stars and a glass sphere; (7) a flat desert road vanishing under a yellow-to-purple sky; (8) cream paper with sepia map contours and one red thread; (9) black with a large magenta halftone flower and a heavy white title; (10) painterly lilac and peach clouds with a tiny kite; (11) an almost empty off-white cover with one small red tooth; (12) lime green with a black blueprint grid and a gear train.

The favicon is an inline SVG data URI: a 32 × 32 black rounded square (radius 7) holding a yellow #FFD21F rectangle (x 9, y 7, 11 × 18) as a book front and a white sliver to its right (polygon 20,9 23,10 23,24 20,25) as its page edge.

Page title: "Folio™ Archive: twelve books you can pick up". Meta description: "An archive of twelve invented books in 3D. Scroll the row, flip to the shelf, pull one out, turn it over, open the cover and read a page."

## 2. Colours, type and the unit

| Token | Value | Use |
|---|---|---|
| Background | #000 | Page, WebGL clear colour, loader |
| Ink | #fff | Titles, active states |
| Dim | #8b8b8b | Secondary text, idle buttons |
| Faint | #4a4a4a | Ruler years without a book, ruler ticks |
| Line | rgba(255,255,255,.14) | Hairlines, table rules |
| Yellow | #FFD21F | The ARCHIVE badge, focus rings |
| Panel greys | #161616 (toggle and round button), #1c1c1c (arrow buttons, Back pill, small player buttons), #2a2a2a (big play button), #3a3a3a (pressed toggle segment, idle wave bars), #3d3d3d (unread excerpt words), #777 (ruler years that have a book, idle index rows) |

Fonts: **Inter Tight** (weights 400, 500, 600) for everything by default, body 500, 16px, line-height 1.25, antialiased; **JetBrains Mono** (400, 500) for every small technical label; **Caveat 700** only for the hand-written label on the book.

Everything is sized in one fluid unit, **u = the smaller of (viewport width ÷ 1440) and (viewport height ÷ 900)**, so the layout is designed at 1440 × 900 and scales as a whole. Small text also has a pixel floor (given below as "min"). The standard easing is cubic-bezier(.2,.7,.2,1). The body never scrolls in the browsing view (overflow hidden, overscroll-behavior none); in the detail view it scrolls vertically only.

## 3. Layers

From back to front: (a) a fixed full-viewport canvas for the 3D scene, touch-action none, grab cursor, pointer cursor while a book is hovered; (b) the detail scroll content (z 2), which is transparent, lets pointer events through except inside its sections, and only exists in the layout in detail view; (c) fixed interface pieces (z 5); (d) the label that follows the book (z 6); (e) two full-screen overlays (z 20); (f) the loader (z 40).

Interface pieces marked "browse only" fade out (opacity 0 in .3s, then visibility hidden, no pointer events) when the detail view opens; pieces marked "detail only" do the reverse.

## 4. The browsing interface (designed at 1440 × 900, all values × u)

**Top left bar** (left 20, top 16; flex row, centred, gap 22; 13.5 size, min 12px). In order: the wordmark "FOLIO™" (weight 600, 15, min 13px, tracking −.01em); a text button "Index" and a text button "Disclaimer" (dim, white on hover, .2s); a yellow pill badge reading "ARCHIVE" in JetBrains Mono 500, 11 (min 10px), tracking .04em, black on #FFD21F, fully rounded, padding 4 / 11 / 4 / 8, preceded by a tiny black-outlined capsule icon (22 × 10, 1.5px border, a 1.5px slanted divider at 38% skewed −20°). This bar stays visible in both views.

**Top centre** (browse only): a 26 × 26 (min 24px) square button with a 1px hairline border and 5px radius, holding a four-corner "full screen" glyph (stroke 1.6, dim; white with a #777 border on hover). It toggles browser full screen.

**Top right** (right 20, top 13; gap 8): a segmented toggle (browse only) on a #161616 pill with 7px radius and 3px padding, two segments "Wave" and "Shelf" at 12.5 (min 11.5px), padding 5 / 13, radius 5, dim; the pressed one is #3a3a3a with white text (aria-pressed). Next to it, always visible, a 28 × 28 (min 26px) round #161616 button with a crossing-arrows "shuffle" glyph (stroke 1.8, round caps), which turns 180° over .5s on hover and jumps to a random different book.

**Year ruler** (browse only; left 20, top 68% of the viewport; JetBrains Mono 400, 10.5, min 9px; faint). One cell per year from 1997 to 2022 inclusive (one before the first book to one after the last), each 44 wide, never shrinking, the year centred above a 7-high centre tick, with a bottom rule made of a 1px dot every quarter cell. The whole ruler is rotated 2.6° clockwise about its left end so it runs slightly downhill like the row of books, and is clipped at the viewport width minus 30px. Years that have a book are #777; the active book's year is white, weight 500, with a 4px white dot 10 above it. In Shelf view the ruler becomes a vertical column on the right edge (right 18, from top 110 to bottom 110, years spread evenly, right-aligned with an 8-wide tick to the right of each, no rotation, the active dot 12 to the left of the year).

**Meta row** (browse only; left 20, bottom 86; JetBrains Mono 400, 11.5, min 10px; dim; gap 16; one line): "05 / 12" in white 500, then the author, then the catalogue code "FOL-050" (FOL- plus the two-digit position plus 0), then "224 pages, 17 chapters".

**Title** (browse only; left 18, bottom 14): the active book's title, Inter Tight 600, 74, tracking −.045em, line-height 1, one line. If it would be wider than 56% of the viewport, its font size is scaled down to fit exactly. On every change the title **scrambles in**: each frame 1.4 more characters are fixed from the left and the rest are replaced by random letters (spaces stay spaces) from the set A–Z and a–y without J, Q, j, q, w, x, z, until the full title stands.

**Description** (browse only; left 846, bottom 20, width 330; 13.5, min 11.5px, line-height 1.3, dim): the book's one-sentence description.

**Arrows** (browse only; right 20, bottom 18; gap 6px): two 42 × 42 (min 38px) #1c1c1c buttons with 6px radius, a left arrow and a right arrow (stroke 1.8, #aaa); on hover they turn white with a black arrow. They step one book back or forward.

**The label on the book** (fixed, follows the book every frame, pointer events off except its second line). It hangs from a 9px white dot with a 3px translucent white ring. Line one: black hand-written text on a solid white strip, Caveat 700, 21 (min 17px), padding 4 / 11 / 5: the book's tag line, for example "seventeen houses and one suitcase". Line two, 3px below: white uppercase JetBrains Mono 500, 10.5 (min 9.5px), tracking .06em, on black with a 1px white border, padding 4 / 8: the kind and length, "MEMOIR · 224 PAGES". The label is positioned at the projected screen position of the active book's top corner that is furthest to the upper right (of the four top corners, the one maximising x − 0.4·y), 10px to the right and 14px above, clamped so it never leaves the right edge and never rises above 54px from the top. It fades out (.3s) while the row is between two books (more than 0.3 of a step from a whole position) or being dragged, and fades back when the row settles.

**Loader**: a black full-screen layer with "FOLIO™ 0%" in JetBrains Mono 400, 12px, tracking .1em, dim; the number counts the covers loaded. It fades out over .6s once all twelve covers have loaded (or after 9 seconds at the latest).

## 5. The twelve books (all invented)

| # | Title | Author | Year | Cloth colour | Ink colour | Kind | Pages | Chapters | Parts | Editions | Thickness | Tag line |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Salt Year | Ines Maravall | 1998 | #1E3A5F | #F4F1E8 | Novel | 312 | 28 | 3 | 6 | 0.17 | a slow river, a long goodbye |
| 2 | The Quiet Engine | Tobias Renn | 2001 | #D9502B | #FFF3E2 | Novel | 268 | 19 | 2 | 9 | 0.15 | one ship, no sound, far from home |
| 3 | Paper Orchards | Lia Okonjo | 2003 | #2F5D3A | #F3EBD3 | Poems | 96 | 41 | 4 | 3 | 0.09 | forty-one poems about fruit and grief |
| 4 | Night Ferry to Vasa | Henrik Aulin | 2005 | #0E1B2E | #F2D34B | Crime novel | 384 | 52 | 3 | 11 | 0.20 | nine hours, one missing passenger |
| 5 | A Field Guide to Leaving | Mara Estlin | 2007 | #C8415B | #FFF1EC | Memoir | 224 | 17 | 2 | 5 | 0.13 | seventeen houses and one suitcase |
| 6 | The Glass Almanac | Oriel Vance | 2009 | #0F4C4A | #E7C873 | Fantasy | 512 | 36 | 4 | 14 | 0.25 | a year where every day is forecast |
| 7 | Low Sun, Long Road | Caleb Arroyo | 2011 | #E0A62A | #2A1840 | Novel | 296 | 24 | 3 | 7 | 0.16 | two brothers, one borrowed car |
| 8 | The Cartographer’s Daughter | Sunniva Holt | 2012 | #E8E0D0 | #2B2018 | Historical novel | 432 | 33 | 3 | 8 | 0.22 | the coast she drew did not exist |
| 9 | Static Bloom | Yuki Tanabe | 2014 | #111111 | #FF4FB0 | Essays | 208 | 12 | 2 | 4 | 0.12 | twelve essays on noise and flowers |
| 10 | Borrowed Weather | Anselm Okafor | 2016 | #9A8BD0 | #2C1B5A | Stories | 184 | 9 | 1 | 3 | 0.11 | nine stories, none of them sunny |
| 11 | Milk Teeth | Petra Voss | 2018 | #F2EFE9 | #B3221D | Horror | 240 | 21 | 3 | 10 | 0.14 | do not count them twice |
| 12 | Slow Machines | Dario Kessel | 2021 | #B8D430 | #111111 | Non-fiction | 352 | 15 | 3 | 5 | 0.19 | how we learned to wait |

Thickness is in scene units, where every book is 1 wide and 1.5 tall. The page opens on book 5.

**Short descriptions** (description paragraph, back cover, details section):
1. A lighthouse keeper’s daughter spends one year learning the tides, and the family that keeps leaving on them.
2. A survey ship loses the hum of its own engine, and its crew slowly realise how much the noise was holding them together.
3. Short, exact poems that move through an orchard season by season, counting what ripens and what is left on the branch.
4. A passenger vanishes between two ports, and an off-duty detective has until dawn and no jurisdiction.
5. A memoir in seventeen addresses, about what a person keeps when she keeps moving.
6. In a city that can read tomorrow’s weather in glass, an apprentice finds a day the almanac refuses to show.
7. Two brothers drive their late father’s car west to return it to a man neither of them has met.
8. In 1780 a mapmaker’s daughter finishes his last chart, and adds one harbour of her own.
9. Essays on attention: on gardens, dial tones, bad reception and what grows in the gaps.
10. Nine stories in which the weather belongs to someone else: a neighbour, an ex, a country left behind.
11. A dentist in a small town notices that the children are losing teeth they never had.
12. A history of the things built to make us wait, from tide clocks to loading bars, and what waiting was for.

**Long notes** (back cover and the last section):
1. Told in twelve months and three movements, it is a book about staying put: quiet on the surface, with a strong pull underneath, and one of the gentlest endings in the archive.
2. Retro in dress and modern in nerve, this is science fiction about silence. The first half is a ship’s log; the second is what the log left out.
3. A slim green book that people give to each other. Four sections, one for each season, and not a wasted word in any of them.
4. Fifty-two short chapters, one for every ten minutes of the crossing. It is a locked-room mystery where the room is moving and the suspects have cabins.
5. Each chapter is a house and what was left in it. Funny when you expect it to be sad, and the other way round.
6. The thickest book on the shelf and the fastest to read. Four seasons, thirty-six chapters and a map you will keep turning back to.
7. A road novel that stops often and never for long. Twenty-four chapters, each named for the town where they ran out of something.
8. A patient, beautifully made historical novel about who gets to put names on things. The red thread on the cover is in the story too.
9. Twelve essays that begin with small annoyances and end somewhere tender. Read them out of order; the author says she wrote them that way.
10. Light to hold and hard to shake. The title story, about a man who rents out his balcony to a cloud, is the one everybody quotes.
11. Clean, white and deeply unpleasant, in the best way. Twenty-one chapters, each shorter than the last.
12. Fifteen machines, fifteen chapters. A calm and funny argument that patience is a technology, and we are letting it rust.

**Reading samples** (the words that light up in the player):
1. In March the sea took the lower path and nobody argued with it. My mother moved the boots one shelf higher and went on peeling potatoes. That is how we learned things in that house: the water said it once, and we adjusted.
2. On the fortieth day the engine stopped making its sound, though every gauge swore it was running. We stood in the corridor with our hands on the wall like people checking a child for fever. The wall was warm. The quiet was not.
3. I planted a pear for every year you were alive. They flower anyway. In the autumn I stand under the heaviest branch and let it decide which of us is carrying the other.
4. The ferry left on time, which was the last ordinary thing it did. By midnight the purser had counted the cars twice and the passengers three times. The cars agreed with the manifest. The passengers were one short.
5. The trick to leaving is to pack the kettle last. Everything else can go in a box days ahead, but the kettle means you still live there. I have boiled water in seventeen empty kitchens and I have never once felt homeless while it was heating.
6. Every morning the glassreaders hung tomorrow in the square: a pane of rain, a pane of wind, a pane clear as held breath. People planned their weddings by it. Then came the morning they hung a pane that showed nothing at all, and the square went quiet.
7. We ran out of radio first, somewhere past the last grain tower. My brother drove with one hand and argued with the other. Dad had owed a stranger a car for thirty years, and it turned out a debt like that has its own gravity.
8. My father taught me that a map is a promise. You draw a harbour and some captain, years later, bets his ship on your ink. So when I added the little bay north of the cape, I knew exactly what I was doing. I was lying to the sea.
9. My grandmother kept a radio in the greenhouse, tuned between stations. She said the tomatoes liked the hiss. I used to think she was joking. Now I leave a window open on the motorway side and I swear the basil leans toward it.
10. The cloud arrived on a Tuesday with one small bag. It was polite. It paid in advance. It sat on my balcony and rained only on the geraniums, and for the first time in years I had something to say to the woman downstairs.
11. Children lose twenty teeth. This is not a matter of opinion. So when the Halloran girl brought me her twenty-first in a folded tissue, smiling with a full and perfect mouth, I did what any professional would do. I counted again.
12. The first loading bar was a lie, and a kind one. Nothing inside the machine moved at the speed of that little stripe. An engineer simply noticed that people forgave a wait they could watch, and so he drew them something to watch.

## 6. The 3D scene

**Renderer and camera.** Antialiased WebGL renderer on the fixed canvas, pixel ratio capped at 2, sRGB output, ACES filmic tone mapping at exposure 1.05, black clear colour. A perspective camera with a 30° vertical field of view at (0, 0, 10), looking down −z, near .1, far 100. One scene unit at z = 0 therefore equals (viewport height ÷ (2 · 10 · tan 15°)) pixels; this ratio is used to place the book over DOM elements.

**Lights.** White ambient at .62; a white key directional light at intensity 2.5 from (−3, 5, 7); a cool rim light, #bfd4ff at 1.5, from (6, 2, −5); a warm fill, #ffe9d0 at .55, from (5, −3, 6).

**Anatomy of a book** (a group, 1 wide × 1.5 tall × its thickness d, boards .014 thick). Cloth surfaces are a physical material in the cloth colour, roughness .62, no metalness, clearcoat .28 with clearcoat roughness .5; paper surfaces are a standard material at roughness .95.
- *Front board*: a thin box whose outside face carries the cover image and whose inside face is plain endpaper #E9E1CF; its edges are cloth. It hangs from a **hinge group** placed on the spine edge (x = −.5, z = d/2 − .007), so rotating the hinge about its vertical axis swings the cover open like a real book.
- *Back board*: the same box at the back; inside face endpaper, outside face a drawn back cover (below).
- *Spine*: a box .014 wide and d deep on the left edge; its outer face carries the drawn spine.
- *Page block*: a box (.95 × 1.44 × d − .032) set .012 toward the spine, in paper: its fore-edge and its top and bottom faces carry a fine striped "page edges" texture (cream #EFE7D6 with random brownish hairlines every 2px, vertical on the fore-edge and horizontal on top and bottom); its front face carries the drawn title page; the other faces are plain #e9e1cf.

**Drawn textures** (2D canvas, sRGB, anisotropy 8, drawn after the fonts have loaded):
- *Spine* (160 × 1024): filled with the cloth colour, a faint light strip down the left 10px and a soft shadow down the right 12px. Reading top to bottom (text rotated 90°): the title in Inter Tight 600 in the ink colour, starting 60px from the top, 62px high and shrunk in 2px steps (down to 26px) until it is no longer than 620px; then the author in uppercase JetBrains Mono 500, 26px at 85% opacity, ending about 190px from the bottom. At the foot: a 44 × 5 ink bar and "F™" in Inter Tight 600, 22px, centred.
- *Back cover* (600 × 900): cloth colour; in ink, from 120px down with 70px side margins: the tag line as a quotation with a capital first letter and a full stop inside curly quotes (Inter Tight 600, 30px, 40px line step); then at 86% opacity the short description and, after a gap, the long note (Inter Tight 400, 23px, 33px line step), all word-wrapped; at the foot two JetBrains Mono 500, 18px lines: "FOLIO™ ARCHIVE · year" and "KIND · n PAGES" in capitals.
- *Title page* (600 × 900): paper #F4EEDF with a soft brown gutter shadow fading over the left 90px. Centred in #1b1712: the author in uppercase JetBrains Mono 500, 20px at y 190; the title in Inter Tight 600, 54px, wrapped, from y 300 with 60px line step; the kind in italic Georgia 24px below it; a short 40 × 2 rule; and at the foot "FOLIO™ ARCHIVE" and the year in JetBrains Mono 500, 17px.

**Wave layout** (the default). For a book that is *o* places from the current position (o may be fractional while moving) and *a* = how close it is to being the active one (1 at o = 0, falling linearly to 0 at one place away):
- position x = o · 1.22 + .7 − .36·a; y = −o · .58 + .62 + .1·a; z = −o · 1.5 + .7·a. So earlier books sit up and to the left and closer to the camera, later ones down, right and further away, and the active book steps .7 toward the viewer and slightly left and up, out of the fan.
- rotation (Euler order YXZ): x −.2 + .06·a, y −.72 + .2·a, z −.34 + .1·a radians. Every book leans back, turns its cover toward the left and tilts clockwise, with the active one a little straighter.
- uniform scale 1.42.

**Shelf layout.** All books turn spine-out (rotation y = 90°, nothing else), standing in a straight row: x = (o · .3 + g) · 1.5 where g = sign(o) · min(|o|, 1) · .42 opens a gap on both sides of the active book; y = .1; z = (.9·a) · 1.5 − 1, which pulls the active book forward out of the row; scale 1.5.

**Blending and smoothing.** A layout value eases from 0 (wave) to 1 (shelf) with an exponential rate of 4.2 per second; every book's target position is interpolated and its target rotation spherically interpolated between the two layouts by that value. Each frame every book then moves toward its target position, rotation and scale with an exponential rate of 7.5 per second, so nothing ever snaps. The row position eases toward its target at rate 6.5. A hovered book grows 4% and rises .06 (eased at rate 10). Before the loader lifts, the books wait 6 units below their places and rise into the fan as the page appears.

## 7. Moving along the row

- **Wheel or trackpad** (vertical or horizontal, whichever is larger): the target position moves by delta × .0032 books, limited to between −.3 and 11.7; 150ms after the last wheel event it snaps to the nearest whole book. The default scroll is prevented in the browsing view.
- **Drag on the canvas**: horizontal drag (and in Wave view vertical drag at 60%, so dragging along the diagonal feels natural) moves the row; a full step is 22% of the viewport width in Wave and 16% in Shelf. On release it snaps to the nearest book.
- **Click**: a pointer that moved less than 7px counts as a click. Clicking a book that is not active travels to it; clicking the active book opens the detail view. Picking uses a raycast against the book meshes.
- **Keys**: Right or Down goes to the next book, Left or Up to the previous, Enter (with the focus on the page or the canvas) opens the active book, S switches Wave and Shelf, Escape closes an overlay or leaves the detail view.
- Whenever the nearest whole position changes, the title, meta row, description, ruler highlight and label texts update to that book.

## 8. The detail view (pulling a book out)

Opening it: the row locks on the active book; the body gets the detail state and may now scroll; the page scrolls to the top. A detail value eases from 0 to 1 at rate 4.5.

- **The other eleven books fall away**: each has its own random drop vector (x ±2.5, y −7 to −12, z ±2) and a random tumble orientation, fixed when the page loads; their targets move by the drop vector and turn 60% of the way to the tumble as the detail value rises, so they slide off the bottom of the screen and return the same way on leaving.
- **The active book flies to the centre**: target centre of the viewport, target height 60% of the viewport height, facing the viewer with a slight three-quarter turn (y −.35 radians) and a .06 backward lean.
- **Drag to rotate**: the first screen of the detail content is an empty, full-height section over the canvas (vertical touch panning allowed). Dragging on it sideways turns the book about its vertical axis: 7 radians per viewport width. The rotation follows the pointer through a fast exponential ease (rate 12), and on release keeps spinning with the release speed (limited to ±9 rad/s) decaying at rate 2.6, so a flick carries it round to show the spine and the back cover. Left and Right keys turn it by half a radian.
- **The label** now reads "Drag to rotate 360°" on its white hand-written strip, and its second line becomes a real button, "OPEN THE COVER" (inverts to white on hover, focusable). It still follows the book's top corner and fades out once the page has scrolled more than 12% of a screen.
- **Open the cover**: the button (or the O key) first turns the book to the nearest front-facing angle plus half a radian, then swings the front board open on its hinge to −2.55 radians (about 146°) with a smoothstep ease at rate 5, revealing the endpaper inside the board and the drawn title page on the page block. The button then reads "CLOSE THE COVER" and closes it again. The cover also closes by itself as soon as the page scrolls past the first 15% of the first transition.
- **Detail-only interface**: a "← Back" pill at bottom left (left 20, bottom 18; #1c1c1c, fully rounded, padding 8 / 15, 13 size; white with black text on hover) which returns to the row, and "SCROLL FOR MORE ↓" at bottom centre (JetBrains Mono 400, 10.5, tracking .14em, dim), visible only while the page is within 10% of the top. The top bar and the shuffle button stay; choosing a book from Index or shuffle while in detail first leaves the detail view and travels 350ms later.

### 8.1 Scroll section two: the reading sample

A centred column at least one screen tall with 120 of top padding. At the top is an invisible placeholder box, 200 × 250. As the page scrolls through the first 80% of a screen, the book (smoothstep) shrinks and travels from the centre of the screen to sit exactly on this placeholder, matching its height, and straightens to face the viewer. Because the book is drawn on the fixed canvas, its position is recomputed every frame from the placeholder's on-screen rectangle.

Below it, centred: the title (Inter Tight 600, 40, tracking −.035em); a mono line "Author · year · First pages" (11.5, dim); then a **waveform bar**, at most 520 wide (86% of the viewport on small screens) and 34 tall: 96 thin vertical bars with 2px gaps and heights between 18% and 100%, generated from a fixed pseudo-random sequence seeded by the book's position so every book has its own shape; idle bars are #3a3a3a, played bars white. Under it "0:00" on the left and "0:24" on the right in mono 10.5 dim. Then three round buttons with 10px gaps: start again (38, #1c1c1c, circular arrow), a larger play/pause (48, #2a2a2a, a triangle that becomes two bars while playing) and stop (38, a rounded square); all turn white with a black glyph on hover.

Below the controls is the sample text: at most 640 wide, 22 size (min 16px), line-height 1.32, tracking −.015em, balanced wrapping, minimum height 7em, every word in its own span and coloured #3d3d3d. Pressing play runs a 24-second timer: the waveform fills left to right, the elapsed time counts up, and the words turn white one after another (.35s colour fade each) in step with the bar, so the passage is "read" in exactly 24 seconds. Pause holds it, stop and leaving the book reset it, start-again restarts from zero, and clicking anywhere on the waveform jumps to that point. There is no sound.

### 8.2 Scroll section three: details

A band at least 80% of a screen tall with a hairline on top, padding 40 / 22 / 80, as a three-column grid (1.25fr, .9fr, auto; gap 60): on the left the short description as a statement (24 size, min 17px, line-height 1.18, tracking −.025em, at most 19em wide); in the middle a definition list of six rows, each a mono dim label on the left (11) and a 600-weight value on the right (13.5), separated by hairlines with 12 of padding: Author, Published, Imprint ("Folio™ Archive"), Pages, Chapters, Catalogue ("FOL-050"); on the right a second invisible placeholder, 210 × 250. As this placeholder rises from 92% to 50% of the viewport height, the book travels (smoothstep) from the first placeholder to this one, tips back a quarter of a radian and starts **turning continuously** on its vertical axis at .7 radians per second.

### 8.3 Scroll section four: the big title

Padding 40 / 22 / 110. The title again as a giant single line: Inter Tight 600, 172 (never more than 12.2vw), tracking −.055em, line-height 1, then scaled down if necessary so it exactly fits the page width minus 44px. 140 below it, a two-column row aligned to the bottom: on the left the kind in brackets, "(Memoir)", at 58, weight 400, tracking −.04em; on the right the long note (22 size, min 16px, line-height 1.2, at most 22em, aligned to the right edge). 60 below that, three equal columns, each with a hairline on top, a mono dim label (11) and a big figure (Inter Tight 500, 64, tracking −.04em): Parts, Chapters, Editions.

## 9. Overlays

Both are full-screen layers of 90% black over everything, fading in .3s, closed by "CLOSE ×" (mono 12px, dim, top right), by clicking the dark area or by Escape.
- **Index**: a centred list at most 720px wide (92vw) and 84vh tall, scrollable. Twelve rows, each a button with a four-column grid: a mono two-digit number, the title (Inter Tight 600, between 18 and 30px, tracking −.03em), the author and the year (both mono 12px, dim), with a hairline under each row. Rows are #777, turning white and sliding 14px to the right on hover. Choosing one closes the overlay and travels to that book.
- **Disclaimer**: one centred paragraph, at most 520px wide, 18–26px, weight 500: "Every book in this archive is invented: the titles, the authors, the imprint and the reviews that were never written. The covers were drawn for this page. Pull one off the shelf anyway."

## 10. Small screens (width 820px or less, or a portrait window)

The unit becomes viewport width ÷ 430, capped at 1.15px. The Disclaimer button, the badge and the full-screen button are hidden. The books are drawn at half the wave spread, shifted .2 left and .55 up, at scale 1.05; the shelf is drawn at scale .9, 3 units further back and .35 up. The meta row wraps above the title (left 14, bottom 106); the title sits at bottom 58 with a size of 11.2vw (at most 46px) and is fitted to the screen width minus 26px; the description is hidden; the arrows sit at bottom right (14, 12). The ruler moves to 150px from the bottom with 34px cells and a 2° tilt, and is hidden in Shelf view. In detail view the book is 50% of the screen height; "Back" sits bottom left and "SCROLL FOR MORE" bottom right. The details band becomes one column with the spinning book centred (170 × 210), the last row becomes one column, the kind is 34px and the figures 40px. The page must never scroll sideways.

## 11. Accessibility and motion preferences

The canvas has a text label explaining how to move and open a book; every icon button has a label; the toggle uses pressed states; focus rings are 2px yellow with a 3px offset. With reduced motion requested, all easing becomes immediate, the title does not scramble and CSS transitions are cut to almost nothing.

## 12. Checks before you finish

1. All twelve covers load through the resizer and appear on the fronts of twelve books of different thicknesses; the loader counts to 100 and lifts.
2. Wheel, drag, arrows and keys all travel the row, and it always settles on a whole book with the title scrambled in, the label attached to the book's corner and the right year lit on the ruler.
3. Shelf shows twelve readable spines with the active one pulled forward; Wave returns to the fan without a jump.
4. Clicking the active book drops the others and centres it; dragging turns it past the spine and the back cover; the cover opens on its hinge onto the title page and closes.
5. Scrolling carries the book to the reading sample, then to the details where it turns by itself; the sample fills and lights its words in 24 seconds; the giant title fits the width.
6. Back, Escape, Index and shuffle all return to the row cleanly; nothing overflows sideways at 390px wide.
