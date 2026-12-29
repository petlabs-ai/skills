# Desktop Launch Paths — Windows

## The source update gate

On a git-installed Hermes that is behind upstream, **every `hermes` CLI command** triggers `venv_sync.py` before doing anything else. It prints:

```
hermes: finishing an interrupted source update...
```

and then builds Node dependencies, the TUI, and the desktop app. This can take minutes and time out (default 30s foreground, 600s max). While it runs, **all** `hermes` subcommands block: `hermes setup`, `hermes auth`, `hermes config set`, `hermes desktop`, `hermes doctor`.

This is not a bug in the command you ran — it is a gate on the whole CLI. The fix is not to try a different `hermes` subcommand; it is to either wait for the update to finish or bypass the CLI entirely.

## When the gate is not present

The gate is absent when:
- The install is sealed/bundled (no `.git` at the project root)
- The checkout is current (commit matches the installed stamp)
- A `.hermes-bootstrap-complete` receipt exists and matches the current commit

Check with:

```bash
git -C "$HERMES_HOME/hermes-agent" rev-parse HEAD   # current commit
git -C "$HERMES_HOME/hermes-agent" log --oneline -1   # what's installed
```

## Launch path A — Normal

```bash
hermes desktop
hermes gui   # alias
```

**What it does:** npm install (if needed), build source dist, package Electron app, launch packaged app.
**When to use:** CLI is unblocked, you want the full pipeline, this is the first launch after install.
**Downside:** slow; blocked by the source update gate.

## Launch path B — Skip-build source mode

```bash
hermes desktop --skip-build --source
```

**What it does:** launches Electron against the existing `apps/desktop/dist/` without rebuilding. Skips npm install and the build step.
**When to use:** `dist/index.html` exists, `node_modules/electron` is present, you want a faster launch than Path A.
**Requirements:** `dist/` must be built already. If it's missing or torn, the launch fails with an error message telling you to build first.
**Downside:** still goes through the Hermes CLI, so still blocked by the source update gate.

## Launch path C — Direct Electron (bypass Hermes CLI entirely)

```bash
# Find Electron binary
ELECTRON="$HOME/AppData/Local/hermes/hermes-agent/apps/desktop/node_modules/electron/dist/electron.exe"
DIST="$HOME/AppData/Local/hermes/hermes-agent/apps/desktop/dist"

# Launch (background)
"$ELECTRON" "$DIST" --local &
```

**What it does:** runs Electron directly against the source dist, completely bypassing the Hermes CLI and its source-update gate.
**When to use:** the CLI is blocked by the source update and you need the desktop app running now.
**Requirements:**
- `node_modules/electron/dist/electron.exe` exists (npm install in `apps/desktop/` has run at least once)
- `apps/desktop/dist/` exists with a valid `index.html`
**Flags:**
- `--local` — show the local-models UI in the app
- `--hermes-root PATH` — override the Hermes source root (sets `HERMES_DESKTOP_HERMES_ROOT`)
- `--cwd PATH` — initial project directory (sets `HERMES_DESKTOP_CWD`)

### Packaged app variant

If a packaged app exists at `apps/desktop/release/win-unpacked/Hermes.exe`, launch that instead:

```bash
"$HOME/AppData/Local/hermes/hermes-agent/apps/desktop/release/win-unpacked/Hermes.exe" &
```

This is the same app `hermes desktop` (Path A/B) would launch for you. Useful when the CLI is blocked but the packaged app is already built.

## Verifying the app is running

```bash
# Check the process
ps aux | grep electron | grep -v grep

# Check for the CDP debug port (dev server only — not in packaged mode)
curl -s --max-time 3 http://127.0.0.1:9222/json/version
```

An empty CDP response is expected in packaged mode — the CDP port is only open for dev-server runs.

## Killing the app

```bash
pkill -f electron
# or target specifically
pkill -f "hermes-agent/apps/desktop"
```

## Setting up the CDP port for DOM inspection

For DOM inspection (see `inspecting-hermes-desktop-dom` skill), the CDP port must be open. It is open by default on dev-server runs (`npm run dev` or `HERMES_DESKTOP_DEV_SERVER` set) on port 9222. Packaged builds and `electron .` against `dist/` do NOT open it.

To get a CDP port for inspection without disturbing a running app, launch your own isolated instance:

```bash
cd apps/desktop
HERMES_HOME=$HOME/.hermes/cache/scratch/cdp-probe-home \
HERMES_DESKTOP_DEV_SERVER=http://127.0.0.1:5174 \
HERMES_DESKTOP_CDP_PORT=9333 \
  npx electron . --user-data-dir=$HOME/.hermes/cache/scratch/cdp-probe-userdata &
```

The separate `--user-data-dir` dodges Electron's single-instance lock. Use a port other than 9222.
