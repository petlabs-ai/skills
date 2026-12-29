# Message delivery diagnostics

Distilled checks for duplicated assistant messages. Establish the layer before editing anything.

## Layer order

1. Generation and streaming: single-writer fences and interim-text dedup usually prevent the
   backend from emitting two final messages.
2. Gateway fan-out and replay: multiple live sockets on one backend can deliver every event twice;
   look for epoch- and sequence-based dedupe applied to primary and secondary peers.
3. Desktop rendering: interim/complete folding collapses a duplicate final onto an existing bubble.
4. Persistence and replay: duplicate stored rows are filtered by `active` / `compacted` flags and
   folded by display generation.

## Checks that decide the layer

- Grep both source and the SHIPPED frontend bundle for dedupe markers. A guarded source tree with
  an unguarded bundle explains a live recurrence without any new defect.
- Query state read-only for repeated `message_uid` or identical key tuples, then check whether visible
  rows share a display identity. Hidden duplicates with one active generation are not the cause.
- Display duplicates cannot trigger repeated tool actions: tool calls execute in the backend turn
  loop, ids are uniquified on replay, and approval resolutions are idempotent. Say this explicitly
  when asked about unintended repeated actions.

## Repair gate

Reproduce the trigger with a bounded two-socket or skewed interim/complete frame capture before
patching. If the trigger was not reproduced, report a ranked hypothesis and add a regression case
around the existing guard; do not present a runtime change as a verified fix.
