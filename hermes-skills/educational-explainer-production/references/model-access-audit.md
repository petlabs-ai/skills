# Model access audit

Answer "what can we actually use, and what does it cost" from evidence, not from a model
name someone supplied.

## Enumerate configured routes without exposing secrets

- Read the client configuration for provider entries only: name, base URL, wire protocol and
  which environment variable holds the key. Configuration holds settings; secrets live in the
  environment file.
- List credential-like variable **names** present in the environment, never their values. Print
  a boolean or a name list, not the contents.
- Record which local or remote endpoints are actually listening before blaming a model. A
  connection refusal is a dead service, not a missing model.

## Probe the model catalogue

- Request the provider's documented model listing endpoint with the bearer credential and
  record the HTTP status plus the returned identifiers.
- Interpret status honestly: 200 means the route answered (still check the body), 401 means the
  route exists and needs different auth, 404 usually means the wrong path or a provider whose
  listing endpoint differs. A non-JSON 200 is suspicious.
- Filter identifiers by modality and task family. A text-only listing tells you nothing about
  image, video, speech or music availability — say so instead of implying coverage.

## Verify the claim before wiring it

- Confirm the model exists, its launch stage, modalities, context or duration limits, and its
  price from the provider's own documentation or a primary announcement.
- Note provenance obligations (watermarks, synthetic-media disclosure) and commercial-use
  terms alongside the price.
- When a price is quoted per count, per second or per token, establish what the billing unit
  represents for that specific offering before using it in a budget.

## Entitlement versus API

| Route | What it covers | What it does not |
|---|---|---|
| Consumer subscription (chat app, flow/vids product) | Manual use inside that product, usually with usage caps | API calls, programmatic access, transfer to another account or agent |
| Developer API key | Programmatic calls against that key's billing | Anything assumed from a subscription balance |
| Free tier or trial | Limited free quota | Unmetered production, renewal after expiry |

Hand off only approved prompts, exported assets or notes between a subscription product and
the studio. Never copy a cookie, token or shared session into a project, and never point an
agent at a generic credential-attaching proxy as though it were a scoped broker.
