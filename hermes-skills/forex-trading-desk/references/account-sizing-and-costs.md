# Account Sizing and Costs

## Contract and pip conventions

| pair type | contract size (units per 1.00 lot) | pip size |
|---|---|---|
| forex majors/crosses | 100,000 | 0.0001 (JPY quotes: 0.01) |
| gold (XAUUSD) | 100 oz | 0.10 |

A `0.01` lot is therefore 1,000 units of a currency pair, or **1 oz of gold**.

## Converting P&L to account currency

`pnl_ccy = lots * contract_size * (exit - entry)` (sign-flip for shorts), then
convert the quote currency to account currency:

- `XXXUSD` → factor 1
- `USDJPY` → `1 / USDJPY`
- `EURGBP` → multiply by `GBPUSD`

Keep a small live rate map (from the same data feed) rather than hard-coding.

## Risk-based sizing

```
risk_usd  = equity * risk_pct
units     = risk_usd / (stop_distance * quote_to_usd_factor)
lots      = round(units / contract_size, 2)
```

Then **apply the broker minimum lot** (typically 0.01):

- If `lots < 0.01`, floor to `0.01` and recompute the **actual** risk actually taken.
- Reject the trade if actual risk exceeds a per-trade cap (e.g. 25%) or if margin
  used would exceed a sane fraction of equity.
- Check margin as `units * price / leverage`; leverage changes margin, never the
  monetary risk of a given lot size.

## Spread and round-trip cost

Typical demo spreads (price terms): EURUSD 0.00008, GBPUSD 0.00010,
USDJPY 0.009, XAUUSD 0.35–0.40. Charge the spread once per round trip at entry.

`cost = spread_price * units * quote_to_usd_factor`.

On a small account this dominates: a single micro-lot round trip on EURUSD is
roughly 0.4% of a $20 balance. High-frequency scalping at tiny account sizes is a
cost trap regardless of signal quality.

## Small-account viability test

Before agreeing to trade any instrument, compute:

```
smallest_position_risk_pct =
    (min_lot * contract_size * typical_ATR_move * quote_to_usd) / equity
```

- EURUSD, $20, M15 ATR ≈ 4 pips → ≈ 2% (workable).
- XAUUSD, $20, M15 ATR ≈ 76 pips → ≈ 38% (**not tradable**; even a $100 account is
  ~15%). Gold needs a larger demo or a broker offering sub-0.01 oz lots.

If the smallest possible position risks more than roughly 5–10% of equity, the
market does not fit the account — say so with this arithmetic rather than quietly
accepting the trade.
