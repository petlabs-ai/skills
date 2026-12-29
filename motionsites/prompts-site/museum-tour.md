# Museum Tour (museum-tour)

Category: Art | Type: hero | Source: https://motionsites.ai/design/museum-tour

# Atrium: an interactive walk through a sculpture hall, in a quiet spatial-glass interface

Build a full-screen, single-page interactive museum tour for a fictional museum app called **Atrium**. The whole screen is a photoreal, daylit classical sculpture hall with one glass vitrine in front of the visitor. Thin frosted-glass panels float over it in the style of a spatial-computing headset interface: a search pill at the top, a small carousel on the left, a detail card on the right, a dock at the bottom. The visitor can drag to turn the sculpture a full 360 degrees inside its vitrine, tap white dots on it to open close-up notes, and walk through the hall to three more vitrines as a real camera move. Nothing on the page scrolls: it is one fixed canvas with interface on top. One HTML file, inline CSS and JS, no framework. The only external script is mp4box.js 0.5.2, loaded inside a worker to read video frames. Recreate it exactly as specified.

The mood is calm and bright: pale limestone, soft daylight, almost-white glass, near-black text. The interface is deliberately subtle. It must never fight the photograph. There is no dark gradient, scrim, vignette or text shadow anywhere.

## 1. Font

One family for everything: **Geist** (Google Fonts), weights 400, 500 and 600. Fallback stack: `ui-sans-serif, system-ui, -apple-system, "Helvetica Neue", Arial, sans-serif`. Font smoothing antialiased.

Google Fonts stylesheet: `https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&display=swap`
Latin font file (the standalone embeds it as base64): `https://fonts.gstatic.com/s/geist/v5/gyByhwUxId8gMEwcGFWNOITd.woff2`

| Role | Settings |
|---|---|
| Body default | 400, 13px, line-height 1.45 |
| Piece title in the detail card (h1) | 600, 19px, line-height 1.2, letter-spacing -.015em (16px on phones) |
| Logo word "Atrium" | 600, 14.5px, letter-spacing -.01em |
| Small caps labels ("MORE IN THIS ROOM", "DESCRIPTION", popover headings) | 500, 10px, uppercase, letter-spacing .13em, soft ink colour |
| Description paragraph | 400, 12.2px, line-height 1.5, ink at 82% |
| Maker line | 400, 12px, soft ink |
| Meta chips | 400, 10.5px |
| Dock buttons | 500, 12px |
| Search input | 400, 12.5px |
| Buttons in the card | 400, 11.5px |
| Degree readout | 500, 11px, tabular numerals |
| Hotspot labels, hint, picture tag | 11px / 11px / 500 10px with .06em letter-spacing |
| Keyboard key chips | 500, 10.5–11px |

## 2. Colours

| Token | Value | Use |
|---|---|---|
| `--ink` | `#1d1b17` | all text and icons (warm near-black) |
| `--soft` | `rgba(29,27,23,.62)` | secondary text, small caps labels, placeholder |
| `--faint` | `rgba(29,27,23,.4)` | the "/" key hint in the search pill |
| `--blue` | `#2a4bd8` | the single accent, cobalt: active dock button text, selected hotspot, saved state, switch tracks that are on, the saved-count badge, the "Front" link, the position dot on the floor plan, the thin loading line under the dock |
| `--g` | `.34` | opacity of the white glass fill; the Glass slider in Settings changes it between .12 and .70 |
| `--line` | `rgba(255,255,255,.5)` | 1px border of every glass surface |
| page background | `#e9e3d8` | shows only before the first photo arrives |

Hairlines inside glass are `rgba(29,27,23,.07)` to `.22`. White at 50–80% is used for hover and active fills.

## 3. The glass surface

Every panel, pill, round button, label and popover uses the same recipe, class "glass":

- fill: white at `--g` opacity (`rgba(255,255,255,.34)`)
- backdrop filter: blur 26px, saturate 1.25
- border: 1px solid `rgba(255,255,255,.5)`
- shadow: `0 10px 34px rgba(70,56,30,.07)` plus an inner top highlight `inset 0 1px 0 rgba(255,255,255,.35)`

That is all. No coloured tint, no dark edge, no glow.

### Depth on pointer

The floating panels (search pill, carousel, detail card, dock, popovers, toast) react to the pointer so they feel like sheets hanging in the room. The pointer position is normalised to -1…1 on both axes (`mx`, `my`) and eased towards its target at about 6 per second. Each panel is translated by `mx × d` and `my × d` pixels and tilted in 3D with a 1100px perspective by `mx × t` degrees around the vertical axis and `-my × t` degrees around the horizontal axis.

| Panel | d (px) | t (deg) |
|---|---|---|
| Search pill | -5 | 0 |
| Carousel (left) | -9 | 2.2 |
| Detail card (right) | -12 | -2.6 |
| Dock | -5 | 0 |

The photograph behind moves the other way: it is drawn 3.5% larger than needed and shifted by up to 14px horizontally and 9px vertically against the pointer. The "Depth on pointer" switch in Settings turns all of this off (panels flat, photo at exact cover size). Touch pointers do not drive it.

## 4. Assets (use these exact URLs)

Photos are loaded through a resizer: `https://images.higgs.ai/?default=1&output=webp&url=<encodeURIComponent(photo URL)>&w=2560&q=82`. Both hosts send open CORS headers, so the pictures can be drawn to a canvas and the clips can be fetched.

### 4.1 Photos (four vitrines, 16:9, 3840 × 2160 originals)

All four are eye-level photographs taken in the same bright classical hall: white limestone walls with arches and pilasters, an arched glass skylight roof, pale polished limestone floor with soft patches of daylight. In each, a clear frameless glass vitrine on a pale limestone plinth stands slightly left of centre (the piece is centred at about 34% of the frame width, 47% of its height), with the piece on a small low round stone turntable base inside.

| # | Piece | What the photo shows | Original URL | Resized URL used by the page |
|---|---|---|---|---|
| 0 | Girl with Braids | The main hall looking down its length to the arched end window, marble statues on plinths in the distance. White marble bust of a young woman, hair braided and wound into a bun, head turned slightly to her left | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121400_76c94212-7e00-43df-a17b-f7d2043b1175.png | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_121400_76c94212-7e00-43df-a17b-f7d2043b1175.png&w=2560&q=82 |
| 1 | Walking Horse | Further down the hall, looking at the left arcade of tall arches with warm shadow between the columns. Small bronze horse, green-brown patina, one foreleg raised | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121521_d34232b8-ff37-43a9-ba8a-6171c9c8493d.png | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_121521_d34232b8-ff37-43a9-ba8a-6171c9c8493d.png&w=2560&q=82 |
| 2 | The Open Hand | The far end of the hall in front of the huge arched window with trees outside, a marble bench on the right. A colossal white marble right hand standing on its wrist, fingers slightly curled | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121520_ae9109d1-eec7-4f01-be9f-841fc18e84f6.png | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_121520_ae9109d1-eec7-4f01-be9f-841fc18e84f6.png&w=2560&q=82 |
| 3 | Olive Amphora | A quieter side room with a rounded apse niche, an arched doorway back to the main hall on the right. Terracotta amphora with two handles, orange clay, a black band of olive leaves | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121522_b380c4c3-c167-4e59-bdf0-6e2d8c0a3c10.png | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_121522_b380c4c3-c167-4e59-bdf0-6e2d8c0a3c10.png&w=2560&q=82 |

The same photo is used three ways: as the first paint of the scene before the clips are decoded, as the cropped picture in the detail card, and as every thumbnail.

### 4.2 Turntable clips (one per piece)

Four H.264 clips, 1920 × 1080, 25 fps, 130 frames (5.2 s), no sound. The camera is locked off. Only the small stone turntable turns, carrying the piece through one full 360-degree revolution and ending in the starting pose, so the clip loops. The first frame matches the photo of that vitrine.

| # | Piece | URL |
|---|---|---|
| 0 | Girl with Braids | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121520_1279f954-4563-44b6-af6c-fc3c8140429a.mp4 |
| 1 | Walking Horse | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121709_baf9b355-6f69-48c5-8667-6ab0091783fd.mp4 |
| 2 | The Open Hand | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121709_1ed308b5-1231-4b96-aa3b-128cc5724ecc.mp4 |
| 3 | Olive Amphora | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121705_00e59de6-7df7-46c3-b5d3-edba5dc80b0b.mp4 |

### 4.3 Walk clips (between neighbouring vitrines)

Three H.264 clips, 1920 × 1080, 25 fps, 130 frames, no sound. Each is one continuous steadicam move at eye level. Its first frame is the photo of the vitrine it leaves and its last frame is the photo of the vitrine it reaches. Played backwards it walks back.

| Clip | What happens | URL |
|---|---|---|
| 0 → 1 | Glides right past the bust, travels down the hall and pans left to settle on the bronze horse in front of the arcade | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121713_ce037b31-a4a9-4a78-b22e-1b5263753fac.mp4 |
| 1 → 2 | Leaves the horse, turns right, travels the length of the hall towards the great arched window and settles on the marble hand | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121714_8207e288-c88f-448d-8d4a-bff740d8f00c.mp4 |
| 2 → 3 | Leaves the hand, turns right through an arched doorway into the side room and settles on the amphora | https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261222_121714_d5213f98-0582-428c-bd56-23e2e4bc4a23.mp4 |

### 4.4 Script

`https://unpkg.com/mp4box@0.5.2/dist/mp4box.all.min.js`, imported inside the decoding worker only.

## 5. The scene canvas and the clip engine

One `<canvas>` fixed to the viewport, 2D context without alpha, backing store at device pixel ratio capped at 1.5. It redraws only when something changed.

**Framing.** The 16:9 frame is drawn at cover size (width = the larger of viewport width and viewport height × 16/9), times 1.035 when depth is on. On desktop, when the frame is wider than the viewport, it is positioned so the piece (34.3% across the frame) sits at 36% of the viewport width; otherwise it is centred. At 820px and narrower the piece is placed at 50% of the width and 36% of the height. The frame is always clamped so it covers the screen. The pointer shift from section 3 is applied before clamping.

**Decoding.** The seven clips are never played in `<video>` elements. Each is fetched once inside a Web Worker, demuxed with mp4box, decoded with the WebCodecs VideoDecoder, drawn into an OffscreenCanvas at 1600 × 900 (1120 × 630 on phones) and stored as JPEG blobs at quality .88, one per frame. At most two workers run at once. Order: turntable 0, walk 0→1, turntable 1, walk 1→2, turntable 2, walk 2→3, turntable 3; when the visitor asks to walk somewhere, the clips for that walk jump to the front of the queue. The generated clips repeat one frame every second, so frames 24, 49, 74 and 99 are dropped from every clip, and the last frame of each turntable clip is dropped because it repeats the first.

**Drawing.** For the frame the state needs, the page turns that JPEG blob into an ImageBitmap (kept in a least-recently-used cache of 48) and draws it. The five frames ahead in the direction of travel are requested early. If a frame is not ready, the last drawn picture stays up; there is never a blank frame and never an opacity fade between pictures. Until the first turntable clip is decoded, the resized photo of the vitrine is drawn instead.

**Fallback.** With reduced motion on, or without VideoDecoder or OffscreenCanvas, no clips are decoded: the scene shows the photos and changing vitrine is a straight cut.

## 6. Turning the piece

The state has a rotation `rot` measured in turns. The frame shown is the turntable clip of the current vitrine at the fraction `rot mod 1`.

- **Drag anywhere on the scene** (pointer capture, cursor "grab", "grabbing" while held): dragging left turns the piece forwards. One full turn takes a drag of 42% of the frame width, with a floor of 420px.
- **Inertia:** on release the piece keeps turning at the drag speed (capped at 2.2 turns per second) and slows with the factor .04 per second. If the pointer rested for more than 90 ms before release there is no inertia.
- **Wheel or trackpad:** scrolling turns it, 1400 wheel units per turn, using whichever axis moved more.
- **The turn ruler:** a small glass pill, 176 × 30px (150 wide on phones), radius 15, centred under the piece at 81.5% of the frame height (kept above the dock). It holds a circular-arrow icon, a strip of fine vertical ticks (1px ticks every 8px, ink at 55%, faded out at both ends by a mask) and the angle in whole degrees, for example "124°". The ticks slide as the piece turns. The pill is a slider: dragging it turns the piece (260px per turn) and the left and right arrow keys step it by 1/24 of a turn when it has focus. When the piece rests more than 8 degrees away from the front, the degree number is replaced by a cobalt text link, **Front**, which spins the piece back to the nearest front view with a cubic ease in and out lasting .5 s plus 1.2 s per turn of distance.
- **Turn on its own:** a Settings switch, off by default. When on, after 2.5 s without input the piece turns at one revolution per 26 s.
- **Hint:** a glass pill reading "Drag to turn the piece" sits above the vitrine (19% of the frame height) and fades out after 6 s or on the first drag or wheel.

## 7. Hotspots and close-ups

Each piece has three hotspots. They are placed in frame coordinates, so they stay glued to the sculpture at any window size and follow the pointer parallax. They are shown only while the piece faces front (within 1.2% of a turn), nobody is walking and the Hotspots switch is on; otherwise they shrink to nothing with a springy scale.

A hotspot is a 34px hit area with a 13px white dot (1px soft ink ring, soft shadow) and a 1px white ring that pulses outward every 2.6 s (scale .6 to 1.7 while fading). Hover enlarges the dot by 1.25 and shows its name in a small glass label to the right. Clicking selects it: the dot turns cobalt with a 3px white ring and the label stays visible. In the detail card the small caps heading "DESCRIPTION" changes to the hotspot's name, the paragraph cross-fades (160 ms) to the hotspot's note, the picture tag changes from "Front" to "Close-up", and the picture glides (.7 s, cubic-bezier(.2,.7,.1,1)) into a tight crop of that detail. Clicking the same dot again, clicking the scene, turning the piece or pressing Escape returns everything to the overview.

| Piece | Hotspot | Position (x, y of frame) | Close-up crop (centre x, y, zoom) | Note |
|---|---|---|---|---|
| Girl with Braids | Braids | .343, .345 | .345, .36, 6.5 | Each braid was cut with a flat chisel and then deepened with a drill. Walk round to the back: the bun is finished as carefully as the face, so she was meant to be seen from every side. |
| | Gaze | .392, .415 | .385, .41, 7 | The eyes were left blank, without drilled pupils. They were once painted. Faint traces of red-brown pigment survive in the corner of the left eye. |
| | Drapery | .36, .6 | .365, .6, 5 | A thin tunic pinned at the shoulder, with a heavier mantle folded across the chest. The folds are deep on the front and barely sketched behind. |
| Walking Horse | Head | .41, .4 | .405, .4, 7 | The mane is clipped short and upright, the way cavalry horses were kept. The nostrils are flared and the ears point forward: it is listening to something ahead. |
| | Raised leg | .415, .6 | .41, .59, 7 | The whole weight sits on three hooves. Balancing a hollow bronze like this took careful work on the wall thickness inside each leg. |
| | Tail | .275, .52 | .28, .53, 7 | The tail was cast separately and joined with a pin. You can see the seam as a thin bright line when the piece turns. |
| The Open Hand | Fingertips | .365, .33 | .365, .34, 7 | The nails are only lightly marked. From the ground, six metres below, nobody would have seen more. The carver saved the effort. |
| | Palm | .33, .52 | .335, .52, 6.5 | Three shallow lines cross the palm. They are too regular to be damage. Someone cut a life line into a god. |
| | Break | .345, .685 | .345, .68, 6.5 | The break at the wrist is clean and old. A square socket in the middle once held an iron dowel that fixed the hand to the arm. |
| Olive Amphora | Neck | .35, .41 | .35, .405, 7 | A row of tongues round the neck, painted in thinned slip that fired black. The spacing drifts a little towards the left handle, where the painter ran out of room. |
| | Olive band | .345, .545 | .35, .54, 6 | Twenty-two leaves on a single stem. The jar was turned slowly on the wheel while the brush stayed still. |
| | Handle | .405, .44 | .4, .44, 7 | Each handle was pulled from a strip of clay and pressed on while both were still damp. A thumbprint is fired into the lower join. |

"Zoom" means the photo is shown at that many times the width of its box, centred on the given point.

## 8. Walking between vitrines

Asking for another vitrine (carousel, arrows, Next piece, gallery, floor plan, search, arrow keys, Home) starts a walk:

1. Any open hotspot closes and the audio guide stops. The piece first spins back to its front view the short way round (1.1 s per turn of distance, cubic ease).
2. The walk clip then plays from the page's own frame store: forwards to go deeper into the hall, backwards to come back. One hop takes 2.1 s. When the destination is more than one vitrine away each hop takes 1.25 s and they chain without stopping.
3. If the clip is still decoding, the scene waits on the front view. A 1.5px cobalt line along the bottom edge of the dock grows with the decoding progress and the destination thumbnail in the carousel shows a small white spinner.
4. The moment the walk is requested, the detail card's text slides down 6px and fades out (.25 s), is replaced with the destination piece, and comes back; the search placeholder, carousel selection, dots and floor-plan marker update too. The panels themselves stay on screen during the walk, so the hall moves behind the glass.
5. On arrival the turntable of the new piece is at its front view, the new hotspots pop in and the turn ruler fades back (it is hidden during a walk).

A request made during a walk is queued and starts when the current one lands.

## 9. Interface, desktop

### 9.1 Search pill (top centre)

Glass pill, 300 × 38px, radius 19, 22px from the top, centred. A 14px magnifier icon at 60% opacity, a borderless input, and a small "/" key chip on the right. The placeholder always names the current piece: `Search for “Girl with Braids”`. On focus a glass list (radius 16, 5px padding) drops 6px below the pill with every piece; typing filters by title, maker, material, room and hotspot names. Each row has a 38px square thumbnail, the title in 500 weight and "Material · Room" in soft ink at 11px; the first row is highlighted with white at 50%. Up and down arrows move the highlight, Enter walks to it and clears the field, Escape blurs. No match shows "Nothing in the hall by that name." Pressing "/" anywhere focuses the field.

### 9.2 Carousel (left)

Glass panel, 248px wide, radius 18, padding 11px 12px 10px, 4.2vw from the left edge, vertically centred. Heading "MORE IN THIS ROOM" centred in small caps; the heading is also the handle for dragging the panel. Below it a row: a 20px round outline arrow button, a strip showing three square thumbnails at a time (radius 9, 6px apart) and a second arrow button. The strip holds all four pieces and slides (.6 s) so the current one stays in view. The current thumbnail has a 1px ink outline 3px outside it; hover lifts a thumbnail by 2px. Under the row, four 5px dots; the current one is solid ink and slightly larger. Thumbnails are the piece photo cropped tight on the piece.

| Piece | Thumbnail crop (centre x, y, zoom) | Detail card crop |
|---|---|---|
| Girl with Braids | .365, .42, 5 | .365, .44, 3.3 |
| Walking Horse | .345, .5, 4.4 | .345, .5, 3.2 |
| The Open Hand | .35, .46, 4.6 | .35, .48, 3.2 |
| Olive Amphora | .35, .52, 4.6 | .35, .52, 3.2 |

### 9.3 Detail card (right)

4.6vw from the right edge, width the smaller of 318px and 27vw, vertically centred a little above the middle.

- **Button row above the card:** four 28px round glass buttons. On the left, a speaker (audio guide) and a four-way arrow (move handle). On the right, a cross (hide) and a question mark (help). Hover fills them with white at 62% and scales to 1.06; an active one is white at 80% with a cobalt icon.
- **Card body:** glass, radius 20, padding 7px 7px 14px.
- **Picture:** full width, aspect ratio 1 : .92, radius 14. It is the piece photo, cropped as in the table above. A small glass tag sits at its bottom left reading "Front" or "Close-up". Moving the pointer over the picture works as a loupe: the crop zooms to 1.5× and follows the pointer; leaving returns it.
- **Text:** the title (h1), then a maker line with a 12px person icon, then three outline chips (material, height, room), then the small caps heading and the description, with a minimum height of 92px so the card does not jump.
- **Actions:** two 30px outline pills. **Save** with a heart icon: it toggles to "Saved" in cobalt with a filled heart, raises a toast ("Saved to your list" / "Removed from your list") and updates the dock badge. **Next piece →** walks to the next vitrine; on the last piece it reads "Back to start".
- The cross hides the card body (fade, scale .96, 8px down) and leaves the four buttons; opening a hotspot or pressing the cross again brings it back.
- The move handle drags the whole card anywhere; double-click it to put the card back. The carousel moves the same way by its heading.

| Piece | Maker line | Chips | Description |
|---|---|---|---|
| Girl with Braids | Unknown workshop, 2nd century | Marble · H 58 cm · Room I | A bust of a young woman, her hair braided and wound into a bun at the back. The head turns a little to her left, as if someone has just said her name. Tool marks still show in the drapery at the shoulders. |
| Walking Horse | Northern foundry, 1st century BC | Bronze · H 41 cm · Room I | A small bronze horse caught mid-step, one foreleg raised. It was cast hollow in a single pour. The green-brown surface is two thousand years of slow weather, not paint. |
| The Open Hand | Fragment of a colossal figure | Marble · H 52 cm · Room II | A right hand, larger than life, all that is left of a statue that once stood about six metres tall. The fingers curl as if they held a staff. It was found face down, which is why the palm is so well kept. |
| Olive Amphora | Coastal workshop, 5th century BC | Terracotta · H 46 cm · Room III | A storage jar for oil, thrown on a wheel in two parts and joined at the shoulder. A band of olive leaves runs all the way round the belly. Turn it: the painter never lifted the brush. |

**Audio guide.** The speaker button reads the title and the text currently in the card aloud with the browser's speech synthesis at rate .95. While it speaks the icon is replaced by three small bars bouncing between 3 and 11px. Pressing again, walking away or Escape stops it. Without speech synthesis a toast says "Audio guide is not available here".

### 9.4 Dock (bottom centre)

Glass pill, 46px high, radius 23, 22px from the bottom. From the left: the logo (a 17px mark of four rounded squares, the bottom-right one at 35% opacity, and the word "Atrium"), a hairline divider, then buttons 32px high with radius 16:

| Button | Icon | Action |
|---|---|---|
| Home (with label) | house | Walks back to the first piece; if already there, spins it to the front. Shown active (white at 72%, cobalt) while the first piece is current and no popover is open |
| Gallery | stacked frames | Opens the gallery popover |
| Search | magnifier | Focuses the search pill |
| Floor plan | folded map | Opens the floor plan popover |
| Saved | heart, with a 14px cobalt count badge that pops in when the count is above zero | Opens the saved list |
| Settings | two sliders | Opens settings |
| divider | | |
| Sign out (with label) | door with arrow | Clears the saved list, walks back to the first piece and shows the toast "Signed out. The hall stays open." |

### 9.5 Popovers

One at a time, centred 78px above the bottom, up to 430px wide, glass, radius 20, padding 14px. They open with a fade and a scale from .96 anchored at the bottom centre (.25–.3 s) and close on Escape, on a click outside, or when a piece is chosen. Each has a small caps heading.

- **Gallery, "THE HALL, FOUR PIECES":** a row of four cards (two columns on phones): square thumbnail with radius 11, title in 500 weight at 11.5px, "Material · Room" in soft ink. The current piece has a 1px ink outline. Click walks there. Shortcut: G.
- **Floor plan, "FLOOR PLAN":** a line drawing, 400 × 170 units: a long hall, a second room at its right end with the window wall marked by a heavier line, and a side room below it joined by a doorway gap. A dotted route runs through four stops, each a white circle with the piece's name; the current stop is cobalt. A smaller cobalt dot with a white ring marks the visitor and travels along the route during walks. Clicking a stop walks there. Shortcut: M.
- **Saved, "SAVED PIECES":** rows with a 38px thumbnail, title and maker; click walks there. Empty state: "Nothing saved yet. Tap Save on a piece you like."
- **Settings, "SETTINGS":** rows separated by hairlines. Switches (34 × 20px track, 16px white knob with a springy slide, cobalt when on): **Hotspots** (on), **Turn on its own** (off), **Depth on pointer** (on). A range slider **Glass** from 12 to 70, starting at 34, which sets the glass opacity live on every surface.
- **Help, "HOW TO LOOK AROUND"** (from the question mark): a two-column list of key chips and explanations: Drag / Turn the piece all the way round; Dots / Open a close-up note; ← → / Walk to the next vitrine; "/" / Search the hall; G M / Gallery and floor plan; Esc / Close anything.

### 9.6 Toast

A small glass pill, radius 15, 74px from the top, centred. It slides down 10px while fading in and leaves after 1.9 s.

## 10. Keyboard

Right and left arrows walk to the next and previous vitrine. "/" focuses search. G opens the gallery, M the floor plan. Escape closes popovers, the open hotspot and the audio guide. Every control is a real button with an aria-label; the switches use role "switch" with aria-checked; the turn ruler is role "slider" with its angle as the value.

## 11. Phones (820px and narrower)

- The scene is framed on the piece (50% across, 36% down).
- The carousel is hidden; the gallery popover and the Next piece button replace it.
- The search pill is 14px from the top and as wide as the screen minus 28px, up to 300px, without the "/" chip.
- The detail card becomes a bottom sheet 12px from each side and 74px from the bottom, without tilt: the four round buttons sit above it, and the body is a two-column grid with a 96px square picture on the left and, on the right, the title (16px), maker line, the description clamped to three lines (11.5px) and the two action pills (26px high). Chips and the small caps heading are hidden.
- The dock is 14px from the bottom and shows icons only (no "Atrium" word, no labels, no divider before Sign out).
- Popovers sit 68px from the bottom. Clips are decoded at 1120 × 630.
- No horizontal scrolling at any width.

## 12. Motion summary

| What | Timing |
|---|---|
| Interface easing | mostly `cubic-bezier(.2,.7,.1,1)` or `(.2,.8,.2,1)`; springy pops use `cubic-bezier(.3,1.5,.5,1)` |
| Picture crop change | .7 s |
| Card text swap | .25 s out, new text in after .22 s |
| Hotspot pop | .35 s scale with overshoot |
| Hotspot pulse | 2.6 s loop |
| Popover | .25 s fade, .3 s scale |
| Carousel slide | .6 s |
| Walk | 2.1 s per hop, 1.25 s per hop when chained |
| Spin to front | .5 s + 1.2 s per turn of distance |
| Pointer depth easing | about 6 per second |

With reduced motion the hotspot pulse stops and clips are not used.

## 13. Must not

- No dark overlay, gradient, scrim, vignette or text shadow over the photograph. Readability comes from the glass blur only.
- No opacity cross-fade between photos or video frames, and no `<video>` element on the page.
- No real museum, artist, artwork or brand names. Atrium and the four pieces are invented.
- No page scroll.
