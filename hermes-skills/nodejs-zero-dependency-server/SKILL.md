---
name: nodejs-zero-dependency-server
description: "Use when building a Node web app without npm packages."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [nodejs, sqlite, http, backend, frontend, zero-dependency, windows]
    category: software-development
    related_skills: [windows-local-setup, dogfood]
---

# Node web apps with zero npm dependencies

Build a complete, runnable web app or JSON API on a host where you do not want to
install packages: no bundler, no framework, no native modules to compile. Uses
only Node built-ins — `node:http`, `node:sqlite`, `node:crypto`, `node:fs`.

## When to Use

- The user asks for a website / dashboard / API and you want it running fast
  without `npm install` (offline, flaky registry, memory-constrained host).
- Node is >= 22.5, so `node:sqlite` is built in.
- You need a single process that serves both a JSON API and static pages.

## Stack

- One `node:http` server: `/api/*` goes to the router, everything else to static
  files, with a small page-route map for clean URLs.
- `node:sqlite` (`DatabaseSync`) for storage, WAL mode.
- `node:crypto` `scryptSync` for password hashing, `randomBytes` + HMAC for
  session tokens.
- ESM (`"type": "module"`).
- Front end: static HTML + one hand-rolled CSS design system + vanilla ES
  modules. No build step.

## Procedure

1. **`package.json`** — `"type": "module"`, scripts (`start`, `dev` with
   `--watch`, `seed`). No dependencies.
2. **`src/config.js`** — brand + env in one object, read through `process.env`
   with safe defaults. This is the file you edit to rebrand or reconfigure.
3. **`src/db.js`** — `openDatabase(path)` runs `PRAGMA journal_mode=WAL`,
   `foreign_keys=ON`, `busy_timeout`; `createSchema(db)` with `IF NOT EXISTS`;
   `migrate(db)` adds columns introduced after the first schema; `seed(db)` is
   idempotent (guard on a marker row, not on a count).
4. **`src/auth.js`** — `hashPassword`/`verifyPassword` (scrypt, 64-byte output,
   `timingSafeEqual`), `createSession` (random token, store its SHA-256, return
   the raw token), `getSessionUser`, `destroySession`, `publicUser` (strips
   hashes).
5. **`src/router.js`** — method + pattern router with `:params`, `send`/`ok`/
   `fail`, `parseCookies`, `cookieHeader`, `readBody` with a size cap, and
   `makeCtx(db, req, res, params)` that attaches `cookies`, `user`, `ip`.
6. **`src/routes/*.js`** — one `registerX(router)` per area (meta, auth,
   account, admin). Handlers are `(ctx) => ...`; `requireAdmin(ctx)` guards.
7. **`server.js`** — MIME map, path-traversal guard, `PAGE_ROUTES` clean-URL map,
   a periodic maintenance interval (`.unref()`), graceful SIGINT/SIGTERM.
8. **`public/`** — `index.html`, `auth.html`, `app.html`, `admin.html`, one
   `assets/css/main.css` design system, per-page ES modules plus `common.js`.
9. **`scripts/smoke.mjs`** — end-to-end fetch test against the live server.

## Pitfalls

- **`node:sqlite` binds strictly by placeholder count.** Passing an argument to
  `.all()`/`.get()` when the SQL has **zero** `?` placeholders throws
  `SQLITE_ERROR: column index out of range` (errcode 25) — a confusing message
  for a missing `WHERE user_id=?`. Count placeholders before binding.
- `stmt.run()` returns `{ changes, lastInsertRowid }`; `lastInsertRowid` may be
  a bigint — wrap with `Number()` when you need a number.
- Check availability before designing around it:
  `node -e "require('node:sqlite')"`. On Node < 22.5 it is absent or flagged.
- **Never let `db.js` import route modules.** Routes import db; db imports only
  config/auth/util. A cycle makes `db` helpers `undefined` at call time.
- Store a **hash** of the session token in the database, set the raw token in an
  `HttpOnly` + `SameSite=Lax` cookie, and look sessions up by hash. Clear the
  cookie with `Max-Age=0`.
- **Windows / git-bash: kill a port holder with single-slash `taskkill`.**
  `pid=$(netstat -ano | grep ':8787' | grep LISTENING | awk '{print $5}')` then
  `taskkill /F /PID "$pid"`. `//F` stays literal (MSYS path conversion is off) and
  taskkill rejects it. Never `taskkill` a whole browser image name — the user's
  real browser shares it.
- **Large file writes:** `write_file` refuses to overwrite a file it has not fully
  read in the current session, and one huge write can time out. Either delete the
  file first (`rm`) and rewrite, or write part 1 ending in a marker comment and
  `patch` the marker with part 2. Re-check the byte count after a big patch.
- **SVG gradient ids:** generate the id once into a variable and interpolate it
  in **both** `<linearGradient id="${gid}">` and `fill="url(#${gid})"`. A
  random id in only one place silently drops the fill.
- **Chart hover listeners:** bind `mousemove` once (flag on the element) and read
  `el._pts` / `el._tip` inside the handler. Replacing `innerHTML` does not remove
  the element's own listeners, so binding per render leaks handlers.

## This user's expectations

- **Premium look, not a wireframe.** Hand-rolled design system: CSS custom
  properties, a display + body font pairing, glass cards, gradient accents,
  reveal-on-scroll, animated SVG charts with hover tooltips. Never ship default
  browser styling or an unstyled page.
- **Editable without code.** Put platform content behind DB settings with an
  admin console, and expose an optional **Google Sheets sync** for products,
  exchange rates, users, balances, growth controls, payment account numbers and
  announcements. Keep passwords out of the sheet. This user expects to change
  almost everything from a spreadsheet.
- **International by default.** Multi-currency storage with an auto-detected
  display currency (timezone/locale) and a manual override.
- **A runnable artifact.** Seed demo data, ship demo credentials, leave the
  server up, and state the URL.

## Verification

- `node --check <file>` on every module — works for ESM because `package.json`
  sets `"type": "module"`.
- Import the pure helper modules in Node and exercise formatting / detection
  directly (they must not touch the DOM at module scope).
- Run the fetch-based smoke script against the live server and assert on response
  shape, not just HTTP status.
- If a headless browser cannot launch, say so plainly and fall back to syntax
  checks plus API tests. Do **not** claim visual verification you did not do.

## References

- `references/node-sqlite-api.md` — `DatabaseSync` API, return shapes, PRAGMAs,
  migrations, and the placeholder-count rule in detail.
