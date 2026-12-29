# Fuzzhollow (fuzzhollow-studio)

Category: Agency | Type: landing | Source: https://motionsites.ai/design/fuzzhollow-studio

# Fuzzhollow: build brief

Build this page exactly as described: a one-screen hero for a fictional music studio, **Fuzzhollow**. A big fluffy ring, orange at the top and hot pink at the bottom, tumbles slowly in the middle of the screen. The left half of the screen is frosted glass, so the ring is a soft glow on the left and razor-sharp fur on the right. The cursor strokes the fur, and two arrows switch the ring and the whole page through four colour looks.

The ring is **real-time WebGL2 hair, not a picture and not a video**: about 190,000 separate strands. Make it one self-contained `index.html` with inline CSS and plain JavaScript. No frameworks and no libraries. The page never scrolls.

What must be right:
1. The fur looks real: tufts, dark roots, pale wispy tips, stray hairs outside the outline.
2. The blur on the left is a live blur of the moving ring, never a static picture.
3. A hard vertical edge in the exact centre of the screen separates the two halves. There is no line, shadow or border on it.
4. Text, panel and icons stay still. Only the ring moves.

---

## 1. Assets and fonts

There are no images and no videos. Everything is drawn in code.

Font: **Poppins** (Google Fonts), weights 600, 700 and 800, latin subset:
`https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&display=block`

Use `font-display: block`, `-webkit-font-smoothing: antialiased`, and the fallback `system-ui, sans-serif`.

Page title: `Fuzzhollow · Music studio`. Meta description: `Fuzzhollow is a music studio where you write it, record it and release it.`
Favicon: an inline SVG ring, 32×32, circle radius 10, no fill, stroke 9 px `#e23a5f`.

## 2. The four looks

| | Sunset (start) | Candy floss | Little chick | Frosted berry |
|---|---|---|---|---|
| Right background | `#fcbfac` | `#f5cfe0` | `#fbe9c4` | `#f3c0c3` |
| Glass background | `#e8a5ac` | `#ecbfd3` | `#eccca5` | `#e6afb4` |
| Ink (all text and icons) | `#521a27` | `#4b2446` | `#4a3510` | `#4a1226` |
| Fur A (top) | `#fc7e55` | `#f28db8` | `#fbcb3c` | `#c23a62` |
| Fur B (bottom) | `#e23a5f` | `#6aa8ee` | `#f3a91c` | `#a42a52` |
| Root A | `#c5421f` | `#cc4f88` | `#d68c12` | `#7d1438` |
| Root B | `#9c163a` | `#3f70c4` | `#bd6d0c` | `#64102e` |
| Tip A | `#ffdccb` | `#ffe3ee` | `#fff0b4` | `#fff1ec` |
| Tip B | `#ffbdc4` | `#dcecff` | `#ffe08e` | `#ffe6e6` |
| Frost (extra pale tips) | 0 | 0.05 | 0.05 | 0.5 |

The glass colour is brightened in the shader (section 7), so on screen the Sunset left half reads about `#f3b3bb`.

Before the canvas paints, the page background is `linear-gradient(90deg, #f4b6bc 50%, <right background> 50%)`.

## 3. Layout

### Design unit
`--u: min(100vw / 1440, 100vh / 900)`. Every number below is in units, so 35 means `calc(35 * var(--u))`. On upright screens the unit changes (section 4).

Layers, bottom to top: the full-screen canvas (`position: fixed; inset: 0; touch-action: none`), then a full-screen `main` with `pointer-events: none` whose links and buttons turn pointer events back on.

### Landscape (wider than tall)

| Element | Position | Style |
|---|---|---|
| Logo | left 35, top 24, width 73 | SVG below |
| Navigation | centred horizontally, top 14, one row, gap 58, items centred | Poppins 700, 25 units (at least 11 px), letter spacing −0.02em, line height 40 (at least 24 px) |
| Menu icon | last item in the navigation row | three lines, 42 × 26, stroke 4, at least 20 px wide, tap area at least 24 px |
| Arrows | right 24, top 26, gap 18, each button 48 × 66 (at least 28 × 30 px) | chevrons 47 high, stroke 7.4, square ends, mitred corners |
| Tool buttons | right 35, column, gap 23, centred vertically and then moved up 18 | 56 × 56 squares (at least 26 px), 3-unit ink border (at least 1.5 px), no fill, icon 80% of the inside |
| Tagline | above the headline, 14 below it | Poppins 600, 23.4 units (at least 11 px), letter spacing −0.02em, one line |
| Headline | left 35, bottom of the block at 44 | Poppins 800, 95 units, line height 0.9, letter spacing −0.045em, shifted left 0.05em |
| Button | right 35, bottom 46, height 57 (at least 30 px), side padding 27 | Poppins 700, 23.5 units (at least 11 px), letter spacing −0.02em, 3-unit ink border, square corners |

### Exact text
- Navigation: `Mixing`, `Records`, `Bookings`
- Tagline: `Write it | Record it | Release it.`
- Headline, one word group per line: `Sound` / `You Can` / `Hold`
- Button: `BOOK A DAY`
- Menu panel: `Mixing`, `Records`, `Bookings`, `Book a day`

### Icons (all `fill: none; stroke: currentColor`)
- **Logo,** viewBox 0 0 73 73, round caps: a circle at 36.5, 36.5 with radius 34.6 and stroke 3.6, holding nine vertical sound-wave bars with stroke 4.6: `M13.5 33v7M19.6 30v13M25.7 32v9M31.4 25v23M37 17v39M42.8 25v23M48.6 28v17M54.4 32v9M60 33.5v6`
- **Menu,** viewBox 0 0 42 26: lines at y 2, 13 and 24
- **Previous / next,** viewBox 0 0 28 47: `M25 3 5 23.5 25 44` and `m3 3 20 20.5L3 44`
- **Tool icons,** viewBox 0 0 24 24, stroke 2, round caps and joins:
  - Heart: `M12 20.5S3 15 3 8.9C3 6 5.2 4 7.7 4c1.8 0 3.4 1 4.3 2.6C12.9 5 14.5 4 16.3 4 18.8 4 21 6 21 8.9c0 6.1-9 11.6-9 11.6Z`
  - Pause: `M8.5 5v14M15.5 5v14` with stroke 3. Play: `M7 4.5v15L20 12Z`
  - Globe: circle radius 9.5 at 12, 12, plus `M2.5 12h19M12 2.5c5.3 5.7 5.3 13.3 0 19M12 2.5c-5.3 5.7-5.3 13.3 0 19M4.5 6.8h15M4.5 17.2h15` with stroke 1.5
  - Tick (after copying): `m4.5 12.5 5 5 10-11` with stroke 2.6

### Menu panel
It hangs under the menu icon: top 74, left edge at the screen centre plus 38, at least 300 units (190 px) wide, padding 28 × 32 (at least 18 × 20 px), rows 12 apart, text 30 units (at least 17 px), weight 700, line height 1.35. Background: the glass colour at 62% opacity over `backdrop-filter: blur(26 units) saturate(1.25)`, with a 3-unit ink border and square corners.

## 4. Upright phones and tablets

Use `@media (max-aspect-ratio: 1/1)`. This is its own layout: the whole ring sits large in the upper part, with the words and controls below it.

- `--u: min(100vw / 390, 100vh / 760)`, side margin 20.
- Logo 46 wide, top 18.
- The three navigation links are hidden. The menu icon (30 wide in a 44 × 42 tap area) sits at the right margin, top 20.
- Headline 58 units. The text block's bottom is at 84. Tagline 14.5 units (at least 11 px), 9 above the headline.
- Button at the left margin, bottom 24, height 42 (at least 34 px), text 15.5, side padding 18, 2-unit border.
- Tool buttons in a row at the right margin, bottom 24, each 42 square (at least 34 px), gap 9, 2-unit border.
- Arrows right 12, bottom 88, buttons 42 × 50, gap 6, chevrons 28 high.
- Menu panel at the right margin, top 72, at least 210 wide, text 22, padding 20 × 22.
- **Ring:** measure `top` = the logo's bottom edge + 4 px and `bottom` = the text block's top − 2 px. Ring radius = min(46.5% of the width, half of that gap), centred between them. Ring scale = radius / (0.45 × screen height).

Nothing may overlap or leave the screen from 320 × 568 to 2560 × 1440, including phones held sideways (844 × 390).

---

## 5. Ring motion

The ring is a torus in units of screen height: ring radius 0.275, tube radius 0.092, seen from a camera 3.6 away with a long lens, so a point at depth z is scaled by 3.6 / (3.6 − z). In landscape its scale is 0.935, its centre is at +0.007 across and −0.012 up from the middle of the screen.

It plays one 3.35 s move forwards and then exactly backwards: a 6.7 s loop with no pause. It starts facing you, puffs, leans back while rolling sideways, ends almost edge-on, and returns.

| Time (s) | Tilt (°) | Roll (°) | Drop | Fur length | Starting lean | Bend | Outward sweep |
|---|---|---|---|---|---|---|---|
| 0.00 | 2 | 0 | 0 | 1.00 | 0.50 | 0.70 | 0.10 |
| 0.30 | 2 | 0 | 0.004 | 0.86 | 0.45 | 0.80 | 0.10 |
| 0.60 | 3 | 0 | 0.006 | 0.62 | 0.95 | 0.85 | 0.15 |
| 0.80 | 5 | 1 | 0.008 | 0.62 | 0.90 | 0.80 | 0.55 |
| 1.00 | 8 | 3 | 0.006 | 0.88 | 0.62 | 0.75 | 2.30 |
| 1.20 | 23 | 10 | −0.008 | 0.88 | 0.60 | 0.75 | 2.30 |
| 1.40 | 43 | 19 | −0.014 | 0.78 | 0.48 | 0.72 | 1.20 |
| 1.60 | 56 | 18 | −0.006 | 0.72 | 0.52 | 0.75 | 0.80 |
| 2.00 | 62 | 10 | 0.012 | 0.84 | 0.35 | 0.65 | 0.50 |
| 2.40 | 65 | 4 | 0.016 | 0.88 | 0.30 | 0.60 | 0.50 |
| 2.80 | 73 | 1 | 0.020 | 0.80 | 0.40 | 0.65 | 0.40 |
| 3.10 | 82 | −2 | 0.034 | 0.72 | 0.45 | 0.70 | 0.35 |
| 3.35 | 88 | −5 | 0.052 | 0.66 | 0.50 | 0.70 | 0.30 |

- Tilt turns the ring around the horizontal axis, then roll turns it in the picture plane. Drop moves it down, in screen heights.
- Join the rows with a **monotone cubic** per column: the slope at a row is the harmonic mean of the slopes on both sides, 0 where they change sign, and 0 at both ends. The speed must never jump, and the ring must never stop mid-move.

## 6. The fur

### Growing it (once, with a fixed random seed)
- 190,000 strands (120,000 when the shorter side of the screen is under 600 px), spread evenly over the surface: accept a random point with probability (0.275 + 0.092 cos v) / 0.367, where u runs around the ring and v around the tube.
- Lay a jittered grid of 62 × 19 tuft centres over the same surface, odd rows shifted by half a cell, jitter ±0.45 of a cell. Give each tuft a random number.
- Each strand finds its nearest tuft and stores a pull towards it of 70–98% of the distance, plus four random numbers of its own.
- Under the fur is a solid torus with a tube 2% thinner, in the root colours, so no background shows through.

### Shape of a strand
Each strand is a ribbon of 6 segments, drawn as one instanced triangle strip. Let t run from 0 at the root to 1 at the tip.
- **Length:** 0.106 × fur length × (0.45 to 1.13 at random) × (0.82 to 1.18 per tuft). 7% are stray hairs: 42% longer and pulled into the tuft only a fifth as much.
- **Curve:** it leaves the surface leaning by "starting lean" and keeps bending by "bend", as a circular arc, towards a flow direction. The flow direction mixes three slow sine waves over the surface, a random turn per tuft (±0.55 rad) and a small one per strand (±0.17 rad). "Outward sweep" adds a push away from the hole, so the fur fans out like petals.
- **Tufts:** pull each strand towards its tuft centre by t², so roots are spread and tips meet in points.
- Add a slight waviness (3.5% of the length) and a slight downward sag (12% × t²), always towards the bottom of the screen.
- **Width:** 0.00086 of the screen height, narrowing to 22% at the tip, never thinner than 0.68 px. The ribbon always faces the viewer. Fade the last 40% of the strand by up to 80%.

### Colour of a strand
- **Fade A → B:** a soft step across the ring, from A at the top to B at the bottom, with ±0.08 noise per tuft so the border is furry. The direction of the fade turns with the tilt (0.0145 rad per degree), so both colours stay visible in every pose, even edge-on.
- Root colour at t = 0, fur colour from about t = 0.6. Strands at the edge of a tuft stay darker for longer, which gives the dark valleys between tufts.
- **Light** from the upper right front, direction (0.42, 0.62, 0.66): 0.86 + 0.30 × wrapped light + 0.12 × hair sheen. Vary each strand's brightness by ±11%.
- 28% of strands are mixed 52% towards the tip colour, as pale guard hairs.
- Tips fade towards the tip colour, by 30% facing you and up to 85% at the outline, plus the look's frost value.
- Hair on the far edge of the outline is blended to a pale mix of fur and tip colour, for a glowing, wispy halo. Finish with a very faint tight highlight.

Draw with depth testing, 4× multisampling and alpha-to-coverage, so thin hairs stay soft without sorting.

## 7. Frosted glass

Each frame:
1. **Sharp picture:** the ring on the right background at full size. Clip it to the right half and skip strands that the glass covers.
2. **Soft picture:** the same ring on the glass background, only 200 px high, with a thinner coat of 30,000 strands 0.0030 wide.
3. Blur the soft picture twice, each time sideways then up and down, with a Gaussian of sigma 3.6 px (radius 14) at that small size. That is a blur of about 2.5% of the screen height.
4. **Combine:** left of the centre, show the blurred picture mixed 10% towards the glass colour and multiplied by (1.05, 1.10, 1.09). Right of the centre, show the sharp picture. Add ±0.3% noise everywhere so the gradients don't band.

Both backgrounds have a very soft light: full colour near 62% across and 62% up, falling by 6% towards the far corners.

## 8. Interactions

**Load, once.** Wait for the fonts. Then the text and icons rise 22 px and fade in, 760 ms each, `cubic-bezier(.2, .7, .2, 1)`, starting after 60 ms + 55 ms × order. Order: logo 0; the links 1, 2, 3; menu icon 4; arrows 5; heart 5, pause 6, globe 7; tagline 2; headline lines 3, 4, 5; button 7. The ring is already there and moving.

**Stroking the fur.** Moving the pointer over the ring parts the fur and combs it in the direction of the movement. When the pointer slows, rests or leaves, the fur springs back.
- Keep a grid of 96 × 28 patches over the ring, each with a two-way push and a speed. Upload it each frame as a small smooth texture that the strands read.
- Patches within 0.135 of a screen height of the pointer (and facing the viewer) are pushed, strongest in the middle with a smooth falloff. The force is "away from the pointer × 0.9 × press" plus "pointer velocity × 2.2", turned into the surface's own directions and multiplied by 330.
- Press is 1 on every pointer move and fades with exp(−2.2 × seconds). The velocity adds up 9 × each move (in screen heights) and fades with exp(−9 × seconds).
- Each patch is a spring: acceleration = force − 150 × push − 13 × speed. Limit the push to ±1.8 and run up to four small steps per frame.
- A pushed strand leans over by its push and lies flatter (62% of its length closer to the skin). **It keeps its length:** after the push, scale it back so it is never more than 8% longer than before. Strokes must never shoot hair outwards. Darken the roots by up to 30% where the fur is parted.
- On touch, a finger does the same, and lifting it releases the fur.

**Arrows and the ← → keys** step through the four looks in a circle: Sunset, Candy floss, Little chick, Frosted berry. Every fur and background colour blends over 0.9 s with a smoothstep, starting from whatever is on screen, so fast clicks never jump. The ink colour blends over 0.9 s too (`ease-in-out`, on a registered `@property --ink` colour). The ring keeps moving. On hover the chevron slides 18% in its direction (0.3 s).

**Heart** fills with the ink colour, with a small springy pop to 1.12 (0.45 s, `cubic-bezier(.3, 1.8, .5, 1)`). Click again to empty it.

**Pause / play** eases the ring's clock to a stop or back to speed (the speed approaches its target at 7 per second), and the icon swaps. Stroking still works while it is paused.

**Globe** copies the page's address and shows the tick for 1.4 s.

**Menu icon** turns into a cross (0.4 s, `cubic-bezier(.3, 0, .2, 1)`; the middle line fades). The panel fades in and drops 10 px into place (0.3 s and 0.35 s, ease-out). It closes with the icon, Escape, a click outside or a click on a link.

**Hovers:** links grow a 3-unit underline from the left (0.35 s ease-out). Tool buttons get a 14% ink fill (0.3 s). BOOK A DAY fills with ink and its text takes the background colour (0.3 s). Keyboard focus shows a 3 px ink outline, 5 px away.

The page is one screen, so links do not go anywhere.

## 9. Speed, fallbacks and accessibility

- Canvas pixels: the screen's own density up to 1.5 (up to 2 on small screens), never more than 2.4 million in total. It should run at 60 frames per second on an ordinary laptop.
- **Safeguard for slow machines:** after the first 3 s, take the middle frame time of every 80 frames. If it is over 21 ms three times in a row, go down one level: 78% of the strands; then also 85% of the pixels; then 60% and 75%. Make the remaining strands wider so the coat stays full. If the machine recovers for 8 groups, go back up one level, once. Ignore frames while the tab is hidden.
- **Embedding:** the page may open at zero size (inside a preview frame). Skip measuring and drawing until it has a size, and measure again on every size change.
- **Reduced motion:** the ring is still in its first pose, nothing rises in, and colours switch at once. The play button still starts it.
- **No WebGL2:** show a soft CSS ring, a gradient from `#fc7e55` to `#e23a5f` with blurred edges, min(80vw, 84vh) wide, over the two-tone background.
- The canvas is `aria-hidden`. Icon buttons have labels: "Previous colour", "Next colour", "Like" (with `aria-pressed`), "Pause the ring" / "Play the ring", "Copy the page link", "Menu" (with `aria-expanded`). A hidden live region announces the new look and "Link copied".

## 10. Check before you finish

- At 1440 × 900 the ring is about 757 px across, slightly right of centre, and cut exactly at x = 720.
- The fur looks soft and deep at rest, with no bald patches, no visible solid core and no spikes.
- The loop has no jump at 3.35 s or 6.7 s.
- The blur on the left moves with the ring at the same moment as the right.
- All four looks are readable and the text never touches an icon at any size.
