# Offline verification recipes

Implement only the checks relevant to the project. Keep expected results and the observed evidence distinct. These checks are not substitutes for testing an actual isolated runtime or authenticating a provider.

## Protected profile audit

- Before project writes (or immediately after approval if the baseline itself must be saved inside the authorized root), enumerate existing profiles and record metadata per relative path: type, size, and modification time. Use `lstat` and skip directory links/junctions. Group configuration, stored skills, memory and job definitions separately from active runtime files such as cron locks/heartbeats. Keep auth file metadata separate; never open credentials to obtain a hash.
- Compare the same scoped records after the work. Keep per-entry metadata or separately hashed groups so a heartbeat cannot turn the entire result into an unexplained mismatch. Report exactly which groups differ and do not guess the cause. If the original audit kept only a combined digest, a recent-mtime scan can identify candidates, not reconstruct the prior contents.
- For a platform-native probe via Python, use `Path.resolve()` for the requested root and `lstat()` on each component. Handle symlinks, Windows reparse points and, when single-root file ownership matters, hard links. Reject traversal and Windows device/stream names at CLI boundaries. Explain that these are input checks, not race-proof confinement.

## Fixture-led pipeline and ledger

- For a stdlib project with tests under `tests/`, run `python -B -m unittest discover -s tests -v` from the workspace. Exercise one complete fixture job and denial cases; assert both the command result and the file/database state. `-B` avoids bytecode writes; inspect where child processes, test runners, and SQLite put their temporary files before running under a strict write boundary.
- Replay local success, charged failure, and one bounded retry keyed by task, unit and attempt. Feed them through the real routing and ledger, not a mock ledger. Assert unaffected units are not retried, fake costs never enter the project database, and live routing is denied even if the declarative config is changed. An unknown charge keeps its reservation open until reconciled.
- For a local SQLite gate, use integer minor units and one `BEGIN IMMEDIATE` transaction for reading headroom plus inserting a hold. Check the job cap and monthly spend plus pending holds, protecting the reserve and carrying unresolved holds through the accounting boundary. Require dated quotes, fees and FX provenance; record provider currency and converted costs. Reconcile each attempt once, including billed failures; record and pause on overages rather than suppressing them. Test two concurrent requests that each fit alone but exceed the cap together. Keep billing enforcement and real owner authentication outside the simulator; provider alerts are not hard limits, and stopping new work cannot reverse in-flight charges.

## When the pipeline produces video

- Use local synthetic stills, clips, and tones, and replay API-shaped metadata separately. Validate timing on the frame grid, then assemble with the installed FFmpeg. Probe the finished container, decode all audio/video, and round-trip subtitle text and times. Verify the frame count, dimensions, duration, codecs, and audio parameters rather than using file existence as the acceptance test. A test tone does not verify speech, and a technical pass is not editorial approval.
- If the encoder allocates too much frame-buffer memory, compare lower thread and lookahead settings on the same fixture before dropping resolution. Re-run the full frame-count and decode checks on the finished output; lower resource use does not establish higher visual quality.
