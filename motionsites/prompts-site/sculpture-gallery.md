# Sculpture Gallery (sculpture-gallery)

Category: Art | Type: hero | Source: https://motionsites.ai/design/sculpture-gallery

# Sala Morante: a classical sculpture gallery you can turn by hand, in a spatial-glass interface

Build a full-screen, single-page interactive museum screen for a fictional gallery room called **Sala Morante**. The whole viewport is a photoreal classical painting gallery in one-point perspective: grey walls, a white coffered ceiling with rows of small black track spotlights, a carved marble doorway on the right, gilt-framed paintings, a polished inlaid marble floor and a round brown velvet bench in the foreground. A white marble statue of a robed figure stands in the middle of the room. Smoky frosted-glass interface floats over the photograph in the style of a spatial-computing headset: an information panel on the left, two glass cards with the other two statues either side of the centre one, an "Expand View" pill above it, a four-icon dock and three page dots below it, and a painted Renaissance-style portrait of the sculptor cut out and pinned to the right edge of the screen.

The statue is the interface. The visitor drags it to turn it a full 360 degrees with inertia, drags a small handle around an arc on the floor, hovers a side card to spin that figure, clicks a card to make the two statues trade places in one flying move, opens detail markers on the marble, and presses Expand View to make the panels slide away while the camera physically walks into the room. Nothing scrolls: it is one fixed stage. One HTML file with inline CSS and JS, no framework. The only external script is mp4box.js 0.5.2, loaded inside a Web Worker to read video frames. Recreate it exactly as specified.

All names are invented: the sculptor Livio Morante, the town Porto Vellano and the three works do not exist. Use no real artist, museum or brand.

There is no dark gradient, scrim, vignette, text shadow or darkening layer behind any text anywhere. The only shadow in the whole page is the soft contact shadow under the centre statue.

## 1. Font

One family for everything: **Poppins** (Google Fonts), weights 400, 500 and 600. Fallback stack: `system-ui, -apple-system, "Segoe UI", sans-serif`. Font smoothing antialiased. All text is white.

Google Fonts stylesheet: `https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600&display=swap`

Latin font files (the standalone embeds these three as base64 `@font-face` rules):
- 400: `https://fonts.gstatic.com/s/poppins/v24/pxiEyp8kv8JHgFVrJJfecnFHGPc.woff2`
- 500: `https://fonts.gstatic.com/s/poppins/v24/pxiByp8kv8JHgFVrLGT9Z1xlFd2JQEk.woff2`
- 600: `https://fonts.gstatic.com/s/poppins/v24/pxiByp8kv8JHgFVrLEj6Z1xlFd2JQEk.woff2`

Every size below is given in **u**, the layout unit defined in section 3. On a 1600×900 window 1u = 9px.

| Role | Settings |
|---|---|
| Panel heading "Livio Morante" (h2) | 600, 1.95u, margin-bottom .35em |
| Panel sub-heading "Description" (h3) | 600, 1.72u, margin 1.1em 0 .1em |
| Panel paragraphs | 400, 1.34u, line-height 1.5, soft white |
| Work meta line (title, year, material, height) | 500, 1.3u, pure white, margin-bottom .45em |
| Pills ("Expand View", "Add to my gallery") | 600, 1.62u |
| Card label under a side card | 500, 1.45u, letter-spacing .01em |
| "…" menu rows and popover rows | 500, 1.45u; the small second line in a row is 400 at .86em, soft white |
| Popover heading | 600, 1.75u |
| Popover note text | 400, 1.4u, line-height 1.5, soft white |
| Search field | 500, 1.5u |
| Detail tooltip title / body | 600, 1.75u / 400, 1.42u, line-height 1.5, soft white |
| Quote bubble | 400, 1.42u, line-height 1.5; attribution line 500 at .88em, soft white, upright (not italic) |
| Hint line | 500, 1.3u, letter-spacing .02em |
| Dock badge | 600, 1.05u, line-height 1.5em |

## 2. Colours and glass

| Token | Value | Use |
|---|---|---|
| Page background | `#3b3936` | shows only before the room photo loads |
| `--ink` | `#fff` | all text and icons |
| `--soft` | `rgba(255,255,255,.86)` | secondary text |
| `--g` | `.34` | glass density, changed live by the Glass slider (range .12 to .70) |
| `--glass` | `rgba(92,92,96,var(--g))` | fill of every glass surface |
| `--line` | `rgba(255,255,255,.22)` | 1px border of every glass surface |
| Round icon buttons in the panel | `rgba(255,255,255,.16)`, `.3` on hover | |
| Dock button hover / active | `rgba(255,255,255,.2)` / `.26` | |
| Row hover in menus and popovers | `rgba(255,255,255,.18)` | |
| Saved state of the save pill | background `rgba(255,255,255,.92)`, text `#3a3733` | |
| Dock badge | background `#fff`, text `#3a3733` | |
| Contact shadow | radial gradient, closest-side, `rgba(20,14,8,.42)` at centre, `rgba(20,14,8,.16)` at 55%, transparent at 100% | |
| Focus ring | 2px solid white, 2px offset | |

**Glass recipe**, used by the panel, both cards, both pills, the dock, the "…" menu, the popover, the tooltip and the quote bubble: the `--glass` fill, `backdrop-filter: blur(26px) saturate(1.3)` (with the -webkit- prefix too), a 1px `--line` border and an inner top highlight `inset 0 1px 0 rgba(255,255,255,.16)`. No outer drop shadow.

## 3. Stage, units and layers

- `html` and `body` are `position: fixed; inset: 0; overflow: hidden`, so nothing can scroll even when a field takes focus.
- `#stage` fills the viewport, `touch-action: none`, text selection off, cursor `grab` (and `grabbing` while a drag is in progress).
- Two CSS units on `:root`: **`--u: min(1vh, .7143vw)`** for every size and horizontal measure, and **`--v: 1vh`** for vertical positions. The result: on wide windows everything is sized by height; on windows narrower than about 1.4:1 the panel, cards, portrait and type shrink with the width so all of them still fit, while vertical positions stay tied to the room photo. JavaScript mirrors this as u = min(H/100, W/140).
- Live CSS variables written by JavaScript every frame they change: `--mx` and `--my` (smoothed pointer position, each from -1 to 1), `--e` (Expand View progress, 0 to 1) and `--g` (glass density).
- Stack, back to front: (1) a full-viewport 2D `<canvas id="room">` that draws the room; (2) a "mid" layer with the contact shadow, the floor arc, the two glass cards, three statue canvases, an invisible hit area, the arc handle, the detail markers and their tooltip; (3) a "ui" layer with the Expand pill, the left column (panel + save pill), the portrait, the quote bubble, the dock, the dots, the popover and the hint.
- Both layers are `position: absolute; inset: 0; pointer-events: none` with their children re-enabled, and `will-change: transform`. Pointer parallax: the mid layer is translated by (`--mx` × -10px, `--my` × -6px), the ui layer by (`--mx` × -18px, `--my` × -10px). The room photo itself also shifts (section 5), so the three depths slide against each other.
- Inside the mid layer the z-order is: contact shadow 0, arc 1, side-card statues 2, centre statue 3, hit area 4, handle 5 (or 1 when it is behind the statue), markers 6, tooltip 7.

## 4. Assets

Every image and clip is a generated asset. All files live under the prefix `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/`. Still images are requested through the resizing proxy `https://images.higgs.ai/?default=1&output=webp&url=<url-encoded file URL>&w=<width>&q=85`. Videos are fetched directly from the file URL.

| Asset | File URL | How it is used |
|---|---|---|
| Room still (3840×2160, empty gallery, no statues, no people) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_063517_ad5801ae-fdea-41fc-80a3-7814c1fa51d8.png` | proxy at w=2560 (w=1280 on phones); the resting background |
| Room dolly clip (camera walks straight forward into the same room; the bench leaves the bottom of the frame; first frame equals the still) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_063652_18e351c6-18b6-4df9-960a-3223f373a504.mp4` | decoded to frames; scrubbed by the Expand View progress |
| Sculptor portrait (painted in an old-master style: bearded man with dark curls, dark green velvet coat, white ruffled collar, holding a wooden mallet and a chisel; background removed, transparent PNG, square) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_063547_0b6245c3-28d8-4a2c-9758-3a2ab8c21dff.png` | proxy at w=1100 (w=640 on phones) |
| Statue 1 still, The Lantern Bearer (transparent 9:16 cut-out) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_063020_2df9a359-8d08-48a8-a032-215f7b3eab2b.png` | proxy at w=810 (w=540 on phones); first paint |
| Statue 1 turntable (the same figure on flat chroma green, one full 360° turn that ends in the start pose) | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_063550_2ed88d85-3c0c-46b7-95ec-a6e0192374ff.mp4` | decoded to frames; use frames 0 to 122 |
| Statue 2 still, Brother Reading | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_063019_84584842-1dad-48c0-9045-7da3c77cf3e8.png` | as above |
| Statue 2 turntable | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_063546_ce6681d5-160c-4490-924c-3f183bf8a4c6.mp4` | use frames 0 to 124 |
| Statue 3 still, The Shepherd of Vellano | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_063015_d172b5f9-e85a-4025-bafc-3f158d118ba9.png` | as above |
| Statue 3 turntable | `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261223_064227_d4e01c61-dfa0-495d-b002-bfe386a3e48d.mp4` | use frames 0 to 126 |
| mp4box.js 0.5.2 | `https://unpkg.com/mp4box@0.5.2/dist/mp4box.all.min.js` | imported inside the worker only |

The three statues are white Carrara marble, each on a rough-cut marble base, lit softly from the upper left, and each fully robed:
1. **The Lantern Bearer**: a tall bearded scholar in a hooded cloak with an embroidered border, holding a pierced lantern up in his right hand and a closed book against his chest.
2. **Brother Reading**: a bald monk in a plain habit with a rope belt, reading an open book held in both hands.
3. **The Shepherd of Vellano**: a bearded shepherd leaning on a tall crook, a ewe pressed against his leg.

Clip facts that the code depends on: every clip is 130 frames at 24fps. The generator repeats frames 24, 49, 74 and 99 in clips 1, 2 and the room clip, so those four frames are skipped; statue 3 repeats only frame 24. Each clip also holds its last frames, so each is cut at the end frame listed above (the room clip is cut at frame 124).

## 5. Video frames, the green key and the room

**Decoding.** Videos are never played in a `<video>` element. A Web Worker (created from an inline string through a Blob URL) fetches the mp4, demuxes it with mp4box, decodes it with WebCodecs `VideoDecoder`, draws each frame on an `OffscreenCanvas` and posts it back as a JPEG Blob (quality .9), keyed by its presentation order. Statue frames are stored at 810×1440 (540×960 on phones), room frames at 1920×1080 (1280×720 on phones). The worker throttles itself (it waits while more than 6 frames are pending or the decode queue is above 8). At most two workers run at once; the load order is statue 1, the room clip, statue 2, statue 3, and a clip jumps to the front of the queue when the visitor hovers its card, brings it to the centre or presses Expand View. Decoded blobs are turned into `ImageBitmap`s on demand and kept in a least-recently-used cache of 64 bitmaps; the next 5 frames in the direction of travel are requested ahead. If WebCodecs or OffscreenCanvas is missing, or the visitor prefers reduced motion, no clip is loaded and the page still works with the stills.

**Statues.** Each statue is its own `<canvas>` (810×1440 backing store) with a WebGL context using premultiplied alpha. One full-canvas quad draws the current frame through a small keying shader: take d = green minus the larger of red and blue; alpha = (1 minus smoothstep from .07 to .26 of d) multiplied by the texture's own alpha; where d is positive, clamp green down to the larger of red and blue (this removes the green fringe); output colour multiplied by alpha. Because the shader also honours the texture's own alpha, the transparent still is painted through the same shader as the first frame, and the green-screen frames replace it as soon as they are decoded, with no visible change.

A statue's rotation is a number in turns. The frame shown is the usable frame nearest to (rotation modulo 1) × usable frame count, so the clip loops seamlessly in both directions.

**Room.** The room canvas has a backing store of viewport size × device pixel ratio (capped at 2). At rest it draws the 4K still. During Expand View it draws the dolly-clip frame at index round(E × (frames − 1)), where E is the expand progress, and falls back to the last drawn image while a frame is still decoding. The image is drawn "cover" style at 16:9, 3% larger than needed when pointer parallax is on, anchored 56% of the way down the overflow, and shifted by up to 10px horizontally and 6px vertically with the smoothed pointer. If the dolly clip could not load, Expand View zooms the still by up to 22% instead. The canvas is only redrawn when something changed.

## 6. Layout at rest (desktop)

Measures are in u unless a percentage of the viewport width (W) or height (H) is given. The reference picture is a 1600×900 window, where 1u = 9px.

**Centre statue.** Its base sits on the floor at 69% H, horizontally centred, and the tallest figure is 42% H high. Each figure has a height factor (1, .9 and .95) and a measured bounding box inside its 9:16 frame as fractions [left, top, right, bottom]: Lantern Bearer [.1125, .0975, .886, .9155], Brother Reading [.196, .108, .8, .8875], Shepherd [.175, .124, .793, .883]. Position and scale are computed from the box so that the bottom of the base lands exactly on the anchor and the box is centred on it. The canvases are placed with a `translate3d` + `scale` transform from the top-left origin.

**Contact shadow.** An ellipse under the base: width 1.72 × the arc radius, height .36 × the arc radius, top edge 5.5% of the statue height above the anchor. It moves with the centre slot.

**Floor arc and handle.** A thin white elliptical arc (stroke 1.6px) lies on the floor around the base: horizontal radius = the larger of .62 × the figure's width and .3 × its height, vertical radius = 20% of that, centre 3.5% of the statue height above the anchor. Only the front part is drawn, from -1.25 to +1.25 radians either side of the front, and its stroke is a horizontal gradient that fades to transparent at both ends (opaque from 22% to 78%). A round handle rides the full ellipse: 2.1u wide, `rgba(255,255,255,.3)` fill, 1.5px white border, 8px backdrop blur, a solid white dot in the middle (inset 28%) and an invisible 14px larger touch area. Its angle equals the statue's rotation; it is scaled from .72 at the back to 1 at the front, and when it is on the far side it drops behind the statue.

**Side cards.** Two glass cards, 17.4u wide and 23.6u tall, corner radius 2.6u, vertically centred on 52.3% H, their centres offset from the screen centre by the smaller of 27.5u and 30% W. The other two statues stand inside them: base at 93% of the card height, figure height 82% of the card height × its height factor. The statue canvases are siblings of the cards, not children, so a statue can fly out of its card. Under each card a one-line label with the work's title is hidden by a clip-path and revealed on hover.

**Expand pill.** Centred horizontally, 16.4u wide, 4.4u tall, fully rounded, top at 20.5% H. A diagonal two-arrow "expand" icon (stroke 2.2) and the words "Expand View".

**Left column.** Left edge at the larger of 2.4% W and (50% W − 86u); width 33.5u; top at 50% H − 22.5u. A flex column, centred, gap 2.2u, holding the panel and under it the "Add to my gallery" pill.

**Panel.** Glass, corner radius 3.2u, padding 1.7u 2u 2.3u. A top bar with two round 3.9u buttons at opposite ends: a back chevron on the left and a three-dot "more" button on the right (the bar itself is the drag handle, cursor `move`). Then the sculptor heading and biography, then the "Description" block for the statue currently in the centre.

**Portrait.** Pinned flush to the right edge of the screen: 40u wide, 39u tall, top at 53% H − 19.5u, no border radius, `overflow: hidden`. The image covers the box, aligned to its top right, so the sitter's shoulder runs off the edge of the screen and the bottom is a straight crop. It is a button (role button, focusable).

**Dock.** Glass pill centred at 77.4% H, padding .7u, gap .7u, four round 3.7u icon buttons: home (active), search, museum (with the saved-count badge at its top right) and profile. Icons are 24-unit line icons at 48% of the button, stroke 2.

**Dots.** Three bars centred at 82% H, gap .8u, each .72u tall and 1.3u wide in `rgba(255,255,255,.55)`; the active one is 9.4u wide and solid white. Width animates over .5s.

**Hint.** At 87.5% H, centred: a small left-right arrow icon and "Drag the statue to turn it". It scales to zero on the first interaction or after 7 seconds.

## 7. Copy

Document title: "Sala Morante — a sculpture gallery you can turn by hand". Meta description: "Walk into Sala Morante: three marble figures by Livio Morante that you can turn, swap and study up close."

**Panel, fixed part**
- Heading: "Livio Morante"
- Paragraph: "Italian sculptor born in the harbour town of Porto Vellano in 1502. Trained in masonry and stone carving from an early age, he developed a reputation for expressive, contemplative figures in marble. Morante worked for civic and religious patrons across northern Italy, and was known for blending rigorous craft with a deep humanism."

**Panel, per statue** (heading "Description", then the meta line "Title, year · Carrara marble · height", then the paragraph)

1. The Lantern Bearer, 1541 · Carrara marble · 2.6 m. "Standing 2.6 metres high, the statue depicts a robed scholar on a journey of knowledge, holding a lantern to symbolise inquiry and a book to represent learning. The work exemplifies Morante's mastery of drapery and his focus on the intellectual life."
2. Brother Reading, 1536 · Carrara marble · 1.9 m. "Carved for the library of a hillside convent, this monk has stopped mid-step to finish a page. Morante left the back of the habit almost flat, because the figure was meant to stand in a niche between two bookcases."
3. The Shepherd of Vellano, 1548 · Carrara marble · 2.2 m. "Morante's last large figure returns to the hills above his home town. The shepherd leans on his crook while a single ewe presses against his leg, a quiet group that the sculptor kept in his own workshop until his death."

**Detail markers** (position as a fraction of the statue's 9:16 frame: x, y)

| Statue | Marker | x, y | Note |
|---|---|---|---|
| 1 | The lantern | .20, .29 | "Six pierced panels, each cut right through the block so that daylight passes between them. It took Morante a winter to hollow it without cracking the arm." |
| 1 | The book | .59, .34 | "Closed and held against the heart. The clasp carries a small compass rose, the mark of the Porto Vellano stonecutters." |
| 1 | The hem | .31, .74 | "A running band of vine leaves, carved no deeper than a fingernail, follows every fold of the cloak down to the base." |
| 2 | The open page | .50, .31 | "The two visible pages are blank. Morante said the reader should decide what a wise man reads." |
| 2 | The rope belt | .56, .60 | "Three knots hang from the cord, undercut so deeply that they stand free of the habit behind them." |
| 2 | The face | .50, .17 | "Eyes lowered, mouth slightly open, as if sounding out a word. The model was the convent's own librarian." |
| 3 | The crook | .74, .14 | "Staff and figure were cut from a single block. The crook is the thinnest piece of marble Morante ever risked." |
| 3 | The ewe | .30, .67 | "Her fleece is drilled, not chiselled: hundreds of shallow holes that catch the light like wool." |
| 3 | The hand | .47, .31 | "One hand gathers the cloak at the chest, a gesture Morante borrowed from the fishermen of his harbour." |

**Sculptor quotes** (shown one at a time, in curly quotes, followed by the attribution line "Livio Morante, workshop notes")
1. "The stone already knows the figure. My work is to stop before I spoil it."
2. "I carve the cloth first. If the folds are honest, the man inside them will be too."
3. "Walk around it. A statue that only speaks from the front is a painting."
4. "Porto Vellano taught me patience. The sea takes a century to round one pebble."

**Other strings**: "Expand View" / "Close View"; "Add to my gallery" / "In my gallery ✓"; menu rows "Listen to the guide" (becomes "Stop the guide" while speaking), "Turn to the front", "Give it a full turn", "Fold the panel" (becomes "Unfold the panel"); search placeholder "Search the room"; empty search result "No figure in this room matches that."; popover headings "My gallery" and "Your visit"; empty gallery note "Nothing here yet. Bring a figure to the centre and press “Add to my gallery”."; settings rows "Turn slowly when idle", "Detail markers", "Follow the pointer" and the slider label "Glass"; hint "Drag the statue to turn it". Accessible labels: the hit area is a slider labelled "Turn the statue" with a value from 0 to 360; cards say "Bring <title> to the centre"; the portrait says "Hear from the sculptor"; its alt text is "Painted portrait of the sculptor Livio Morante holding a mallet and chisel"; dock buttons "Home", "Search", "My gallery", "Visit settings"; back button "Previous figure"; menu button "More".

## 8. Interactions

**Turning the centre statue.** An invisible hit area covers the figure (1.24 × its width, its full height). Pressing on it, or anywhere on the empty room, starts a drag with pointer capture. Horizontal movement turns the statue: one full turn per max(300px, 95% of the statue's height). Velocity is tracked as a running average; on release the statue keeps spinning and decays exponentially (factor e^(−2.6·dt)), capped at 2.2 turns per second; if the pointer rested for more than 90ms before release there is no throw. The mouse wheel or trackpad turns it by delta / 1400 turns. Left and right arrow keys give it a push of half a turn per second.

**Arc handle.** Dragging the handle sets the rotation directly from the pointer's angle around the ellipse (taking the shortest way round), with a smaller throw on release.

**Idle turn.** After 6 seconds without interaction the centre statue starts turning very slowly (.04 turns per second, eased in over 1.5 seconds), unless a tooltip is open. Any interaction resets the timer.

**Side cards.** Hovering a card lifts it .7u and scales it to 1.03 (.5s, cubic-bezier(.3,.9,.3,1)), reveals its label, and makes its statue spin at .16 turns per second; on leave the statue eases round to the nearest front view in .7s. Clicking a card swaps: that statue takes the centre slot and the centre statue takes the card's slot. For .95 seconds all three statue canvases get a transform transition (cubic-bezier(.62,.04,.18,1)) so the two figures fly past each other, changing size on the way; meanwhile the incoming figure makes exactly one extra full turn (eased in and out over .95s) and the outgoing one eases to its front view (.8s). The panel's Description block is replaced and its three lines rise in from below, staggered by 50ms (.6s, cubic-bezier(.2,.8,.2,1)), each clipped by the block. The dots, card labels, save pill and markers update. Input is locked for .98s.

The same swap is triggered by the panel's back button (previous figure), the dots, a search or gallery row, the keys 1, 2, 3 and the up and down arrows.

**Expand View.** Clicking the pill (or pressing E) animates the expand progress from 0 to 1 over 1.25s with a cubic ease-in-out. Driven by that one value: the room canvas scrubs through the dolly clip, so the camera really walks forward and the bench drops out of frame; the centre statue's base moves from 69% H to 84.5% H and its height grows from 42% H to 69% H; the left column slides off to the left (150% of its width), the portrait slides off to the right (150%), the two cards with their statues slide out sideways by 62% W; the pill rises from 20.5% H to 6% H and its label becomes "Close View"; the dock moves down by 15.6% H and the dots by 14.4% H so they stay under the larger statue. Everything stays interactive: the statue can still be turned and the markers still open. Clicking again, or Escape, plays it in reverse.

**Detail markers.** Three round markers (2.6u, white 1.5px ring, `rgba(255,255,255,.22)` fill, 8px backdrop blur, solid white centre dot) sit on the centre statue. They only exist while the statue faces front (within 3.5% of a turn) and no swap is running; they pop in and out with a scale from 0 (.35s, cubic-bezier(.3,1.4,.4,1)). Clicking one fills it white (centre dot turns `#6b665e`) and opens a glass tooltip 30u wide (corner radius 2u, padding 1.6u 1.9u) beside it, on the right when the marker is on the left half of the screen and on the left otherwise, scaling out from the marker (.3s, cubic-bezier(.3,1.2,.4,1)). Clicking the marker again, clicking elsewhere, turning the statue more than 6px or swapping closes it. The markers follow the statue through Expand View.

**Save.** "Add to my gallery" toggles the centre statue in a saved set. Saved state: the pill turns almost solid white with dark text and reads "In my gallery ✓"; the badge on the dock's museum icon pops in (scale from 0, cubic-bezier(.3,1.5,.4,1)) with the count.

**Dock and popover.** One glass popover (40u wide, max 92vw, corner radius 2.6u, padding 1.6u) opens above the dock, growing from its bottom centre (.32s, cubic-bezier(.3,1.2,.4,1)); its bottom edge is 27% H from the bottom of the screen. Home closes everything, leaves Expand View, turns the statue to the front, returns the first statue to the centre, unfolds the panel and puts the left column back. Search shows a rounded search field (4.4u tall, `rgba(255,255,255,.14)` fill) and one row per statue; typing filters the rows against title, description, year and material. My gallery lists the saved statues or the empty note. Profile opens "Your visit": three toggle rows with a small switch (4.4u × 2.5u, knob slides 1.9u and turns dark when on) for the idle turn, the markers and pointer parallax, and a range slider that sets the glass density `--g` from .12 to .70 live. Each statue row has a tiny thumbnail (68×104 canvas) copied from that statue's live WebGL canvas, cropped to its bounding box, plus title and "year · height". Clicking a row swaps that statue in. Clicking the same dock icon again, clicking outside or Escape closes the popover.

**Panel menu and dragging.** The three-dot button opens a small glass menu (23u wide, corner radius 2u) that scales out from its top right corner: listen to the guide (reads the title, year and description aloud with the browser's speech synthesis at rate .96; press again to stop), turn to the front (.6s), give it a full turn (2.6s), fold the panel (hides the biography and description so only the top bar remains). Dragging the panel's top bar moves the whole left column anywhere within -5% to 60% W horizontally and ±30% H vertically.

**Portrait.** Hovering scales the image to 1.035 from its lower right (.7s). Clicking it (or Enter / Space) shows the next quote in a glass speech bubble 27u wide above and to the left of the portrait (corner radii 2.2u except a .5u bottom-right corner, pointing at the sitter), scaling out from its bottom-right corner (.32s, cubic-bezier(.3,1.25,.4,1)); it closes itself after 5.2 seconds.

**Pointer parallax.** The pointer position is smoothed every frame toward its target with a factor of 1 − e^(−5·dt) and written to `--mx` / `--my`. Touch input does not drive it.

**Pills and buttons.** Pills scale to 1.05 on hover and .96 while pressed (.3s, cubic-bezier(.3,1.3,.4,1)); round panel buttons scale to 1.08; dock buttons to 1.1.

**Keyboard summary.** ← → turn; ↑ ↓ previous / next figure; 1 2 3 jump to a figure; E expand; F face front; Escape closes the popover, the menu and the tooltip and leaves Expand View.

All motion is transform-based. No element fades by opacity: things appear by scaling from zero, sliding or being un-clipped.

## 9. One render loop

A single `requestAnimationFrame` loop does everything, with dt capped at 50ms: smooth the pointer; advance the expand tween; for each statue advance its tween, inertia, idle turn or hover spin, and repaint its WebGL canvas only when its frame changed or a newly decoded frame arrived; re-run the layout only while expanding or expanded, otherwise just move the arc handle; show or hide the markers; redraw the room canvas only when it is dirty. The layout function is also run on resize.

## 10. Phone layout (max-width 820px)

- `--u` and `--v` both become .92vh. Statue canvases are 540×960, room frames 1280×720.
- The room is drawn 1.5× larger with its horizon at 43% H so the floor fills the lower screen.
- Centre statue: base at 49% H, height 30% H. In Expand View: base 74% H, height 50% H.
- Cards: 25% W wide, 21u tall, top at 20% H, centres 34.5% W either side of the middle.
- Expand pill at 10.5% H; hint above it at 8u from the top; dots at 58u, moving down 27u in Expand View.
- The left column becomes a bottom sheet: 3% W from both sides, 4u from the bottom, items left-aligned; the panel is limited to 27u tall and scrolls inside; it slides down out of view in Expand View and cannot be dragged.
- The dock sits at the bottom right (3% W, 4u from the bottom), beside the save pill.
- The portrait is small: flush right, top 44u, 34% W wide, 17u tall. The quote bubble is 62% W wide at 6% W from the right, 32u from the top.
- The popover opens 12u from the bottom. Tooltips open below their marker, clamped inside the screen.
- Crossing the 820px breakpoint reloads the page, because the frame sizes change.

## 11. Reduced motion and fallbacks

With `prefers-reduced-motion: reduce`: no clips are loaded, statues stay on their stills, swaps and Expand View happen instantly, the idle turn is off and the CSS transitions on statues, cards, pills and the panel text are removed. Without WebGL the statue canvases stay empty but nothing throws; without speech synthesis the listen row does nothing.

## 12. Checklist

1. At rest, a 1600×900 window shows: the grey gallery with the brown bench at the bottom centre; the Lantern Bearer standing on the floor in the middle with a thin white arc and a round handle under it; Brother Reading in a glass card to its left and the Shepherd in a glass card to its right; the "Expand View" pill above; the smoky glass panel at the left with "Livio Morante", his biography and the Lantern Bearer description; "Add to my gallery" under it; the painted sculptor with his mallet flush against the right edge; the four-icon dock and three dots below the statue.
2. Dragging the statue turns it smoothly through a full 360° with no visible seam and no green fringe, and it coasts after release.
3. Clicking a card makes the two statues fly past each other and trade places in under a second while the incoming one makes one full turn.
4. Expand View walks the camera into the room, not a zoom of a flat picture, and the panels leave sideways.
5. Markers appear only on a front view and each opens its own note.
6. In a window narrower than about 1.4:1 the panel, cards and portrait shrink together and nothing overlaps or is cut by the window edge except the portrait's shoulder, which is meant to run off the right side.
7. No dark overlay sits behind any text, and nothing fades in by opacity.
