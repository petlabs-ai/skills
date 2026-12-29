# Orvel (oval-fragrance-store)

Category: Ecommerce | Type: landing | Source: https://motionsites.ai/design/oval-fragrance-store

# ORVEL: Oval Fragrance Store

Build a one-page fragrance store called **ORVEL** with three connected views: **Categories**, **Products** and **Product**. Every photo sits in a tall oval, and one thin line carries the visitor from view to view. The mood is quiet and editorial: a flat pale page, large serif capitals and nothing decorative. The page itself never scrolls; only the product grid and the product page scroll inside their own areas. Use plain HTML, CSS and JavaScript with no animation library. There is no video and no 3D.

---

## 1. Assets

Six 1360 × 2048 photo sheets, each a 2 × 2 grid of four portrait photos, and one large single photo. All photos already have a plain blush background that matches the oval colour.

| Name | Contents by cell (0 top left, 1 top right, 2 bottom left, 3 bottom right) | URL |
|---|---|---|
| b1 | Bottles: rose, cedar, iris, orange | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141717_255998d1-bca5-4f3c-b1e6-95251e4dc5e6.png&w=1360&q=85 |
| b2 | Bottles: fig, peony, violet, sandalwood | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141720_75731872-b218-4c50-aaff-e91b78d67509.png&w=1360&q=85 |
| b3 | Bottles: vetiver, lemon, neroli oil, vanilla oil | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141722_2791536f-8ab6-4cf0-8e6b-d91bdc94f79d.png&w=1360&q=85 |
| i1 | Ingredient close-ups, same order as b1 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141945_59aa5714-813c-4675-bab5-bee200936477.png&w=1360&q=85 |
| i2 | Ingredient close-ups, same order as b2 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141948_cec2bc09-deaa-4e0e-901e-13a9dbf0d85d.png&w=1360&q=85 |
| i3 | Ingredient close-ups, same order as b3 | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141951_ca31af0a-4cdf-4337-aa63-c2069adc9218.png&w=1360&q=85 |
| hero | The fig bottle alone, for the large product oval | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141725_b00649df-57c0-4de1-9c2b-13bad80bf7b2.png&w=1360&q=85 |

**Placing a photo.** Use a CSS background at 200% × 200% size. Position is 0% or 100% on each axis, by cell. The photo layer fills the oval, then gets its own zoom and shift (listed with each product; shifts are fractions of the oval's own width and height). Every ingredient photo uses zoom 1.04 and shift down 2%. The large fig photo is drawn at 100% × 100% with zoom 1.04 and shift up 2%.

**Tab icon:** an inline SVG ellipse, 20 × 30 in a 32 × 32 box, filled `#6C533D`.

## 2. Fonts

| Font | Weight | Used for | File |
|---|---|---|---|
| Cinzel | 500 | Category words, curved product names, price on the product page | https://fonts.gstatic.com/s/cinzel/v26/8vIU7ww63mVu7gtR-kwKxNvkNOjw-uTnfY3lDQ.woff2 |
| Hanken Grotesk | 500 | Everything else | https://fonts.gstatic.com/s/hankengrotesk/v12/ieVq2YZDLWuGJpnzaiwFXS9tYvBRzyFLlZg_f_NcgWZq5vBM.woff2 |

All text is uppercase. Load both with `font-display: block`.

## 3. Colours

| Role | Hex |
|---|---|
| Page | `#F7F2EF` |
| Oval behind each photo | `#E6D0C8` |
| Display type, Add to cart button, small headings, focus ring | `#6C533D` |
| Interface text, lines, pill outlines | `#241B15` |
| Scrollbar thumb | `#D3BBB0` |
| Colour a returning view starts from | `rgb(165,141,128)` |
| Ring cursor outline | `#8B8078` |
| Ring cursor fill while pressed | `rgba(200,185,176,.55)` |

No shadows and no gradients.

## 4. Scale

Three layouts, chosen by window size (W × H):

- **Wide:** W ÷ H is 1.12 or more. One unit `u` = the smaller of W/1440 and H/848. Horizontal positions scale by `X` = W/1440, so the layout always reaches both edges.
- **Tablet:** not wide, and W is 600 or more.
- **Phone:** everything else.

Recalculate everything 60 ms after a resize, waiting for any running transition to finish. All sizes below are for the wide layout at 1440 × 848 unless stated.

## 5. Content

**Categories**, in order, each with its left and right product and its four sub-filters:

| Word | Left | Right | Sub-filters |
|---|---|---|---|
| NEW IN | 2 | 6 | IRIS, VIOLET, FIG, LEMON |
| GIFTS | 4 | 5 | FIG, PEONY, ROSE, VANILLA |
| FLORAL (start) | 0 | 1 | ROSE, IRIS, PEONY, VIOLET |
| WOODY | 7 | 8 | CEDAR, VETIVER, FIG, SANDALWOOD |
| CITRUS | 3 | 9 | ORANGE, LEMON, NEROLI |
| OILS | 10 | 11 | NEROLI, VANILLA, ROSE, CEDAR |

**Products.** A slash in the copy is a line break.

| # | Name | Family | Price | Tags | Notes | Copy | Photo | Zoom, x, y |
|---|---|---|---|---|---|---|---|---|
| 0 | GARDEN ROSE AND PALE MUSK | floral | $220 | ROSE | ROSE, MUSK, PEAR | A CLEAR MORNING ROSE, / STILL COOL FROM THE NIGHT, / RESTING ON PALE MUSK / AND A LITTLE GREEN PEAR. | sheet 1 cell 0 | 1.2, 0, -.03 |
| 1 | SPLIT CEDAR AND DRY AMBER | woody | $280 | CEDAR | CEDAR, AMBER, RESIN | DRY CEDAR, FRESHLY SPLIT, / WARMED BY SLOW AMBER / AND A THREAD OF RESIN / THAT STAYS UNTIL EVENING. | sheet 1 cell 1 | 1.1, 0, -.01 |
| 2 | DUSK IRIS AND COLD SLATE | floral | $240 | IRIS | IRIS, SLATE, SMOKE | POWDERED IRIS AT DUSK / OVER COOL, WET SLATE, / WITH A FAINT LINE OF SMOKE / TO KEEP IT QUIET. | sheet 1 cell 2 | 1.2, .02, -.03 |
| 3 | BITTER ORANGE AND HONEY | citrus | $200 | ORANGE | ORANGE, HONEY, CLOVE | BITTER ORANGE PEEL, / BRIGHT FOR THE FIRST HOUR, / THEN SLOWLY ROUNDED OUT / BY HONEY AND SOFT CLOVE. | sheet 1 cell 3 | 1.2, 0, -.02 |
| 4 | SUN-RIPENED FIG AND CEDAR | floral | $260 | FIG, ROSE, CEDAR | FIG, CEDAR, ROSE | A LUSH, EARTHED FLORAL / WHERE SUN-RIPENED FIG MELTS / INTO WARM CEDAR, SOFTENED / BY A QUIET ROSE. | sheet 2 cell 0 | 1.2, 0, -.02 |
| 5 | SOFT PEONY AND PINK SALT | floral | $230 | PEONY | PEONY, SALT, LYCHEE | FULL PEONY PETALS / LIFTED BY A PINCH OF SALT, / SWEET ONLY AT THE EDGES, / CLEAN ALL THE WAY DOWN. | sheet 2 cell 1 | 1.2, -.02, -.02 |
| 6 | WILD VIOLET AND WET STONE | floral | $290 | VIOLET | VIOLET, STONE, MOSS | WILD VIOLETS AFTER RAIN, / GROWING CLOSE TO STONE, / WITH DARK MOSS BELOW / AND COLD AIR ABOVE. | sheet 2 cell 2 | 1.2, 0, -.02 |
| 7 | WARM SANDALWOOD AND MILK | woody | $270 | SANDALWOOD | SANDALWOOD, MILK, TONKA | CREAMY SANDALWOOD / STIRRED INTO WARM MILK, / WITH A GRAIN OF TONKA. / CLOSE TO THE SKIN. | sheet 2 cell 3 | 1.2, .03, -.02 |
| 8 | SMOKED VETIVER AND EARTH | woody | $250 | VETIVER | VETIVER, EARTH, PEPPER | ROOTS PULLED FROM DRY EARTH, / SMOKED OVER A LOW FIRE / AND FINISHED WITH PEPPER. / DEEP, BUT NEVER HEAVY. | sheet 3 cell 0 | 1.16, .02, -.06 |
| 9 | LEMON GROVE AND SEA LIGHT | citrus | $210 | LEMON | LEMON, SALT, THYME | A LEMON GROVE AT NOON, / WITH THE SEA JUST BEHIND IT. / SHARP PEEL, SALTED AIR / AND A TOUCH OF THYME. | sheet 3 cell 1 | 1.2, .02, -.04 |
| 10 | NEROLI BLOSSOM BODY OIL | oils | $160 | NEROLI | NEROLI, ALMOND, TEA | WHITE NEROLI BLOSSOM / PRESSED INTO ALMOND OIL. / WARM IT IN YOUR HANDS, / THEN LET IT SETTLE. | sheet 3 cell 2 | 1.16, .04, 0 |
| 11 | BLACK VANILLA AND SILK OIL | oils | $180 | VANILLA | VANILLA, SILK, RUM | BLACK VANILLA PODS / STEEPED FOR NINETY DAYS / IN A LIGHT, DRY OIL / THAT FEELS LIKE SILK. | sheet 3 cell 3 | 1.2, -.02, -.05 |

**Page title:** ORVEL Fragrance Library. **Description:** A quiet fragrance store where every bottle sits in an oval and opens to show what it is made of.

## 6. Parts shared by all views

**Navbar.** Transparent, over everything, text centred 40u from the top (at least 20 px). Left, 52X from the edge: `ORVEL`, letter-spacing .33em. Right, 30X from the edge: `MENU` and `CART`, 64u apart. Text is 24u (at least 12 px), line height 1.2, letter-spacing .13em. ORVEL and MENU both open Categories.

**Hairline.** 1 px, ink at 72% opacity, from .62 × the side margin to the same distance from the right edge. It is two pieces with an optional gap between them. It sits above the page colour but behind ovals and words. It moves between views and never fades out while moving down.

**Filter.** Centred at the bottom, its middle at 5.85% of H from the bottom edge. Three buttons, 32u apart: `FLORAL`, `ALL`, `WOODY`. Each is 45u high (at least 30 px) with 36u side padding. One pill outline (1 px ink, fully rounded) sits round the active button and slides to the next: x and width, .6 s, *slide* curve. It is hidden on the Product view.

**Ring cursor** (mouse only; hide the system cursor). A 44u circle (at least 30 px) with a 2 px outline and no fill. It follows the pointer by closing the gap with a .045 s time constant. While pressed it fills and shrinks 14%. While the wheel turns it stretches into an upright capsule, 55% taller and 8% narrower, and returns 190 ms after the last wheel event. Shape changes use a .07 s time constant.

**Focus.** 2 px `#6C533D` outline, 4 px away. Ovals keep an oval outline.

### The oval

A true ellipse (50% radius, not a capsule) that clips two photo layers: the bottle on the front and the ingredients on the back. Below it, centred, the price: 24u text, letter-spacing .11em, its middle 13u + 6 px + half the oval height below the centre. The whole oval is one button labelled with name and price.

**Hover (mouse) or keyboard focus.** The oval turns like a coin, top to bottom:

1. The whole disc, photo included, squashes vertically to 1.2% of its height in .25 s. Curve: exponential ease-in, `(e^(5.3(x−1)) − e^(−5.3)) / (1 − e^(−5.3))`. Width never changes.
2. At the flat moment the photo swaps from bottle to ingredients.
3. It opens from 20% to 100% in .42 s. Curve: exponential ease-out, `(1 − e^(−6.4x)) / (1 − e^(−6.4))`.
4. From the first moment, the product name travels along an ellipse round the oval. The path starts at the bottom, runs clockwise up the left side and over the top. The path sits 17u outside the oval; the text is Cinzel 38u, `#6C533D`, letter-spacing .02em. It enters from the start of the path and stops centred over the top. .68 s, *name* curve.
5. The family word (`FLORAL`) rises into view from behind a mask, centred above the curved name, 15u text (at least 11 px). .3 s, starts at .24 s, ease-out.

The hovered oval comes to the front. On leave, the same coin turn brings the bottle back, the name slides back out the way it came in .5 s, and the family word drops in .3 s. If the pointer leaves early, every part reverses from where it is.

## 7. View 1: Categories

**Words.** Six centred serif capitals, Cinzel 114u, line height 1, 119u apart, `#6C533D`. The active word sits at 40.2% of H, so with FLORAL active the list reads NEW IN, GIFTS, FLORAL, WOODY, CITRUS, OILS with FLORAL third. All words have the same strength.

**Line.** At the height of the active word, with a gap round it: half the word's width plus .3 × the type size on each side.

**Ovals.** One pair for the active category: 318u × 480u, centres at 216X and 1226X, 48.35% of H.

**Stepping.** One step moves to the next or previous category; it stops at the first and last. Input: wheel, arrow keys, Page Up/Down, or a vertical swipe of more than 36 px.

- The list moves by 119u in .66 s, *word* curve, and the gap in the line resizes to the new word in the same time.
- During the move the spacing between words stretches by up to 20% and returns: `sin(π · x^0.93)^1.4`, linear time.
- The photos start .17 s later and take 1.27 s, *pair* curve. The two sides move in opposite directions: stepping forward, the left pair moves up and the right pair moves down, each by 1.22 × H, and the next pair follows from the other end.

**Wheel rule.** Never wait for the wheel to go quiet. A gap over 180 ms, or a change of direction, starts a new push. A push gives one step. Falling values (trackpad tail) re-arm it, and a value more than 1.35 × the recent average then counts as a new push. While the wheel keeps turning without slowing (value at least 8), step once every 1.1 s. Steps are at least 1.1 s apart. A request during a step waits, one deep, and plays next. Expected: one notch gives 1 step; a 4.5 s steady spin gives 5; one flick gives 1; two overlapping flicks give 2.

**Entrance.** Wait for both fonts and all photos (at most 5 s). Draw every photo once, almost invisible, so nothing has to load on the first click. Then play the "panel" move from section 10 with FLORAL active. The navbar is already there. The filter fades in over .36 s, starting at .63 s.

## 8. View 2: Products

**Header.** The active category name, 22u, centred at the top, about 62u down. The line runs full width at 100u. Under it, 13u lower, the four sub-filters: 20u text, 46u apart, 32 px high. The active one has a 1 px underline that grows from the left in .4 s.

**Grid.** Scrolls inside the area below the line. Twelve scattered ovals. Centres and sizes on the 1440 × 848 frame (x scales with X; the rest with u):

| Slot | x | y | w | h |
|---|---|---|---|---|
| 1 | 258 | 342 | 218 | 305 |
| 2 | 1248 | 595 | 258 | 361 |
| 3 | 591 | 510 | 266 | 372 |
| 4 | 936 | 402 | 242 | 330 |
| 5 | 156 | 664 | 197 | 277 |
| 6 | 905 | 995 | 236 | 330 |
| 7 | 560 | 1078 | 250 | 345 |
| 8 | 1215 | 1130 | 240 | 332 |
| 9 | 240 | 1130 | 262 | 362 |
| 10 | 880 | 1420 | 262 | 362 |
| 11 | 540 | 1590 | 230 | 318 |
| 12 | 1230 | 1610 | 250 | 345 |

One result alone sits at 720, 530 and is 282 × 390. Two results use slots 3 and 4.

**Order.** The category's own pair first, then products 4, 5 and 3, then the rest by number. The grid shows every product unless a filter is on.

**Scroll.** The wheel moves a target; the grid closes the gap with a .15 s time constant. Touch scrolls natively. Arrow keys move 120 px, Page keys 80% of H.

**Filtering.** FLORAL, ALL and WOODY filter by family; a sub-filter filters by tag and sets the pill to ALL. Clicking an active sub-filter clears it. The ovals travel sideways, never fade:

- Direction: moving the pill left sends everything right, and the reverse. Sub-filters send everything right.
- Each oval moves in 1.12 s, *slide* curve, changing size on the way. Those nearest the edge they are heading for start first, spread over .2 s.
- On wide screens think of three rows of four columns. An oval moves two columns along its own row into the next slot. If a different product belongs there, the oval turns like a coin halfway (closes in .267 s from .3 s, opens in .42 s from .567 s) and shows the new product.
- Ovals that leave go off the side; new ones come in from the opposite side.
- When there are only one or two results, the old set leaves and the new set enters as whole groups.
- If the grid was scrolled, it returns to the top in 1.1 s.

On Categories, the FLORAL and WOODY buttons open that category with the filter on. ALL is already active there.

**Open a product:** click an oval.

## 9. View 3: Product

Two columns. The left column scrolls; the oval stays in place.

**Path line** (52X, 92u down, 15u text): `FLORAL * FIG * ORVEL`, made of the category, the first tag and the brand. It returns to Products. A page-coloured block behind it hides the text that scrolls past.

**Left column,** 400u wide (at least 265 px), starting 130u down, 19u text (at least 12 px), letter-spacing .15em:

1. Price in Cinzel 64u, letter-spacing -.02em, ink. On the same row, right: `ADD TO CART`, a filled `#6C533D` pill, 48u high, 16u page-coloured text.
2. `SELECT SIZE`, then `30 ML`, `50 ML`, `100 ML`. The active size has a 1 px pill outline and wider padding. 50 ML is the default. The price is multiplied by .6, 1 or 1.6 and rounded to $10.
3. A 1 px line at 45% opacity.
4. `NOTES`, then the three notes, 28u apart.
5. Another line.
6. The four-line copy, line height 1.58.
7. Five small ovals, 75u × 107u, 14u apart: fig, rose, iris, orange, peony. Photo zoom 1.18, up 3%. The active one has a 1 px ink ring with a 3 px gap.
8. `MADE IN SMALL BATCHES` (in `#6C533D`): EACH BOTTLE IS POURED BY HAND, RESTED FOR SIX WEEKS AND SEALED WITH A GLASS STOPPER.
9. `DELIVERY`: SENT IN TWO TO FOUR DAYS WITH A 2 ML SAMPLE TO TRY BEFORE YOU OPEN IT.

**Large oval.** 737u × 1112u, centre at 937X, 680u down, so it runs off the bottom of the screen. The product name is always shown, curved over the top: Cinzel 74u, 24u outside the oval. No price and no family word. The fig uses the large photo; other products use their sheet.

**Switching with a small oval.** The name slides out in .3 s. The large oval turns like a coin and opens with the new bottle. Price, notes and copy fade out in .22 s and back in .3 s once the new bottle appears. The new name slides in, .85 s, *arc* curve.

**Cart.** Add to cart: the button reads `ADDED` for 1.2 s and the navbar reads `CART 1`, `CART 2` and so on. Clicking the cart opens the last bottle added. An empty cart reads `EMPTY` for 1.2 s.

## 10. Moving between views

Curves, as cubic-bezier:

| Name | Values |
|---|---|
| drop | .66, .02, .01, .98 |
| panel | .56, .18, .1, .69 |
| up | .63, .13, .01, .85 |
| slide | .66, 0, 0, 1 |
| name | .42, .08, .16, 1 |
| arc | .45, 0, 0, 1 |
| word | .2, .34, .3, 1 |
| pair | .72, 0, .12, 1 |
| soft | .4, .1, .1, 1 |

**Categories to Products** (click a word; if it is not the active one, step to it first):

1. The word narrows to 96% in .14 s, then widens to 104.5% in .26 s.
2. The other words fade out in .55 s from .14 s.
3. From .53 s, for .5 s, the clicked word closes from both sides to its middle, and the gap in the line closes with it (curve .5, .05, .6, 1).
4. The line then rises to 100u: .52 s from .24 s, *up* curve.
5. The two photos of the pair travel and resize into the first two slots: .95 s from .24 s, *slide* curve.
6. The other ovals rise from .94 × H below: 1 s each, starting at .28 s plus up to .2 s from left to right (curve .45, .1, .1, 1).
7. The category name rises into the header at .62 s (.4 s). The sub-filters fade in at .6 s (.3 s).

**Products to Product** (click an oval):

1. The line falls from its place to just below the screen: .94 s, *drop* curve. The product page is revealed above it, as if the line pulls it down.
2. The large oval rises into place from .6 × H below: 1.02 s, same curve.
3. The name sweeps along its curve: .95 s from .3 s, *arc* curve.
4. The left column fades in: .38 s from .42 s. The path line rises in at .48 s.
5. The category name rolls up and out (.34 s), the sub-filters fade (.2 s) and the filter fades (.35 s from .2 s).

**Back to Categories or Products** (ORVEL, MENU, the path line or Escape), the "panel" move:

1. The next view slides up over the current one as a solid panel, from the bottom edge to full height: .68 s, *panel* curve.
2. The panel starts as `rgb(165,141,128)` and settles to the page colour in .52 s. The photos go from 35% to full strength in the same time.
3. Its content rises with it from .41 × H lower: words .95 s, photos 1.1 s, *soft* curve. On Categories the left photo comes from below and the right photo from above, each from .56 × H away.
4. On Categories the line grows from both edges to the word: .5 s from .42 s. On Products it fades in: .3 s from .45 s.
5. The filter fades in: .36 s from .63 s.

Ignore clicks while a view is changing. Browser back and forward move between views and use the same transitions.

## 11. Tablet

Interface text 17 px; side margin 36 px; navbar text centred at 36 px.

- **Categories:** words 70 px and 80 px apart (at 768 wide), active word at 47% of H. Ovals 198 × 299 px, the left at 15.2% W and 36% H, the right at 84.8% W and 60% H.
- **Products:** line at 104 px. Three columns at 17.5%, 50% and 82.5% of W; ovals 23.5% of W wide and 1.42 × as high; the middle column sits 42% of an oval lower.
- **Product:** the oval comes first, 58% of W wide and 1.46 × as high, whole and centred, with the name over it. The text column follows at full width, and the whole page scrolls. The path line is hidden.

## 12. Phone

Interface text 14 px; side margin 20 px; navbar text centred at 28 px.

- **Categories:** words 66 px and 66 px apart. Only three show: the active one at 48.2% of H and one on each side. One oval sits above the words at 30% of W and one below at 70% of W, each .6625 as wide as it is high and at most 72% of W high, sized to clear the words by 4 px. Prices sit beside the ovals, on the inner side.
- **Products:** line at 84 px. Two columns at 27% and 73% of W; ovals 35.5% of W wide and 1.42 × as high; the right column sits 45% of an oval lower.
- **Product:** as on tablet, with the oval at 70% of W.

On touch screens the first tap on a product turns its oval and shows the name; the second tap opens it. The ring cursor is hidden. No sideways scrolling, no text under 11 px and no touch target under 24 px at any size from 320 × 568 to 2560 × 1440.

## 13. Reduced motion

With `prefers-reduced-motion: reduce`, every change happens at once with no movement. All views and controls still work.

## 14. Final check

- The first screen shows FLORAL active, the rose bottle left ($220), the cedar bottle right ($280), and ALL in the pill.
- The line passes behind the ovals and never crosses a word.
- Ovals never overlap each other at rest, and prices stay clear of the filter before scrolling.
- Turning an oval squashes the photo; it does not crop it.
- Moves run at 60 fps with transforms only, and nothing jumps when they end.
