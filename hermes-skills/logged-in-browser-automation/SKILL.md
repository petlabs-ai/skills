---
name: logged-in-browser-automation
description: "Use when a page needs the user's login session."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Browser, CDP, Authentication, Login, Scraping, Chrome]
    category: web
    related_skills: [blocked-page-recovery, computer-use]
---

# Logged-in Browser Automation

When a page renders nothing because the session is not authenticated — a login
wall, a private profile, an account area — the agent's own headless browser
cannot help: the user cannot log in there, and a logged-out session sees nothing.
Attach to a real browser window instead and read the page over the Chrome
DevTools Protocol.

## When to Use

- A page returns a login form or an empty body and the content needs the user's
  session.
- The user is already logged in on their own browser (Chrome / Brave / Edge)
  and you need that data — social profiles, account dashboards, private
  communities, creator platforms.

Skip when the page is public (use `web_extract` or the headless browser tool), or
when the user is not entitled to the content.

## Always-On Rules

- **Never ask for, type, or handle the user's credentials.** They log in
  themselves in the window you launch. This is non-negotiable.
- **Use a separate profile directory.** Chrome 136+ refuses
  `--remote-debugging-port` on the default profile, so a dedicated
  `--user-data-dir` is required — which also means the user logs in once in that
  window.
- **Read page text, not screenshots.** `Runtime.evaluate` returns DOM text as
  data, so no vision model is needed and the result is copyable and citable.
- **Treat the data as live** and cite it normally — this is the user's real
  session viewing the real page.

## Procedure

1. **Launch a browser with a debugging port and a separate profile.**

   ```bash
   "/c/Program Files/Google/Chrome/Application/chrome.exe" \
     --remote-debugging-port=9222 \
     --user-data-dir=C:/Users/<user>/cdp-chrome \
     --no-first-run --no-default-browser-check about:blank &
   ```

   Verify the port is live: `curl -s http://127.0.0.1:9222/json/version`

2. **Have the user log in** in that window. Tell them the window is a separate
   profile from their normal browser, so their existing session is untouched.
   Wait for them to confirm before driving. If several accounts exist, the
   provider shows a chooser — let the user pick, then confirm which account you
   landed in before reading any IDs from the page.

3. **Drive it with `scripts/cdp.mjs`** — a zero-dependency Node driver (Node 22+
   has a built-in `WebSocket` and `fetch`):

   ```bash
   node scripts/cdp.mjs navigate "https://example.com/area"
   node scripts/cdp.mjs eval "document.body.innerText.slice(0,3000)"
   node scripts/cdp.mjs run steps.json   # [{nav:...},{wait:ms},{eval:...}]
   node scripts/cdp.mjs tabs
   ```

   Page state persists in the browser between invocations, so navigate then
   evaluate in separate calls.

## Pitfalls

- **Distinguish browser setup from a site login wall.** If Browser Use says real-profile mode needs a Chromium default, the site was not reached. For public pages, try the desktop preview or a public text fetch before asking for sign-in; do not change the user's default browser or settings to make a fetch work. Desktop preview actions require the user to be viewing that Hermes chat. If the chat is not focused, ask them to select it or share the visible page text rather than repeating the action in a different session.
- **Test whether sign-in is for reading or interacting.** A visible sign-in banner or “Log in to like or comment” does not prove the thread is inaccessible. Fetch the official public post URL without cookies and check the actual comment text in the public document, not just the comment count or metadata. Report how much is visible; stop at real authentication boundaries and do not probe nonpublic endpoints.
- **Wait for render before evaluating.** A freshly navigated SPA returns an
  empty `body.innerText` for the first few seconds. `navigate` waits for
  `readyState` plus a settle delay; if text is still empty, re-evaluate after a
  sleep rather than concluding the page is blank.
- **Pick the right target.** `/json/list` includes `browser_ui` targets
  (`chrome://omnibox-popup`) and leftover `about:blank` tabs. The script filters
  to real pages; if you connect manually, filter `type === 'page'` and skip
  `chrome://` URLs.
- **Do not use this to reach content the user is not entitled to.** The session
  is the user's own — use it for pages they could see by logging in themselves.
- **Do not treat this as a way around a paywall or access control.** It is a
  convenience for the user's own authenticated session, not an access bypass.
- **Sensitive pages re-challenge.** Account-settings and app-password pages ask
  for the password again even when the user is already signed in. Stop at the
  password field — the user completes that step in the window, never the agent.
- **A multi-account chooser is a decision, not a step.** When Google or another
  provider shows an account picker, stop and let the user click. Choosing for
  them lands the session in the wrong tenant, and every ID pulled afterwards
  (company, product, mailbox) belongs to it.
- **Closing the last tab quits Chrome, so helper scripts must leave one open.**
  A dump-and-close driver that opens a single tab and then calls `/json/close`
  silently exits the whole browser the moment it is the only tab — the user sees
  "the window closed by itself" and loses their authenticated session mid-task.
  Never auto-close the tab you opened; open a tab per job and leave it, or keep
  a parked `about:blank` alive.
- **Launch the browser as a tracked long-running process, not a detached spawn.**
  Start it with the terminal tool's `background=true` (`persist_on_release` if it
  must outlive the session) rather than a detached `Popen`; otherwise agent
  lifecycle cleanup reaps it between turns. Verify the port after launching.

## Support Files

- `scripts/cdp.mjs` — minimal CDP driver: `navigate`, `eval`, `run`, `newtab`,
  `tabs`. Copy it next to your working files or run it from the skill directory.
