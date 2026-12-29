# Automatic instruction inheritance

Topical depth for making a canonical instruction file part of every agent's effective system
prompt, including future profiles and delegated subagents. A SOUL.md reference stanza is not
inheritance: it depends on the agent voluntarily opening the file.

## Supported mechanism

A Python plugin's `ctx.register_system_prompt_section(id, content, position="after_memory",
max_chars=4000)` is the supported injection hook. Sections render at initialization into the
volatile tier of the system prompt (after skills/memory, before the profile line), freeze per
session, and have no `skip_context_files` flag — so they also reach `delegate_task` children.
A callable content function is re-read at render time, keeping the Markdown file the only source
of truth. Per-section cap is 4000 chars, total 8000; split a larger canonical file at `##`
boundaries into two sections.

## Procedure

1. Create `<home>/plugins/<name>/plugin.yaml` and `__init__.py`. In `register(ctx)`, read the
   canonical Markdown from its ABSOLUTE default-home path and register one section per chunk.
   Allow `HERMES_INTELLIGENCE_STANDARD_PATH` as an override.
2. Resolve the canonical path absolutely. `get_hermes_home()` inside a plugin returns the ACTIVE
   PROFILE home, so a profile-relative lookup finds no canonical file and silently registers
   nothing — a real failure that pass/fail checks on the default home will miss.
3. Copy the plugin directory into every `<profile>/plugins/` and enable it in every home with
   `hermes plugins enable <name> --no-allow-tool-override`, exporting `HERMES_HOME` as the profile
   directory each time. Verify the enable landed in each profile config, not just the default.
4. Verify with a redacted diagnostic: build the system prompt per home and print only the
   `## Plugin Context:` section IDs and whether the canonical title appears. Repeat with a
   synthetic agent having `skip_context_files=True` to prove the subagent path. Also check
   `hermes logs` for `Session plugin prompt section: id=...` markers.
5. For creation-time inheritance, patch the fresh-profile layout function to copy the plugin into
   a new profile and append an enable block to a config that has no `plugins:` section, and append
   the short reference to the default SOUL template. Do NOT add a default `plugins.enabled` to
   `config_defaults.py`: the surrounding code deliberately omits it because a default list
   clobbers a user's existing allow-list on merge.
6. Verify with a throwaway profile created without cloning: config entry, plugin directory, SOUL
   reference, two injected sections, then delete the profile and confirm removal.

## Pitfalls

- Do not infer inheritance from a passing default-home check; profile homes resolve a different
  home and their plugin discovery is per-profile.
- Existing sessions keep frozen prompt bytes by design. A running serve whose startup log predates
  the plugin cannot be assumed to have it loaded; a controlled restart is required, and it must be
  coordinated when a live session is on that service.
- Guard plugin registration with best-effort exception suppression in profile-creation paths so a
  missing source tree cannot fail profile creation.
- Clear stale plugin `__pycache__` after editing the loader, and re-run the per-home diagnostic.
