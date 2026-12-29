# Multi-channel shared controls

For a studio that runs several channel bots instead of one, the failure mode is silent
budget multiplication and cross-channel interference. Keep the controls below.

## One ceiling, shared accounting

- **Never multiply the monthly ceiling by the channel count.** A single authoritative ledger
  holds every channel's holds and settlements, so concurrent reservations contend on the same
  rows. Per-channel sums computed from separate databases are not a ceiling.

## Allocation and activation

- Give each channel an optional hard allocation cap so one channel cannot consume the whole
  ceiling; planning weights are hints, caps are enforcement.
- A channel without an approved identity stays in configuration mode and its reservation calls
  must fail closed at admission time. Gating in the UI alone is not enforcement.
- Refuse to self-authorize: shared control code exposes no owner-approval path. Approvals come
  from an authenticated owner interface outside the worker's reach.

## Bounded execution

- Default to one admitted job at a time, with a per-channel open-job cap. Treat concurrency as a
  hard limit, not a throughput promise. A full queue must reject or wait, never spill into
  parallel heavy renders.

## Separation that survives registration

- Each channel keeps its own memory, assets and topic history; never read another channel's
  directory, and never recycle the same video across channels.
- Registering a profile in a shared install does not give it separate secrets: profiles can fall
  back to a shared credential store. Provider keys belong in a broker the bots cannot read.

## Checks worth automating

- Cross-channel containment: one channel filling its allocation must still be refused by the
  shared operating cap, and the other channel must observe the reduced headroom.
- One stop blocks every channel and survives reopening the ledger; a queue slot must be released
  before the next admission.
- Typed generation requests reject self-supplied endpoints, keys, shell commands, and attempts
  beyond one retry per unit.
- Config-mode channels cannot reserve, and an unknown channel cannot reserve.
