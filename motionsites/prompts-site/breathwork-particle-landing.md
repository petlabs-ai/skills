# Ondel (breathwork-particle-landing)

Category: 3D Website | Type: landing | Source: https://motionsites.ai/design/breathwork-particle-landing

# Ondel: a three-section breathwork landing page made of live particles

Build one full-screen landing page with three sections: a jellyfish, a nautilus shell and a coral fan. Each object is built live from hundreds of thousands of tiny loose grains (three.js Points with a custom shader, never video, never a flat image). One scroll dissolves the current object into grains and forms the next. A pure white three-step block grows out of a bottom corner and carries the headline. The mood is calm, underwater and premium: soft lavender-to-slate light, dense navy cores, frosted white rims.

Use plain HTML, CSS and one JavaScript module, plus three.js 0.170.0 from https://cdn.jsdelivr.net/npm/three@0.170.0/build/three.module.min.js. No other library.

## 1. Assets

- Jellyfish grain source, 1600 px wide, flat green background: https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141803_110a51bc-cec6-40f7-be78-73002694c953.png&w=1600&q=90
- Nautilus grain source: https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141804_995d47e0-f2f8-45e8-aaca-4ffcc62f0537.png&w=1600&q=90
- Coral grain source: https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141805_0e30f17b-42ed-4d3c-b29e-ce19ca2b8e5a.png&w=1600&q=90
- Photo of a man floating in water: https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261222_141803_02c0233c-1b28-4c2d-9b92-8ddc49ca037e.png&w=1000&q=90

The three green stills are never shown. They are read once through a hidden canvas (load them with crossOrigin "anonymous") to get the position and colour of each grain. The photo is shown as a normal image.

Font: Inter from Google Fonts, https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,400..600&display=swap, weights 400 and 500 only. Self-host or embed the latin woff2 if you can.

## 2. Colours

- Page and white block: #FFFFFF
- Ink (text, dark play button, tag outline): #1C2438
- Card body text: #3E4A62
- Blue buttons: #345986, hover #1C2438
- Selected row in the menu: #E6EAF1
- Stage background: linear gradient at 118 degrees, #D6CDDC 0%, #C9C5D6 28%, #A9B2C8 62%, #97A7BD 100%
- Glass cards: rgba(196,208,224,.28) with a 1 px inner outline of rgba(255,255,255,.28), no backdrop blur
- Grain colour ramp by brightness: 0 rgb(14,22,44); .22 rgb(36,52,92); .45 rgb(84,112,164); .68 rgb(150,176,220); .86 rgb(214,226,246); 1 white
- Soft haze colour for forming and leaving objects: rgb(139,167,213)

## 3. Frame and scaling

The page never scrolls natively: html and body are full height with overflow hidden, overscroll-behavior none, touch-action none. The stage is fixed, 3 px in from every window edge. Its corners (radius 44 units) are drawn by a white overlay with a huge white outer shadow, above the canvas and sections but below the nav, so white meets white with no hairline.

Every size is in design units, a CSS variable --u set by script from the stage width W and height H:

- Wide (default): u = min(W/1434, H/894).
- Tall (W < 1.05 H: phones and upright tablets): u = min(W/384, H/838, 1.7). Stage radius 28.
- Short (H < 520 px and not tall: phone on its side): u = H/600.

Text never goes below 11 px, and buttons never below 24 px.

## 4. Navigation (all sections, wide layout)

- Wordmark "Ondel": left 50, top 28, size 37, weight 500, letter-spacing -.045em.
- Centred links "Sessions", "Sounds", "Stories": top 36, gap 48, size 21, weight 400, letter-spacing -.025em. They jump to sections 1, 2 and 3. Hover fades them to 60% opacity.
- White pill "Start free": right 109, top 28, height 44, side padding 26, size 20.
- White round menu button: right 41, top 28, 45 wide by 44 high, with two short thick rounded lines, the lower one shifted slightly left. It opens a white rounded panel under it (230 wide, radius 20 px, 8 px padding) listing the three sections, the current one tinted. The panel fades and drops 8 px in .25 s and closes on Escape or an outside click.
- Hover on the pill and the round button: ink background, white content, .25 s.

## 5. The white stepped block

One SVG shape anchored to a bottom corner of the stage. It has three steps, given as width from the side edge and height from the bottom: 292 by 354, 540 by 281, 789 by 119. All outer and inner corners have radius 27, and where the block meets the stage side and bottom, the stage gets the same soft fillet. Sections 1 and 3 sit bottom right; section 2 is mirrored, bottom left. To animate it, multiply all three widths by the same progress from 0 to 1 and redraw the path on every frame, limiting each corner radius to half the space available. The block stretches out of the side edge; it never slides.

Inside it (offsets from the block's own side edge):

- Outlined pill tag: side 37, bottom 290, height 37, side padding 24, 1.5 px ink outline, size 20, letter-spacing -.03em.
- Two-line headline: side 30 (34 when on the left), bottom 74, size 97, line height 93, weight 500, letter-spacing -.058em, aligned to the block's side.
- Blue pill button: side 567, bottom 43, height 53, side padding 33, size 21.5, white text.

## 6. Section content

**Section 1, Sessions (block bottom right, object left)**
- Photo card: right 38, top 108, 346 by 197, radius 27. In its top-right corner (8 down, 9 in) a 38 round ink button with a white play triangle.
- Caption under the photo, right-aligned: "Four minutes, eyes closed", size 18.5.
- Glass card: right 24, top 354, width 371, radius 25, padding 20 20 23 30. Title "A slower rhythm" (31, weight 500, -.045em). Text on two lines, size 18, line height 1.47: "Gentle breathwork to quiet the noise." / "A simple way to reset and feel steadier."
- Tag "Breathwork". Headline "Breathe out," / "drift deeper." Button "Take a breath".

**Section 2, Sounds (mirrored: block bottom left, object right)**
- The same photo card at left 38 with the caption "Hold it up, hear the tide", left-aligned.
- Glass card at left 24: "A quieter room"; "Low tides and long, slow swells." / "Recorded close, mixed to play low."
- Tag "Ocean sound". Headline "Slow down," / "settle in." Button "Hear the tide".

**Section 3, Stories (block bottom right, object left)**
- Glass signals card: right 24, top 108, width 371, padding 20 26 18 30. Heading "Tonight's rhythm" (17, weight 500) with a small blue dot before it. Two rows, each with a value (35, weight 500), a small label (16) and a 150 by 44 live line on the right: "5.5" "breaths a minute" with a slow ink sine wave, and "12" "waves a minute" with a blue line of rounded peaks. Both lines keep flowing.
- Glass card at right 24, top 330: "A softer night"; "Let the last wave carry the day out." / "Stories that fade as you fall asleep."
- Glass stats card: left 38, bottom 43, width 372, three equal columns, padding 17 24: "4 min" "a session", "24" "sea sounds", "3" "new weekly" (values 31, labels 16).
- Tag "Sleep stories". Headline "Rest longer," / "rise lighter." Button "Start tonight".

## 7. Turning a still into grains

Work in source pixels scaled to a 2048 px wide image. For each pixel, alpha = 1 - clamp((green - max(red, blue)) / 235). Pick random pixels with alpha above .22 and keep each with probability 1.15 × alpha². Remove the green mathematically: divide red and blue by alpha, take green minus (1 - alpha) × 255, divide by alpha, and limit it to the average of red and blue plus 6. Turn the result's brightness into the ramp colour above and mix 72% ramp with 28% original.

Grain counts on desktop: jellyfish 230,000, nautilus 402,500, coral 253,000. On phones (shorter side under 600 px) use 120,000 as the base with the same ratios (1, 1.75, 1.1). Cut the coral's trunk below y = 1165 with a ragged edge.

Grains near an outline have a 16% chance to be "loose": offset in a random direction by 2 + 34 × random^2.2 px. All others get .8 px of jitter. Use a seeded random generator, so the object is the same on every visit. Give each grain four random values for its size, timing, drift direction and flicker.

Draw with THREE.Points, an orthographic screen-space camera, no depth test, premultiplied alpha blending and pixel ratio capped at 1.75. A grain is a small hard-edged disc, about 1.2 to 2.5 units wide, alpha .96. In haze state it becomes a soft disc 5 times larger with alpha .13 and the haze colour.

Object placement as centre x, centre y, and the maximum width and height it must fit:
- Wide: jellyfish .318 W, 484, 812 × 800. Nautilus W - 432 - 20% of (W - 1440), 412, 780 × 634. Coral .335 W, 432, 790 × 660.
- Tall: centred, in the space between 66 units from the top and 412 from the bottom, W - 30 wide.
- Short: jellyfish .29 W, 318, .52 W × 470. Nautilus .70 W, 235, .52 W × 330. Coral .29 W, 300, .52 W × 460.

## 8. How objects form

n is the grain's position inside the object's box, 0 to 1. Each grain has a key: .78 × n.y (or 1 - n.y when it grows upward) + .72 × (horizontal distance from the foot)² + random ±.1 + a small sine wobble. Its age is clamp((progress × 1.46 - key) / .34). While age is below 1 the grain sits away from its place by (1 - age)² × (18 to 88 units in a random direction, 46 units above or below, and 35% towards the foot).

- **Jellyfish on first load:** from the top down, no haze. Grains at the growing edge are loose and dark (42% brightness) and brighten as they land.
- **All later arrivals:** the growing edge is a flat soft blue haze that sharpens into grains and full shading.
- **Nautilus** forms from the top down, **coral** upward from its stem.

Progress is a blend of linear and smoothstep: 35/65 on first load, 50/50 later.

## 9. How objects leave

Order: 1 - (2.2 × (n.x - .5)² + .45 × n.y) + random ±.18 + a small sine wobble, so the sides and the tip go first. Each grain then runs t from 0 to 1. Its pull is t³: x moves 62% of the way to the object's centre line, and y moves to 40 units above the top edge. Scatter peaks mid-way at about 22 units sideways and 15 vertically. Alpha fades after t = .82. The whole object thins and drains out through the top.

- The jellyfish leaves as crisp grains the first time.
- The nautilus and coral first turn into flat blue haze from the top down, then drain.

**Thread:** when the coral is next, a 2.4-unit-thin curved line of 5,200 particles runs from the top edge at 27% of the width down to the coral's foot. Its head arrives first, then its tail follows. It is drawn behind the objects.

## 10. Life at rest

- Every grain circles its place by .45 units; loose grains by up to 6. Brightness flickers ±13%, and 1.5% of grains sparkle white.
- On the jellyfish only, a bright icy band travels from top to bottom in 1.35 s and repeats every 2.4 s. It starts 2.5 s after the first load, or 3.2 s after a return.

## 11. Cursor: a soft magnetic push

When the mouse moves over the particles, nearby grains drift away from it and then return to their exact place, even if the mouse stops on top of them. Movement is the only thing that pushes.

- Keep a 112 × 72 grid of offsets over the stage and send it to the shader as a small half-float texture with linear filtering.
- Energy follows cursor speed: target = speed / (650 units per second), capped at 1. It rises at rate 16 per second and falls at 7.
- Within 105 units of the cursor, the push is directed away from it with strength 20 units × energy × 6.75 × q × (1 - q)², where q is distance / 105. So it is zero at the cursor, strongest a third of the way out and smooth at the edge.
- Each cell eases towards a stronger push at rate 13 per second and back to zero at 3.6.
- Each grain multiplies the offset by .3 to 1.6 and bends it slightly sideways, so the grains part loosely and never move as one sheet.
- The same area brightens by up to 55% × energy, so the light also fades when the mouse stops.

The visible result is a 10 to 13 px drift that settles within about 2 seconds. Mouse only, not touch.

## 12. Timeline

Times are seconds from the start of the section. "Out" is cubic ease-out, "in-out" is cubic ease-in-out, "soft" is smoothstep.

**First load:** the nav fades in at once (.45 s, plain CSS, before anything else is ready). The page then comes in while the jellyfish finishes, as one move: object 0 to 1.4. Photo .8 to 1.3, out. White block .85 to 1.7, in-out. Glass card .95 to 1.45, out. Tag 1.55 to 1.73, soft. Headline line one 1.5 to 1.9, out; line two 1.58 to 1.98, out. Button 1.75 to 2.02, soft. The hero is complete about 2 s after the first grain.

**Every later section:** the old one leaves first. Text, cards and button go in .08 to .14 s, the block narrows back from .07 to .32 (in-out), and the object leaves from .1 to .72. The thread runs .6 to 1.06 (coral only). The new object forms .66 to 1.7. First card 1.97 to 2.55, out. Other cards 2.05 to 2.78, out. Block 1.82 to 2.76, in-out. Tag 2.74 to 2.9, soft. Headline lines 2.78 to 3.14 and 2.86 to 3.22, out. Button 3 to 3.28, soft.

How each piece appears: cards fade in while an 8-unit blur clears; headline lines rise from 125% below inside a mask; the button uncovers from left to right; the tag and nav only fade.

Run everything from one clock, so any change can start from whatever is on screen. 

**Loading:** never leave the stage empty. Set the design unit with a small inline script before the first paint, and preload the jellyfish still and three.js (in a single-file build, embed both, so the hero waits for no download). Build only the jellyfish before the entrance, draw it once, and start. Fetch the other two stills in parallel and build them in the background in slices of about 4 ms per frame (11 ms once the hero is complete). Decode them with createImageBitmap from a fetched blob and read the pixels in strips of 64 rows. Hand each finished object to the graphics card only when the screen is still. If a visitor asks for a section that is not built yet, build that one first and open it the moment it is ready.

## 13. Moving between sections

One gesture moves exactly one section: down goes to the next, up to the previous. After section 3 it loops to section 1, and going up from section 1 goes to section 3.

- **Wheel and trackpad:** the first event of a scroll triggers the step. The rest of that scroll, inertia included, is ignored. A new scroll counts after a pause of 320 ms, a change of direction, or a clear new push (over 1.35 times the recent average after the scroll had been fading). Nothing is accepted until 2 s after the last change, when the new object has formed (1.4 s on first load), and nothing else is queued. If the wheel never stops turning, the page may move on once every 3.4 s, so it never feels stuck.
- **Touch:** a swipe over 36 px, up or left for next, down or right for previous.
- **Keys:** Down, Right and Page Down for next; Up, Left and Page Up for previous. Ignore key repeat.
- **Nav links and menu:** jump straight to a section.
- **Play button:** plays the sections one after another, moving on every 7.6 s, and turns into a pause icon.

"Start free" and the three blue buttons are placeholder links.

## 14. Phones and upright tablets (tall layout)

- Wordmark left 20, top 18, size 27. Links are hidden; the menu holds them. "Start free" pill 36 high (at least 30 px), size 14, beside a 36 round menu button at right 16, top 17.
- The whole object sits large and centred on top.
- One row above the block, bottom 306, height 88: the photo (112 wide, radius 18, focus at 72% across, play button 28) and the glass card (234 wide, radius 18, title 17, text 12.5). Section 1 puts the card on the right, section 2 mirrors it. In section 3 the signals card fills the row (356 wide) with its two readings side by side. The caption, stats card and section 3 text card are hidden.
- Block steps: 162 by 286, 318 by 226, then a full-width foot 90 high, radius 20.
- Tag: side 20, bottom 240, height 29, size 14. Headline: side 20 (18 on the left), bottom 96, size 59, line height 57. Button: side 20, bottom 26, height 46, size 16.
- At 345 px wide or less, show only the first sentence of the glass card and hide the two live lines.

**Phone on its side (short layout):** hide the caption, text card and stats. Photo 230 by 104 at top 86. Signals card 330 wide at top 82 without its heading.

## 15. Accessibility and reduced motion

Section 1 uses an h1 and the others h2. Sections that are not shown are hidden and inert. The canvas and block are hidden from screen readers. Every control has a visible focus outline and a label. With prefers-reduced-motion, show each section in its finished state at once, with no shimmer, light band, thread or cursor push.
