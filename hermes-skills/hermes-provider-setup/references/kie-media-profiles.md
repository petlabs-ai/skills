# Kie media and multi-profile provisioning

## Scope

Use for installing Kie Marketplace media adapters or distributing an explicitly authorized Kie credential across Hermes profiles. Do not generalize authorization for one key into permission to clone other credentials, memories or roles. Preserve upstream eligibility, account and session restrictions; a reseller is not a way around them.

## Safe discovery

- Fetch the official documentation index at `https://docs.kie.ai/llms.txt`; copy exact model IDs and OpenAPI schemas, not marketing names.
- When asked to reuse existing credentials, verify only the authorized profiles via their supported profile-local media bridge's read-only balance call. Report authentication and positive-balance status without displaying keys or copying them into the dispatcher. Balance and public schemas still do not prove account-specific model access, rights or permission to charge.
- When several authorized profiles return authentication errors, compare profile-local values only in memory and deduplicate identical keys before testing. Separate absent keys, provider-reported expiry and transport failure; never log values, hashes, authorization headers or raw error messages. Confirm an alternate existing key belongs to the authorized studio before accepting it through a masked local balance-only checker, not via ambient fallback.
- Read-only balance authentication is documented at `GET https://api.kie.ai/api/v1/chat/credit`. It can return HTTP 200 with a non-200 application `code`; inspect both. This is different from authenticated inference, which may spend even on a one-word test.
- GPT model metadata is at `/openai/v1/models`; Claude model metadata is at `/anthropic/v1/models`, while Claude inference uses `/claude/v1/messages`. Do not infer listing routes by appending `/models` to every inference base.
- Cache verified schemas and model metadata in durable integration storage, not just the 24-hour scratch directory. Metadata availability is not proof that inference or generation works. Some Marketplace routes (such as Kie music and sounds) document an exact model in an example but omit a model enum. For offline preparation only, check the official model field and full request example, pin that exact model, validate the payload, and reject callbacks. Do not infer that shared `createTask` URLs imply identical output or billing contracts.
- On hosts whose web-extract backend is search-only, retrieve official Markdown through `terminal` using a bounded HTTPS request. A missing/forbidden schema is a blocker for that model, not permission to invent it.

## Integration approach

- Use supported `PluginContext.register_tts_provider`, `register_image_gen_provider`, `register_video_gen_provider` and `register_tool`. Native provider adapters offer common controls; an explicit schema-driven Marketplace tool is needed for model-specific reference images, editing, dialogue, sound, seeds and enhancement controls. Reject unsupported controls instead of silently claiming to apply them.
- Marketplace media commonly uses `POST /api/v1/jobs/createTask`, then `GET /api/v1/jobs/recordInfo?taskId=...`. Preserve `taskId` before polling. Verify the model, task ID, final state and documented output envelope before delivery: image/video commonly use serialized `resultJson.resultUrls`, whereas supported Suno Marketplace audio uses `data.response.data[].audio_url`. Do not select `stream_audio_url` or a cover image as final audio. An HTTP success, document example, or fixture response is not provider-verified delivery; missing usage stays unknown.
- Do not retry a generation POST after a timeout: the server may already have accepted a chargeable job. Mark the submission unresolved and reconcile it before any separately approved retry.
- Before paid generation, run a credential-free public fixture through the actual guarded download and decode path in the exact owner launch environment. Importing only the public downloader module can miss lazy dependencies (for example `hermes_yaml` via URL safety in a standalone Windows checkout); if needed scope the checkout import path to that process, not the Desktop install. Require HTTPS at each hop, keep public-address checks enabled, never send Kie auth to a media CDN, and validate bytes rather than trusting the URL suffix. A successful task followed by failed local delivery calls for read-only collection, not another generation.
- Keep moderation enabled. Verify model-specific duration/aspect-ratio fields; not every video endpoint exposes portrait control. Never invent a field from a related model.

## Profile and key controls

- Resolve the active profile via `get_hermes_home()` at call time, including A→B→A in a multiplexed process. A shared code directory does not imply shared credential fallback.
- Store only the selected `KIE_API_KEY` in each authorized profile's `.env`. Do not copy the whole root `.env` merely to give a new bot Kie. Native Hermes cloning may intentionally copy other data; a Kie provisioning step must not broaden that behavior itself.
- Batch configuration writes through the actual `hermes_cli.config.set_config_value` implementation in a fresh interpreter per target. This preserves YAML round trips without repeatedly booting the whole CLI. Pass keys through stdin or hidden entry, not argv or logs. Read back exact targets after deployment and verify defaults, unrelated secrets, identities, production skills and financial settings remain unchanged.
- Native profile creation does not universally inherit every provider/plugin. Bot Forge's clone-from-default path copies config and credentials but not arbitrary standalone plugin directories. A supported `tool_execution` middleware can provision only newly created profiles after successful `create_agent`, `create_team`, `copy_agent` or `import_agent` calls. Call `next_call` exactly once, preserve its result, and report provisioning errors without rerunning creation.
- That middleware does not cover direct GUI/CLI creation. Document an explicit profile-sync command for those paths; never claim universal future-bot inheritance without testing every path. Do not patch Hermes core to special-case a vendor plugin.
- Key rotation should prompt without echo and update only the selected key in the requested profiles. Test with fixture keys; never repeat a real key in reports. Reopen long-running surfaces and start new sessions when necessary rather than mutating a cached conversation's toolset.

## Approval and financial boundaries

- Setup authorization is not spending authorization. Default to no submitted inference/generation jobs, no automatic retries and no paid fallback.
- Exact-payload, expiring, single-use local approvals prevent accidental submissions but are not provider-enforced spending caps or a security boundary against a process that already has the API key. Disclose this distinction.
- A new connector must not become a parallel path around an existing shared studio budget or eligibility gate. Leave the paid route blocked until the central ledger/approval transport is integrated and tested.
- A local pause prevents new adapter submissions only. It does not cancel provider jobs, disable direct API calls or govern chat-model billing.
- When evaluating same-user supervision, distinguish Hermes's native `pre_tool_call` approval hook from a paid Kie gate. Confirm the installed plugin actually uses the hook for that operation; a generic shell/tool approval (including remembered approvals) is not an exact-spend authorization, a provider cap, or Windows isolation. Keep studio submit blocked if the protected dispatcher is unenrolled; use owner-controlled provider submission and import without moving bots or opening another credential path.
- When the owner manages the overall budget, keep monthly and channel totals informational. Bind spending to a finite, exact manifest and enforce its aggregate monetary and credit limits separately from provider billing. Do not treat promotional token rates as a verified maximum for an individual task. For an owner-operated first sample, prefer the provider's signed-in Playground and import the matching WAV and provider usage record; label owner-supplied evidence separately from authenticated API reconciliation.
- For Gemini Flash Lite narration, validate the Marketplace schema and build `speakers` plus `dialogue_turns` with matching IDs. Do not reuse the generic ElevenLabs `text`/`voice`/`speed` payload or infer this model's fields from a chat endpoint. Keep schema discovery, offline request validation, fixture dispatch and measured provider output separate.
- For owner-approved API batches, keep bot output as an untrusted manifest of exact operations. Have the operator review one digest in a protected console, persist provider task IDs, and separate `run` from a read-only-to-provider `collect` so recovery never issues a second POST. A documented balance GET proves key access and available credits only, not model entitlement, commercial rights or a maximum charge.
- Separate a one-time owner-operated Kie test from bot dispatch. When the owner requests a direct API test, use a trusted native masked process with an in-memory key and no ambient credential fallback; a dispatcher is not needed for balance checks or explicitly authorized owner-only jobs. Keep the same process for balance, gated generation, and result collection where practical, and if it has exited reopen only a GET-only collector for known jobs. For a Playground test, validate the imported media and task usage and do not treat it as authenticated API activation. Leave unknown currency conversion unset.
- Do not treat a passing Windows owner SID check as worker isolation when both processes run under the same Windows account. Test the real distinct worker principal, credential/ledger ACLs and absence of direct paid routes before enabling live dispatch.

## Narration acceptance

- Compare the installed preset enum against the current official OpenAPI list. Exercise the normal schema and plan handlers with each mapped profile identity; assert the exact channel in each manifest and reject an invalid voice. Scratch identity checks are not a live-session or paid generation test. Require editable, explicit voices rather than writing a producer default. Keep local segment manifests and PCM assembly independent of provider access and preserve existing takes.

## Managed Desktop dependencies

- Reproduce imports in the managed `installs/*/environments/*/venv/Scripts/python.exe` runtimes, not just PATH Python or the checkout venv. Prefer the installed `ruamel.yaml` safe loader for public OpenAPI specs when Desktop lacks PyYAML, retaining a safe legacy fallback only if needed. Verify public document import, local planning and denial of unapproved submission in a scratch profile; do not infer live inference or change the shared managed runtimes. Already-running processes may retain the old code.

## Verification

1. Validate official request schemas offline with advanced native parameters retained.
2. Load the plugin through the real Hermes manager in disposable, credential-isolated homes with HTTP denied. Check all native registries, exposed platform toolsets, management hooks and approval denial before any network call.
3. Test a successful post-create hook with a disposable profile and the real config writer; verify only the authorized key is copied and no permanent bot or kickoff inference is created by the test.
4. Exercise timeout ambiguity, duplicate approval consumption, HTTP-200 application errors, output conflicts, root/ambient-key rejection, and pause/resume behavior.
5. For all-profile work, append each result to a durable JSONL file, then programmatically compare collected names with the live roster. Registration is not the same as enabled tool exposure.
6. Test the user-facing command exactly. A command registered in a plugin can still fail in the live CLI because bootstrap/update or discovery fails earlier. Provide a genuinely exercised standalone helper instead of claiming the shortcut works.
7. Report separately: local configuration/loader tests, read-only live authentication/metadata tests, and authorized paid output tests. Do not call untested media quality or commercial suitability proven.
