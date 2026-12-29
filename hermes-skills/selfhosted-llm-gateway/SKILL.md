---
name: selfhosted-llm-gateway
description: "Use when deploying or fixing a self-hosted LLM gateway."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [llm, gateway, qwen, waf, captcha, cdp, cookies, reverse-engineering]
    category: software-development
    related_skills: [windows-local-setup, hermes-provider-setup, blocked-page-recovery]
---

# Self-hosted LLM gateway

Deploy and operate a local service that exposes OpenAI/Anthropic/Gemini-compatible
endpoints in front of a third-party chat API — and keep it working when the
upstream authenticates you, rate-limits you, or serves a captcha instead of a
completion.

## When to Use

- Building, running, or debugging a gateway that fronts someone else's chat API
- A gateway returns HTTP 200 with an empty or placeholder completion
- The upstream rejects requests that a normal browser session accepts
- Credentials keep expiring and must be re-supplied by hand
- A local gateway process keeps disappearing between sessions

## Rule 0 — HTTP 200 is not success

Gateways routinely answer **200 with a JSON error body and zero SSE deltas**
when the upstream captchas or rate-limits the call. The failure surfaces
downstream as a generic placeholder message and `completion_tokens: 0`.

Never accept a 200 as proof. Require all three:

- `usage.completion_tokens > 0`
- content that is not the gateway's own placeholder string
- no captcha/risk-control marker in the gateway log (`_____tmd_____`, `punish`,
  `FAIL_SYS_USER_VALIDATE`, `RGV`)

## Rule 1 — capture the upstream contract from the real client

Never reconstruct an upstream auth or header contract from docs, READMEs, or
memory. Web clients change these constantly (a `version` header that must match
the currently deployed front end is the norm). Drive the logged-in browser over
CDP and record what it actually sends — see
`references/cdp-cookie-header-capture.md` and `scripts/cdp.py`.

## Rule 2 — separate the three failure classes

They look identical from the outside and have unrelated fixes:

| Symptom | Class | Fix |
|---|---|---|
| `Token has expired` / auth error | credential lifetime | refresh, don't re-inject |
| 200 + zero deltas + risk-control marker | missing headers or missing clearance cookie | capture and replay the real request |
| `no such host` / connection refused | local network or dead service | diagnose before touching config |

## Procedure

### 1. Build and run from source

Prefer a portable toolchain and a from-source build over a container when the
host has no Docker (see `windows-local-setup`). Record the listener address:
`0.0.0.0` is LAN-reachable — say so.

### 2. Wire it into the client as a provider

Follow `hermes-provider-setup`. Two rules that bite here:

- The alias must name a model the **downstream key** can actually see, not one
  from an admin catalogue.
- Model discovery is cached. If the provider vanishes from the client's model
  list, re-run discovery or restart the client before debugging config.

### 3. Prove a real completion

Send one minimal completion and apply Rule 0. Do this before changing anything.

### 4. Capture the upstream request

With the user logged in to the upstream in a browser, capture the headers and
cookies of a successful call. Compare against what the gateway sends.

### 5. Fix the header set

Add exactly the headers the real client sets. Send no more than that — extra
headers are usually tolerated, but a missing one is fatal.

### 6. Make the credential durable

Decode the credential's own claims to learn its real lifetime. Short-lived
access tokens are normal; there is almost always a long-lived refresh
credential alongside them. Implement refresh against the refresh endpoint
rather than making the user re-supply a token.

### 7. Forward the browser cookie jar

Risk-control clearance is usually carried in a **cookie**, not a header. Load
the captured cookie header into the gateway's HTTP client cookie jar so every
upstream request carries it. Headers alone only pass while no challenge is
issued.

### 8. Launch the service detached

A long-lived service started as an agent background process is killed by
session cleanup. Launch it detached from the shell so it survives — see
`windows-local-setup`. Verify with a fresh shell, not the launching one.

## Pitfalls

- **A gateway fallback catalogue is not the real one.** When the upstream
  model-list fetch fails, gateways serve a built-in default list. Diagnose
  network reachability before concluding the config is wrong.
- **A transient DNS or network blip masquerades as a config bug.** A
  `no such host` upstream error means the gateway cannot reach the internet,
  nothing more. Check resolution before touching config.
- **Never print credentials into the transcript.** Harvest to a file and print
  lengths, prefixes, and expiry only.
- **Modern browser cookies cannot be decrypted offline.** Chrome/Brave use
  app-bound encryption; `Local State` + DPAPI unwrapping alone is not enough.
  Ask the browser for them over CDP instead.
- **A solved captcha is not a permanent pass.** The clearance cookie expires;
  plan for re-capture, and use the refresh credential for the token itself.
- **Local patches to a cloned upstream are overwritten by `git pull`.** Record
  what was changed so it can be reapplied.
- **Reduce upstream chatter before blaming the WAF.** Session pre-warming and
  retry storms generate the very rate-limit responses you are chasing.

## Verification

- [ ] One minimal completion returns real content with `completion_tokens > 0`
- [ ] No risk-control marker in the gateway log
- [ ] A second completion succeeds after the access token's lifetime has elapsed
      (proves refresh, not luck)
- [ ] The provider lists the expected models in the client, verified with the
      downstream key
- [ ] The service still answers from a fresh shell after the launching session
      ends

## References

- `references/qwen-chat-upstream.md` — the Qwen chat API contract: required
  headers, refresh endpoint, cookie clearance, model catalogue behaviour
- `references/cdp-cookie-header-capture.md` — driving a logged-in browser over
  CDP to read decrypted cookies and capture authoritative request headers
- `scripts/cdp.py` — dependency-free CDP-over-WebSocket client used by the above
