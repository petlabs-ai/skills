---
name: three-explainer
description: Plan, build, review, and render narrated explainer videos with Remotion, Three.js, and React Three Fiber. Use for technical animations, mechanism cutaways, and educational visualizations.
---

# Three.js explainer production

Use Remotion as the timeline and renderer. Use Three.js through React Three Fiber for shots that need spatial relationships, cutaways, or a visible mechanism. Use Remotion text and 2D graphics for names, units, equations, and captions.

## Load what the job needs

- Load `remotion-best-practices`, then the `remotion-markup` 3D guidance for canvas and frame timing. Use `remotion-render` for exports and `remotion-captions` for subtitles when available. [Official Remotion skills](https://www.remotion.dev/docs/agents/skills)
- Read `references/production.md` for story, art direction, narration, and review. Use `references/episode-brief.md` to write the shot list. Read `references/rendering.md` when wiring a canvas or validating an export.
- Use `examples/GearRatio.tsx` for a small working example of an entirely frame-driven 3D shot. Adapt the framing and labels to the current topic.

## Make the episode

1. **Research and outline.** Write the viewer's question and one takeaway. Record sources and flag simplified models. Outline a hook, the mechanism in steps, and a payoff. Make the initial shot pose the question visually.
2. **Set the look and timing.** Pick a hero still with legible labels and a clear focal object. Assign each shot one visual job. Draft narration line by line, create or ingest voice audio, then measure cues and place shot boundaries and highlights. Refine timing against playback.
3. **Build the strongest shot first.** Run a short real render around the hardest camera move, label, or effect. Check the output before building the rest of the episode. Use the design and geometry that best explain the action.
4. **Build the episode in scenes.** Use a shared palette, type scale, easing, and label conventions. Derive every changing transform, shader value, and highlight from the composition frame or a scene-local frame. Keep scene durations and speech cues in a single shot list. Keep source assets local to the project and record where they came from.
5. **Review renders.** Render a draft and inspect representative stills and the motion around cuts, overlaps, and narration cues. Provide the stills to a vision-capable reviewer if configured. Revise the largest issues and re-render the affected frames. Verify technical claims, label placement, subject continuity, narration intelligibility, and caption sync.
6. **Export and verify.** Produce an H.264 MP4, editable source, and a caption sidecar when applicable. Verify resolution, frame rate, duration, and expected audio with `ffprobe` or equivalent. Report the output paths, what you inspected, and any remaining limitations.

Work through the requested stages and fix recoverable errors. When an input is missing, use a reversible preview assumption and record it. Reuse the project's package manager, lockfile, and supported dependencies. Keep external publishing and paid renders within the user's authorization.
