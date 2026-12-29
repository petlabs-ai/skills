---
name: elite-storyboard
description: Use when mapping spoken beats to timed visual scenes.
---

# ELITE_STORYBOARD

**Use when:** mapping measured narration to visuals. Apply `policies/excellence.md`; the producer retains the cost and creative decisions.

1. Mark actual line boundaries from the voice track. Use a 30 fps timeline and scene milliseconds rounded to the nearest frame timestamp. Compare a motion-led and a diagram-led treatment for the hardest beat. Pick motion only when it clarifies a process, reveals a cutaway, or gives essential spatial context.
2. For every scene write: stable `id`, start/end/duration, `kind`, local asset basename, `motion`, prompt, camera, exact narration cue, and continuity reference IDs. Specify lens/composition, subject position, scale, lighting, camera move, transition intent, and what must remain stable. For a clip provide `clip_in_ms`. Keep prompts and expected quality evidence beside the job.
3. Plan the opening frame for mute viewing; protect safe areas and caption contrast. Compare the cutaway or label against the evidence before generation. Keep cue text ordered, legible, and non-overlapping.
4. Use `schemas/storyboard.schema.json` and `templates/storyboard.template.json`. Run `python -B -m studio validate <storyboard.json>`. For a targeted correction, change and version only the affected scene and any measured dependent timing.

**Verify:** Every shot has a purpose tied to a line, the timeline is contiguous, and visual changes are not later than the words they explain. A 30 fps validator will reject timing gaps and off-frame cuts.
