# Photo Well (photo-well)

Category: Photography | Type: hero | Source: https://motionsites.ai/design/photo-well

# Photo well and koi pond: an interactive 3D scene you scroll down into (rebuild prompt)

Build a single full-screen interactive page called **Stillwater**. You look straight down a deep round well whose wall is covered in hundreds of overlapping photographic prints laid in a spiral. At the bottom is a green koi pond with nine photographs floating on it, lily pads, eleven koi, and a figure in a straw hat sitting on a wooden jetty holding a fishing rod. Scrolling lowers the camera in a slow corkscrew from the top of the well down to just above the water. At the bottom the pointer becomes the fishing float: moving it ripples the water, clicking the water feeds the koi, and clicking a floating photograph lifts it out of the pond, flips it up to face you and shows its title, place and one sentence beside it, with a small live effect inside the picture (steam, rain, snow and so on). You can keep each photograph in a nine-slot basket or put it back. There is a rain toggle, a sound toggle (all sound is synthesised, there are no audio files) and a time-of-day slider from morning to night. Holding the pointer still clears the water and brings the koi closer, and a clock counts how long you have been still.

One HTML file, inline CSS, one inline ES module. three.js 0.160.0 is the only library. Everything is drawn in one WebGL canvas with hand-written shaders; the interface is plain HTML on top. Recreate it exactly as specified.

## 1. Fonts and colours

- **Geist** 400, 500, 600, 700 (clean grotesque sans): all interface text. Headings are Geist 600 with very tight tracking.
- **Geist Mono** 400, 500: the stillness clock only.
- Google Fonts: `https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&display=swap`
- Stacks: `"Geist","Helvetica Neue",Arial,sans-serif` (`--text`) and `"Geist Mono",ui-monospace,monospace` (`--mono`). The standalone embeds the latin woff2 files as base64.

| Token | Value | Use |
|---|---|---|
| `--deep` | `#071C18` | page background, WebGL clear colour, text on the solid button, float outer ring |
| `--jade` | `#14503F` | reserved accent (declared, not used by any rule) |
| `--print` | `#E9E6D4` | all text, slider track and thumb, solid button fill, fishing line |
| `--koi` | `#E8602C` | the orange ring of the fishing float |
| `--lily` | `#E79DB5` | pressed state of Rain and Sound, the "where" line of a moment, focus ring |
| `--night` | `#0D1A36` | reserved |

`--pad: clamp(18px, 3vw, 44px)`; `--ease: cubic-bezier(.2,.7,.2,1)`. `body`: Geist 500, 16px/1.4, letter-spacing -.012em, antialiased, `overflow-x: hidden`. Focus ring: 2px solid `--lily`, offset 4px, radius 3px.

## 2. Assets (use these exact URLs)

Every picture is a 2688 × 1520 PNG on the same host, with a lighter WebP beside it. Load the WebP first with `crossOrigin = "anonymous"` and fall back to the PNG if it fails:

- WebP: `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_<id>_min.webp`
- PNG: `https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_<id>.png`

**Nine floating photographs** (16:9, used whole):

| # | Moment | id | Picture |
|---|---|---|---|
| 1 | First tea | `101505_6cb334de-26bc-4a06-877a-845107e9c8ad` | A green tea bowl on a wooden saucer on a low table by an open paper window, maple leaves outside |
| 2 | Rain, indoors | `101507_06fb2c4e-294f-4a69-a25e-9b0af120d5b1` | An old window streaked with rain looking over terracotta rooftops, a pot of basil on the sill |
| 3 | The good chair | `101511_1b162e71-f52f-471e-8a7f-e3006aa5d84e` | A ginger and white cat curled asleep on a grey blanket in an armchair, in warm afternoon sun |
| 4 | One red leaf | `101514_4ffdc59f-9ea4-4e20-83bd-82dcf4fdd752` | A mossy forest stream with a small waterfall and a single red maple leaf on a rock |
| 5 | Nobody’s bicycle | `101512_f6698a04-2e83-4aa2-a214-d3070742f147` | An old bicycle with a wicker basket leaning on an ivy-covered ochre wall in a narrow lane |
| 6 | After breakfast | `101509_268e33fe-6fd7-47dc-9d88-0c4b7030d6c2` | A sunlit kitchen table after breakfast: a jug of wildflowers, a mug, a bowl, a half-peeled orange and crumbs |
| 7 | Hardly any wind | `101510_5acfc648-9afc-4df3-966d-c0837bf2315e` | A path through a tall green bamboo grove |
| 8 | Valley, not up yet | `101510_07997933-bced-4a2a-beb2-17795d6e18ab` | A valley filled with mist at dawn under a pink sky, one roof showing |
| 9 | Lamp left on | `101508_8e792d86-76e9-44bb-830d-73c1f3323f90` | A white wooden house with a lit window on a snowy street at blue hour, town lights across the water |

**Other artwork:**

| Use | id | How it is cut |
|---|---|---|
| Wall sheet A (nine more quiet scenes in a 3 × 3 grid) | `101512_257261db-e0bc-4e3b-b51e-f0e842363591` | cell j: source x = (j mod 3) × 896 + 12, y = floor(j / 3) × 507 + 8, 872 × 490 |
| Wall sheet B (nine more, 3 × 3) | `101513_f68935c6-1f22-471d-95d9-7551bc346429` | same |
| Pond bed (pebbles, sand and sunken leaves seen from above) | `101506_fe6c0bc3-e1fb-4538-aa73-0ec3c6f2b306` | the centre square: x 584, y 0, 1520 × 1520 |
| Koi sheet (six koi seen from above on transparency, 3 × 2: top row orange-and-white, gold, red-white-and-black; bottom row white, black-and-orange, orange; all facing right) | `101506_95c73a3a-edb5-4764-ba84-d1e949bf939e` | fish i: x = (i mod 3) × 896, y = 247 for the top row and 828 for the bottom row, 896 × 510 |
| Lily sheet (six plants from above on transparency, 3 × 2: three kinds of pad in the top row, three flowering lilies in the bottom row) | `101515_42aecec3-b374-4018-ab00-751a70e10381` | plant i: x = (i mod 3) × 896, y = 0 or 760, 896 × 760 |
| Jetty (top-down wooden jetty on transparency with a seated figure in a conical straw hat at its right end, a wicker basket and a folded cloth beside them) | `101514_6bdb3293-0153-475e-8e65-2e4eb76734b3` | whole image |

Full URLs, for reference:

- photo 1: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101505_6cb334de-26bc-4a06-877a-845107e9c8ad_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101505_6cb334de-26bc-4a06-877a-845107e9c8ad.png)
- photo 2: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101507_06fb2c4e-294f-4a69-a25e-9b0af120d5b1_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101507_06fb2c4e-294f-4a69-a25e-9b0af120d5b1.png)
- photo 3: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101511_1b162e71-f52f-471e-8a7f-e3006aa5d84e_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101511_1b162e71-f52f-471e-8a7f-e3006aa5d84e.png)
- photo 4: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101514_4ffdc59f-9ea4-4e20-83bd-82dcf4fdd752_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101514_4ffdc59f-9ea4-4e20-83bd-82dcf4fdd752.png)
- photo 5: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101512_f6698a04-2e83-4aa2-a214-d3070742f147_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101512_f6698a04-2e83-4aa2-a214-d3070742f147.png)
- photo 6: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101509_268e33fe-6fd7-47dc-9d88-0c4b7030d6c2_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101509_268e33fe-6fd7-47dc-9d88-0c4b7030d6c2.png)
- photo 7: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101510_5acfc648-9afc-4df3-966d-c0837bf2315e_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101510_5acfc648-9afc-4df3-966d-c0837bf2315e.png)
- photo 8: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101510_07997933-bced-4a2a-beb2-17795d6e18ab_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101510_07997933-bced-4a2a-beb2-17795d6e18ab.png)
- photo 9: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101508_8e792d86-76e9-44bb-830d-73c1f3323f90_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101508_8e792d86-76e9-44bb-830d-73c1f3323f90.png)
- wall sheet A: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101512_257261db-e0bc-4e3b-b51e-f0e842363591_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101512_257261db-e0bc-4e3b-b51e-f0e842363591.png)
- wall sheet B: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101513_f68935c6-1f22-471d-95d9-7551bc346429_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101513_f68935c6-1f22-471d-95d9-7551bc346429.png)
- pond bed: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101506_fe6c0bc3-e1fb-4538-aa73-0ec3c6f2b306_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101506_fe6c0bc3-e1fb-4538-aa73-0ec3c6f2b306.png)
- koi sheet: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101506_95c73a3a-edb5-4764-ba84-d1e949bf939e_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101506_95c73a3a-edb5-4764-ba84-d1e949bf939e.png)
- lily sheet: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101515_42aecec3-b374-4018-ab00-751a70e10381_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101515_42aecec3-b374-4018-ab00-751a70e10381.png)
- jetty: https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101514_6bdb3293-0153-475e-8e65-2e4eb76734b3_min.webp (backup https://d8j0ntlcm91z4.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/hf_20261219_101514_6bdb3293-0153-475e-8e65-2e4eb76734b3.png)

Library: `https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js`, mapped to the bare name `three` with an import map, imported as `import * as THREE from 'three'` in a `<script type="module">`.

While loading, a centred line in Geist 600, 22px, letter-spacing -.04em reads "Filling the pond, N%" (15 pictures); it fades out and the canvas fades in over 1.2s when everything is ready (class `ready` on `<html>`).

**Textures built at load** (2D canvases turned into sRGB `CanvasTexture`s, anisotropy 8): each photograph at 1680px wide; the bed at 1400px; the jetty at 1800px; six koi at 560px wide; six lilies at 480px wide; and one **wall board** of 4080 × 1920 holding all 27 pictures in a 6 × 5 grid of 680 × 384 cells (cells 0 to 8 from sheet A, 9 to 17 from sheet B, 18 to 26 the nine floating photographs; the last three cells stay empty).

## 3. Page structure and interface

```
canvas#gl          fixed, full window, touch-action pan-y
div#track          height 620vh: it only gives the page its scroll length
div.load           "Filling the pond"
main.ui            fixed, full window, pointer-events none (buttons, inputs and labels re-enabled)
  div.brand        "Stillwater"
  div.tools        Rain · Sound · time-of-day slider
  section.intro    giant title, sentence, button
  section.hud      tip line + nine basket slots (left), stillness clock (right)
  section.moment   title, where, sentence, "Keep it" / "Put it back"
```

All interface text has only a hairline `text-shadow: 0 1px 1px rgba(0,0,0,.3)`. There are **no gradient shades, scrims or dark panels behind the text** in any state: the type sits directly on the pictures and the water.

Three state classes on `<html>` drive everything: `down` once scroll progress passes .05, `pond` once it passes .93, `focus` while a photograph is held (plus `shown` once its text may appear).

- **Wordmark** (top left at `--pad`): "Stillwater", Geist 600, 22px, line-height 1, letter-spacing -.045em. Invisible at the top of the page, fades in with `down`.
- **Tools** (top right, gap 26px, each control at least 40px tall): text buttons "Rain" and "Sound" that turn `--lily` when pressed (`aria-pressed`), then the current time name ("Morning", "Midday", "Dusk", "Night"; right-aligned, min-width 66px) and a 132px range slider with a 2px `--print` track and an 18px round `--print` thumb. Slider range 0 to 1, step .005, start .12. Names: below .25 Morning, below .52 Midday, below .78 Dusk, else Night.
- **Intro** (bottom left at `--pad`, max-width `min(760px, 100vw − 2 × --pad)`): only the `h1` "Stillwater" in Geist 600, `clamp(52px, 8.5vw, 136px)`, line-height .86, letter-spacing -.065em, pulled left by .05em. There is no sentence and no button under it; the visitor simply scrolls. With `down` it fades out (.5s) and slides up 24px (.8s).
- **Solid button**: `--print` fill, `--deep` text, min-height 46px, padding 0 20px, radius 4px, weight 600, no text shadow; hover `#fff`.
- **HUD** (bottom, left and right at `--pad`, visible only with `pond`): on the left a 15px tip line (starts "Click a floating photo to catch it.") above a row of nine slots, each a 58 × 36px button with a 2px border `rgba(233,230,212,.5)`, radius 2px, fill `rgba(7,28,24,.5)`; a kept photograph shows as the slot's background image with a solid `--print` border; slots lift 4px on hover. On the right, right-aligned: the label "Still for", the clock in Geist Mono 500, `clamp(44px, 5vw, 72px)`, line-height .95, letter-spacing -.06em ("0:00"), and under it "Longest m:ss" once there is a record.
- **Moment panel** (bottom right at `--pad`, width `min(29vw, 430px)`): `h2` in Geist 600, `clamp(44px, 5vw, 80px)`, line-height .9, letter-spacing -.058em, pulled left by .03em, 14px above the next line; the place in `--lily`; the sentence at `clamp(17px, 1.3vw, 20px)`; then, 24px lower, the solid button "Keep it" and an underlined text button "Put it back" (gap 22px). It fades and rises 16px into place when `focus shown` is set. While a photograph is held the wordmark, tools, intro and HUD are hidden.

## 4. The nine moments

| # | Title | Where | Sentence | Sound layer | Effect inside the picture |
|---|---|---|---|---|---|
| 1 | First tea | Uji, 6:10 am | Too hot to drink yet. Nothing to do but hold the cup and wait. | birds | 0: steam rising from the cup |
| 2 | Rain, indoors | Porto, a Tuesday | Every plan for the day, quietly cancelled. The basil is pleased. | rain | 1: raindrops running down the window glass |
| 3 | The good chair | Ghent, 4:30 pm | It was your chair once. You sit on the floor now and that is fine. | purr | 2: dust motes drifting in the light |
| 4 | One red leaf | Yakushima, October | It had the whole forest to land in and it picked here. | stream | 3: the stream water shimmering |
| 5 | Nobody’s bicycle | Lucca, after lunch | It has been leaning there since spring. Someone still pumps the tyres. | cicadas | 2: dust motes |
| 6 | After breakfast | Aarhus, Sunday | The crumbs can stay a bit longer. So can you. | birds | 2: dust motes |
| 7 | Hardly any wind | Arashiyama, 7:00 am | A thousand stems, all leaning the same small amount. | leaves | 4: the bamboo swaying, more toward the top |
| 8 | Valley, not up yet | Asturias, 5:50 am | One roof showing. Somewhere under there, a kettle. | wind | 5: a band of mist sliding across |
| 9 | Lamp left on | Bergen, December | They knew you would be late, and that it would be snowing. | wind | 6: snow falling |

## 5. The scene

Units are metres-ish; y is up; the pond is the disc of radius **R = 6.4** at y = 0. Camera: perspective, 55° vertical field of view, near .1, far 90. Renderer: antialiased, pixel ratio `min(devicePixelRatio, 2)`. If the smoothed frame time stays above 26 ms, the pixel ratio drops by .4 (not below 1) every 90 frames.

One shared set of light uniforms feeds every shader: time, a light colour, night (0 to 1), dusk (0 to 1), a dim factor (1 normally, .3 while a photograph is held, eased), clarity and rain.

**Time of day.** The slider value t (eased toward its target at rate 2.2/s) picks the light colour by linear interpolation between these stops: 0 → (1.06, .97, .82); .35 → (1.08, 1.08, 1.02); .66 → (1.06, .62, .42); .85 → (.2, .28, .46); 1 → (.15, .22, .4). Night = clamp((t − .66) / .2). Dusk = clamp(1 − |t − .66| / .24).

### 5.1 The well wall

- An instanced mesh of 16:9 planes: **17 prints per turn**, rising **1.22** per turn, from y = .34 up past y = 37 (about 510 prints). The wall radius grows with height: `R + .12 + y × .1`, so the well opens like a funnel.
- Print i sits at angle `i × 2π / 17` (plus a tiny stagger), faces the centre and leans back by about .5 rad (±.07 random), is about 1/17 of the circumference wide (×1 to 1.1), is rotated a few hundredths of a radian at random, and alternate prints sit .05 further in so they shingle.
- Each print shows one random cell of the wall board, avoiding the same picture as its near neighbours along the spiral and on the turns directly above and below. A cream border (2.8% × 5% of the print, colour (.78, .76, .64) with fine grain) frames the picture.
- Shading: darker toward the bottom of the well (×.34 at the water to ×1 at y = 22) and toward each print's lower edge; tinted green near the water; moving caustic light on the lowest prints; at night a warm lamp glow on one side of the lower wall.
- Prints sway very slightly. When the pointer is over the wall (not over the pond), the prints near the point it hits lean out toward the camera by up to .75 and brighten, and the cursor becomes a pointer.
- **Clicking a wall print knocks it off:** it leaves the wall, tumbles down with a side-to-side sway while growing to 1.5 wide, lands flat on the water with a ripple and a plop, floats for 5 seconds, then sinks and fades over 2 seconds.
- Behind the prints is a dark open cylinder (`#03100d`).

### 5.2 The water

- A real **height-field simulation** on a 256 × 256 half-float texture, stepped twice per frame: `velocity += (average of 4 neighbours − height) × 1.6; velocity ×= .986; height += velocity; height ×= .997`, with up to 12 gaussian drops added per step and the field forced to zero outside the pond's circle.
- Everything under the surface (the bed, koi and their shadows, lily shadows, photograph shadows, the jetty's shadow) is first drawn from straight above with an orthographic camera into its own texture (2048², 1024² on narrow screens). The surface shader then samples that texture **offset by the water's slope**, so ripples really bend what is below.
- On top of that the surface adds: two layers of animated caustics, a lens term that brightens crests, a cloudy green murk that hides the bed, a sharp specular glint, a soft sky reflection that turns orange at dusk, a moon reflection and a warm lamp reflection at night, and a dark rim near the bank.
- **Clarity:** murk is thick while the pointer moves and thins out as you hold still: clarity = clamp((seconds still − .8) / 3), eased. Still water shows the pebbles and the koi clearly.
- The pointer leaves a trail of small ripples as it moves across the pond.
- **Rain:** when on, about 38 drops a second land at random points of the pond.

### 5.3 Koi

Eleven koi, each 1.25 to 1.9 long, drawn as flat textured strips just under the surface with a soft dark shadow below them. Their bodies bend in a travelling sine wave that is stronger toward the tail and faster when they swim faster. Behaviour, in order of priority: wander with a slow wobble and stay inside radius 4.5; keep apart from each other; if there is food, race to the nearest pellet and eat it when the head reaches it (small ripple, high plop); if the pointer moves fast within 1.9 of a fish, it darts away; if the pointer has been still for more than 2.5 seconds, they drift in and circle it. Turning and speed are eased, never instant.

**Feeding:** clicking open water drops six tan pellets in a small cluster with a ripple and a plop, and the tip changes to "They’re hungry. Click anywhere on the water to feed them again."

### 5.4 Lilies

Sixteen lily plants around the edge of the pond in five clusters, sizes .7 to 1.5, each anchored to its spot by a soft spring. They are nudged aside by the moving pointer and by floating photographs, rock slightly, and cast a shadow on the bed. Flowering lilies sit above the pads.

### 5.5 The floating photographs

- Nine prints, 1.95 wide, 16:9, each with a cream border (2.6% × 4.6%, colour (.82, .80, .69)) and a soft shadow on the bed, lying flat on the water at a slight random angle.
- Home positions in a wide window (x, z): (1.7, −.1), (−1.9, −4.3), (.95, −3.5), (3.5, −2.75), (4.2, .35), (3.4, 3.25), (.75, 3.0), (−1.9, 3.75), (−4.1, −3.1). In a portrait window: (.9, .4), (−1.7, −4.7), (.9, −4.2), (2.3, −2.3), (−.9, −2.5), (2.2, 2.4), (−.9, 2.5), (1.2, 4.5), (−1.7, 4.5).
- They bob gently, drift around their home on a spring, push each other apart, are nudged by a fast pointer passing close by, and stay inside radius R − 1.
- Hovering one lifts it .12, enlarges it 6% and brightens it; the fishing float rises and grows 1.5×; the cursor is hidden (the float is the cursor). The tip becomes "Click to catch it, or drag it around."
- **Dragging** moves it (with small ripples); releasing leaves it where you dropped it.

### 5.6 The jetty, the rod and the float

The jetty picture (8 wide) lies just above the water at the left, reaching in toward the centre, with its shadow on the bed. A tapered brown rod (`#7c5a2c`) curves from the figure's hand toward the float, and a thin cream line runs from the rod tip to the float; both are redrawn every frame as curved ribbons. The float is four stacked discs: dark ring (.15), cream (.125), orange (.085), pale highlight (.03). At rest it drifts in a small loop near the centre; at the pond it follows the pointer closely.

### 5.7 Fireflies

Seventy additive points drifting above the water, visible only at night, pulsing warm yellow.

## 6. Scrolling down the well

Scroll progress p = scrollY / (page height − window height), eased (rate 5/s). With k = smoothstep(p) and open = 1 − k:
- camera height = mix(rest height, 33, open), where the rest height is 12 (in portrait, between 12 and 18 so the whole pond fits the width);
- the camera circles off-centre as it descends: horizontal offset radius `open × 3.4` at angle `open × 5.2 × .8 + 2.2`, and its "up" vector rotates by `open × 5.2` rad, so the view corkscrews;
- it looks at a point slightly off the pond centre that converges on the centre at the bottom;
- the pointer adds a small parallax (up to .45 sideways, .35 forward, eased).
- "pondness" = clamp((p − .8) / .18); pond interactions switch on above .9.

There is no "go down" button: the descent is driven by scrolling only.

## 7. Catching a photograph

Clicking a floating photograph (a press and release less than 8px apart):
1. A cast "whoosh" plays; after a short wind-up (.35 of the timeline) the water splashes in five ripples around the print with a plop.
2. Over about 1.3 seconds the print rises from the water to a position 5 units in front of the camera, turning to face you and growing, with a paper-like bend that peaks halfway. The fishing line pulls it up and the rod bows; more small ripples follow it.
3. In a wide window it comes to rest on the left: up to 60% of the view width (and at most 80% of the height), 4.5% in from the left edge and slightly above centre. In a portrait window it is 90% of the width in the upper part.
4. The rest of the scene dims to 30%. At 72% of the way the text panel appears and focus moves to "Keep it".
5. The picture's own effect fades in as it rises (see the table in section 4): steam, running raindrops, drifting dust motes, shimmering water, swaying bamboo, sliding mist or falling snow.
6. Once it is up, it tilts slightly with the pointer, and where the pointer moves over it the picture ripples as if still wet.
7. The moment's sound layer fades in half a second after the click (if sound is on).

- **Keep it:** the print shrinks away toward the bottom-left into the basket; its slot fills with the picture. Tip: "In your basket. Click it to look again." after the first, "N still floating." after that, and "That’s all nine. Nothing left to do but sit." when all are kept, at which point the time of day moves to night (.95).
- **Put it back** (also Escape, or clicking anywhere off the print): it flips back down to where it was with four ripples and a plop. Tip: "Back in the water."
- Clicking a filled basket slot lifts that photograph again from the basket.
- Scrolling is locked while a photograph is held.

## 8. Stillness

While at the pond a timer counts the seconds since the pointer last moved, a key was pressed or anything was clicked, shown as m:ss. Moving resets it; if the run was over 3 seconds and beat the record, "Longest m:ss" is updated. After 6 still seconds the tip reads "Good. The water clears and the koi come closer when you hold still."

## 9. Sound (Web Audio, off until "Sound" is pressed)

A 5-second stereo white-noise buffer is the source for everything; there are no audio files. Looping layers, each a filtered copy of the noise with a slow tremolo: water (low-pass 420 Hz), rain on the pond (high-pass 1800 Hz), indoor rain (band-pass 2600 Hz), stream (band-pass 900 Hz), leaves (band-pass 3400 Hz), wind (band-pass 380 Hz), plus two cricket tones (4300 Hz and 5600 Hz sines chopped at 15 and 38 Hz), a purr (noise under 260 Hz chopped at 25 Hz with a slow breathing swell) and bird chirps (one to four quick rising sine notes, at random about every second, quieter toward night).

Mix: by the pond you hear water and birds, with crickets fading in at night and rain if it is on. Holding a photograph swaps in that moment's layer and pulls the pond sounds down. One-shot sounds: a rising sine "plop" for ripples, food and landings (pitch varies), and a band-passed noise "whoosh" for the cast and for flicking a print off the wall.

## 10. Small screens and accessibility

At 820px and narrower, or portrait: tools gap 16px, slider 84px wide with the time name hidden; title 15vw; the HUD stacks with the clock above the slots, slots shrink to share the width at 30px tall; the moment panel spans the width at the bottom (no shade behind it). Under 520px tall the clock is hidden, moment titles are 38px and the main title 64px.

`touch-action: pan-y` on the canvas so the page still scrolls; a touch that starts on a floating photograph does not scroll. The canvas is `aria-hidden`; the tip line and the moment panel are `aria-live="polite"`; each slot has a label ("Catch: First tea" or "Look again: First tea").

Reduced motion: no camera corkscrew or parallax (the camera simply lowers), scroll progress is not eased, catching and returning are near-instant, and CSS transitions are cut to .01s.

## 11. Acceptance checks

- At the top you look down a funnel of overlapping photographs to a small green pond far below, with the giant word "Stillwater" at the bottom left.
- Scrolling spirals the camera down until the pond fills the view; the wordmark, tools and then the basket and clock appear.
- Moving the pointer over the wall makes nearby prints lean out; clicking one sends it tumbling into the water.
- At the pond the float follows the pointer, ripples trail behind it and bend the pebbles and koi below, and clicking water feeds the koi.
- Clicking a photograph lifts it to the left of the screen with its title, place and sentence on the right, its effect running inside the picture; "Keep it" fills a basket slot; "Put it back" returns it with a splash.
- Holding still clears the water, brings the koi in and runs the clock.
- The slider moves the light from warm morning through orange dusk to blue night with fireflies, a moon and a lamp glow.
- No horizontal scroll at any width; no console errors.
