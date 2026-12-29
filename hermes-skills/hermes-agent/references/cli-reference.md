# Hermes CLI Reference

Live sources when anything looks stale: `hermes --help`, `hermes <command> --help`,
https://hermes-agent.nousresearch.com/docs/reference/cli-commands

### Global Flags

```
hermes [flags] [command]        (no subcommand = interactive chat)

  --version, -V             Show version
  -z, --oneshot PROMPT      One-shot: print ONLY the final response (for scripts/pipes)
  -m MODEL  --provider P    Model/provider override for this invocation
  -t, --toolsets LIST       Comma-separated toolsets for this invocation
  --resume, -r SESSION      Resume session by ID or title
  --continue, -c [NAME]     Resume by name, or most recent session
  --worktree, -w            Isolated git worktree mode (parallel agents)
  --skills, -s SKILL        Preload skills (comma-separate or repeat)
  --profile, -p NAME        Use a named profile
  --yolo                    Skip dangerous command approval
  --tui / --cli             Force the Ink TUI / classic REPL
  --ignore-rules            Skip AGENTS.md/SOUL.md/memory/skill injection
  --safe-mode               Disable ALL customizations (troubleshooting)
  --pass-session-id         Include session ID in system prompt
```

### Chat

```
hermes chat [flags]
  -q, --query TEXT          Single query, non-interactive
  --image PATH              Attach a local image to a single query
  -Q, --quiet               Suppress banner, spinner, tool previews
  --checkpoints             Enable filesystem checkpoints (/rollback)
  --max-turns N             Cap tool-calling iterations
  --source TAG              Session source tag (default: cli)
```
(plus the global flags above)

### Configuration

```
hermes setup [section]      Wizard (model|tts|terminal|gateway|tools|agent)
hermes model                Interactive model/provider picker
hermes fallback [add|remove|list]  Fallback provider chain
hermes config [show|edit|get|set|unset|path|env-path|check|migrate]
hermes login / logout       OAuth sign-in / clear stored auth
hermes doctor [--fix]       Check dependencies and config
hermes status [--all]       Component status
```

### Tools & Skills

```
hermes tools [list|enable NAME|disable NAME]   Per-platform toolsets (curses UI with no args)

hermes skills list|browse|search QUERY|inspect ID
hermes skills install ID    Hub identifier OR a direct https://…/SKILL.md URL
hermes skills config        Enable/disable skills per platform
hermes skills check|update|uninstall|publish PATH
hermes skills tap add REPO  Add a GitHub repo as a skill source
hermes bundles              Skill bundles (one /<name> alias loads several skills)
```

### MCP Servers

```
hermes mcp add NAME (--url or --command) | remove | list | test NAME
hermes mcp catalog | install NAME     Curated catalog install
hermes mcp configure NAME             Toggle tool selection
hermes mcp serve                      Run Hermes as an MCP server
```
Details (transport, tool discovery, catalog): `references/native-mcp.md`.

### Gateway (Messaging Platforms)

```
hermes gateway run|install|start|stop|restart|status|setup
```

20+ platforms: Telegram, Discord, Slack, WhatsApp (Baileys + Business Cloud API), iMessage (Photon — `hermes photon setup`), Signal, Email, SMS, Matrix, Mattermost, Teams, LINE, SimpleX, ntfy, Google Chat, Home Assistant, DingTalk, Feishu, WeCom, Weixin, API Server, Webhooks. Open WebUI connects via the API Server adapter. Most adapters ship under `plugins/platforms/`.
Docs: https://hermes-agent.nousresearch.com/docs/user-guide/messaging/

### Sessions

```
hermes sessions list|browse|rename ID TITLE|delete ID|export OUT|prune|stats
hermes sessions import --from {claude,codex} PATH  # foreign traces, not Hermes JSONL exports
```

### Cron / Webhooks

```
hermes cron list|create SCHED|edit ID|pause|resume|run ID|remove|status
    Schedules: '30m', 'every 2h', '0 9 * * *', ISO timestamp
hermes webhook subscribe NAME|list|remove NAME|test NAME
```
Webhook payloads/routes: `references/webhooks.md`.

### Profiles

```
hermes profile list|create NAME (--clone|--clone-all|--clone-from)|use|show|delete
hermes profile rename A B | alias NAME | export NAME | import FILE
hermes profile migrate-identity A B   Retry a completed rename's session/routing identity migration
```

For a presentation-only rebrand, preserve the canonical profile directory and routing ID. Check `profile.yaml` display name/description and the Bot Mode title (`ui_meta['hermes-bots'].title`), preserving the other UI fields and revision semantics; use the Desktop editor or installed profile metadata writer. Check the proposed alias against live canonical IDs, friendly-name mention forms, existing wrappers and PATH commands before creating it. Native profile aliases are shell wrappers (Windows `.bat`); they are not a replacement for the canonical `@handle` displayed in the roster. Verify the new names in the live Bots tab without restarting active work.

For a byte-preserving avatar replacement, verify the installed `profiles.set_asset` format/size limits and use the canonical profile asset (`assets/avatar.png`, `.jpg`, or `.webp`) rather than the Desktop file picker, which may resize. Back up the old asset and compare the installed bytes with the original. The running roster can cache its previous face or photo; check the actual UI separately and do not restart active work to force a refresh.

### Credentials & Pools

```
hermes auth                 Interactive credential manager
hermes auth add [PROVIDER]  Add OAuth or API-key credential (nous, openai-codex, qwen-oauth, …)
hermes auth list|remove P IDX|reset PROVIDER|status
```
Multiple credentials per provider form a pool that rotates automatically and skips exhausted keys.

### Other

```
hermes desktop / gui        Native desktop app
hermes dashboard            Web admin panel + embedded chat (--stop / --status)
hermes proxy                OpenAI-compatible local proxy backed by an OAuth provider
hermes portal               Quick setup / sign in via Nous Portal
hermes kanban <verb>        Multi-agent work-queue board
hermes project              Named multi-folder workspaces
hermes skin list|use|set    Switch/tweak skins (see references/themes.md)
hermes pets <verb>          Pet mascots (see references/petdex.md)
hermes memory setup|status|off|reset   Memory provider
hermes secrets bitwarden|onepassword   External secret stores
hermes moa                  Mixture-of-Agents slots
hermes hooks / security / backup / import / checkpoints / console
hermes logs [-f] [errors]   View agent/error logs
hermes send                 One-off message through a gateway platform
hermes pairing / plugins / insights / journey / computer-use
hermes acp                  ACP server (IDE integration)
hermes completion bash|zsh|fish
hermes update / uninstall / claw migrate
```

Plugin- and provider-supplied subcommands (e.g. `hermes photon setup`) only appear once their plugin is installed/active.

### Cross-device access and transfer

- For live continuity, use **one Hermes host and two access points** rather than copying the runtime. Do not put a live `state.db`/WAL, credentials, or the whole Hermes home under bidirectional file sync: files can conflict and two gateways can run the same jobs.
- Check the actual host release (`hermes --version`, `hermes --help`) before following current [Desktop Web Access](https://hermes-agent.nousresearch.com/docs/user-guide/desktop#open-it-from-your-phone-or-another-computer) docs. Older installs may have `hermes dashboard`/`hermes serve` but lack `hermes webapp`. Prefer an authenticated, encrypted connection, such as an HTTPS private VPN endpoint. Do not forward Hermes ports on the router or proxy a loopback-only backend as if that made it authenticated.
- For a Windows-to-Windows handoff of the exact same desktop, check whether Windows Remote Desktop is **already** enabled with Network Level Authentication. On a trusted home network, the other PC can use its built-in Remote Desktop Connection (`mstsc`) without installing Hermes. Check the current Wi-Fi address rather than reusing a stale one. A TCP test from the host only proves the host is listening; have the user open an existing chat from the other PC before claiming end-to-end access. The host must stay awake; Windows may lock its local display during the remote session. Do not disable the firewall or bypass identity warnings to get it working.
- For a one-time move, see [Backup & Transfer](https://hermes-agent.nousresearch.com/docs/user-guide/backup-and-transfer) and check `hermes backup --help` / `hermes import --help` on the actual releases. Backup/import is not ongoing sync, and the destination still needs a working runtime. A full backup can contain credentials; don't treat it as a shareable export. Preserve destination data, use a private transfer, and reauthenticate separately where possible.
- If both machines must run independently, don't substitute Remote Desktop or a shared gateway. Use a separate install and data home on each. Identify the Windows version and architecture before choosing a package: the signed Windows 11 MSIX bundle contains the base runtime; `Hermes-Setup.exe`, a source installer, and an `.appinstaller` descriptor still need downloads. Copy the actual signed payload over a private transfer if bandwidth is the blocker. Full offline chat additionally requires a usable local model on each machine.
- For a first copy without credential stores, stage only the requested data. Use SQLite's backup API for a current snapshot including committed WAL pages, not a filesystem copy. Exclude WAL/SHM, environment and auth files, old prompts with local instructions, transient gateway routing/leases, and active schedules. Redact known secret patterns from exported text but still handle the archive as private. Check the exact archive members (a default-profile export may omit the canonical DB), then restore with the actual importer into a new isolated `HERMES_HOME` and check database integrity and row counts. Don't import over existing target chats.
- For recurring two-way use, restrict file sync to selected user-owned text trees with versioning and conflict copies. Plain file sync cannot merge independently written chat histories; chat continuation needs an application-aware, tested merge or explicit handoff. Prefer testing that adapter against disposable profiles before granting it access to private sessions. Keep sign-ins, channel bindings, live DBs, and job execution local to each machine.

### Where to Find Things

| Looking for... | Location |
|---|---|
| Config options | `hermes config edit` · [Configuration docs](https://hermes-agent.nousresearch.com/docs/user-guide/configuration) |
| Tools / toolsets | `hermes tools list` · [Tools reference](https://hermes-agent.nousresearch.com/docs/reference/tools-reference) |
| Skills catalog | `hermes skills browse` · [Skills catalog](https://hermes-agent.nousresearch.com/docs/reference/skills-catalog) |
| Provider setup | `hermes model` · [Providers guide](https://hermes-agent.nousresearch.com/docs/integrations/providers) |
| Env variables | `hermes config env-path` · [Env vars reference](https://hermes-agent.nousresearch.com/docs/reference/environment-variables) |
| Gateway logs | `~/.hermes/logs/gateway.log` (or `hermes logs`) |
| Sessions | `hermes sessions browse` (reads state.db) |
