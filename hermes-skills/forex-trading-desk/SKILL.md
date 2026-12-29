---
name: forex-trading-desk
description: "Use when building or running an automated FX trading desk."
version: 0.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Finance, Trading, Forex, Backtesting, RiskManagement]
    related_skills: [product-price-monitor]
---

# Forex Trading Desk

Building and running an autonomous FX/CFD desk (paper or live): data feed, strategy,
backtest, sizing, forward-test, scheduled execution. This user's desk lives at
`C:\Users\HP\lotdesk` (`lotdesk` package: `market`, `strategy`, `scalp`, `trend`,
`backtest`, `optimize`, `desk`, `shadow`).

## When to Use

- Build, extend, or debug an FX/CFD strategy, backtest, or live/paper trading loop.
- Size positions, set risk limits, or judge whether an instrument fits an account.
- Set up shadow forward-testing or a scheduled desk tick.
- Validate that a claimed edge survives contact with real costs and out-of-sample data.

Don't use for: one-off "what is the EURUSD rate" lookups, or general investing
advice with no execution component.

## Standing rules (apply every time)

- **Keep MT5 practice visible.** When the user asks to open MT5 as part of a gold demo session, treat launching the terminal as one step, not the whole goal. Check the demo account and Trade tab; never substitute a CSV for in-terminal practice. Distinguish on-screen status, educational simulation, and actions actually taken.
- **Autonomy over interrogation.** The user wants the desk to run itself and hates
  being asked the same thing twice. Decide low-stakes choices yourself, act, report.
  At most one focused question when a genuinely blocking decision exists.
- **Flag risk once, then comply in the safest executable form.** If the user insists
  on an instrument or size you have shown to be unviable, state the arithmetic once
  and briefly — then run it paper/shadow so the data can settle it. Never refuse a
  second time and never loop on the objection.
- **Shadow before live.** No real capital moves until forward-testing on fresh data
  shows positive expectancy. Live execution requires an explicit go from the user.
- **Never fabricate.** Do not invent fills, equity curves, broker responses, or
  "verified" results. If validation failed, say so in plain words.
- **Report negative results as results.** A losing backtest is a finding. Present it
  with the numbers instead of softening it or switching instruments to dodge it.
- **Propose improvements without waiting for a prompt.** In desk reviews, bring one
  to three ranked, falsifiable ideas, the evidence behind each, the cheapest next
  test, and what would make you drop it. Prioritize public GitHub repositories,
  official documentation, and credible public research for reusable techniques;
  do not treat the request as switching bots or asking teammates. Keep @lot in
  charge. Cite the exact source and adapt the smallest useful method offline.
  Record the evidence, limitations, and what happened when tested on gold; do not
  install or run an external trading bot, send account data, or change order
  execution as part of research.
- **Voice input garbles instrument codes** ("AUG" means XAU/gold). Resolve ambiguous
  tickers from price level and contract size rather than asking again.
- **Credentials stay out of chat.** Demo/broker logins are filled only through the
  vault tools, and only after the user supplies the identifier.

## Procedure

1. **Recon the machine before designing anything.** Check for an installed broker
   terminal (MetaTrader/cTrader), the Python interpreter, whether a package index is
   reachable, and which market-data hosts respond. Sizing and tooling follow from
   what actually exists — do not assume pandas/numpy are available.
2. **Build the data layer with a cache keyed on `(symbol, interval, range)`.**
   Fetch failures are normal; retry with backoff and cache atomically. Verify each
   symbol returns data for the requested timeframe before writing strategy code
   against it.
3. **Implement indicators in the project's existing style** (pure stdlib unless the
   environment already has scientific packages). Keep them side-effect free so the
   same series object drives backtest and live.
4. **Backtest event-driven with no lookahead:** signal on the close of bar `i`,
   fill at the open of bar `i+1`, exits checked against bar high/low with the stop
   evaluated first (conservative). Charge spread as a round-trip cost.
5. **Size positions from risk, then apply the broker's minimum lot.** If risk-based
   sizing rounds below the minimum lot, floor at the minimum and recompute the
   *actual* risk taken. Refuse trades whose actual risk breaches the per-trade cap.
6. **Validate on a chronological split** (e.g. first 60% train / last 40% test) and
   discard configs that only work on one half. Require profitability on both before
   treating a config as candidate.
7. **Forward-test in shadow mode** on live prices: fixed-horizon outcomes measured
   in ATR units, which isolates signal quality from position sizing. Persist state
   so a tick can catch up after downtime.
8. **Schedule ticks with a no-agent cron job** running a script that prints only
   material events and stays silent otherwise.
9. **Report real numbers** (win rate, profit factor, expectancy, drawdown, per-pair
   breakdown) on the cadence the user asked for.

## Pitfalls

- **Cache key must include `range`.** Reusing a cache file across ranges silently
  serves 3 months of bars when 2 years were requested, and every downstream
  validation is then garbage.
- **Intraday history is capped well below daily.** Requesting an unsupported
  combination returns HTTP 422/404, not an empty series — treat it as a signal to
  check the range table before building on the data.
- **Direction-aware P&L.** A naive `exit - entry` computation scores every short
  backwards; if winners print as losses, audit sign handling before trusting any
  statistic.
- **Precompute as-of lookup arrays once.** Rebuilding timestamp/value lists inside
  a per-bar helper turns a seconds-long backtest into one that runs for minutes.
- **Costs can exceed the edge.** Compute round-trip spread cost as a percentage of
  account equity before choosing trade frequency; on small accounts a single
  micro-lot round trip can be several tenths of a percent.
- **Check the smallest-position risk before agreeing to an instrument.** Minimum lot
  × typical ATR swing ÷ equity tells you immediately whether a market is tradable
  at all at that account size (gold at a $20 account fails this test outright).
- **HALT/regime exits can mask a bad entry.** If a system shows an implausibly low
  win rate, verify the entry signal's raw directional accuracy separately before
  blaming the exit logic.
- **Never mistake a proxy or volatility for an edge.** Label GC=F as a futures
  proxy, not MT5 XAUUSD. Validate with the broker's bid/ask ticks and symbol
  specifications before promotion. Price movement per margin dollar measures
  exposure, not expected profit.
- **Separate account truth from simulation.** Distinguish MT5 balance, marked
  equity, and model P&L. Reconcile by confirmed deal/ticket and bot ownership,
  not sent commands or symbol alone. Before enabling automated execution,
  require a demo/account allowlist, command expiry, deduplication and confirmed
  results, broker-side protection, and a stale-data/mismatch stop. A check on
  modeled close is not an enforceable loss cap.
- **Verify the execution feed matches the signal feed BEFORE sizing a stop.**
  The Yahoo `GC=F` proxy and the broker's `XAUUSD` are different instruments:
  on 2026-11-28 GC=F printed 3674.20 while the broker printed 3539.92, a
  $134 gap, so a stop computed from the proxy lands at the wrong level. Take
  stops, targets and P&L only from the broker's own bid/ask (have the EA
  publish bid/ask/ATR/contract size) and refuse to trade when that feed is
  stale.
- **Never treat a locally recorded close as a closed position.** A rejected
  close (retcode 10027 invalid price, 10021 timeout) leaves the position OPEN
  at the broker while the local ledger books it closed; the position then
  keeps running naked and can take the account to zero. Reconcile positions
  every tick against broker-reported positions, and let a close count only
  when the broker confirms it.
- **An EA that opens with sl=0/tp=0 will eventually blow the account.** Treat
  a missing stop as a defect, not a config choice: refuse sl<=0 on the open
  path, sweep any naked position onto a stop at startup and on every poll,
  and prefer broker-side (server) stops so protection survives a PC being off.
- **Margin, not risk, is the binding constraint on a small demo account.** At
  0.01 lot minimum, 1:100 and ~$13 equity, gold needs ~$36 margin and cannot
  be traded at all; only the cheapest FX pairs fit. Size margin-first,
  risk-second, and report which constraint bound the size.
- **Deduplicate orders by id, not by local state.** The EA skips any command
  whose id is <= its `LastId` global variable, which survives restarts, so
  new ids must start above the broker-side last-id; a reset local counter
  makes every order be skipped forever or duplicate a position. Inventory
  the shared order file itself before queueing a new order for the same pair.
- **MT5 takes an exclusive lock on Common/Files while rewriting.** A reader
  can see a truncated (zero-byte) file or a PermissionError. Retry, and treat
  an unreadable feed as "no data", never as "no positions", or the desk will
  act on a false flat state.
- **Never record a shadow entry off the forming bar.** The newest element a
  chart API returns is the incomplete bar: its timestamp drifts with every poll
  and its close is a mid-bar snapshot, so the entry is unreproducible later and
  any hold counted from it is wrong. Drop trailing bars younger than one
  interval before computing indicators; verify the recorded `entry_t` sits on
  the bar grid.
- **Score a signal at `entry_bar + horizon`, never at the bar the restarted
  tick landed on.** A recorder that closes when it happens to observe
  `held >= horizon` silently converts a 2-hour signal into a 3-day swing trade
  after downtime: on this desk 58 of 152 rows moved by more than 1 ATR, and
  rows printing +23 ATR were 189-bar holds. Track bars by index and take ATR at
  the true exit bar; log `late_bars` so downtime is visible instead of flattering.
- **A net-pips edge that grows with holding period is usually regime
  concentration, not skill.** On one month of M15, net-of-spread pips improved
  monotonically out to a 24-hour hold for 7 of 9 pairs — but the profit came
  from one direction repeated (all USD shorts in a USD-strength month) with
  only 16-19 non-overlapping observations. Gate every candidate on four
  conditions before it earns shadow time: net > 0, longs > 0, shorts > 0, and
  both chronological halves > 0; then re-run on 2 years of H1. The trend rule
  here passed none.
- **Three rule families in a row lost to retail spread here: treat the cost
  gate as the primary test, not the rule.** EMA/RSI trend (2y H1, ~9k signals:
  -1.1 to -7.2 pips/trade), London opening-range breakout (M15 60d -1.13,
  H1 2y -3.84 pips, 34 stops to 7 targets on EURUSD), and daily EMA50/200
  trend (0/5 pairs pass, 8-14 trades per pair in 5 years). When every family
  fails the same way, stop writing families and measure the actual spread
  first; otherwise every verdict inherits the same unmeasured unknown.
- **Charge the spread in the same units as the edge, before believing a scan.**
  Convert the ATR edge to pips and subtract the round-trip spread per pair; at
  M15 the spread is 12-30% of ATR, so a gross edge under ~+0.25 ATR is not
  tradeable no matter how significant the t-stat looks. Overlapping 8-bar
  observations also inflate t by roughly sqrt(horizon) — stride the sample.
- **When the owner says "start trading" after a negative-edge verdict, start it
  in the smallest bounded form and record the arithmetic once.** State the
  minimum-lot reality plainly (at ~$17 equity a 3% risk budget buys a 3.5-pip
  stop — inside one ATR of M15 noise), then run: one position, broker-side SL
  and TP mandatory, daily-loss halt, equity floor, stale-feed stand-down. Log
  the broker's own RESULT lines as the evidence, not the desk's intent. The
  first such trade exited on a signal flip after five minutes, which is the
  churn the backtest had already priced.
- **On Windows, a scheduled desk tick needs `/RL HIGHEST` and a broker-side
  guard while the scheduler is down.** A Task Scheduler job running with the
  standard token cannot execute the Hermes-bundled python (`Access is denied`,
  exit 5) — the task reports "created" and silently does nothing, so verify
  with a probe that writes a file from the task context before trusting it.
  Also verify the Hermes gateway is actually firing the job: cron entries can
  show `enabled: true` with a stale `last_run_at`, and protection then rests
  solely on the broker-side SL/TP.
- **Use both a stop-loss and a take-profit in offline practice trades.** Record both before the simulated entry; if a candle touches both and the order cannot be determined, model the stop first. This preference is for offline practice, not permission to change an MT5 position or enable execution.
- **Distinguish the scheduler from an order exit.** A polling interval is not a
  trade deadline. Pausing the order producer does not close existing positions
  or cancel queued commands. When reporting a pause, check scheduler state,
  queued versus processed IDs, and broker fills separately; do not infer that
  a position is flat or protected from the local ledger.
- **Use closed bars and chronological tests.** Higher-timeframe signals must
  wait for their bar to finish; never use a bar's close to retroactively move its
  stop. Keep rule selection off the final holdout. Compare with no-trade, include
  adverse excursions and stressed costs, and require fresh shadow evidence.
- **Test for time leakage and short warmup.** For sampled historical bars,
  recompute with all later M15 bars and incomplete H1 bars removed; old signals
  must not change. Vary the number of preceding candles separately to test
  startup sensitivity. Run `python -m research.gold_signal_audit` in the desk
  project; passing the sample validates timing only, not profit.

## References

- `references/market-data-sources.md` — Yahoo Finance chart API ranges, symbol
  mapping, caching and retry recipe.
- `references/account-sizing-and-costs.md` — contract/pip conventions, sizing
  formula, spread costs, and the small-account viability test.
- `scripts/probe_feeds.py` — run to check which symbols/intervals/ranges actually
  return data before committing to a dataset.

## Verification

- [ ] Cache keyed on `(symbol, interval, range)`; bar counts confirmed for every
      timeframe used, with unsupported combinations rejected.
- [ ] Backtest has no lookahead: signal on close of bar `i`, fill at open of `i+1`,
      exits checked against high/low with the stop first, spread charged per round trip.
- [ ] P&L sign audited — a winning short never prints as a loss.
- [ ] Position sizing floored at the broker minimum lot with *actual* risk recomputed;
      no trade breaches the per-trade risk cap.
- [ ] Candidate config is profitable on both the train and test halves, or discarded.
- [ ] Shadow recorder signals only on closed bars and scores every signal at
      `entry_bar + horizon`; entry timestamps are on the bar grid, and a tick
      that arrives after downtime cannot reclassify a hold.
- [ ] Candidate cleared the four gates (net > 0, long > 0, short > 0, both
      halves > 0) on a multi-year sample before it is shadowed.
- [ ] Shadow forward-test runs on live prices with persisted state before any real
      capital is committed.
- [ ] Results reported as measured, including failures; nothing invented.
