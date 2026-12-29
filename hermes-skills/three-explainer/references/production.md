# Story, art direction, and review

## Build an explanation around visible cause and effect

- Write the narration as something a person would say out loud. Start with a question about an observable result. Introduce only the part names a viewer needs for the next action. End by answering the same question with the model on screen.
- Give every shot one teaching job. Use an orthographic view when relative positions and dimensions matter. Use perspective, an exploded view, or a section cut when the viewer needs depth or access to an internal part. Keep the illustration schematic when exact dimensions are unavailable. Identify a schematic when that distinction matters to the explanation.
- Define a compact palette with a neutral base and a meaning for each accent. Keep one meaning per accent throughout the episode. Put short labels next to the relevant parts. Use camera movement to reveal or follow an event, and hold still while viewers read numbers or compare states. Reserve 2D screen space for captions.
- Build details in order of teaching value. Silhouette, contact points, direction, scale, text, and timing come before particles, depth of field, bloom, and other finishing effects. Check the look at the intended viewing size.

These choices apply signaling, coherence, and verbal/visual timing principles from [Mayer's review of instructional video design](https://www.sciencedirect.com/science/article/pii/S2211368121000231).

## Time it to the voice

- Record a real read or synthesize a scratch voice early. Use one voice and a consistent pace. Listen for technical names, units, awkward pauses, and quiet or clipped words. Save the edited voice track with the project so a retry can reproduce the timing.
- Use the actual waveform or caption timestamps to place reveals. For example, begin highlighting the output gear when the narrator names it and leave the half-turn visible through the end of the sentence.
- Import `.srt` into `@remotion/captions` or generate a first-pass caption JSON from the narration. Review spelling, cue boundaries, and reading speed. Keep caption cues editable. A clean voice with subtle action sounds is often enough. Keep any music below the narration.

[Hermes voice and TTS](https://hermes-agent.nousresearch.com/docs/user-guide/features/tts) · [Remotion captions](https://www.remotion.dev/docs/captions/) · [Whisper CLI](https://www.remotion.dev/docs/cli/whisper/transcribe)

## Inspect three kinds of evidence

| Evidence | What to look for |
| --- | --- |
| Hero still and per-shot stills | Silhouette, contrast, one obvious focal point, safe margins, and clear distinction between captions and diagram labels |
| Draft playback | Cause appears before effect, the eye can follow the action, cuts feel motivated, labels point to the intended part, and motion starts and settles with the narration |
| Final file and sidecar | Correct duration and aspect, first and last scenes intact, technically correct labels and units, intelligible audio, and a synced caption file |

Sample frames just before and after challenging cuts as well as the center of each shot. Ask a vision reviewer to identify the frame, visible issue, and one specific correction. Compare before and after with the same frame numbers. Ask a viewer to explain the mechanism in one sentence when human review is available.

## Optional Hermes skills

- **`dream-loop`** compares concept art against rendered stills. Use the comparison loop for hero shots and detailed materials. Supply a reference frame yourself if an image-generation tool is unavailable.
- **`concept-diagrams`** is a reference for concise diagram layouts, arrows, grouping, and legible labels. Put the resulting 2D overlay on the Remotion timeline.
- **`kanban-video-orchestrator`** is an option for repeated production with parallel research, asset, or review work. Give each worker a concrete deliverable and use one writer for the shared timeline.

[Hermes optional skills catalog](https://hermes-agent.nousresearch.com/docs/reference/optional-skills-catalog)
