# Running a screen's forward test

Every screen must be judged on legs chosen BEFORE the results were known. This
is the procedure that tells you whether a screen has an edge, and it is the
part that is easy to skip and impossible to recover later.

## Why it matters

A rule fitted to settled results can look perfect and mean nothing. A screen
here read 11/11 = 100% on the data that produced its own thresholds, and
6/11 = 54.5% against a 54.3% break-even forward. The in-sample number was
below even its own Wilson lower bound. Every backtest percentage without a
forward counterpart is untested.

## Procedure

1. **Log every candidate before kickoff.** One JSONL row per leg: event name,
   `eventId`, exact line, price, the full-game line, the ratio, league,
   timestamp, whether it passed the rule, and *why it failed*. Logging the
   rejects matters — the complement bucket is what tells you the rule is doing
   work rather than riding league or price.
2. **Persist `eventId` in the log.** The board endpoint only lists the current
   game day's fixtures, so a leg logged without an id becomes permanently
   unsettleable once the slate rolls over. If the board returns
   `eventId: None`, resolve it from the event endpoint or another board page
   before writing the row.
3. **Dedupe on event, not just event-plus-line.** The book moves first-half
   lines between scans, so one fixture appears on two lines. Two legs on one
   game are perfectly correlated and cannot fail independently: keeping both
   double-counts the game in the hit rate.
4. **Verify fixture identity before settling.** Require the event endpoint's
   teams, league and tip-off to match the pre-tip row. An `eventId` found near a
   fixture name in board JSON can belong to the next event; never trust it until
   the event payload matches. Read `gameScore` by the competition's period format:
   Q1+Q2 for quarters, period 1 for halves. Extra overtime entries do not change
   the format. A final SportyBet game typically reports `matchStatus: "Ended"`.
5. **Grade from the forward ledger only.** Report the hit rate, mean
   price-implied break-even (`mean(1 / decimal odds)`), and Wilson interval.
   Break-even still includes the bookmaker's margin. At mixed odds also check
   flat-stake net return: sum the winning decimal payouts and subtract the
   number of graded legs.
6. **Compare against the whole scanned population**, not just the passes. If
   the passes beat break-even but the population does not, and the population's
   interval contains break-even, the market is efficient and the screen found
   nothing.
7. **Require n >= 40 forward legs before believing any hit rate.** Below that,
   a single leg flips the number by 5-8 points.

## Decision rule

- Forward CI **excludes** break-even and the edge is positive -> candidate, but
  size on the CI lower bound, not the point estimate.
- Forward CI **contains** break-even -> the screen is dead. Disable it, say so
  plainly to the user, and do not re-fit.

## The trap

When the forward test comes back negative you will notice a sub-slice that
looks good ("price 1.85-1.90 hit 60% on 20 legs"). Cutting that out and
re-arming the rule is not a discovery — it is the same fitting error that
produced the original overfit, and it will look equally good in-sample while
being equally worthless. A slice carved out of a losing population inherits
that population's break-even; the slice's own interval will usually still
contain break-even. Check that interval before you celebrate it.

## What to do instead of re-fitting

1. **Say the screen failed, with the numbers.** "This has no edge" is a
   complete, useful answer.
2. **Keep the logging running** so a different screen can be tested forward
   from day one.
3. **Look for independent evidence** — verified team news, confirmed line
   movement, a model edge that has itself cleared a forward test. Ratio and
   price screens alone have not produced an edge here.
4. **A day without a qualifying screen is a day without a bet.** A negative-EV
   habit is more expensive than a missed win.

## Automation notes

- The cron scheduler resolves a job's script from the profile's `scripts/`
  directory, so the data path must be an explicit absolute `DATA_DIR`, not
  derived from `__file__`.
- The forward-test grader needs its own schedule separate from the alerting
  job, and the ticker must actually be running — verify the heartbeat age
  rather than trusting that a schedule was configured.
- A grader can print the entire rolling report even on no-change runs. Check
  both the pre-run and any manual rerun: a rerun can show zero after the
  pre-run already appended new settlements. Compare with the last successful
  run's final report, not its embedded pre-run snapshot: that run may already
  have verified and reported a correction. Suppress truly unchanged reports,
  not an unreported correction or a newly resolved leg.
- Zero automatic settlements does not prove the API worked. Compare ledger
  keys, then probe any outstanding event by ID with the configured request
  headers. An old fixture can still say `Not start` even when it was played.
  For paper grading only, if the feed has no score, match the teams, date and
  tip-off to the official league box score and corroborate the period scores.
  Append from the original pre-tip row once, recording both source URLs, the
  period scores and the stale feed status. When auditing existing settlements,
  flag IDs shared across different fixture names; multiple lines for the same
  fixture are normal. If an ID is confirmed to belong to another fixture,
  preserve the previous result as correction metadata and replace the grade
  only with independently verified scores for the logged fixture. Leave an
  unverified ID unset. Re-run the grader in report mode and verify the exact
  ledger keys and totals. Never change the original pre-tip row or infer
  bookmaker settlement from third-party scores.
- Keep the alerting script's thresholds and its explanatory text in the same
  edit, and keep the research copy and the cron copy byte-identical.
- Backfill `eventId` into historical rows from any saved board snapshot when a
  slate rolls over, or the settle step loses those legs permanently.