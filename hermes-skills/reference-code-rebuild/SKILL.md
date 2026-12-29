---
name: reference-code-rebuild
description: "Rebuild a reference video's look and rhythm in code."
version: 1.0.0
author: YT Channel 03 Producer
license: UNLICENSED
metadata:
  hermes:
    tags: [reference-video, code-rebuild, frame-audit, threejs, storyboard]
    related_skills: [shot-director, three-explainer, still-to-film]
---

# Reference-to-code rebuild

Turn a reference video into an original, code-only rebuild. Use the video to learn **rhythm, layout grammar, and what each visual beat is for**. Do not use it as footage, texture, audio, a style source for exact assets, or evidence about the creator's software.

## When to Use

Use this when someone supplies a reference video and wants an original code/3D recreation, a production prompt for a coding agent, or frame-level style and rhythm analysis. Skip it for transcript summaries, generic mood references, or tasks that need publishing or paid generation.

## Before work

1. Fix the one audience takeaway and the owner's intended use (build prompt, review reference, or full original episode). Keep the source in a separate folder from anything the renderer can load as an asset unless the owner explicitly wants it in a private pack.
2. Keep owner-supplied style screenshots outside production assets. Translate what each picture does (illustration, quotation, verification, reaction) into new shots made from original art or independently verified, attributed source material for the new topic. Never crop, trace, composite or repurpose the supplied reference pictures, their characters or the evidence visible inside them for the new cut.
3. Extract frames only after reading the file with `ffprobe`. Record dimensions, frame rate, total picture frames, start PTS, container duration, audio stream facts, and a SHA-256. Do not infer duration from the filename or player UI.
4. Separate the three clocks: **picture frame** (0-based, `F / fps`), **container/seek time** (often offset by the first PTS), and **speech time** (container audio clock). State which clock every timestamp uses.

## Frame evidence

- Confirm one decoder: probe frame timestamps, then decode with a single thread and count frames. A `1:1` decode must match the probe count exactly; record the first and last frame and tick steps.
- Audit every frame, not just keyframes: light/dark coverage and a change score versus the previous frame. Compression changes scores, and equal-luminance color changes can hide. Treat scores as review candidates.
- Review a dense grid first (1 s in the opening minute, no gap over 4 s after), then a change atlas of threshold candidates. Label both. Candidate starts are not the creator's cuts; an image is often several frames after the event.
- Look at the tiles yourself. Do not describe motion, emphasis, or text from filenames or from an automated detector alone.
- Quote only legible text. If source pages are visible, read enough to identify what is being shown, but do not treat an on-screen source as independent verification.

## Speech evidence

Prefer the published transcript for narration and a visible source for numbers/names. If captions are unavailable or unreliable, use a locally cached ASR model in offline mode; keep that as a separate, clearly labeled evidence tier. Cross-check opening, ending, numbers, and names against the picture. Record segment count, transcript text span, and a spoken pace only as an estimate. Never claim continuous listening, stem separation, instrument/tempo provenance, or a specific production tool from a finished MP4.

## Build the prompt

Produce a master prompt plus a timed beat map, not a vague style brief. The master prompt should cover:

- assignment and non-negotiables: original drawings, no copied assets or voice, fictional data labeled, no recommendations, no sponsor recreation;
- a target visual system: canvas/aspect/fps, palette roles, ink construction, type/evidence rules, character and prop rules, Z/layer plan;
- a shot vocabulary with named recipes (proof-led open, source selection, baseline-vs-stress, presenter reset, method/correction, mechanism loop, callback) and one primary move per shot;
- camera rules for an orthographic page, with reframe targets and a stand rule for physical objects;
- a code contract: frame-timeline data, deterministic poses, seekable rendering, reuse, export settings, test gates;
- narration/edit rules tied to measured cues, not word-count estimates;
- a 20–35 s fictional calibration excerpt with new numbers, a label, and a viewer question;
- a beat map that gives each timestamp the picture, its writing job, and the recipe, plus an explicit “do not copy this” column.

Pitch two genuinely different approaches for the central visual treatment (for example ink-first orthographic versus lightly lit perspective). Use accuracy/rights as hard gates, then score comprehension, payoff, originality, continuity, and cost from 0–5 with reasons. Record why the winner won.

## Verify and hand off

- Assert counts the brief depends on: decoded frames, grid size, candidate count, beat count, calibration scene spans, and that beats are contiguous and ordered. Include the last frame and end-card interval separately from the container tail.
- Check Markdown link targets, balanced code fences, and archive CRC. Copy the MP4 into the pack only if the owner wants a self-contained reference pack; otherwise cite the original path and do not duplicate a large media file.
- Report exact measured evidence and plain limitations: sampled versus exhaustive, visual versus audio, candidates versus cuts, transcript versus ASR. No “watched it” claims when the evidence is stills plus a transcript.

## Delivery shape

- Production prompt for the coding agent.
- Evidence index with the raw data files, atlas page map, and the reproducible scanner/verification commands.
- A short handoff saying what is measured, what is inferred, and what remains unreviewed.

Keep the source video unmodified. Do not publish, spend, or connect a provider as part of this workflow.