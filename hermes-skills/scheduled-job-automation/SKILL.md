---
name: scheduled-job-automation
description: "Use when a recurring job must run without an agent."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [scheduling, cron, automation, windows, reliability]
    category: software-development
    related_skills: [windows-local-setup, systematic-debugging]
---

# Scheduled job automation

Making a recurring job actually run on a machine where no agent session (and no
supervising process) stays alive: picking the scheduler, proving it fires,
proving the job is *allowed* to run, and reading its result instead of its
status field.

## When to Use

- A tick, watcher, scraper, keep-alive or trading loop must run every N minutes.
- An existing cron/scheduled job may have stopped firing and nobody noticed.
- A service or job needs to survive session end, agent restart or reboot.
- You are about to tell the user "it is scheduled" — that claim needs evidence.

Not for one-shot background commands inside a live session (use the terminal
tool's background mode); those die with the session by design.

## Rule 1 — "scheduled" is a claim, prove it

Three separate things fail independently, and every one of them looks healthy
from the outside:

1. the scheduler process is not running;
2. the job exists and is enabled but never fires;
3. the job fires and cannot execute its payload.

Check, in that order, and only then say it is running:

```bash
# 1. is the scheduler alive at all?
ps aux | grep -i '[c]ron'          # linux/macos
sc query schedule                  # windows: service must be RUNNING

# 2. did the job actually run, and when?
schtasks /Query /TN "<job>" /FO LIST /V | grep -i -E "Last Run|Last Result|Next Run"
crontab -l; journalctl -u <unit> -n 20

# 3. did the payload produce an artefact?
tail -5 <logfile>; ls -l <output>
```

A job list showing `enabled: true` with a `last_run` hours old, or a
`next_run` in the past, means **the work is not happening** — the listing is a
frozen snapshot written by a scheduler that has since died. Say so plainly and
fix the transport before doing anything else. Work that *looks* scheduled but is
not is worse than work that is visibly off, because every later claim inherits
the error.

## Procedure

1. **Decide whether the scheduler is the right transport.** A job that must run
   while no user is logged in, or survive agent restarts, needs the OS
   scheduler. A job only needed during a session should stay a session
   background process — do not install machinery for it.
2. **Write a wrapper script, not an inline command.** The wrapper sets its own
   environment, resolves its interpreter, redirects output to a log, takes the
   job's single-instance lock, and can be run by hand to reproduce the scheduled
   behaviour exactly.
3. **Register the job**, then immediately **run it once** and inspect: exit code,
   log line, artefact.
4. **Verify across a real boundary** — wait for the next natural fire time and
   confirm `Last Run` advanced and the log grew. One manual run proves the
   payload; only a scheduled fire proves the schedule.
5. **Make the job fail visibly.** Non-zero exit, a marker line in the log, or a
   health file the consumer reads. Silent success is indistinguishable from
   silent non-execution.
6. **Tell the user the transport, the cadence and the precondition** the job
   depends on (machine awake, terminal app open, credentials present), plus how
   to stop it.

## Windows Task Scheduler

```bash
schtasks /Create /TN "<job>" /TR "C:\path\run_job.cmd" /SC MINUTE /MO 5 /RL HIGHEST /F
schtasks /Run    /TN "<job>"
schtasks /Query  /TN "<job>" /FO LIST /V | grep -i -E "Last Run|Last Result|Next Run"
```

- **Single-slash flags.** In an MSYS/git-bash shell `//Create` reaches the tool
  literally and fails `Invalid argument/option`. The same mangling bites GUI
  launching: `cmd //c start "" app.exe` can open an interactive `cmd` and start
  nothing — use `powershell -NoProfile -Command "Start-Process -FilePath '...'"`.
- **`/RL HIGHEST` is usually required and its absence fails silently.** The task
  reports `SUCCESS ... created`, `Last Run` advances, and the payload exits **5
  (ACCESS_DENIED)** because a standard token cannot execute a binary under
  another application's private directory (agent-bundled interpreters, portable
  toolchains under `%LOCALAPPDATA%`, sandboxed installs). The only signal is
  `Last Result: 5` plus an empty log.
- **Redirect inside the wrapper**, never in `/TR`: a redirect quoted through
  `schtasks` breaks, and a failed redirect then hides the real error.
- **Resolve the interpreter in the wrapper** instead of hard-coding a path that
  may contain masked or per-machine characters:
  `for /d %%d in ("%LOCALAPPDATA%\<vendor>\<tool>*") do set "PY=%%d\python.exe"`.
- `/RU`/`/RP` store a password; avoid it. A per-user task that runs only while
  logged on is fine when the work itself needs the desktop session.

- `scripts/verify_task.cmd` — register the task with this as its action before
  trusting the real job: it proves the task token can both *execute* the
  interpreter and *write* to the target path, and prints the resolution it used.

## Linux / macOS

- `cron`/`launchd` inherit a minimal environment: set `PATH` explicitly in the
  script, use absolute paths, and never rely on the interactive shell's `nvm`,
  `pyenv` or venv activation.
- `%` is special in crontab lines — escape as `\%`.
- Log to a file with a timestamped line per run; an MTA-less system drops
  crontab output silently, so `MAILTO=""` plus your own log is the reliable pair.
- `systemd` timers are preferable when you need dependency ordering,
  `Persistent=true` catch-up after downtime, or journald capture of failures.

## Pitfalls

- **A scheduler that looks enabled can be dead.** Report the transport's own
  evidence (`last_run` advancing), not the registration entry.
- **A retry/poll budget tuned by assumption fails silently.** Any reader polling
  a file another process rewrites (truncate-then-write) sees zero-byte reads for
  a real fraction of samples; measure the readable fraction before choosing a
  retry count, and prefer straddling the rewrite window (many short polls) over
  a few long sleeps.
- **`-RedirectStandardOutput` can hang the PowerShell call even when the child
  started.** Check the port/artefact separately rather than assuming failure.
- **A detached process survives session cleanup, not a reboot.** If it must
  always be up, it needs the OS scheduler plus a watchdog that restarts it.
- **A truncated rewrite can still PARSE.** Zero-byte reads are the easy case. The
  dangerous case is a partial file where the header/account line has landed and
  the record lines have not: it parses cleanly as "nothing there" while the
  process it describes is busy doing something. Cross-check any count the file
  declares (`pos=3`, `rows=1200`) against the records you actually parsed, and
  treat a mismatch as no-data and retry, not as an empty result.
- **Two overlapping runs of the same job can both act.** A scheduled fire and a
  manual run, or a slow run overlapping the next tick, each read the shared
  state, each decide, and each write — and the one that read a partial file takes
  the destructive action. Take an atomic lock around the whole job with a
  stale-age takeover (so a killed run cannot wedge it forever) and release it in
  a `finally`; never hand-run the job while the scheduler is live.
- **A job that mutates external state needs an ownership check.** Before sending
  any command to a system that acts on "the thing called X", confirm X is the
  record you think it is — an id from your own ledger, not a name match. Systems
  that act by name (“close EURUSD”) will happily act on someone else’s record.
- **Do not schedule a job that will act on stale state.** The job must be able to
  tell "no data" from "nothing to do", and must refuse to act when its input is
  older than a stated ceiling.
- **Do not quietly replace the user's existing scheduler.** Report what you found
  and why the old transport was not firing, or the same failure gets
  re-diagnosed next session.

## Verification

- [ ] Scheduler service confirmed running, not just the job entry present.
- [ ] Job run once by hand: exit code, log line and artefact all seen.
- [ ] Job observed across at least one real scheduled boundary (`Last Run`
      advanced, `Last Result: 0`, log grew).
- [ ] Payload resolves its own interpreter and paths; no dependency on an
      interactive shell's environment.
- [ ] Failure is visible (non-zero exit or a marker line), and stale input makes
      the job stand down rather than act.
- [ ] The job takes a single-instance lock, and refuses to act on input that is
      internally inconsistent (declared count differs from records parsed).
- [ ] User told the cadence, the precondition, and how to stop it.
