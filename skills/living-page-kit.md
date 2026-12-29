# Living page kit (VBASE): page-story then living-page

Use when Peter wants a landing page, sales page, launch or waitlist page that looks premium and feels alive: scroll motion, a living hero picture, 3D cards, a working demo of the product. Works with or beside skills/motion-websites.md.

Source: living-page-kit.zip from VBASE, attached in Buffy's thread (files/living-page-kit.zip). The full kit is 650 KB of engine, guides, starter, tools and a finished example page (Roost example.html). It is not copied into this repo by hand; ask Buffy to attach the zip to the chat that needs it.

## The order of work (never skip step 1)
1. Story first: write story.md with the spine: Love (what the reader wants), Villain (what blocks them), Turn (one sentence that flips it), New life (their day after), One action (one verb, same button everywhere), plus the living thing (one picture that stands for the feeling after, e.g. a sleeping dog for "it is handled"). Use page-story: one idea per screen, each section opens the next, loud then quiet, let the reader touch the product by the middle. No invented reviews, numbers, logos or claims without a source.
2. Direction: write 10 lines in direction.md: feeling, living thing, colour journey, type, light, one signature move, three things the page will not do. Show 2-3 first screens that differ in idea if the person is around.
3. Living thing: make or choose one hero picture, rig it (scripts/make_hero.py asleep.png --awake awake.png --out site/img; tune in assets/tools/photo-rigger.html).
4. Build: copy assets/kit to the page as kit/ and start from assets/starter. Build the whole page rough top to bottom before polishing. Read references/engine.md, scenes.md, motion.md, cards-and-3d.md, live-product.md.
5. Look hard: python scripts/check_page.py site/index.html --out check, look at every screen on desktop, 390px phone and motion off. Plan three rounds.
6. Hand over: say what is a placeholder and what the person must supply.

## What feels expensive
One living thing that means something and reacts a little. Springs, not timers. Each scene becomes the next (same cards, new shape; same light, later hour). Huge tight type and lots of nothing. The product on the page, touchable. Real pictures, real words.

## What feels cheap (ban list)
Theme costume in menus and buttons; mascots that exist for no reason; drawn-on eyes or faces; the whole product UI shown tiny; someone else's page with words changed; three spectacles in a row; laptop fan (heavy animation); purple gradients, glass cards, three icons in a row, everything centred.

## House rules
Works without JS (real text, img, links, forms). prefers-reduced-motion gets a finished still page. Phones designed, not shrunk. Text never under moving things (data-keep). One clock: add motion as a Living.part or CSS, never a second animation loop. Only pictures and names the owner has rights to. Label what is not real yet. Never invent proof.
