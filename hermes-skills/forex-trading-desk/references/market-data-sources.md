# Market Data Sources

## Primary: Yahoo Finance chart API (no key required)

```
GET https://query2.finance.yahoo.com/v8/finance/chart/{symbol}?range={range}&interval={interval}
Headers: User-Agent: Mozilla/5.0 ...   (a browser UA is required; default urllib UA is rejected)
```

Response shape: `chart.result[0].timestamp[]` parallel to
`indicators.quote[0].{open,high,low,close,volume}[]`. Entries containing `null`
must be dropped, not zero-filled.

## Verified range limits

| interval | largest useful `range` | notes |
|---|---|---|
| 5m, 15m | `60d` | `3mo`/`6mo`/`2y` return **HTTP 422**; explicit `period1`/`period2` epoch windows also 422 for intraday |
| 1h | `2y` | ~12.5k bars |
| 1d | `5y` and beyond | ~1.3k bars per 5 years |

Intraday history is capped far below daily history. Never assume a range works —
probe it, and never build a validation set without confirming the bar count.

## Symbol mapping

- Majors and crosses: append `=X` (e.g. `EURUSD=X`, `GBPJPY=X`).
- **Gold:** `XAUUSD=X` returns **404 for intraday**. Use `GC=F` (front-month gold
  futures, quoted in USD) as the tradable gold proxy and store it under a
  canonical `XAUUSD` name so the rest of the code is symbol-agnostic.
- Always confirm a candidate symbol returns bars before wiring it into a pair list;
  symbols differ between providers and some brokers' feeds are not on Yahoo at all.

## Caching

- Cache filename **must** include `interval` **and** `range`, e.g.
  `{pair}_{interval}_{range}.json`. Keying only on pair/timeframe silently serves a
  short history whenever a longer one is requested.
- Write atomically (`tmp` then `os.replace`) so a killed fetch never truncates a
  cache file.
- Serve from cache only while younger than a freshness budget; live ticks want a
  short budget, backtests want a very long one.

## Fetch hygiene

- Retry with increasing backoff; the endpoint intermittently returns empty 200
  payloads, which is different from an exception and must be retried too.
- Keep requests modest and reuse cached bars inside a backtest instead of
  re-fetching per parameter config.
