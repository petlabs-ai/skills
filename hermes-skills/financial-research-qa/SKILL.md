---
name: financial-research-qa
description: Use when verifying macro data or financial claims.
version: 0.1.0
author: Hermes Agent
license: MIT
metadata:
  hermes:
    tags: [Macroeconomics, Data Quality, Fact Checking]
    related_skills: [grounded-citations]
---

# Financial Research QA

## When to Use

Use for public-source macroeconomics, central-bank releases, market-history lessons, and checking purported financial edges. Keep the work educational; never issue an order, connect a brokerage account, or treat a research verdict as financial advice.

## Procedure

1. Write the claim, question, time of observation, units, expected mechanism, and what would disprove it before testing. Label any hypothesis generated after looking at the data as exploratory.
2. Retrieve numbers from the original issuer (e.g., BEA, BLS, Fed, ECB, BIS, IMF). Record series ID, units, transformation, period, release timestamp/time zone, vintage and source URL. Use Grounded Citations and attach evidence. Group republished accounts by source lineage; agreement between copies is not independent evidence. Report inaccessible sources and conflicting values explicitly.
3. For revisions use [ALFRED real-time periods](https://fred.stlouisfed.org/docs/api/fred/realtime_period.html) or archived original releases. Keep observation period and public availability distinct. When only vintage date is known, exclude same-day observations for intraday tests; use the documented release timestamp or mark unavailable. Reject missing, future, duplicate, or wrong-vintage rows. Never silently fill from present-day FRED. A current-data connector is not a vintage archive.
4. Prevent overfitting: freeze the question, comparison, windows and metric before evaluation; reserve a chronological holdout, list attempts, and reclassify used holdouts as development data. Re-run selected historical calculations with future rows physically removed. Do not treat a historical fit, one favorable period, or a synthetic demonstration as predictive evidence.
5. Challenge each important explanation with a plausible rival, shared cause, confounder or placebo/comparison. For gold examples, consider USD moves, real yields, time-zone alignment and concurrent announcements. Distinguish description, association, prediction and causation. Seek inconvenient observations explicitly; a missing counterexample is not proof.
6. Report sample size, sensitivity to time windows and assumptions, uncertainty (interval when justified), missing data and strongest rival explanation. For claimed profits, distinguish historical simulation, demo and account statements; look for dated independent records, fees, slippage, exposure, drawdown, leverage and selection bias. Mark claims supported, mixed or not established.
7. In recurring reviews bring one checked example and one transferable method with a source, a counterexample, and a limitation; don't ask the user to hunt for sources. Inspect public GitHub documentation first and adapt only the useful method, not a whole bot. Judge independent work by evidence rather than agreement between agents.

## GDP revision benchmarks

- Compare revisions for the same release stages, units, and historical window. Use BEA’s dated *Comparisons of Revisions to Real GDP* PDF for published benchmarks and record the sample printed in that PDF; a live summary can use a different window. Compare the magnitude to the mean absolute revision, not to the signed mean. A mean alone cannot establish a percentile or how often revisions exceeded a threshold. An unchanged rounded headline can still hide offsetting component revisions; check the dated technical notes.

## Market-history QA lessons

- Check OHLC finiteness and consistency, timestamp order, grid alignment, candle completion, input age and source instrument separately. A stale off-grid terminal quote does not become a valid completed candle merely because time passes. Use `research/market_data_quality.py` for offline input checks; it must not modify caches or import order execution.
- Report absent grid slots as unclassified gaps until session and holiday calendars are checked. Do not invent/interpolate prices or treat every interval without a bar as a feed failure. File hashes identify bytes, not source authenticity; proxy filenames are not provenance.
- Audit the audit: comparing a latest-value helper on two different input tails may correctly yield different values. Establish same-index/same-information comparisons and inspect real callers before declaring look-ahead bias. A sampled pass establishes neither exhaustive causality nor profit.

Reference implementation: `research/macro_vintages.py` in the local `lotdesk` workspace. Run `python -m research.macro_vintages` from that workspace to reproduce the original-vs-revised GDP example; it reads archived educational inputs only. See `research/macro-research.md` for evidence and the public repository review.
