---
name: hermes-setup
description: "Install and configure Hermes Agent."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [hermes, setup, configuration, desktop, windows, providers, gateway]
    related_skills: [hermes-agent]
---

# Hermes Setup

## When to Use

Use this skill when: installing Hermes for the first time; reconfiguring providers, models, or `.env` secrets; getting the desktop app running on Windows; bypassing the CLI source-update blocker; or setting up STT/TTS voice (faster-whisper, Edge TTS, ElevenLabs, shared model cache).


## Quick Start

```bash
curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash
hermes setup
hermes model
hermes doctor
hermes desktop              # native Electron app
hermes dashboard            # web admin panel
hermes                      # CLI chat (default)
```

## Config Files

| File | Purpose | Rule |
|------|---------|------|
| `~/.hermes/config.yaml` | All settings | **No secrets.** Use `hermes config set KEY VAL` when CLI works; hand-edit only when blocked. |
| `~/.hermes/.env` | API keys and credentials ONLY | Each key: `KEY=value`. Loaded automatically on startup. Never commit. |

### Provider config in config.yaml

```yaml
model:
  default: omniroute/free-b
  provider: omniroute
  context_length: 1000000
  aliases:
    omniroute: omniroute/free-b
    or: openrouter/openrouter/auto

providers:
  omniroute:
    name: omniroute
    base_url: "http://localhost:20128"
    model: free-b
  openrouter:
    name: openrouter
    api_key_env: OPENROUTER_API_KEY
```

- **Built-in providers:** only need `api_key_env`.
- **Custom/local providers:** need `base_url` + `model`. Add `api_key_env` only if the service requires a key.

### .env format

```
OPENROUTER_API_KEY=sk-or-...
OMNIROUTE_API_KEY=
NVIDIA_API_KEY=
NOUS_API_KEY=
```

## The Source-Update Blocker

**Symptom:** Every `hermes` CLI command prints `hermes: finishing an interrupted source update...` and hangs for minutes.

**Root cause:** a stale `source-completion-pending` marker in PM's install-state dir (`<hermes-home>/installs/<id>/`). When it is present, `prepare_launch()` runs the source-completion tail — launchers, then a full npm/electron product build — before any command. Being behind upstream is *not* the trigger; the marker is, and it survives the underlying work already being done.

**Diagnose before deleting anything.** `PM_PY` is the PM-selected interpreter (`pm.environments.project_python(<repo>)`), not the bootstrap Python on PATH:

```bash
"$PM_PY" -c "import sys; sys.path.insert(0, r'<repo>'); import pm; print(pm.venv_is_current(project_root=r'<repo>'))"
```

- **`True`** — dependencies are already synced, so the tail's work is done. Back up and delete `<install-state-dir>/source-completion-pending`, then re-test. Resolve the dir with `pm.environments.install_state_dir(<repo>)`.
- **`False`** — run `hermes update` and let it finish. Never delete the marker.

Refresh the identity stamp when it names an older commit than `git rev-parse HEAD`:

```bash
"$PM_PY" -c "import sys; sys.path.insert(0, r'<repo>'); from hermes_cli.source_stamp import write_source_stamp; write_source_stamp(r'<repo>')"
```

Do **not** hand-write `.hermes-bootstrap-complete` to silence this. The receipt is not what gates the tail — the pending marker is — so a fabricated receipt changes nothing and leaves the install identity wrong.

**Cost gate before any real update.** Measure first, then state the cost and get a decision. `hermes update --check` (is there anything to pull?) and `hermes update --plan` (what gets rebuilt, which services restart) are both read-only and are the measurement step. A full `hermes update` pulls every commit since the last sync and rebuilds every product; on a slow link that is a large download plus a long build. Do not launch a colossal fetch or rebuild as an unremarked background step — it is the decision, not a detail.

**Desktop update-check error (cosmetic):**

The desktop may show a "We couldn't reach the update server" / "Access is denied. check-failed" notification on startup. This is a git ACL issue in the source-check subprocess and does not affect functionality. The app otherwise works normally. Ignore or disable update checks in config.

### When `hermes update` cannot fetch

`fatal: fetch-pack: invalid index-pack output` means the received pack was incomplete or corrupt — usually an interrupted fetch on a slow link. Git keeps the partial download behind as garbage:

```bash
git -C <repo> count-objects -v                 # read the "garbage:" line
rm -f <repo>/.git/objects/pack/tmp_pack_*      # safe: incomplete packs are unusable
```

Then tune git for a large fetch on a slow connection and retry:

```bash
git -C <repo> config http.postBuffer 524288000
git -C <repo> config http.lowSpeedLimit 0
git -C <repo> config http.lowSpeedTime 999999
git -C <repo> fetch --no-tags origin main
```

Measure the rate before committing to the update — a multi-hundred-megabyte fetch on a slow link can run for hours, and every interrupted attempt leaves more garbage to clear.

## Desktop App

**The desktop is only a frontend.** It connects to a Hermes gateway backend via JSON-RPC. Without a running gateway the window opens and immediately exits with "unable to find model" / "cannot find electron app" errors.

**Always start a gateway first:**

```bash
hermes gateway run
```

### Windows launch methods

**Batch file:**

```bat
@echo off
set "HERMES_DIR=<hermes-dir>"
set "ELECTRON_EXE=%HERMES_DIR%\apps\desktop\node_modules\electron\dist\electron.exe"
set "USER_DATA=<fresh-profile-path>"
if exist "%USER_DATA%" rmdir /s /q "%USER_DATA%" 2>nul
cd /d "%HERMES_DIR%\apps\desktop"
start "Hermes Desktop" "%ELECTRON_EXE%" --user-data-dir="%USER_DATA%" .
exit
```

**Desktop shortcut (PowerShell):**

```powershell
$ws = New-Object -ComObject WScript.Shell
$desktop = $ws.SpecialFolders('Desktop')
$lnk = $ws.CreateShortcut("$desktop\Hermes Desktop.lnk")
$lnk.TargetPath = "<electron-exe-path>"
$lnk.WorkingDirectory = "<desktop-app-folder>"
$lnk.Arguments = '--user-data-dir="<path>" .'
$lnk.Save()
```

WorkingDirectory must be the desktop app folder, not the electron.exe directory.

### Zombie processes

```powershell
Get-Process electron -ErrorAction SilentlyContinue | Stop-Process -Force
```

## Multi-Provider Setup

```yaml
model:
  default: omniroute/free-b
  aliases:
    omniroute: omniroute/free-b
    or: openrouter/openrouter/auto

providers:
  omniroute:
    name: omniroute
    base_url: "http://localhost:20128"
    model: free-b
  openrouter:
    name: openrouter
    api_key_env: OPENROUTER_API_KEY
  nvidia:
    name: nvidia
    api_key_env: NVIDIA_API_KEY
```

Switch at runtime via `/model <alias>` in CLI or desktop model picker.

## Voice (STT/TTS)

See `references/voice-setup.md` for the full install and config procedure. Summary:

**STT (local):** Install `faster-whisper` + `ctranslate2` into the Hermes venv. The venv has no pip by default — run `ensurepip --upgrade` on the venv Python first. Set `HF_HOME` env var for a shared model cache. Download the model (e.g. `base`) by instantiating `WhisperModel` — it downloads automatically. Choose model size based on available RAM (check with `Get-CimInstance Win32_OperatingSystem`).

**TTS:** Edge TTS (free, online, no install) or ElevenLabs (premium, best quality, needs API key). Voice selection goes in `config.yaml`, not `.env`.

Config snippet:
```yaml
stt:
  enabled: true
  provider: local
  local:
    model: base

tts:
  provider: edge
  edge:
    voice: "en-GB-Ryan"
```

Use `/voice on`, `/voice tts`, or `/voice off` to control voice mode at runtime. The desktop app needs a running gateway for voice features.

## Verification

1. **CLI:** `hermes chat -q "hello"` → response from default model.
2. **Desktop:** launch → send message → response (gateway must be running).
3. **Config:** `cat ~/.hermes/config.yaml` — providers and model look right.
4. **Secrets:** `cat ~/.hermes/.env` — keys present.

## References

- `references/windows-desktop-launch.md` — Windows Electron launch recipes and shortcut creation.
- `references/voice-setup.md` — STT (faster-whisper) and TTS (Edge TTS, ElevenLabs, Piper) install, shared model cache, voice selection, and config.
