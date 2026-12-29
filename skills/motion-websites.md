# Motion Websites

Build a site, landing page, hero, demo or redesign that looks made by a studio. Distilled from a close study of the MotionSites builder repo.

## 0. The prompt library (read this first)
The vault holds all 41 finished MotionSites build prompts, copied from the public repo at a pinned commit:
- `motionsites/PROMPTS.md` lists every prompt by group with its file path.
- Groups: `3d-website-builder` (8), `cinematic-scroll-websites` (10), `walk-in` (7), `examples` (16).
- Read the index, pick the ONE design closest in feel, then read that prompt file in full (it ships in this repo, so read the file at that path directly, or fetch it by its raw link). Never build from memory of a prompt.
- If a prompt file is missing or a group has gaps, fetch the same path from the public repo Motionsites-AI/claude-skill.
- Attribution: the upstream licence is kept at `motionsites/LICENSE-upstream.txt`. Use the prompts as private reference to build, and never leave the reference's own brand, pictures or text on a page.
- If a job used a prompt and we improved it (swapped in a better palette, a fixed scroll engine, a stronger signature), add a short note to the top of a copy in `motionsites/improved/<name>.md` in the vault so the next job starts from the better version.

## 1. The one rule that decides quality
AI sites look average because they start from a vague idea and weak media. Start from ONE real, finished reference design, keep its structure and motion, then change every brand thing.

## 2. Steps
1. Settle the brief without a round of questions: what, who, mood in three words, scope (hero by default).
2. Pick one reference from the prompt library. Only one, plus at most one idea from a second.
3. Write the scenes in one line each before coding.
4. Get real media: the user's own, generated, or the MotionSites media shelf. Never invent media URLs.
5. Build one self-contained index.html with inline CSS and JS unless it lives in an existing project.
6. Screenshot desktop (1440) and mobile (390), LOOK at both, fix blocking problems and the two weakest things, shoot once more.
7. Deliver with the file, the screenshot, the reference used and what you invented.

## 3. Composition
- First screen: mark, nav, one headline, one sub, 1-2 CTAs, one media plane. No card grids or icon rows up there.
- Anchors: centred stack, bottom-anchored, left column, or editorial four corners. Centred is the safe default, not the best.
- Text and subject never collide. Move or oversize the media before shrinking the type.
- Depth by layering: ghost word behind a cut-out, cut-out in front of the headline, inset frame with 16-24px padding and 24-40px radius.

## 4. Type and colour numbers
- H1 72-96px desktop, 36-48px mobile, line-height 0.95, tracking -0.02 to -0.05em, weight 400-500, never bold.
- H1 is 5-6 times body size. Two families max, plus optional mono labels at 10-13px with +0.15 to +0.3em tracking.
- 1 background, 1 foreground, 1-2 greys, 1 accent used on at most 3 element types.
- Hierarchy from opacity 100/80/60/40, not new colours.
- Page background equals the media's edge colour, so no overlay and no white flash.
- Near-blacks #000/#050505/#0a0a0a; off-whites #f0f0ee/#f7f5f0.
- Banned: purple or indigo gradients, glow orbs, blobs, radial gradient as the visual, heavy shadows.

## 5. Motion
- Entrance order: nav, eyebrow, H1, sub, CTA, strip. Steps 0.1-0.2s apart, finished by 1.5s.
- Base move: opacity 0-1 plus translateY 20-30px, optional blur 10px-0, duration 0.6-1.1s (0.8 default).
- Easing: entrances cubic-bezier(.16,1,.3,1); state changes (.4,0,.2,1).
- Reveals: IntersectionObserver threshold .15, rootMargin 0 0 -10%, y 20-40px, stagger base + i x step (150 + i x 120ms).
- Hover small: scale <=1.05, 150-300ms, active 0.97.
- One signature technique per page, 2-4 quiet supports. Never five effects in one viewport.
- Never animate backgrounds. No infinite pulses. Always a reduced-motion branch and a visible rest state.

## 6. Copy
- Headline 3-9 words over 2-3 lines, two beats or a contrast pair. Emphasise with italic serif or muted colour, never bold.
- Sub 1-2 sentences, 15-30 words. Nav 3-5 links. CTA 2-3 words, verb first.
- Microcopy: local time, "Available for projects" with a dot, index numbers.
- Never lorem ipsum, "Feature 1/2/3", or emoji as icons.

## 7. Failure guards
- White flash: html,body background is the first CSS rule; media fades in on loadeddata.
- Mobile 100vh: use 100dvh plus safe-area insets.
- Layout shift: fixed-height lines for typed text, reserved aspect ratios.
- Blank page if JS fails: rest state visible, force final state after 2 frames.
- Horizontal scroll: overflow-x clip. Never overflow:hidden on a sticky element's ancestor.
- Check the result against the two weakest things, not everything at once.
