# Autonomous market watch (alert only when material)

Use when the user asks you to keep working without being prompted, or says they will
not remember to send the list again. The user wants continuous operation and silence
until something actually qualifies; do not send progress notes, near misses or single
picks.

## Pattern: script-only watchdog

Use a cron job with `no_agent: true` and a `script`. The scheduler runs the script on
schedule and delivers its stdout verbatim; **empty stdout sends nothing**. This is the
only reliable way to stay silent on quiet slates without burning an LLM run per tick.

1. Write the scan script so it prints an alert ONLY when the eligibility rule is met
   (for this user: at least two qualifying legs and combined odds at or above the
   standing target). Otherwise it exits silently.
2. Place a copy in the profile scripts directory — the cron tool resolves relative
   `script` paths under `~/AppData/Local/hermes/profiles/sporty/scripts/`, NOT under a
   research or work directory. An absolute path elsewhere is refused.
3. Call `cronjob_manage` with `action: 'list'` first; **update the existing job by its
   returned job_id** instead of creating a near-duplicate.
4. On update set `no_agent: true`, `script: '<name>.py'`, and a cron schedule
   restricted to the useful window, e.g. `*/30 0-3,18-23 * * *` for US evening
   basketball in Lagos time. Clear `skills` and `continuity` when moving from an
   agent job to a script job.
5. **Pick a delivery lane that exists on this machine.** `deliver: 'origin'`
   needs a captured origin chat or a configured platform home channel; with
   neither, the scheduler silently degrades it to local and the alert reaches
   nobody while the run still reports success. On a machine with no messaging
   platform configured, `deliver: 'bot-chat:<profile>'` is the lane that posts
   into a chat. Check what the target list actually reports before choosing.
6. **Verify the lane, not just the schedule.** Run the job with a script that
   prints one line and check the run's `delivery_outcome`: `suppressed` means
   empty output (the expected quiet-slate signal), a delivered message means
   the lane works. A schedule that was configured but never fired is not
   monitoring — check the ticker's heartbeat age and the job's `last_run_at`
   rather than assuming the cron expression is doing what you wrote. A backtest
   that is never scheduled is a backtest that never happens.
7. **Never remove or edit a job while it is mid-fire.** The fire claim is
   keyed to the running execution; deleting the job or mutating it under the
   worker tears down the claim and the run is discarded as stale. Wait for a
   run to finish before cleaning up.
8. Verify by running the script directly from the command line. Confirm both
   branches: an alert with real content on a qualifying slate, and truly empty
   output when the board has no candidates. Run it from the scheduler's own
   working directory, not from a research directory, because the scheduler
   resolves the script path differently than you do. Then confirm the job's
   `next_run_at` and `enabled` state.

## Standing rules for the alert script

- Read-only: never submit a betslip, accept changes, deposit or withdraw. The script
  only reads the public JSON board and formats a message.
- Every alert carries the exact fixture, period, side, line, price, combined odds,
  bonus band and break-even, plus an explicit note that it is a forward-test candidate
  and that no bet was placed.
- Keep research logging and alerting separate: a watch script can keep a JSONL ledger
  of every candidate and settlement, while the alert script stays silent unless the
  rule fires. Deduplicate by event name or id plus exact line, because the board often
  returns no event id.
- Unvalidated markets (for example a newly added corners screen) may be logged for a
  forward test but must not be presented as ticket material until their own ledger has
  settled results. Label them `unvalidated-forward-test`.
- Never claim monitoring exists unless a job is actually enabled; quote its schedule
  and id when reporting status.
