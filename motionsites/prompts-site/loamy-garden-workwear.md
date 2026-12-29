# Loamy (loamy-garden-workwear)

Category: Ecommerce | Type: landing | Source: https://motionsites.ai/design/loamy-garden-workwear

# LOAMY: a garden workwear shop you take off the rail

Build a two-section shop page for a fictional garden workwear label called **LOAMY**. Section one, **The Shed**, is a clothes rail: garments hang from it, sway like real clothes, and one click takes a piece down to full height with its details. Section two, **The Looks**, is a line of walking models: the front one is large, the two beside it small, and the outfit they wear hangs on a second rail next to them. Everything can be added to a canvas tote that rises from the floor, receives the clothes one by one, and flies into the counter in the navbar.

All motion is still cut-out images moved by code. There is no video, no 3D and no animation library. Use plain HTML, CSS and JavaScript.

- Page title: "LOAMY | Garden workwear"
- Meta description: "Garden workwear you take down from the rail, turn over and drop into the tote."
- Favicon: inline SVG, 32 x 32, red `#b3121d` square with a white L drawn as a 5 px stroke, path `M11 7v18h11`

## 1. Colour, type, units

| Token | Value |
|---|---|
| Page background, both sections and navbar | `#ece8e6` |
| Ink, all text, buttons, labels | `#12161c` |
| Accent, tote counter, active buttons, VIEW and ADD labels | `#b3121d` |
| Button hover | `#343a44` |
| Hairlines | ink at 50% |

**One font: Archivo variable**, width axis 62% to 125%, weight 400 to 800. File: https://fonts.gstatic.com/s/archivo/v25/k3kQo8UDI-1M0wlSfdnoLg.woff2 (or https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap). Declare `font-stretch: 62% 125%` in the font-face. The whole look comes from two extremes of the same family: very condensed headlines and very wide small capitals.

**Unit.** The design frame is 1440 x 900. `u = min(100vw / 1440, 100svh / 900)`. Every number followed by "u" is multiplied by it. Side margin is 45u.

**Small caps style ("cap").** Width 125%, weight 600, max(11px, 11.5u), letter-spacing .11em, line-height 1.65, uppercase.

**Button style.** Ink fill, white text, square corners, width 125%, weight 700, max(11px, 12.5u), letter-spacing .1em, height max(32px, 50u), background transition .25s. While adding, the fill is accent. The outline version is a 1px ink border that fills with ink on hover.

**Size buttons.** Square, 1px ink border at 70%, width 115%, weight 600, max(11px, 11.5u). The chosen one is filled ink with white text. Clicking another selects it.

No other decoration: no cards, no rounded boxes, no divider under the navbar, no floor line.

## 2. Assets

Ten transparent WebP sheets. Load them with CORS enabled. Crop boxes further down are [left, top, right, bottom] in the pixel size given here.

| Sheet | Pixel size | Link |
|---|---|---|
| **ga** Garments A, front | 3504 x 2336 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_130948_bc466fe1-ce2e-430e-bf6e-50381327a43b.png&w=3504&q=85 |
| **gb** Garments B, front | 3504 x 2336 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_130951_8ce94d2a-18ee-46af-b287-38478a7e0a47.png&w=3504&q=85 |
| **ba** Garments A, back | 3504 x 2336 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131118_991d8284-5a8b-425d-b3de-e01161e9d6a3.png&w=3504&q=85 |
| **bb** Garments B, back | 3504 x 2336 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131121_da210fad-d671-484e-a3e2-4f6f6b40cdf6.png&w=3504&q=85 |
| **fa** Models A, front | 2048 x 1360 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_130943_493674f4-44d7-4a74-9681-2cf6f90a336c.png&w=2048&q=85 |
| **fb** Models B, front | 2048 x 1360 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_130945_2fe530c0-6270-422e-b44b-fc133544ac65.png&w=2048&q=85 |
| **ka** Models A, back | 2048 x 1360 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131106_caf99e42-7b0a-4b59-a16f-b3921929965c.png&w=2048&q=85 |
| **kb** Models B, back | 2048 x 1360 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131114_7cec8160-de6c-4427-887c-ced10275c8ca.png&w=2048&q=85 |
| **to** Tote, empty wooden hanger, clip hanger | 2048 x 1360 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_130958_05ee5ac8-a91c-4e8d-8da1-49886d208b35.png&w=2048&q=85 |
| **bu** Twelve folded bunches | 2048 x 1360 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131128_9b5c56dd-1939-4ae5-b02c-48a090535321.png&w=2048&q=85 |

For the four garment sheets the same link with `w=1752` returns a half-size version. Use it for the first paint of the rail and on phones.

**Loading.** Fetch and cut the sheets in a Web Worker (`createImageBitmap`, then an OffscreenCanvas per crop sized to its on-screen height x device pixel ratio, ratio capped at 2) and send the bitmaps back. If the worker is refused, do the same on the page. Order: half-size front garments first, start the entrance as soon as they are ready, then models front, tote, bunches, full garments front and back, models back. Each garment on the page is a small canvas painted from its bitmap, with its soft shadow drawn in once: rgba(40,28,24,.26), blur 11u, offset 3u right and 7u down. Nothing may decode in the middle of a move. If a larger bitmap arrives while a piece is open, repaint it sharper in place. If images are slow, start the entrance anyway after 6 s.

## 3. Navbar (fixed, both sections)

Height 74u, background the page colour, padding 0 45u, z-index above everything except the cursor label.

- Left: **LOAMY**, width 62%, weight 800, 34u, letter-spacing -.025em. Links to the top.
- Right: cap text **TOTE**, then .8em gap, then a red 2.1em square with the white count, starting at **4**. After 34u, a menu button: two 1.5px ink lines, 34u wide (min 28px), 8u apart.
- Clicking the menu turns the two lines into a cross in .35s and drops an ink panel from under the navbar at the right margin (fades .25s, moves down 8px): **The Shed** and **The Looks**, white, width 62%, weight 700, max(24px, 30u), hover `#ff9a94`. Links scroll smoothly. A click anywhere or Esc closes it.

## 4. Section one: The Shed (100svh)

**Rail.** A full-width metal bar at 152u from the top, max(3px, 4u) high, vertical gradient `#b9b6b5` to `#77787a` at 45% to `#4e5154`.

**Twelve garments** hang from it, hooks 4u above the bar's top edge, first one at the 45u margin. Heights are in the table. The gap between them is (page width - 45u - 48u - total width of the first eight) / 8, at least 6u, so eight are fully in view and the ninth peeks in at the right edge.

**Headline.** **The Shed**, centred, 34u from the bottom, width 62%, weight 700, 196u, line-height .86, letter-spacing -.035em.

**Bottom left** (45u margin, 46u from the bottom), cap: "PLANTING OUT, 2027" / "NINE ORCHARD ROW, THORNBY".

**Bottom right**, right aligned, cap: "PICK A PIECE TO LIFT IT CLEAR." / "TURN IT TO SEE THE SEAMS." / "PULL THE RAIL TO SEE WHAT ELSE."

### Garments, left to right

Prices are written "€290". "/" marks a line break. Clip values are on a scale where the garment box is 460 wide.

**1. Chore Coat** · Coats · €290 · 100% cotton · sizes XS S M L (selected M)
- Material line: "Olive cotton canvas, roomy cut, / three patch pockets, horn buttons"
- Text: "A hardwearing coat for wet mornings, / in a canvas that softens with use."
- Short text for section two: "Durable cotton canvas. Roomy fit, working pockets."
- Rail height 252u. Front box ga [196, 44, 972, 1080], back box ba [192, 28, 968, 1080]
- Hanger clip: neck left 191, right 268, side low 108, centre 92

**2. Clay Overshirt** · Shirts · €165 · 100% cotton · sizes S M L XL (selected M)
- Material line: "Brushed cotton twill, straight cut, / chest pocket, curved hem"
- Text: "An easy layer for cool evenings, / dyed the colour of a flowerpot."
- Short text for section two: "Brushed cotton twill. Straight cut, curved hem."
- Rail height 252u. Front box ga [1388, 44, 2112, 1080], back box ba [1376, 28, 2124, 1092]
- Hanger clip: neck left 191, right 270, side low 117, centre 96

**3. Allotment Dungaree** · Dungarees · €245 · 100% cotton · sizes XS S M L (selected M)
- Material line: "Washed denim twill, relaxed cut, / utility pockets, adjustable straps"
- Text: "A hardwearing dungaree for garden work, / in a washed denim that softens with use."
- Short text for section two: "Washed denim twill. Relaxed, with utility pockets."
- Rail height 405u, tall piece. Front box ga [2736, 20, 3104, 1128], back box ba [2728, 12, 3112, 1132]
- Hanger clip: polygon 88 167, 121 152, 152 230, 183 300, 273 300, 300 235, 333 152, 367 165, 362 215, 330 300, 460 300, 460 1385, 0 1385, 0 300, 122 300, 98 215

**4. Bench Apron** · Aprons · €95 · 100% cotton · sizes ONE TALL (selected ONE)
- Material line: "Heavy cream canvas, leather strap, / two deep pockets, long ties"
- Text: "A long apron for potting and pruning, / with room for twine and a trowel."
- Short text for section two: "Heavy cream canvas. Leather strap, deep pockets."
- Rail height 330u, tall piece. Front box ga [360, 1200, 812, 2296], back box ba [352, 1196, 816, 2300]
- Hanger clip: polygon 0 300, 20 270, 60 225, 135 232, 140 200, 175 138, 181 165, 163 268, 306 268, 306 225, 287 140, 318 185, 342 270, 460 300, 460 1116, 0 1116

**5. Striped Shirt** · Shirts · €115 · 100% cotton · sizes XS S M L (selected S)
- Material line: "Striped cotton poplin, easy cut, / button-down collar, one pocket"
- Text: "A light shirt for hot greenhouses, / cut long enough to stay tucked in."
- Short text for section two: "Cotton poplin. Breathable, easy movement."
- Rail height 257u. Front box ga [1388, 1204, 2116, 2276], back box ba [1384, 1196, 2116, 2284]
- Hanger clip: neck left 187, right 271, side low 118, centre 90

**6. Moss Trouser** · Trousers · €185 · 100% cotton · sizes 34 36 38 40 (selected 38)
- Material line: "Dense cotton drill, wide leg, / double pleats, side pockets"
- Text: "A wide trouser that bends when you do, / pleated at the waist for easy kneeling."
- Short text for section two: "Dense cotton drill. Pleated, with a wide leg."
- Rail height 345u, tall piece. Front box ga [2664, 1180, 3176, 2296], back box ba [2656, 1176, 3184, 2300]
- Hanger clip: flat cut at y 113

**7. Quilted Vest** · Vests · €175 · Cotton, wool fill · sizes XS S M L (selected S)
- Material line: "Diamond quilted cotton, light fill, / corduroy binding, two pockets"
- Text: "A warm layer that leaves arms free, / for digging on a frosty morning."
- Short text for section two: "Diamond quilted cotton. Light, with a warm fill."
- Rail height 232u. Front box gb [392, 20, 1020, 1056], back box bb [388, 20, 1020, 1056]
- Hanger clip: neck left 165, right 297, side low 150, centre 116

**8. Cream Jumper** · Knitwear · €160 · 100% lambswool · sizes S M L XL (selected M)
- Material line: "Undyed lambswool, relaxed cut, / ribbed collar, cuffs and hem"
- Text: "A soft jumper in its natural colour, / knitted thick enough for March."
- Short text for section two: "Undyed lambswool. Relaxed, with ribbed cuffs."
- Rail height 254u. Front box gb [1360, 20, 2136, 1072], back box bb [1360, 20, 2144, 1068]
- Hanger clip: neck left 183, right 280, side low 117, centre 93

**9. Canvas Trouser** · Trousers · €195 · 100% cotton · sizes 34 36 38 40 (selected 38)
- Material line: "Sturdy cotton canvas, wide leg, / front pleats, turn-up length"
- Text: "A sturdy trouser for muddy borders, / long enough to turn up twice."
- Short text for section two: "Sturdy cotton canvas. Relaxed, wide leg."
- Rail height 340u, tall piece. Front box gb [2540, 28, 3068, 1120], back box bb [2532, 20, 3072, 1124]
- Hanger clip: flat cut at y 121

**10. Field Jacket** · Coats · €320 · Waxed cotton · sizes S M L XL (selected M)
- Material line: "Waxed navy cotton, corduroy collar, / four flap pockets, storm cuffs"
- Text: "A waxed jacket for all-day drizzle, / and it gets better every season."
- Short text for section two: "Waxed navy cotton. Four pockets, cord collar."
- Rail height 264u. Front box gb [232, 1156, 1152, 2244], back box bb [236, 1148, 1156, 2244]
- Hanger clip: neck left 203, right 266, side low 92, centre 78

**11. Ochre Cardigan** · Knitwear · €210 · 100% lambswool · sizes XS S M L (selected M)
- Material line: "Chunky lambswool rib, easy cut, / two pockets, horn buttons"
- Text: "A chunky cardigan for the last light, / with pockets for seed packets."
- Short text for section two: "Chunky lambswool rib. Easy, with two pockets."
- Rail height 260u. Front box gb [1336, 1156, 2160, 2232], back box bb [1328, 1148, 2168, 2232]
- Hanger clip: neck left 183, right 276, side low 118, centre 92

**12. Kneeler Trouser** · Trousers · €190 · Cotton moleskin · sizes 30 32 34 36 (selected 32)
- Material line: "Charcoal moleskin, straight leg, / patch pockets, doubled knees"
- Text: "A tough trouser with doubled knees, / made for time spent on the ground."
- Short text for section two: "Charcoal moleskin. Straight, with doubled knees."
- Rail height 350u, tall piece. Front box gb [2544, 1156, 3068, 2296], back box bb [2540, 1148, 3072, 2296]
- Hanger clip: flat cut at y 119

The hanger clip removes the hanger from the image when the garment flies away. For a neck, cut away the area between left and right down to "side low" at the edges and "centre" in the middle, as a soft V. For trousers, cut everything above the given height. For the dungarees and apron use the polygon.

### Pendulum physics

Every garment pivots at its hook (transform-origin 50% 0). Per frame: angular velocity += (-68 x angle - 7.2 x velocity + push) x dt, angle += velocity x dt, limited to 11 degrees either way. It settles by itself in about a second and then stops completely.

- **Mouse passing over a garment** pushes it: velocity += clamp(-horizontal movement in px, -26, 26) x 1.5.
- **The rail moving** pushes all of them: push = clamp(rail speed in u per second x .62, -520, 520), so they lean behind the drag by up to about 9 degrees and swing back.

### Dragging the rail

Drag, swipe or scroll sideways to reach the last four pieces. A drag starts after 6px. The target follows the pointer x 1.15 and stops at both ends. While dragging, the position closes in by 1 - e^(-26 dt) per frame, otherwise by 1 - e^(-14 dt). On release it keeps its speed, decaying by e^(-3.4 dt). Left and right arrow keys move it by 260u. Vertical scrolling always scrolls the page. A drag never counts as a click.

### Taking a piece down (click, tap or Enter), 1.02 s in total

1. The headline and both bottom texts fade out in .34s, starting at .02s.
2. The other garments fade to 20% in .38s, and to 7% where they sit behind the details column. The bar fades to 35%.
3. The details and "HANG IT BACK" fade in over .32s, starting at .1s.
4. At .3s the piece leaves the rail and grows for .72s, curve (.36,0,.1,1), leaning up to 5 degrees on the way, then gives one small swing. It ends centred at 29.2% of the page width, 610u high with its hook at 112u, or 716u high with its hook at 100u for the tall pieces.

**Details column**, right margin 45u, top 174u, 404u wide: category (cap), name (width 62%, weight 700, 50u, letter-spacing -.025em, margins 12u and 18u), material line (cap), price (weight 700, 20u, 20u above and below), text (16u, line-height 1.5), composition (cap, 1px line under it), "SIZE" (cap) and the size buttons (39u x 36u, 9u gaps). Then two buttons side by side, 1.28 to 1, 13u apart: **ADD TO TOTE** (filled) and **SEE THE BACK** (outline). Under them, cap: "DRAG SIDEWAYS TO FLIP THE GARMENT." / "ESC PUTS IT ON RAIL."

**HANG IT BACK**: cap with a 1.5px underline, right margin, top 88u. Turns accent on hover.

**Turning it.** Click the piece, drag it sideways, or press SEE THE BACK. In .24s the front cross-fades to the back while the garment blurs up to 5u in the middle and clears again; the hook stays put. The button then reads SEE THE FRONT.

**Hanging it back** (button, Esc, or a click on empty space): the details fade out and the rail returns in .4s. At .34s the piece shrinks back to its own place for .6s, same curve, and swings when it lands. The headline and texts return in .3s, starting at 1.02s. It waits until the tote has left.

## 5. The tote (both sections)

Sheet **to**: tote box [72, 16, 976, 1324], empty wooden hanger [1092, 128, 1976, 660], clip hanger for trousers [1124, 820, 1944, 1240]. The word **LOAMY** is live text on the tote: width 62%, weight 800, 27% of the tote's width, letter-spacing -.03em, centred, its top at 63% of the height, ink at 93%.

The tote is drawn twice with the clothes between the two copies. The front copy has the inside of the bag and the holes around the handles cut out, so clothes really go into it. The rim is at 39.2% of its height.

Sequence after a click on ADD:

1. The button turns accent and reads **ADDING**.
2. At .12s the tote rises from below the floor for .62s with a small overshoot, curve (.32,.06,.3,1.09), turning from -13 degrees to straight.
3. At .38s the garment slips off its hanger and flies to the tote for .56s in a low arc (up to 70u), tilting up to 15 degrees and shrinking to 84% of the tote's width. **The empty hanger stays on the rail.** Trousers leave the clip hanger.
4. It hangs above the rim for .26s, then drops in over .4s, folding as it goes. In the last third it becomes a folded bunch showing above the rim, and the tote squashes by 1.2%.
5. With several pieces, each starts .5s after the one before, and its bunch replaces the last.
6. The button reads **ADDED**. After 1.1s the tote flies to the counter in the navbar for .42s, shrinking to 12% and fading at the end. The number goes up and pops from 1.35 to 1 in .35s.
7. The garment drops back onto its hanger in .45s and swings. The button returns to its first label.

A second click while the tote is busy is queued and never lost. The same piece can't be added twice at once.

Tote size and place: in section one 348u high, centred at 54.5% of the page width, standing 46u above the bottom. In section two 300u high, centred at 77.5% of the model stage, standing on the models' floor.

**Bunch boxes** (sheet **bu**, garment 1 to 12): [12, 124, 504, 420] [520, 120, 1016, 416] [1032, 124, 1528, 416] [1544, 120, 2036, 428] [12, 560, 504, 852] [524, 588, 1012, 856] [1032, 556, 1524, 852] [1544, 572, 2040, 852] [12, 1020, 504, 1280] [524, 988, 1016, 1280] [1032, 996, 1528, 1280] [1544, 1028, 2036, 1284]. Each is 74% of the tote's width, its bottom at 53.5% of the tote's height.

## 6. Section two: The Looks (100svh)

**Model stage**, left: page width - 635u. Three models stand on one invisible floor line 54u above the bottom, each with a soft oval shadow under the feet and no line.

- Front model: 742u high, centred at 48.5% of the stage.
- Side models: 56% of that size, 33.6% of the stage's width to the left (x 1.02) and right (x .98).

**Panel**, right margin 45u, top 112u, 550u wide, down to 42u above the bottom:

1. Cap: "ON THIS PLOT" / "THREE PIECES · SEEN ON HER" (TWO or THREE, HER or HIM), then a 1px line with 14u above and 16u below.
2. One column per piece, 22u apart: name (width 62%, weight 700, 25u, turns accent while the column or its garment is hovered), short text (12.5u, two lines), price (17u, weight 700), size buttons (33u), **ADD** button (42u high).
3. A second rail, max(2px, 3u), gradient `#b9b6b5` to `#5e6164`, with the same pieces hanging in line with their columns. They sway on hover, and clicking one adds it.
4. **ADD THE WHOLE KIT**, full width, 54u high, text left. On the right the full sum struck through at 60%, then the bundle price: sum x .93 rounded to the nearest 5, for example ~~€600~~ €560. It sends every piece, one after another.

### The six looks, in order

1. Woman in a chore coat, striped shirt and canvas trousers, carrying a watering can. Pieces: Chore Coat, Striped Shirt, Canvas Trouser. Front fa [72, 40, 632, 1320], body centre x 405. Back ka [140, 32, 720, 1332], body centre x 372.
2. Man in a clay overshirt and canvas apron, carrying a trowel. Pieces: Clay Overshirt, Bench Apron. Front fa [1412, 52, 1916, 1316], body centre x 1650. Back ka [1384, 32, 1892, 1332], body centre x 1652.
3. Woman in a quilted vest, cream jumper and moss trousers, carrying a basket. Pieces: Quilted Vest, Cream Jumper, Moss Trouser. Front fb [48, 20, 608, 1340], body centre x 398. Back kb [132, 16, 668, 1340], body centre x 356.
4. Man in a waxed field jacket, cream jumper and kneeler trousers, with a garden fork. Pieces: Field Jacket, Cream Jumper, Kneeler Trouser. Front fb [752, 8, 1272, 1340], body centre x 1030. Back kb [744, 8, 1284, 1340], body centre x 1000.
5. Woman in an ochre cardigan, striped shirt and moss trousers, carrying a potted herb. Pieces: Ochre Cardigan, Striped Shirt, Moss Trouser. Front fb [1440, 32, 1928, 1340], body centre x 1675. Back kb [1412, 28, 1916, 1340], body centre x 1676.
6. Man in denim dungarees and a cream jumper, carrying seedlings. Pieces: Allotment Dungaree, Cream Jumper. Front fa [796, 40, 1248, 1316], body centre x 1024. Back ka [784, 28, 1240, 1332], body centre x 1012.

Place each model by its body centre, not by its box, so props such as the fork or the basket never push it sideways. The back image is drawn 1.2% taller.

### Changing the look, .8 s

- The whole line moves one place to the left. The next model grows from 56% to full size at the centre while the front one shrinks to the left. One curve for the whole line: 60% (.36,0,.1,1) plus 40% (.45,0,.3,1).
- The arriving model blurs up to 7u halfway through and is sharp on arrival. The leaving one blurs up to 2.4u.
- The outer left model fades out in place while a new one fades in on the right. They never cross the stage.
- The old clothes fall off the panel's rail in .36s and disappear behind the button. The new ones drop in from above the rail in .5s each, curve (.34,.08,.22,1), starting at .22s and .09s apart, and swing when they land.
- The panel's text fades out, changes and fades in within .36s.

**It runs by itself.** Each look holds 1 s, then the next one comes, endlessly. It only runs while the section is on screen. It waits while the mouse is over the panel, while a model is turned round and while the tote is busy. After any manual use it starts again in 2.5 s.

**By hand.** Click a side model to bring it forward, drag or swipe the stage, scroll sideways, or use the arrow keys. While dragging, the line follows the pointer; past 16% it goes on, otherwise it returns, in .55s. A click or swipe made during a change is played right after it. Click the front model to turn it round with the same .24s blurred swap, and again to turn it back.

## 7. Cursor label (mouse only)

A 68px round label trails the pointer (closing in by 1 - e^(-13 dt) per frame). The normal cursor stays visible. White text, width 125%, weight 700, 11px, letter-spacing .09em. It fades in .25s and changes with what is under the mouse:

| Under the mouse | Label | Colour |
|---|---|---|
| A garment on the rail, or a side model | VIEW | accent |
| Empty rail or stage | DRAG | ink |
| The open piece, or the front model | TURN | ink |
| A garment on the panel's rail | ADD | accent |
| Navbar, text, buttons | none | |

## 8. Entrance

When the first images are ready, the garments drop onto the rail from above the screen, .9s each, curve (.34,.08,.22,1), starting at .1s and .075s apart from left to right, and swing as they land. The headline and bottom texts fade in over .6s, starting at .75s.

## 9. Phones and tablets

Use the compact layout below 820px wide, on any upright screen, and below 520px high. There `u = max(.86px, min(100vw / 390, 100svh / 780))` and the margin is 18u. Cap text is max(11px, 10.5u) with .08em spacing.

- **Navbar** 58u, logo 30u.
- **The Shed:** at least one screen or 700u high. The rail is 96u from the top, up to 60u lower on taller screens. Garments are 78% of their size with 12u gaps, so about two and a half show. A black pill under the clothes reads "← DRAG TO SEE THE FULL RAIL →" and fades for good after the first drag. Headline 126u, 92u from the bottom. Bottom texts max(11px, 8.6u), width 105%, 20u from the bottom, the left one at most 37% wide.
- **Open piece:** centred, 300u high (332u for tall ones). The details sit below it from 442u, up to 420u wide: name 38u, text 13u. The line about dragging and Esc is hidden. The section grows if the text needs it.
- **The Looks:** one column. Stage 470u high, floor at 456u, front model 376u, side models 56%, up to 190u to each side. Then the caption, the hanging clothes (232u), the columns 10u apart, and the kit button. Buttons are at least 36px high and size buttons at least 24px wide.
- **Swipes:** sideways moves the rail or the looks, vertical scrolls the page.
- Below 375px wide the address line is hidden. Below 351px the panel margins are 8px and the column gaps 3px.

There must be no sideways page scroll at any width from 320 to 2560px, no text under 11px and no overlapping text.

## 10. Accessibility and reduced motion

- Every garment and model is a real button with a name. Enter and Space work. Focus is a 2px accent outline, 3px away. Focusing a garment brings it into view.
- The count is announced politely. Size buttons report their pressed state. The menu button reports whether it is open.
- With reduced motion: no entrance, no swaying, no autoplay, and every change is instant.

## 11. Smoothness

Move everything with transforms and opacity only, on one shared animation loop that stops when nothing moves. Cap the time step at 34 ms. One move is one curve, never two halves. Rebuild the layout after a real resize, but not in the middle of a move.
