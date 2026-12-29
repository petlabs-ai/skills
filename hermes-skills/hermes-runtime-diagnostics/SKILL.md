---
name: hermes-runtime-diagnostics
description: "Use when diagnosing Hermes runtime or reasoning defects."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [hermes, diagnostics, reasoning, providers, configuration, verification]
    related_skills: [hermes-agent, hermes-provider-setup, selfhosted-llm-gateway]
---

# Hermes Runtime Diagnostics

## When to Use

- A configured reasoning level does not match the request actually sent.
- A model route is silently downgrading, falling back, or terminating early.
- A config edit or source patch must be proven active across profiles and running processes.

Use when a model behaves unlike itself, a config change appears ineffective, or a
runtime/provider/reasoning defect is suspected. The deliverable is a working, verified fix plus a
durable evidence record — never just a plan or a list of hypotheses.

## Always-on rules

- Resolve `HERMES_HOME` from the environment before reading config; `~/.hermes` can be a stale
  leftover. Profile configs live under the resolved home.
- Treat a config write as unproven until a runtime resolver and a wire-level check agree. A CLI
  "not a recognized config key" notice can be a stale key registry rather than a rejected write.
- Change configuration with `hermes config set`; it accepts YAML/JSON literals for dict values.
  Do not hand-edit `config.yaml` in a live installation.
- Back up every file before editing and record the exact restore path in the audit document.
- Never print tokens, keys, cookies, auth.json contents or full request headers into a transcript
  or report. Redact logs before echoing them.
- Keep an on-disk audit record and append evidence, confirmed vs unconfirmed findings, remaining
  limitations and rollback steps as the work proceeds.
- Continue through INSPECT → BENCHMARK → DIAGNOSE → REPAIR → TEST → COMPARE → VERIFY → DOCUMENT.
  Do not stop at a plan, a hypothesis, or an untested edit while the objective is still open.

## Procedure

1. **Inventory the real runtime.** Print `HERMES_HOME`, `hermes --version`, the checkout's
   `git rev-parse --short HEAD`, commit date, and `git status --short`. List profile homes. Note
   any uncommitted source edits before touching anything.
2. **Reproduce with a redacted diagnostic.** Import runtime modules from the checkout, load the
   active config, and call the canonical resolver for the model under investigation. Compare the
   resolved value with what the transport actually sends. Print only the fields under test.
3. **Compare against upstream.** Fetch the relevant upstream source file with
   `curl -sS --ssl-no-revoke https://raw.githubusercontent.com/<owner>/<repo>/main/<path>` and
   diff the specific symbols. Backport the upstream logic narrowly; do not replace a whole
   installation to fix one symbol.
4. **Patch every runtime copy.** Enumerate copies with
   `find "$HERMES_HOME" -path '*/agent/<file>.py' -not -path '*/tools/*'`; edit one with `patch`,
   copy it to the rest, remove stale `agent/__pycache__/<module>*.pyc`, and verify identical
   hashes. A single patched copy leaves running workspaces on stale code.
5. **Write configuration through the CLI.** Use `hermes config set` for the global config, then
   loop over profile dirs setting `HERMES_HOME` to each profile before the same call. Pass dict
   values as a quoted JSON/YAML literal. Read the value back and re-run the resolver afterward.
6. **Separate source on disk from code in memory.** Query Windows processes with
   `powershell.exe -NoProfile -Command "Get-CimInstance Win32_Process | ..."`; compare process
   creation time with the patch mtime and check `runtime/active_sessions.json`. Start time alone
   is not proof: grep the service's own startup log for the plugin/registration lines introduced
   by the patch. When a live session is running on the serve process, report the required restart
   instead of interrupting it.
7. **Prove the wire payload locally before spending quota.** Call the transport's request builder
   and print only the reasoning/parameter fields. Follow with one minimal live call if credentials
   permit; if the route is out of credits or rate-limited, restore the previously working default
   and leave the new provider configured.
8. **Benchmark only with real output.** Use small, representative tasks; record correctness,
   completeness, tool calls and latency, and mark token usage unavailable when the CLI does not
   emit it. Never treat response length, latency or tool-call count as a direct measure of
   intelligence.
9. **Write a bounded regression test for continuation behavior.** Reuse the repository's existing
   scripted-response fixtures instead of spending provider quota: drive several dependent tool
   rounds followed by a final answer, assert completion with no synthesized mid-turn user nudge,
   and keep a negative control proving a genuine stall still stops. Never remove an execution
   safeguard to make a test pass. If pytest is absent, bootstrap it in the project venv with
   `python -m ensurepip --upgrade` then `python -m pip install pytest`.
10. **Document and preserve rollback.** Append to the existing audit record: root causes with
   evidence, files changed, verified before/after values, limitations, and step-by-step rollback.

See `references/reasoning-effort-audit.md` for reasoning checks and the common defect table,
`references/instruction-inheritance.md` for automatic system-prompt injection and future-agent
inheritance, and `references/message-delivery-diagnostics.md` for duplicated assistant messages.

## Pitfalls

- Verify the resolved home and read the active config there — a stale `~/.hermes` config makes a
  correct diagnosis look like a broken one because the keys under test are simply absent.
- Backend processes on Windows are invisible to MSYS `ps`; query them with `powershell.exe` and
  `Get-CimInstance Win32_Process`, otherwise loaded code cannot be distinguished from source.
- Enumerate all runtime copies before patching — duplicate install workspaces compile their own
  bytecode, so a patch to one copy leaves the desktop on the old implementation.
- Confirm a saved config key by calling the runtime resolver, not by reading the CLI's success or
  warning text — the key registry can lag the reader.
- Prefer a strong global default plus per-model overrides over global `max` — the entry clamp only
  special-cases the native Codex route, so an unbounded global value reaches providers whose real
  ladder is narrower.
- Treat a successful OAuth/setup as separate from a usable model route — paid routes can be out
  of credits and free routes can rate-limit with a long retry, which looks like a hang; smoke-test
  and restore the prior default if the new route cannot serve a request.
- Use the read-only `hermes update --check` and `--plan` paths when assessing an upgrade; never run
  a full update over uncommitted source patches, since stash re-application can conflict with an
  upstream fix to the same symbol.
- Diagnose a failing git fetch from git config before blaming TLS: an oversized `http.postBuffer`
  makes libcurl fail with an OOM after the TLS handshake already succeeded, and curl.exe's
  `--ssl-no-revoke` setting does not reach git's libcurl.
- Pass absolute paths in benchmark prompts — a CLI agent started from a terminal `workdir` may
  still use its launch directory as its own cwd, so a relative path sends it searching the wrong
  tree and the run measures setup rather than reasoning.
- Report maximum reasoning only with wire evidence, and report benchmark results only from real
  tool output — configuration edits and response length are not proof of either.
- When a UI selector shows a different effort than config, inspect stored per-session reasoning
  overrides first: session overrides are authoritative and the display may be accurate. Fix the
  config endpoint to resolve per model, but never auto-delete an override the owner may have set.
- For duplicated assistant messages, check the shipped frontend bundle and persistence `active`
  flags before editing rendering code; display duplicates do not re-execute tool calls.
- On upgrade, classify each local patch: drop backports whose symbols now exist upstream, relocate
  patches whose target function moved, and keep custom infrastructure. Never stash-pop wholesale.
