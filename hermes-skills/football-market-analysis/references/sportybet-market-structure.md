# SportyBet Nigeria market structure

## JSON endpoints

Call with a normal desktop User-Agent and a `Referer` on the relevant board page.
All are read-only; never add selections, accept changes or submit a bet.

- `GET /api/ng/factsCenter/pcUpcomingEvents?sportId=sr:sport:<id>&marketId=<ids>&pageSize=100&pageNum=1&todayGames=true&timeline=3.2`
  lists fixtures. `pageSize=200` and most `timeline` variants return nothing;
  `pageSize=100&todayGames=true&timeline=3.2` works.
- `GET /api/ng/factsCenter/event?eventId=sr:match:<id>&productId=3` returns every
  market for one fixture.
- `GET /api/ng/promotion/v2/bonus/plans/valid` returns the Multiple Bet Bonus bands.
- `GET /api/ng/factsCenter/flexiblebet/v2/getOddsKey` returns the Flexi price table.

## Market ids

| Sport | id | Market |
|---|---|---|
| football | 18 | full-match Over/Under |
| football | 68 | 1st Half - Over/Under |
| football | 219 | match winner |
| basketball | 68 | 1st half - total |
| basketball | 225 | full-game total |
| basketball | 227/228 | home / away team total |
| basketball | 219 | winner |
| basketball | 223 | handicap |

Outcome `desc` strings carry the line ("Over 65.5", "Over 2.5"); parse the number
from the Over outcome's own desc, because keys include the line and a plain
startswith match on a fixed line will miss. `probability` is per outcome.

## Line semantics: integer lines are push lines

Total markets list integer lines beside half lines. Football first-half examples
for one fixture: Over 1 at 1.61 and Over 1.5 at 2.45; full-match Over 1 at 1.04 and
Over 1.5 at 1.21. Both members of each pair require the same number of goals, so
the prices should match and do not.

An integer line is a push line: a bet on Over 1 wins at two or more goals and is
refunded at exactly one. A half line (Over 1.5) wins at two or more with no push.
The two are different instruments.

Consequences:

- Never feed an integer line into a totals model as a straight over.
- Never compare an integer-line price with a half-line price as if they were the
  same event.
- A consistency or Poisson model built on integer first-half lines produces
  implausible output (it will report large edges on nearly every fixture). Discard
  it rather than staking on it.
- Basketball first-half lines are .5 lines with no push, so first-half basketball
  screens are unaffected.

### Corners are not settleable from the public API

A finished football event returns `markets: []` -- corner lines and their
result are stripped after the match. No endpoint carries actual corner totals:
probed and 404'd `eventStats`, `eventStatistic`, `matchStat`,
`matchStatistics`, `eventstats`, `statistics`, `matchTracker`, `eventTracker`,
`tracker`, `liveTracker`, `matchStats`, `eventGameStats`, `gameStats`,
`resultDetail`, `matchResult`, `footballEvent`, `pcEvent`, `eventDetail`,
`summary`, `matchDetail`. Coverage is also thin (2 of a day's football fixtures
exposed corner markets). Settling a corners screen needs the interactive
signed-in browser, not this API.

## Settlement fields

- `matchStatus` is `"Ended"` for a finished fixture, not `FT`. Other observed
  values: `"Not start"`, `"H1"`, `"H2"`. Accept the finished set explicitly.
- `period` is the number of completed periods.
- `gameScore` is a list of period scores in `"home:away"` form. Its length depends
  on the league: two entries means halves (the first entry is the whole first half),
  four entries means quarters (the first half is the sum of the first two). Never
  assume halves, and never sum all entries for a first-half total.

## First-half share screen

Benchmark the first-half line against the full-game line at **50%** (NBA halves split
50.2%/49.8% over 5,000+ games; the SportyBet board clusters at 49.5-51.4%, median ~50%).
Flag a leg only at 1.5 points of deviation or more, and expect the signal to live on the
size of the deviation, not on the side: in a forward test the overs taken 3+ points below
50% went 7/10, while unders taken within a point of 50% went 5/7 — the latter is noise,
not signal. Report the deduplicated ledger by side and by deviation bucket.

### Reading the book's own implied distribution

Every outcome carries a margin-free `probability` field. It is just de-vigged
odds (verified: mean difference -0.0005, sd 0.006 against de-vigged odds), so
it adds no information by itself. But the LINE LADDER lets you reconstruct the
book's implied distribution: with lines L-0.5, L+0.5, L+1.5,
`P(total = L+1) = p(L-0.5) - p(L+0.5)`. Normalise the interior pmf and take
the weighted mean. Basketball: market `id=68` (1H total), `id=225` (full-game
total). Football: `id=68` (1H O/U), `id=166` / `id=177` (corners). Sign
convention: `P(over L+0.5)` declines as `L` rises, so the first differences
are the pmf.

This is a diagnostic, not an edge source: it shows what the book believes. On
basketball first-half totals it revealed the book expects the first half to be
~47.8% of the full game against a real-world benchmark of ~50% -- i.e. its low
1H line IS its forecast. A screen premised on "the book's line deviates from a
naive benchmark", on a market where the book knowingly sits one side of that
benchmark, is measuring the book and not value. Check this before building any
line-ratio screen.

### Poisson inverse: reading a mean back out of a price

To turn over/under odds into an implied mean (or an implied first-half share):

- Margin-adjust first: `p_over = (1/over) / (1/over + 1/under)`.
- `P(Poisson(lam) > line) = 1 - sum_{j<=line} e^-lam lam^j / j!` is **increasing** in
  `lam`. Bisect accordingly: when `tail(mid) > target`, move `hi` down. Reversing this
  drives every solve to the bracket edge.
- The upper bracket must exceed the largest line on the board. A cap of 12 silently
  returns the cap for a 176.5-point basketball total, and every fixture then reports the
  same share — a uniform 100% or 0% column is the tell that the bracket is wrong.
- Compute the pmf in log space (`exp(-lam + j*log(lam) - lgamma(j+1))`); the direct
  `lam**j / factorial(j)` overflows for large `lam`.
- Then check the output distribution. A real board clusters within a point or two of the
  benchmark; a spread of 30-40% modelled edges means the model is broken, not soft.

## Screen sanity

Two failure signatures to check before staking on any screen:

1. **Degenerate ratios.** A line-ratio screen whose ratios collapse to a handful of
   values and flags nearly every fixture is measuring the book's standard line
   pairings, not value. Football pairs full 2.5 with 1H 1.0, full 3.0 with 1H 1.0,
   full 3.5 with 1H 1.5, so the ratio takes four values and flags most of the card.
   Check the flag rate; a screen that flags everything flags nothing.
2. **Too-good output.** A model reporting 30-40% edges across a whole card is
   broken, not a soft market. Look at the output distribution, find the modelling
   error, and discard the screen if it cannot be fixed.
