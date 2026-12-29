---
name: hermes-provider-setup
description: "Configure Hermes LLM providers, endpoints, and aliases."
version: 0.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [hermes, providers, configuration, api-keys, models, endpoints]
    related_skills: [hermes-agent]
---

# Hermes Provider Setup

Add third-party LLM providers to Hermes: custom OpenAI-compatible endpoints, multi-protocol aggregators, and per-profile replication. Covers the provider config schema, the `api_mode` to URL mapping, endpoint pre-flight checks, and model aliases. Built-in single-key providers (openrouter, deepseek, xai, ...) only need their env var set — no config entry.

## When to Use

- Adding a provider that needs a custom `base_url` or a non-default wire protocol
- A provider serves different model families over different protocols
- A model call fails with a routing or transport error after a config change
- Replicating a provider config across Hermes profiles
- Don't use for: built-in providers that authenticate with a single env var — set the env var; the built-in profile handles routing.

## Prerequisites

- `hermes` CLI on PATH
- The provider's base URL and, if it uses one, its API key — **ask the user; never guess or invent a key**
- The provider's wire protocol (chat completions / Responses / Anthropic Messages)

## Procedure

### 1. Resolve the wire protocol and endpoint shape

Hermes appends a fixed suffix to `base_url` based on `api_mode` (see `agent/agent_runtime_helpers.py`):

| `api_mode` | URL called | Use when the provider documents |
|---|---|---|
| `chat_completions` (default) | `base_url + /chat/completions` | a standard OpenAI-compatible chat endpoint |
| `codex_responses` | `base_url + /responses` | an OpenAI Responses-compatible endpoint |
| `anthropic_messages` | `base_url + /messages` | an Anthropic Messages endpoint |

Accepted aliases: `openai` / `openai_chat` map to `chat_completions`; `responses` / `openai_responses` map to `codex_responses`; `anthropic` / `messages` map to `anthropic_messages`.

If the provider's docs say "the client appends `/responses`", set `base_url` to the root **without** that suffix and use `api_mode: codex_responses`. Same logic for `/v1/messages` with `anthropic_messages`.

**Multi-protocol aggregators need one provider entry per protocol**, not one entry holding many models. See `references/aggregator-gateways.md`.

### 2. Pre-flight the endpoints with curl before writing config

A 401 means the route exists and needs auth; a 404 means the path is wrong. This catches a dead `base_url` before it surfaces as a confusing auth error.

```bash
curl -s -o /dev/null -w "models: HTTP %{http_code}\n"   "$BASE/models"
curl -s -o /dev/null -w "infer:  HTTP %{http_code}\n" -X POST "$BASE/responses" \
  -H "Content-Type: application/json" -d '{"model":"<slug>","input":"hi"}'
```

Check the body too when the status is 200 — some aggregators return errors with HTTP 200 and a `{"code":...,"msg":"..."}` body.

### 3. Write the provider entry

Use `hermes config set` for every key. **Never hand-edit `config.yaml`** — a stray indent corrupts the live gateway.

```bash
hermes config set providers.<name>.name <name>
hermes config set providers.<name>.base_url "<url>"
hermes config set providers.<name>.api_mode <mode>
hermes config set providers.<name>.discover_models true
hermes config set providers.<name>.key_env <ENV_VAR>
```

`key_env` names the env var that holds the key; it does not hold the key itself. `discover_models: true` makes Hermes fetch `<base_url>/models` and populate the model list.

Completion criterion: `hermes config get providers.<name>` prints the entry with every field you set.

### 4. Add model aliases

Short form (`provider/model`):

```bash
hermes config set model.aliases.<alias> <provider>/<model-slug>
```

Full form, when an alias needs its own endpoint or credential:

```yaml
model:
  aliases:
    <alias>:
      model: <slug>
      provider: <name>
      base_url: "<url>"
      key_env: <ENV_VAR>
```

### 5. Replicate to other profiles

Profiles live under `<hermes-home>/profiles/<name>/`. Point `HERMES_HOME` at the profile and repeat step 3:

```bash
HERMES_HOME="<hermes-home>/profiles/<name>" hermes config set providers.<name>.base_url "<url>"
```

`hermes config set` takes ~15-20 s per call. For more than a few keys, run the batch as a background process rather than serially in the foreground.

### 6. Test with a live call — only when authorized

Authenticated inference and media generation can consume credits even for a tiny test. If the user requests a no-charge setup, use only documented read-only authentication/balance/model-list endpoints, validate request schemas offline, and exercise the real Hermes plugin/provider loader in isolated homes with network denied. Report generation and inference as **not live-tested**; never substitute mocked success for an actual provider result.

When a live call is separately authorized:

```bash
hermes chat -q "say hi" -m <model-slug> --provider <name>
```

Then confirm the model list resolved: `hermes config get providers.<name>.models`.

## Pitfalls

- **`hermes config set` is slow** (~15-20 s per invocation — it boots the full app). Batch keys into one background script; don't run them one-by-one in the foreground.
- **Never hand-edit `config.yaml`.** Use `hermes config set`; a stray indent breaks the running gateway.
- **One provider entry per protocol, not per model.** An aggregator that serves GPT over Responses and Claude over Messages needs two entries; a single entry cannot span protocols.
- **Don't put the full request URL in `base_url`.** Hermes appends the protocol suffix itself; `base_url` is the root.
- **Some aggregators return errors with HTTP 200** and a `{"code":...,"msg":"..."}` body. Check the body, not just the status.
- **Model slugs are not normalised.** Some contain dots (`gemini-3.1-pro`); pass them through verbatim.
- **`/v1/models` on the bare host may 404** even when per-model endpoints work. Use the listing path the provider documents.
- **An alias must resolve against the key Hermes actually uses.** A gateway or
  aggregator can expose a different model catalogue per credential. Verify
  `GET <base_url>/models` with the **downstream** key, not an admin or owner key,
  before concluding a model does not exist or an alias is wrong.
- **Model discovery is cached by the client.** If a newly added provider or model
  never appears in the model list, re-run discovery or restart the client before
  debugging the config. A gateway that falls back to a built-in catalogue when its
  upstream model fetch fails will also advertise the wrong set until connectivity
  returns — re-check reachability first.
- **Ask the user for API keys; never invent one.** Offer the safe path (they write the env var themselves) as the default.
- **Verify reasoning effort on the wire, not just in config.** `display.show_reasoning` is visibility only; when `agent.reasoning_effort` is unset the Codex transport silently uses `medium`. Resolve with `resolve_reasoning_config(load_config(), model)` and inspect the transport's outgoing `reasoning` field before claiming a level is active.

## Verification

- [ ] `hermes config get providers.<name>` shows every intended field
- [ ] The pre-flight curl returned 401 (route exists) for both the models and inference paths
- [ ] `hermes config get providers.<name>.models` lists the discovered models
- [ ] A one-shot `hermes chat -q` call with `--provider <name>` returns a completion
- [ ] Every profile that should have the provider shows it in its own `config.yaml`

## References

- `references/aggregator-gateways.md` — multi-protocol aggregator specifics: kie.ai endpoints, model families, error format, working config
- `references/kie-media-profiles.md` — no-charge Kie media setup, per-profile key provisioning, rotation, safe asynchronous jobs, and verification boundaries
