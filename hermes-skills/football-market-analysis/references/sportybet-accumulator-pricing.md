# SportyBet accumulator pricing

## Multiple Bet Bonus bands

Read live from `GET /api/ng/promotion/v2/bonus/plans/valid` (field `bonusRatios`,
`min`/`max` in units of 10000). Bands as shipped:

| Selections | Band |
|---:|---:|
| 2 | 0-3% |
| 3 | 0-5% |
| 4 | 0-8% |
| 5 | 5-12% |
| 6 | 7-16% |
| 7 | 7-20% |
| 8 | 10-25% |
| 9 | 10-30% |
| 10 | 10-33% |
| 11 | 15-35% |
| 12 | 15-37% |
| 13 | 15-40% |
| 14 | 15-42% |
| 15 | 15-45% |
| 16 | 25-50% |
| 17 | 25-55% |
| 18 | 30-60% |
| 19 | 30-65% |
| 20 | 30-70% |
| 21-22 | 35-75/80% |
| 23 | 40-85% |
| 24 | 40-90% |
| 25 | 40-95% |
| 26 | 40-100% |
| 27-28 | 45-110/120% |
| 29 | 50-130% |
| 30 | 50-160% |
| 31 | 50-180% |
| 32 | 50-190% |
| 33-40 | 60-200% up to 70-270% |
| 41-50 | 70-280% up to 100-300% |

Terms: each leg must be priced 1.20 or higher, a cap applies to the maximum bonus,
and some markets are excluded. A ticket lands inside its band depending on the leagues
and markets in the slip, so a diverse slip reaches the top of the band. Return =
stake x combined odds x (1 + bonus). Read the bonus off a settled ticket rather than
assuming a tier, because a cashed-out ticket can show a reduced figure.

## Flexi

Client pricing uses `GET /api/ng/factsCenter/flexiblebet/v2/getOddsKey`:
`oddsKeys` = {3:0.95, 4:0.90, 5:0.90, 6:0.85, 7:0.85, 8:0.80 ... 50:0.15},
`oddsKey` 0.65, `flexibleMinOdds` 1.01, `flexiAverageWeightedRtpMultiplier` 1.0,
`flexiAverageWeightedMinEffectiveRtp` 0.8. The client computes
`totalOdds = oddsKeys[S] / P(at least S-1 of S correct)` from each leg's implied
probability. N selections, win if at least K are correct; pre-match and live;
cashout-able; voided selections can move the threshold.

## Cashout versus holding

Cashout (full; partial on singles up to 10x and single-combination multiples up to
5x; auto-threshold) settles the bet immediately, so a cashed-out ticket never wins
and never pays the bonus. With a band in play, holding wins almost every branch
because the band is worth more than the book's cashout cut. Worked example, six
legs at 1.65 (combined 20.18, 16% band -> 23.41 effective), five legs already won,
one left:

| p(last leg) | Hold EV | Fair cashout | Cashout at 90% | Better |
|---:|---:|---:|---:|---|
| 0.500 | 1,170 | 1,009 | 908 | hold |
| 0.550 | 1,287 | 1,110 | 999 | hold |
| 0.606 | 1,419 | 1,223 | 1,101 | hold |

Use cashout to cut a losing position or free stake, not to lock profit on a bonus
ticket.

## Stacking short legs: edge versus variance

Legs at 1.55 (implied p 0.645), using the maximum band. The band grows with the leg
count fast enough to cancel the compounding margin, so the per-leg edge needed to
break even stays near 1-3% below the book's implied probability at any leg count:

| Legs | min band | mid band | max band |
|---:|---:|---:|---:|
| 3 | 0.0% | -0.8% | -1.6% |
| 5 | -1.0% | -1.6% | -2.2% |
| 6 | -1.1% | -1.8% | -2.4% |
| 8 | -1.2% | -2.0% | -2.8% |
| 10 | -0.9% | -1.9% | -2.8% |
| 15 | -0.9% | -1.7% | -2.4% |
| 20 | -1.3% | -2.0% | -2.6% |
| 30 | -1.3% | -2.4% | -3.1% |

Hit rate is what collapses. At a true leg probability of 0.63:

| Legs | Effective odds | Hit rate | EV |
|---:|---:|---:|---:|
| 3 | 3.9 | 25.0% | -2.2% |
| 6 | 16.1 | 6.3% | +0.6% |
| 8 | 41.6 | 2.5% | +3.3% |
| 10 | 106.5 | 1.0% | +4.9% |
| 20 | 10,891 | 0.010% | +5.7% |
| 30 | 1,333,289 | 0.00004% | +27.4% |

A 30-leg ticket is a lottery with the same break-even edge as a six-leg one. Flexi
restores a usable hit rate (5-30%) but its price needs a larger edge, about 4-7% per
leg versus implied.

## Expected value is not a usable outcome: size by the median

Simulate before recommending a structure. At a true leg probability of 0.567 and an
average price of 1.85, over 50 tickets at a flat 5% stake:

| Legs | Effective odds | Hit rate | EV/ticket | Mean bankroll | Median bankroll | 5th pct |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1.85 | 56.7% | +4.9% | 1.13x | 1.04x | 0.65x |
| 2 | 3.5 | 32.2% | +13.3% | 1.40x | 1.17x | 0.50x |
| 3 | 6.6 | 18.2% | +21.2% | 1.70x | 1.15x | 0.34x |
| 4 | 12.7 | 10.3% | +30.8% | 2.10x | 0.99x | 0.21x |
| 5 | 24.3 | 5.9% | +42.2% | 2.71x | 0.91x | 0.08x |
| 6 | 46.5 | 3.3% | +54.5% | 4.16x | 0.27x | 0.08x |

The mean rises with leg count while the median collapses: the six-leg ticket has the
best advertised EV and loses most of the bankroll in more than half of runs, because a
rare jackpot carries the mean. A twelve-leg 1X2 slip at roughly 45% per leg hits about
0.007% of the time — one win in fourteen thousand tickets — and the bonus band cannot
repair it. Recommend two or three legs at 1.45 or better, a flat 2-5% stake, no auto
cashout, and say plainly that a large short-odds stack buys variance rather than edge.
