# Windows-Specific Quirks

Hermes runs natively on Windows (PowerShell, cmd, Windows Terminal, git-bash
mintty, VS Code integrated terminal). Most of it just works, but a handful
of differences between Win32 and POSIX have bitten us — document new ones
here as you hit them so the next person (or the next session) doesn't
rediscover them from scratch.

### Input / Keybindings

**Alt+Enter doesn't insert a newline** — Windows Terminal (and mintty) grab it
for fullscreen before prompt_toolkit sees it. Use **Ctrl+Enter** instead (the
CLI binds it to newline on Windows; raw Ctrl+J does the same, harmlessly).
To inspect how your terminal reports a keystroke, run
`python scripts/keystroke_diagnostic.py` from the repo root.

### Config / Files

**HTTP 400 "No models provided" on first run** — `config.yaml` was saved with
a UTF-8 BOM (Notepad does this). Re-save as UTF-8 without BOM;
`hermes config edit` writes correctly.

### `execute_code` / Sandbox

**WinError 10106** from the sandbox child process — it can't create an
`AF_INET` socket. Root cause is usually Hermes's env scrubber dropping
`SYSTEMROOT`/`WINDIR`/`COMSPEC` (Python's `socket` needs `SYSTEMROOT` to find
`mswsock.dll`), not a broken Winsock LSP. The `_WINDOWS_ESSENTIAL_ENV_VARS`
allowlist in `tools/code_execution_env.py` covers it; if you still hit it,
echo `os.environ` inside an `execute_code` block to confirm `SYSTEMROOT` is set.

### Desktop blanking or `render-process-gone`

- Correlate `HERMES_HOME/logs/desktop.log` renderer exits (`reason=oom`, then possibly `launch-failed`) with Windows System log `Microsoft-Windows-Resource-Exhaustion-Detector` event 2004. Check `Win32_PerfFormattedData_PerfOS_Memory` for `CommittedBytes` vs. `CommitLimit`; free physical RAM alone does not rule out commit exhaustion.
- If commit is near the cap, check `Win32_ComputerSystem.AutomaticManagedPagefile` and `Win32_PageFileSetting`. With a manually capped page file and ample disk space, prefer restoring Windows automatic management over rebuilding Electron. Get approval before modifying OS settings or rebooting. After reboot, recheck commit headroom under normal load and confirm no new renderer exits or event 2004s. If pressure returns, identify process owners and what is growing before stopping processes.
- For an authorized change when the classic System Properties tabs do not navigate via UI Automation, use elevated PowerShell: `Get-CimInstance Win32_ComputerSystem | Set-CimInstance -Property @{AutomaticManagedPagefile=$true}`. Re-query `Win32_ComputerSystem.AutomaticManagedPagefile` to confirm the saved setting; `Win32_PageFileUsage` can still show the old allocation until reboot. Do not reboot without separate authorization.
- If the recovery page logs `Not allowed to load local resource` when Reload targets the local `dist/index.html`, fully reopen Desktop as a workaround instead of repeatedly clicking Reload. Treat that as a recovery-path issue, not the cause of the original renderer exit.

### Testing on Windows

Prepare the checkout through PM first. With its Python 3.14, build an independent
test environment at a fresh path:

```powershell
python -m pm.build_env --source . --out .venv --group dev --group test
```

The output must not exist. Before regeneration, stop its processes and explicitly
remove only that disposable environment. Do not install into the application
payload or modify a selected dependency generation.

Run the canonical runner through Git Bash:

```bash
scripts/run_tests.sh tests/foo/test_bar.py -v --tb=short
```

The runner discovers `.venv/Scripts/python.exe`, clears credentials and
`PYTHONPATH`, and isolates each test file. For an external test environment,
set `HERMES_PYTHON` to its Python executable. PM shell activation alone does
not supply pytest after the runner clears `PYTHONPATH`.

### Path / Filesystem

**Line endings.** Git may warn `LF will be replaced by CRLF`. Cosmetic — the
repo's `.gitattributes` normalizes. Don't let editors auto-convert committed
POSIX-newline files to CRLF.

**Forward slashes work almost everywhere.** `C:/Users/...` is accepted by
every Hermes tool and most Windows APIs. Prefer forward slashes in code
and logs — avoids shell-escaping backslashes in bash.

