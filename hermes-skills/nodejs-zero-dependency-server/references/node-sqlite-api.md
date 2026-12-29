# node:sqlite — API notes and pitfalls

Built into Node >= 22.5. No `npm install`, no native build.

```js
import { DatabaseSync } from 'node:sqlite';
const db = new DatabaseSync(path);
db.exec('PRAGMA journal_mode=WAL;');
db.exec('PRAGMA foreign_keys=ON;');
db.exec('PRAGMA busy_timeout=5000;');
```

## Statements

```js
const stmt = db.prepare('SELECT * FROM users WHERE id = ?');
stmt.get(id);          // one row as an object, or undefined
stmt.all(id);          // array of row objects
stmt.run(id);          // { changes, lastInsertRowid }
```

- Parameters are **positional** with `?`. Named parameters exist but positional is
  the least surprising.
- `run()` returns `lastInsertRowid`, which may be a bigint — wrap with `Number()`.
- `get()` on no match returns `undefined`, not `null`. Code defensively.
- Rows are plain objects keyed by column alias (`AS s` -> `.s`).

## The placeholder-count rule (biggest footgun)

Binding more arguments than there are `?` placeholders throws:

```
SQLITE_ERROR: column index out of range   (errcode 25)
```

Example of the trap — a forgotten `WHERE`:

```js
// WRONG: query has no placeholder, but one arg is passed
db.prepare("SELECT * FROM investments WHERE status='active'").all(userId);
// RIGHT
db.prepare('SELECT * FROM investments WHERE user_id=? AND status=?').all(userId, 'active');
```

Rule: the number of bound arguments must equal the number of `?`. If there are
no placeholders, call `.all()` / `.get()` with no arguments. When a query is
assembled dynamically, build the `?` list and the argument list from the same
array so they cannot drift.

## Schema and migrations

Create with `IF NOT EXISTS`. For columns added later, inspect and alter:

```js
const cols = db.prepare('PRAGMA table_info(users)').all().map(c => c.name);
if (!cols.includes('growth_apr')) db.exec('ALTER TABLE users ADD COLUMN growth_apr REAL');
```

Call the migration at the end of `createSchema()` so it runs on every open.

## Idempotent seeding

Guard on a marker row, not on a row count (a count of 1 could be an admin you
just created):

```js
seedCurrencies(db);
ensureAdmin(db);
if (findByEmail(db, 'demo@meridian.com')) return { seeded: false };
```

## Transactions

`node:sqlite` has no helper API for transactions — use `db.exec('BEGIN')` /
`COMMIT` / `ROLLBACK`. Keep them short; WAL + `busy_timeout` handles concurrency
for a single-process server.

## Availability check

```bash
node -e "require('node:sqlite')"
```

On Node < 22.5 this throws. Node 22.5–23 may require `--experimental-sqlite`.
