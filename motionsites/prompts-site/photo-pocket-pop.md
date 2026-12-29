# Rollwake (photo-pocket-pop)

Category: Agency | Type: landing | Source: https://motionsites.ai/design/photo-pocket-pop

# Rollwake: Photo Pocket Pop

Build a one-screen website for a film photo lab called **Rollwake**. The page is flat near-black. Six tilted photo prints stick out of a "pocket": their lower parts are cut off by a thin horizontal line, below which sits the footer. Hover a print and it pops up out of the pocket and straightens, its neighbours lean away, and the paragraph at the top right changes to that print's text. Click it and it flies to the centre as blank paper under a red darkroom lamp; **rub it with the cursor and the photo develops under your hand**. Click again and it flips to a handwritten note. Prints can also be dragged, thrown and re-ordered. A small mascot on the contact card follows the cursor with its eyes and hops when clicked.

Use plain HTML, CSS and JavaScript in one file: one animation-frame loop moves everything with transforms, and one small WebGL 1 canvas does the developing. No libraries, no video, no 3D models.

---

## 1. Assets

| Name | What it shows | URL |
|---|---|---|
| Darkroom | man in an apron at red-lit developing trays, one hanging lamp | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_130944_79f6ef69-1682-44e3-92ec-a60002bda96f.png&w=1000&q=85 |
| Camera | silver film camera with strap on a wooden table, beige wall | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_130952_a1b275bd-1b55-4604-b220-50857affde11.png&w=1000&q=85 |
| Negatives | hand holding a strip of amber negatives up to a window with trees behind | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131000_9f1d99b9-28da-4e4f-86b1-a877e467399a.png&w=1000&q=85 |
| Portrait | smiling woman with long dark curly hair, charcoal sweater, holding a camera, grey wall with leaf shadows | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131007_86ac4689-24c4-4126-b588-2a350777ca63.png&w=1000&q=85 |
| Friends | two men laughing at a black and white print, shelves behind | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131015_027e13fa-50f4-43af-a517-dfb8b84e8b93.png&w=1000&q=85 |
| Mascot | transparent sticker of a cream film canister with blank round eyes, open red smile, gloves and shoes | https://images.higgs.ai/?default=1&output=webp&url=https%3A%2F%2Fd8j0ntlcm91z4.cloudfront.net%2Fuser_38xzZboKViGWJOttwIXH07lWA1P%2Fhf_20261225_131017_99ea008f-152f-438e-980f-ad78e2847a58.png&w=640&q=85 |

The photos are 1360 x 2048 at the source and are shown as `object-fit: cover`. Load the five photos with `crossorigin="anonymous"` so WebGL may read them.

**Fonts (latin, woff2):**
- Montserrat 700, for the logo and both headlines: https://fonts.gstatic.com/s/montserrat/v31/JTUHjIg1_i6t8kCHKm4532VJOt5-QNFgpCuM73w5aXo.woff2
- Hanken Grotesk 400: https://fonts.gstatic.com/s/hankengrotesk/v12/ieVq2YZDLWuGJpnzaiwFXS9tYvBRzyFLlZg_f_Ncs2Zq5vBM.woff2
- Hanken Grotesk 600: https://fonts.gstatic.com/s/hankengrotesk/v12/ieVq2YZDLWuGJpnzaiwFXS9tYvBRzyFLlZg_f_NcbWFq5vBM.woff2
- Nothing You Could Do 400, for all handwriting: https://fonts.gstatic.com/s/nothingyoucoulddo/v21/oY1B8fbBpaP5OX3DtrRYf_Q2BPB1SnfZb3OOnVs.woff2

Fallbacks: sans-serif, system-ui, cursive. Use `font-display: block`. Wait for the fonts and all five photos to decode before starting (start anyway after 6 s).

## 2. Colours

Page and footer background #161616. Text #F2F2F2. Paragraph #A3A3A3. Column labels #8F8F8F. Pocket line #2D2D2D. Contact card #1D1D1D. Print border paper #FBFAF7. Undeveloped paper #EFECE4. Back of a print #F4F0E6 with ink #26231F. Link hover #FF6A4D. The rest of the colour comes only from the photos.

## 3. Text, exactly

- Title: `Rollwake | Film photo lab`. Meta description: `A film photo lab for people who still love the process.`
- Logo: `Rollwake`. Nav: `Lab` `Pricing` `About` `Contact`
- Top-left headline, three lines: `Load. Shoot.` / `Soak. Hang.` / `Repeat.`
- Paragraph at rest: `A film photo lab for people who still love the process. Drop off your roll, we’ll develop it, print it, and have it ready the same day. A simple, reliable lab for film in the modern world.`
- Footer columns: **LAB** Develop, Prints, Scanning, Film, FAQ. **ABOUT** Our Lab, Process, People, Journal. **SUPPORT** Contact, Hours, Location, Policies.
- Footer headline (the h1), two lines: `Bring a roll.` / `Watch it appear.`
- Contact card, handwritten, three lines: `Drop your roll` / `before noon` / `prints by six`
- Phone hint: `Drag to see every print`
- Opened print: `Rub the paper to bring up the picture` (touch: `Rub the paper with your finger`), then `Click the print to turn it over` (touch: `Tap the print to turn it over`), and the button `Put it back`

The six prints, left to right:

| # | Print | Paragraph while raised | Note on the back (one line per slash) | Signature |
|---|---|---|---|---|
| 1 | Darkroom | One red lamp, three trays, no hurry. Every roll is developed by hand in the room behind the counter. | Tray one, ninety seconds. / Rock it gently. / Never open the door / while the lamp is red. | Back room |
| 2 | Camera | No camera yet? Borrow one of ours for the weekend, already loaded, and bring it back with a full roll. | Loaner no. 4. / The meter sticks a bit, / so trust your eyes. / Back by Monday, please. | Front desk |
| 3 | Contact card | Drop your roll before noon and pick up the prints by six. Questions are welcome at the counter. | Open Tuesday to Sunday, / nine until seven. / Ring the bell twice / if the red light is on. | See you soon |
| 4 | Negatives | Developing, scans and one set of prints share one simple price. You always get your negatives back. | Hold them to the light. / Frame three is the one. / Print it big, / leave the dust. | Roll 218 |
| 5 | Portrait | Meet the regulars. Some come in with a roll a week, others with one that sat in a drawer for years. | First roll in ten years. / Thirty six frames, / thirty four of them / out of focus. Perfect. | A regular |
| 6 | Friends | We print the good ones and the odd ones. The odd ones usually end up on the fridge the longest. | He said it was blank. / It was not blank. / Two copies please, / one for each fridge. | Table two |

## 4. Units and layout, desktop

One design unit **u** = the smaller of (viewport width / 1440) and (the larger of viewport height / 900 and 0.62px). All sizes below are in u. The page is a column: the pocket area fills the free height, the footer sits under it. Total height is the larger of 100svh and 760u, so on a normal desktop nothing scrolls. On landscape screens lower than 560px the page is at least 980u high and scrolls.

- **Nav:** absolute at the top, 58 high (min 44px), padding 18 top, 44 right, 53 left. Logo left: a line icon of a film canister (28 x 28 viewBox, stroke 2.4, round caps: a 11 x 16 can at x5 y8, a 5 x 4 cap on top, a film tongue 8 x 9 coming out on the right with two dots) at 1.12em, gap 11, Montserrat 700 25 (min 17px), tracking -0.02em. Links right: Hanken Grotesk 600 17.5 (min 12px), gap 49.
- **Top-left headline:** left 53, top 96, Montserrat 700, 47/48, tracking -0.012em.
- **Paragraph:** right 44, top 100, width 548, 24 (min 14px), line-height 1.3, #A3A3A3. All seven texts sit on top of each other in the same box.
- **Footer:** 1px top line #2D2D2D, min-height 266, padding 66 44 34 53, columns left and headline right. Columns: first at least 181 wide, others 164; label 600 12.5 (min 11px), tracking .07em, 12 below; links 18 (min 12.5px), line-height 28 (min 24px). Headline: Montserrat 700 60/63, right-aligned, tracking -0.012em, vertically centred.

**The prints.** Each is 232u wide (up to 1.18x wider when the pocket area is taller than 634u), width / height = 0.62, with a paper border of 3% of the width and a shadow 0 8u 26u rgba(0,0,0,.28). They are clipped at the pocket line. Each slot is defined by the middle of the print's *top edge*: x in 1440ths of the screen width, and its height above the line (scaled with the print).

| Slot | x | Height above line | Tilt at rest | Tilt raised | Layer |
|---|---|---|---|---|---|
| 1 | 169.5 | 252 | 7° | -3.5° | 1 |
| 2 | 343.5 | 179 | -12.5° | -4.5° | 2 |
| 3 | 598 | 222 | 4.5° | 2.5° | 3 |
| 4 | 819 | 200 | -8° | 4.5° | 5 |
| 5 | 1022 | 246 | -6.5° | 4° | 4 |
| 6 | 1301 | 238 | 7.7° | 4.5° | 6 |

Positive is clockwise. **Raised**, the whole print is visible and its lowest corner stops 8u above the line; its centre is the slot's x minus sin(rest tilt) x 0.28 x print height. **The layer order never changes on hover**: a raised print stays behind the neighbours that already covered it.

**Contact card** (print 3): #1D1D1D without a paper border, with a 1px outline of white at 3.5%. Handwriting centred from 15.5% down, 9.05% of the card width, line-height 1.86, rotated -7°, second line shifted -3% and third -7%. The mascot is 58% of the card width, 7% from the right and 2.5% from the bottom, so at rest it is hidden in the pocket. Its two eyes are 12.4% circles at 41.4% from the top, 32.5% and 53.9% from the left; each has a black pupil of 58% with a white 30% glint at the upper left.

## 5. Load sequence

Text and prints are hidden until everything has loaded. Then, at time 0:

1. Texts rise 26u and fade in over 1 s, cubic-bezier(.16,.8,.3,1), with delays: logo 0, nav .06, top headline .1, paragraph .18, footer columns .3, footer headline .38 s.
2. The prints slide up out of the pocket one after another, left to right: start at .25 s + .11 s per slot, .85 s each, cubic-bezier(.16,.84,.3,1), from 0.72 of a print height below their place.
3. They arrive as blank paper. From .55 s into its own slide each photo **develops** for 1.9 s, cubic-bezier(.42,0,.58,1): opacity 0, greyscale, brightness 2.6, contrast 1.5; at 45% opacity .75, greyscale, brightness 1.7, contrast 1.25; at 100% the normal colour picture.

## 6. Hovering the row

- **Pop:** .25 s up, .24 s down, both cubic-bezier(.42,0,.58,1). Position and tilt move together. Moving to another print starts the drop and the next pop on the same frame. A change halfway continues from the current position.
- **Neighbours** lean away: 20u divided by the distance in slots, plus 2.4° divided by the distance, away from the raised print. Spring with stiffness 210, damping 29.
- **Paragraph:** old text fades out and moves 6px down over .22 s; the new one does the opposite after a .1 s delay.
- **Hit area:** test the pointer against the print's *rest* shape, topmost layer first; for the raised print also its raised shape extended down to the line. This prevents flicker when a print moves away from the cursor. Leaving the row drops everything.
- **Links:** each nav and footer link belongs to a print. Hover or keyboard focus raises it and turns the link #FF6A4D (.2 s); a click opens it. Darkroom: Lab, Develop, Our Lab, Location. Camera: Film, Policies. Card: Contact (both), FAQ, Hours. Negatives: Pricing, Scanning, Process. Portrait: People. Friends: About, Prints, Journal. The logo scrolls to the top.
- **Idle wave:** after 4.2 s from the start and 3.5 s without input, a soft wave runs through the row from left to right every 6 s: each print lifts 24u and turns 1.6° as it passes (bell shape, about 3.5 slots per second). Any mouse movement fades it out in .4 s.
- **Mascot eyes:** while the card is raised or opened, both pupils move toward the cursor, up to 32% of their own size, easing 22% of the way each frame.
- **Mascot hop:** clicking it (when raised or opened) plays .9 s: squash 1.12 x .84, jump 42% of its height with -9°, squash 1.1 x .87, second hop 13% with 5°, settle; it blinks once for .22 s. It does not open the card.

## 7. Drag, throw and re-order (mouse)

- Movement over 6px starts a drag; less counts as a click. The print follows the cursor exactly, comes to the front and tilts with its speed (0.008° per px/s, at most 14°).
- When its centre gets closer to another slot (24u of hysteresis), it takes that slot and the prints between shift over by one, with the 210/29 spring.
- On release it flies back into its slot with the speed it was thrown at (spring 95/17, speed capped at 2600 px/s; the landing slot is predicted .09 s ahead). It stays in front until it is nearly home.

## 8. Opening a print

**Flight:** .7 s, cubic-bezier(.45,0,.15,1), from its exact place, tilt and size to the screen centre at -1.4°. Size: height = the smallest of (viewport height minus the larger of 112px and 20%), (the smaller of 84% of the width and 620px) / 0.62, and 1000px. The print in the row is hidden meanwhile, and page scrolling is locked.

**Light:** a layer of rgba(12,12,12,.93) fades in with the flight. Over it, the safelight comes up in .55 s: a radial gradient (75% x 80% at 50% 42%) from rgba(168,18,8,.78) through rgba(74,6,3,.86) at 55% to rgba(24,3,2,.95). The paper border turns from #FBFAF7 to rgb(205,62,44) with it.

**Going blank:** in the first .6 s the photo fades back to blank paper.

**Rubbing:** keep two 64 x 104 grids, *chemistry* and *development*, both from 0 to 1. Every pointer move over the print (no button needed) paints a soft round brush into chemistry: radius 15% of the photo's width, strength 1 minus distance squared, interpolated along the path so fast strokes have no gaps. Each frame, development grows by chemistry x time / .95 s and never goes back.

**Shader**, one full-screen triangle with the photo and the development grid as a linear-filtered texture:
- Add two octaves of value noise (9 x 15 and 26 x 42 cells, weights .6 and .4) to the grid, strongest where development is halfway, so the edge looks like liquid.
- Dark parts of the photo appear first: each pixel fades in over a range of .38 that starts at .62 x its luminance.
- It appears as a slightly warm black and white picture and gains colour from 62% to 100% development.
- Undeveloped paper is rgb(.955,.945,.915) with very fine grain; half-developed areas get a faint wet sheen.
- Under the safelight everything is shown as luminance x rgb(.86,.15,.09), brighter around a point at 46%, 30% and falling off outward. A uniform from 0 to 1 blends between this and the normal colours.

**Finishing by itself:** when half the photo is developed, 2.6 s after the last rub, after 4.5 s without any rubbing, or on a click, a ring spreads from the last rubbed point and develops the rest within about a second. Then the red light fades over .9 s to the dark layer, the photo is in full colour and the hint changes.

**Flip:** a click on the finished print turns it around its vertical axis in .65 s, cubic-bezier(.45,0,.15,1), perspective 1800px, growing 5% halfway. The back has the note at 11% from the top, 9% from the left, 7% of the print width, line-height 1.95, rotated -2.5°, and the signature bottom right at 5.2%, rotated -4°. Another click turns it back.

**Under the print:** the hint (600, 17u, 14 to 22px) and the underlined `Put it back` button (15u, 13 to 19px, #CFCFCF, white on hover), 16px below, fading in over .3 s after the flight.

**Closing:** click outside, `Put it back` or Esc. The print flies back in .55 s to its raised place, turning to its front on the way, and then drops into the pocket. The contact card opens without the red light or rubbing and flips straight away.

## 9. Phones and upright tablets

Used when width / height is at most 21/20. u = the smaller of width / 390 and 1.55px; page margins 20u.

- Order: nav (14 top, logo 18, links 13.5 with a gap of 15), headline 34/36 at top 74, paragraph full width at top 194 (15, min 13px, line-height 1.35), prints, footer. The pocket area is at least 540u high. In the footer the headline (37/40, left) comes first, then the three columns spread over the full width, links 15.
- The prints become a **rail**: 164u wide, 158u apart, the current one in the centre and raised, the next ones cut by the screen edge. It starts on the second print, at rest. A sideways swipe moves the rail with the finger and raises whichever print is in the centre; on release it glides to the nearest one with its momentum (spring 120/22). Vertical swipes still scroll the page. A sideways trackpad scroll works too.
- 3 s after the start, a light pill (#F2F2F2, dark text, 13px 600, double arrow icon) reads `Drag to see every print`. It disappears after the first swipe or tap.
- A tap opens a print; rub with the finger.
- **From 600px wide:** u = the smaller of width / 470 and height / 660; headline 31/33 with the paragraph beside it on the right (46% wide, 13), pocket area at least 392u, footer in one row with the headline (29/32) on the right.

## 10. Keyboard and accessibility

- Every print is a button with a label such as `A silver film camera on a wooden table. Open print`. Tab or Left/Right moves between prints and raises them, Enter opens, Space turns or develops, Esc closes, and the focus returns to where it was.
- The opened print is a modal dialog. Focus outlines (2px white, 4px offset) appear for keyboard use only.
- The paragraph and the hint are polite live regions; hidden texts are hidden from screen readers.
- **Reduced motion:** no slide-in, wave, hop or developing. Prints switch state at once and open directly as finished photos.
- Without WebGL the print opens as a finished photo and everything else works.

## 11. Performance

Move prints only with translate3d and rotate, and only when the value changed. Upload all five textures and draw each once at load, and keep one canvas for the whole page at 1.5x pixel density at most, so opening a print never pauses.
