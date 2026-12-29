# Provider Configuration Patterns

## Built-in providers and their env vars

| Provider | Auth type | Env var(s) | Notes |
|----------|-----------|------------|-------|
| openrouter | API key | `OPENROUTER_API_KEY` | Built-in, no config needed beyond the key |
| anthropic | API key | `ANTHROPIC_API_KEY` | Also accepts `CLAUDE_CODE_OAUTH_TOKEN` |
| nous | OAuth device code | `hermes auth add nous` | Store in auth.json, not .env |
| openai-codex | OAuth | `hermes auth add openai-codex` | Store in auth.json |
| qwen-oauth | OAuth | `hermes auth add qwen-oauth` | Store in auth.json |
| gemini | API key | `GOOGLE_API_KEY` or `GEMINI_API_KEY` | |
| xai | API key | `XAI_API_KEY` | SuperGrok OAuth also supported |
| deepseek | API key | `DEEPSEEK_API_KEY` | |
| zai (GLM) | API key | `GLM_API_KEY` / `ZAI_API_KEY` | |
| minimax | API key | `MINIMAX_API_KEY` | |
| huggingface | Token | `HF_TOKEN` | |
| nvidia | API key | `NVIDIA_API_KEY` | NIM endpoint — see custom provider for self-hosted |
| ollama-cloud | API key | `OLLAMA_CLOUD_API_KEY` | |
| custom | Configured | `model.base_url` + `model.api_key` in config.yaml | For any OpenAI-compatible endpoint |

Full table: `references/providers-and-models.md` in the `hermes-agent` skill (bundled; may be protected — check before reading).

## Custom provider pattern (local / self-hosted OpenAI-compatible)

For a local model server (omniroute, Ollama, LM Studio, vLLM, etc.):

**config.yaml:**

```yaml
providers:
  mylocal:
    name: mylocal
    base_url: "http://localhost:PORT"
    model: model-name

model:
  default: mylocal/model-name
  provider: mylocal
  aliases:
    mylocal: mylocal/model-name
```

**No API key needed** if the local server doesn't require one. If it does, add to `.env`:

```
MYLOCAL_API_KEY=your-key
```

And reference it in config.yaml:

```yaml
providers:
  mylocal:
    name: mylocal
    base_url: "http://localhost:PORT"
    model: model-name
    api_key_env: MYLOCAL_API_KEY
```

## Model aliases

Aliases let you switch models with `/model <name>`:

```yaml
model:
  aliases:
    fav: openrouter/anthropic/claude-sonnet-4.6
    local: omniroute/free-b
    cheap: openrouter/openrouter/auto
```

Short form via CLI:

```bash
hermes config set model.aliases.fav openrouter/anthropic/claude-sonnet-4.6
```

Session-scoped switch: `/model fav`. Add `--global` to persist as default.

An alias with its own `base_url` authenticates with its own credential — the key is resolved from the alias host, never carried over from the previously active provider.

## Multiple providers, one config

You can have many providers in one config.yaml. Hermes picks the `model.default` provider at startup; switch with `/model <alias>` or by changing `model.provider`.

Example — local + cloud fallback:

```yaml
model:
  default: omniroute/free-b
  provider: omniroute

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
    base_url: "https://integrate.api.nvidia.com/v1"
    api_key_env: NVIDIA_API_KEY
```

## API key env var naming

The env var name must match what the provider's plugin expects. For built-in providers, the env var name is fixed (see table above). For custom providers, you choose the name and reference it with `api_key_env` in config.yaml.

**Rule:** the `.env` file is loaded automatically. You do not need to export the var in your shell. Hermes reads `~/.hermes/.env` on startup.

## `.env` is secrets-only

Never put a non-credential setting in `.env`. Settings go in `config.yaml`. Putting `base_url` or `model` in `.env` violates Hermes's config invariant.
