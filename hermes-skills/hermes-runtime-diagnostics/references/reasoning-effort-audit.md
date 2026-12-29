# Reasoning-effort audit

Topical depth for the reasoning half of runtime diagnosis. Keep all probes read-only and print
only the reasoning fields — never credentials or full headers.

## Chokepoints to inspect

- Config resolution: `hermes_constants.resolve_reasoning_config(cfg, model)` — per-model
  `agent.reasoning_overrides` first, then global `agent.reasoning_effort`.
- Vocabulary and clamping: `agent/reasoning_effort.py` — `EFFORT_LADDER`,
  `codex_supported_efforts()`, `clamp_effort()`, `route_supported_efforts()`.
- Codex wire build: `agent/transports/codex.py` — `_resolve_reasoning()` starts from a hard-coded
  default when no config is supplied; `_reasoning_fields()` and
  `ResponsesApiTransport.build_kwargs()` produce the final `reasoning` / `include` fields.
- Chat wire build: `agent/transports/chat_completions.py` — `clamp_reasoning_config()` at the
  entry, then provider-specific clamps for TokenHub/Kimi/LM Studio.

## Common defect table

| Symptom | Check | Cause | Repair |
|---|---|---|---|
| Effort absent, answers feel shallow | Resolve config for the active model with no key set | No explicit effort; transport falls back to its own default | Set `agent.reasoning_effort` through the CLI, then re-resolve |
| Requested top tier becomes the tier below | `codex_supported_efforts(model)` and `clamp_effort('max', supported)` | New model generation missing from the tier membership set | Backport the upstream membership change to every source copy |
| CLI says the key is unrecognized | Reload config and call the resolver | Key registry lags the reader | Trust the resolver; do not relocate the key |
| Every provider gets top effort | `route_supported_efforts(provider, model)` | Entry clamp special-cases only the native Codex provider | Use a strong global default plus per-model overrides for verified tiers |

## Redacted diagnostic pattern

Run from the checkout with the active `HERMES_HOME` exported and the venv activated:

```python
from hermes_cli.config import load_config
from hermes_constants import resolve_reasoning_config
from agent.reasoning_effort import route_supported_efforts, clamp_effort
from agent.transports.codex import _resolve_reasoning, _reasoning_fields

cfg = load_config() or {}
rc = resolve_reasoning_config(cfg, MODEL)
effort = (rc or {}).get('effort') if isinstance(rc, dict) else None
supported = route_supported_efforts(PROVIDER, MODEL)
print('want', effort, 'supported', supported, 'wire', clamp_effort(effort, supported))
print('codex', _resolve_reasoning(MODEL, {'reasoning_config': rc}))
```

For the final payload, call `ResponsesApiTransport.build_kwargs()` with a trivial message and
print only `kwargs['reasoning']` and `kwargs['include']`. Treat this as proof of serialization; a
live call is separate proof that the provider accepts the field.

## Propagation pattern

Set the global key once, then loop over `"$HERMES_HOME"/profiles/*`, exporting `HERMES_HOME` to
the profile directory before each `hermes config set` call. Pass dict literals such as
`'{"model-a":"max","model-b":"high"}'` as a single quoted value. Verify with a per-profile
readback and a resolver call — a count of matching lines in YAML is not proof the reader accepts
the value.

## Session overrides vs displayed effort

A stored per-session override shadows config on resume, so a UI pill can correctly show a level
that differs from the profile config. Inspect `sessions.model_config` read-only before changing
global config:

```python
import sqlite3, json
con = sqlite3.connect('file:' + DB_PATH + '?mode=ro', uri=True)
for sid, model, raw in con.execute("SELECT id, model, model_config FROM sessions WHERE model_config LIKE '%reasoning%'"):
    d = json.loads(raw or '{}')
    print(sid, model, (d.get('reasoning_config') or {}).get('effort'))
```

The chain runs from `config.set key=reasoning` through `create_reasoning_override` and
`model_config.reasoning_config` into `session.info.reasoning_effort`. Make config listing endpoints
use `resolve_reasoning_config(cfg, session_model)` while leaving session-override precedence intact;
verify a fresh session resolves per model and an overridden session still reports its override.
Offer an explicit reset for stale overrides instead of deleting them unprompted.

## Interpretation rules

- A display toggle for reasoning output is visibility, not effort; never substitute one for the
  other.
- `none` is a disable instruction, not a weak level; clamps must never turn an enabled request
  into `none`.
- New model generations require explicit tier membership; verify current upstream symbols rather
  than assuming name prefixes cover them.
- An unsupported level that is silently rounded down is a defect to report, not a success.
