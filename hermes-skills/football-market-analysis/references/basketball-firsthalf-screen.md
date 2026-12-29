# Basketball first-half totals — DISPROVED, and why it could never have worked

Last updated: 2026-12-01. Ledger: `profiles/sporty/research/sportybet/`.

## Verdict: no edge. Do not stake this instrument.

| Population | n | Won | Hit rate | Break-even | 95% CI | Edge |
|---|---:|---:|---:|---:|---|---:|
| RULE v2 (forward, deduped) | 11 | 6 | **54.5%** | 54.3% | 28–79% | +0.3 pts |
| All scanned legs | 62 | 32 | **51.6%** | 54.0% | 39–64% | −2.4 pts |

**In-sample backtest said 11/11 = 100%. Honest forward said 6/11 = 54.5%.**
The Wilson lower bound on the backtest was 74.1% — the truth landed below even
that. A 33-slice feature sweep (ratio, line, full line, both prices, overround,
price spread — median splits, terciles, and a ratio×price grid) produced **zero
slices surviving Bonferroni** (threshold p < 0.0015).

## The actual mechanism

SportyBet publishes a margin-free `probability` on every outcome. Comparing it
to de-vigged odds shows the field is *just odds de-vigged* (mean difference
−0.0005, sd 0.006) — no extra information. But the **line ladder lets you
reconstruct the book's own implied distribution**, and that settles it:

| Fixture | Book's implied 1H mean | Book's implied full mean | Book ratio |
|---|---:|---:|---:|
| VMI v UNC Greensboro | 70.7 | 149.2 | 0.4737 |
| St. Johns v Columbia | 74.9 | 156.2 | 0.4793 |
| Temple v Villanova | 70.0 | 147.1 | 0.4763 |
| Union Florida v Regatas | 63.1 | 124.2 | 0.5084 |

The book expects the first half to be **~47.8% of the full game** on NCAA
fixtures, against a real-world benchmark of ~50% (NBA halves split 50.2/49.8
over 5,000+ games).

**So the book's first-half line is not mispriced — it is its own forecast, and
it deliberately sits below half.** The "deviation from 50%" the screen treated
as an edge is *the book telling you what it thinks*. The over side was priced
to lose from the moment it was offered.

This is the same failure mode as the discarded football first-half screen
(FINDINGS.md, "Football screen — tested and discarded"). Suspect it whenever a
screen's whole premise is "the book's line deviates from a naive benchmark" on
a market where the book is known to sit on one side of that benchmark.

## Reconstructing the book's implied distribution

Each Over outcome carries `probability`. With lines L−0.5, L+0.5, L+1.5 … :
- `P(total = L+1) = p(L−0.5) − p(L+0.5)`
- Normalise the interior pmf and take the weighted mean.

Read the ladder from the event markets: basketball `id=68` (1H total),
`id=225` (full-game total); football `id=68` (1H O/U), `id=177`, `id=166`
(corners). Sign convention: `P(over L+0.5)` declines as `L` rises; the
first differences are the pmf.

## Rules that follow

1. **A screen is only real if it wins on legs chosen before the results were
   known.** Filter-fitted numbers are not evidence.
2. **Require n ≥ 40 forward legs** before believing any hit rate, and apply
   Bonferroni for the number of slices you tried.
3. **Never mine settled data for a better slice.** The "price 1.85–1.90"
   slice looked like 60% and the "≥1.90 → under" slice looked like 71%; both
   are noise (p = 0.28 and worse). Mining is precisely how the 100% was
   manufactured.
4. **When the forward CI contains break-even, stop.** Say so plainly and
   disable the screen.
5. **Judge the instrument, not just the rule.** If no pre-match feature
   separates winners from losers, the market is efficient and no rule over
   those features can help.

## Corners: blocked, do not pursue

`sb_corners.py` and `sb_corners_grade.py` exist and now persist `eventId`, but
corner settlement is not obtainable from the public API:

- A finished football event returns `markets: []` — corner lines and results
  are stripped after the match.
- No endpoint carries actual corner totals. Probed and 404: `eventStats`,
  `eventStatistic`, `matchStat`, `matchStatistics`, `eventstats`, `statistics`,
  `matchTracker`, `eventTracker`, `tracker`, `liveTracker`, `matchStats`,
  `eventGameStats`, `gameStats`, `resultDetail`, `matchResult`,
  `footballEvent`, `pcEvent`, `eventDetail`, `summary`, `matchDetail`.
- Coverage is thin: only 2 of today's football fixtures exposed corner
  markets.

Settling corners needs the interactive signed-in browser. Not worth it here.

## Operational lessons (cost me three days)

- **Persist `eventId` at log time.** The board only lists TODAY's fixtures, so
  a leg logged without an id becomes permanently unsettleable once the slate
  rolls over. 71 legs were lost this way.
- **Verify the cron ticker is actually running** — check the heartbeat age.
  With no gateway the grader fired twice in three days, both manual.
- **Cron resolves scripts from the profile's `scripts/` directory**, so ledger
  paths must use an explicit absolute `DATA_DIR`.
- **A URL containing `%3A` cannot be built with `%`-formatting** (`%3` parses as
  a format spec). Use string concatenation.
- **The book can move a 1H line between scans**, so one event can appear on
  two lines. Keep one line per event and dedupe by event when grading.
- **Keep both script copies byte-identical** and diff them; a stale copy keeps
  proposing tickets the research already discredited.

## Files

- `sb_alert.py` — scans + logs every leg forward; **ticket output disabled**
  (`TICKETS_ENABLED = False`).
- `sb_grade.py` — settles the forward ledger, reports the out-of-sample hit rate.
- `sb_corners.py` / `sb_corners_grade.py` — corners pipeline (blocked on settlement).
- `fwd_test.jsonl` / `fwd_settled.jsonl` — the unbiased forward ledger.
- `calib.json` — the earlier in-sample ledger; historical record only.
- `FINDINGS.md` — full write-up including the 2026-12-01 disproof.