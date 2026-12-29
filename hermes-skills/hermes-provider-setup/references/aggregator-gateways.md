# Multi-Protocol Aggregator Gateways

Some providers resell many vendors' models. They rarely expose one universal OpenAI-compatible endpoint; instead each vendor's models are served over that vendor's own wire protocol. One Hermes provider entry covers exactly one protocol, so an aggregator needs one entry per protocol family.

## kie.ai

Base host: `https://api.kie.ai`. Auth: `Authorization: Bearer <KIE_API_KEY>` on every request.

| Protocol | Model listing | Inference | Model families |
|---|---|---|---|
| OpenAI Responses | `GET /openai/v1/models` | `POST /openai/v1/responses` | GPT (gpt-6.1-terra, gpt-6.1-sol, gpt-6-astra, gpt-5.6, gpt-5.5, gpt-5.2) |
| Anthropic Messages | `GET /anthropic/v1/models` | `POST /claude/v1/messages` | Claude (claude-opus-5-5, claude-haiku-5-5, claude-sonnet-5) |
| Per-model chat completions | — | `POST /<slug>/v1/chat/completions` | Gemini (gemini-3.8-flash, gemini-3.6-flash, gemini-3.1-pro) and others |

Notes:

- There is no single global `/v1/chat/completions`. Chat-completions models are addressed per slug, e.g. `/gemini-3-8-flash-openai/v1/chat/completions`.
- The native Codex path is `/codex/v1/responses`; `/openai/v1/responses` is the documented agent-facing alias.
- Errors come back with **HTTP 200** and a body like `{"code":401,"msg":"Unauthorized - ..."}`. Check `code` in the body, not the HTTP status.
- Slugs are not normalised — `gemini-3.1-pro` contains a literal dot. Pass slugs through verbatim.
- A header literally named `apikey` is rejected; only `Authorization: Bearer` works.
- New users receive free test credits; a key is created at the provider's API-key page.

### Working Hermes config

```yaml
providers:
  kie:
    name: kie
    base_url: https://api.kie.ai/openai/v1
    api_mode: codex_responses
    discover_models: true
    key_env: KIE_API_KEY
  kie-claude:
    name: kie-claude
    base_url: https://api.kie.ai/claude/v1
    api_mode: anthropic_messages
    discover_models: true
    key_env: KIE_API_KEY
```

`kie` serves GPT models over Responses; `kie-claude` serves Claude models over Messages. Both share one `KIE_API_KEY`.

Gemini models use per-model chat-completions paths, so they need per-alias `base_url` entries or a different integration path — confirm the current endpoint shape before adding them.
