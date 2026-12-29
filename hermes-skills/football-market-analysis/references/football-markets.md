# Football market settlement and sources

## SportyBet Nigeria public pages

- [Desktop football board](https://www.sportybet.com/ng/sport/football): inspect the column headings before copying odds from 3 Way & O/U; match totals appear after the 1X2 columns. Look under Other Markets for Odd/Even and open the fixture's +markets menu for more selections.
- [Mobile football board](https://www.sportybet.com/ng/m/sport/football): inspect Home O/U, Away O/U, 1st Half O/U, Corners O/U and GG/NG tabs. Seeing a tab in an extract establishes navigation, not a quote for an upcoming match.
- [Official football rules](https://www.sportybet.com/ng/m/help/how-to-play/sports/football): use to resolve market names and settlement. Regular time normally includes stoppage time but not extra time or shootouts. Confirm any market-specific exception.

## Inspect expanded SportyBet markets in desktop preview

1. If the user logs in manually, open the venue in `desktop_preview` and let them complete login there. On resume, read the existing preview first. If it reports loading, give it one follow-up read; if it still does not render or the bridge times out, reopen the canonical board in the preview, then read the market rows below the account header. Verify the date header and a complete fixture row before recording prices: an open acknowledgement, a footer-only render, or an indexed page with an old date does not establish a current quote.
2. From the board, use the fixture’s `+N` control (not a green odds cell). Prefer a `drive_preview` ref. If the control has no ref, use a fresh scoped desktop capture to identify the visible control; click only if its target is unambiguous. Verify navigation by reading the new URL, exact fixture and kickoff before recording odds.
3. On the expanded page, use `desktop_preview(action='read')` with offsets to inspect All or the relevant tabs: Main, Goals, Half, Bookings, Corners, Specials, Players, Teams and Minutes. Read past the first block of goal markets for exact-goal buckets, stats and same-match combinations. Treat blank or still-loading rows as unpriced, not as absent markets. For cross-sport coverage, open the basketball and tennis boards directly in the preview and verify the rendered fixture dates and headings before citing prices.

## Cross-check a shortlisted fixture

1. Batch domain-restricted `web_search` queries in `execute_code` using both team names, the fixture date and exact market. If a broad query misses the fixture, retry with one match and common team-name variants; a league landing page is not fixture-level coverage.
2. Open the direct fixture page when accessible. Separate exact-market probabilities, qualitative tips, historical frequencies and odds-derived percentages; note when a figure is only visible in a search excerpt. Do not count copies, translated editions or forecasts anchored to the same bookmaker line as independent confirmation.
3. Compare estimates against the current SportyBet price for the same line. For a late slate, reread the live board before comparing replacements: expired fixtures and moved prices can invalidate the earlier shortlist. Verify each board's displayed timezone before comparing kickoffs. Normalize the dated fixture to Lagos time before joining sources; an evening game listed by a North American source may be on the following day in Nigeria. Match competition and participants as well as time, because recurring fixtures can have identical names.
4. If a headline estimate sharply disagrees with the market, check another fixture-specific forecast plus a same-market odds benchmark before ranking it; a lone outlier can create an apparent edge. For retrospective grading, use a final score for the actual match and settlement period, not an in-play score, playoff aggregate, or shootout total.

## Scoreline checks

| Intent | Translate to | Check |
|---|---|---|
| A named team scores at least two | Home/Away Team Over 1.5, as applicable | A 2–2 draw qualifies; victory is irrelevant. |
| A named team scores exactly two | Home/Away Team Exact Goals: 2 | Three goals loses, unlike Over 1.5. |
| A named team scores no more than three | Home/Away Team Under 3.5 | Exactly three wins. Don't substitute a whole-goal line: it may push at equality. |
| Neither team scores four or more | Both individual team totals under 3.5, using a quoted combination if offered | 3–2 meets the team conditions but loses match Under 3.5. |
| Match odd/even | Odd/Even on total match goals | 2–1 is odd; 0–0 is even. Team Odd/Even counts only the named team. |
| Both teams score | GG/NG: GG (Yes) | 1–1 wins GG and loses match Over 2.5; 3–0 does the reverse. |
| Back one team's attack without relying on the opponent | Compare that team's goal line with the match total | 3–0 clears team Over 2.5 but not match Over 4.5; compare actual prices rather than treating them as equivalent. |
