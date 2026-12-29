# Frame-audit recipe

Reusable sequence for a single reference MP4. Run from a private workspace; keep the source untouched.

## 1. Probe and decode

```bash
ffprobe -v error -select_streams v:0 -show_streams -show_frames \
  -show_entries stream=width,height,avg_frame_rate,time_base,start_pts,duration_ts:frame=best_effort_timestamp \
  -of json source.mp4
```

Then decode every frame once with a single thread to raw RGB on a pipe. Assert: decoded count == probed frame count; timestamps strictly increasing; step is constant; last frame time matches the last timestamp. A short clip with `-frames:v N` legitimately starts at a different PTS, so re-probe the clip rather than comparing against the long source.

```python
# Per frame: resize to 320x180, grayscale; score mean abs difference from previous frame
# and the share of pixels above a bright threshold. Keep these as review candidates, not cuts.
```

## 2. Sampling

- Grid: every 24th frame for the first 60 s, then at most 4 s apart, plus the final frame. Save those frames and a readable index.
- Candidates: the opening plus local maxima above two thresholds (a softer one for composition changes, a stronger one for hard changes), collapsing nearby peaks.
- Save candidate frames in a second pass; don't build one giant `select=eq(n,...)+eq(n,...)` filter. That form can fail to allocate on long files. Stream another raw pass and write only the requested indices.
- Reuse a complete frame CSV plus saved grid frames when only the report or atlases changed; add a `--resume` path. Re-decoding everything for a report-only fix wastes time and risks the same failure.

## 3. Packaging checks

- Verify MD5/SHA-256 of the source and the copy in the pack.
- Verify counts: frames, grid tiles, candidate tiles, beats, calibration spans.
- Verify beats are strictly increasing and contiguous; check the final frame and end-card interval separately from container duration.
- Check Markdown relative links exist and code fences are balanced.
- Verify archive CRC, file count, and the large media copy's checksum after extraction.

## 4. Report honestly

State exhaustive numeric measurement, visual sampling, and transcript evidence as separate tiers. Do not say you watched the whole video if the visual pass was sampled; do not say you listened if you used a transcript. Candidate counts are event candidates, not the creator's cut count.
