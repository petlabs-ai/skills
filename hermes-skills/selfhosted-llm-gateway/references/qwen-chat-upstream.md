# Qwen chat API upstream contract

What a server-side client must do to call `chat.qwen.ai` the way the web app
does. Capture the live values rather than trusting this file — the `version`
header in particular tracks the deployed front end.

## Two credentials, two lifetimes

| Credential | Where | Lifetime |
|---|---|---|
| `access_token` (JWT, ~281 chars) | `localStorage` key `token` | ~15 min (`exp - iat = 900`) |
| `refresh_token` (JWT) | cookie on `.qwen.ai`, httpOnly | weeks |

Decode the JWT payload's `exp`/`iat` to confirm rather than assuming. The web app
silently re-mints the access token; a gateway that stores only the access token
dies every 15 minutes and reports it as `Token has expired`.

## Refresh

```
GET https://auth.qwen.ai/api/v2/auths/refresh
Cookie: <full cookie header for .qwen.ai / chat.qwen.ai / auth.qwen.ai>
```

Required headers, captured from the live client:

```
Accept: application/json, text/plain, */*
Accept-Language: en-US,en;q=0.9
Referer: https://chat.qwen.ai/
x-request-origin: https://chat.qwen.ai
Version: <current web-client version>
source: web
Timezone: Mon Jan 02 2006 15:04:05 GMT-0700   (client local time)
X-Request-Id: <uuid>
sec-ch-ua, sec-ch-ua-mobile, sec-ch-ua-platform
```

Response: `{"success":true,"data":{"access_token":"..."}}`.

A `Bad_Request` / `Invalid request header` reply means a header is missing or the
`Version` value is stale — re-capture, do not guess.

## Completion requests

`POST /api/v2/chat/completions` is the heavily guarded endpoint. The web client
sets these explicitly, and omitting any of them yields a risk-control response:

```
version, source: web, timezone, x-request-id, X-Accel-Buffering: no
bx-v, bx-ua, bx-umidtoken
```

`bx-ua` / `bx-umidtoken` may be sent in the degraded form
`defaultFY2_load_failed with timeout@@https://chat.qwen.ai@@<epoch_ms>`.

## Risk-control responses

A challenge comes back as **HTTP 200** with a JSON body, not an error status:

```
{"ret":["FAIL_SYS_USER_VALIDATE","RGV587_ERROR::SM::..."],
 "data":{"url":".../api/v2/chat/completions/_____tmd_____/punish?...&action=captcha"}}
```

Downstream this appears as an empty completion with `completion_tokens: 0`.
The variants differ (`哎哟喂,被挤爆啦,请稍后重试` is the rate-limit flavour) but the
shape is the same. Grep the gateway log for `_____tmd_____` / `punish` /
`FAIL_SYS_USER_VALIDATE` rather than trusting the response status.

## The clearance is a cookie, not a header

Solving the challenge (Aliyun slider, rendered by the page's own JS) sets an
**`x5sec`** cookie on `chat.qwen.ai`. Subsequent requests pass because they carry
that cookie. A server-side client must therefore forward the browser's cookie jar.
Headers alone only pass during the windows when no challenge is issued.

Confirm the real browser can complete before blaming headers: if the browser is
also challenged, the account is at risk-control state, not the client.

## Model catalogue

`GET /v1/models` is proxied from upstream `GET /api/models`. If that fetch fails
(DNS blip, network drop), the gateway falls back to a **built-in default list** of
generic names. Symptom: the provider suddenly exposes a different, smaller model
set. Re-fetch after connectivity returns; do not rewrite config.

## Diagnostics that save time

- `grep -c 'tmd\|punish' <gateway log>` — zero means no challenge in the window.
- Compare admin-key and downstream-key `/v1/models` output; they normally match.
- Check DNS resolution of `chat.qwen.ai` before any config change when upstream
  calls report `no such host`.
