# Instagram Explore Sourcing — the Five Filters

The primary sourcing surface for this user is Instagram Explore, not broad
platform search. Depth for step ② of the procedure.

## The search term

Explore is searched with an **industry + keyword that creators in that industry
use in their own content** — e.g. `parenting tips`, `ai tools`, `side hustle`,
`self publish`, `course creator`.

The term describes **the creator's content niche**, not your product. A product
description ("ebooks and digital products for their fans") returns nothing
usable: the audience follows the creator for the creator's topic, so that is
what the search must target. Confirm the term with the user before scrolling —
it is the single input that determines the whole list.

## The five filters

Apply all five before qualifying a lead for outreach; record failures and unknowns separately.

| # | Filter | Threshold | Where to look |
|---|---|---|---|
| 1 | Video views | 50,000–200,000 | Skip anything in the millions |
| 2 | Followers | 10,000–100,000 | Profile |
| 3 | Not selling their own product | No own course / ebook / coaching link | Link in bio + content |
| 4 | Engagement | Reels averaging ≥ followers ÷ 10 views | Last 10 Reels |
| 5 | Business email in bio | Present | Bio |

Under this co-creation brief, an existing creator-owned paid product is a filter failure. Third-party promotion is a separate signal, not a filter failure.

Filter 4 is a ratio, not an absolute: divide the follower count by 10 and check
that the last 10 Reels clear it on average. One viral Reel is not a pass.

## Verify Reels on their profile grid

1. Open `https://www.instagram.com/<handle>/reels/` in a browser you are allowed to use. If the page requires an authenticated session, follow `logged-in-browser-automation`. Ensure any new tab actually renders the profile before sampling. Use public profile copies and the official bio links for triage if counts are unavailable; mark them as retrieved snapshots, not live verification.
2. In each rendered batch, use `a[href*="/reel/"]` to locate the cards. Read the number associated with `svg[aria-label="View Count Icon"]` (or its visible equivalent), not unrelated text or hover-only likes and comments. Save permalink, displayed count, and pin marker or chronology evidence; scroll to load more cards and merge by permalink, never by count. Capture twice only if needed to confirm order or fill missing data, rather than counting stale or duplicate cards.
3. Drop every pinned card first — its svg carries `aria-label="Pinned post icon"`. A pinned Reel is an older post held at the top of the grid, so it is not inside the recent window; including it inflates the average and can turn a failing account into a passing one. Then identify the ten most recent by publication order. Parse displayed `K`/`M` and separators, compute mean and threshold programmatically, and mark abbreviated results approximate. If fewer than ten are verifiable, mark the mean gate unverified. Separately find a relevant 50K–200K discovery Reel and save its permalink; if none is found, report the sample size and highest observed count, not a claim about the whole account.
4. Open the original bio and linked public storefront or link page. Check visible product titles, ownership and paid/free status. Search captures that list titles alone cannot resolve checkout or pricing. Log a disclosed promotion as such; label a retail link without disclosure only as a third-party link. If key links cannot be reviewed, keep own-product status unverified.

## Capture mechanics that work

Drive a real browser over CDP (`logged-in-browser-automation`); the headless
tool browser renders nothing on Instagram. What actually works:

- **Explore search needs a synthetic input event.** Setting `.value` or
  `Input.insertText` alone leaves the suggestion dropdown empty. Set the value
  through the native setter and dispatch
  `new Event('input', {bubbles: true})` on
  `input[aria-label="Search input"]`, then poll — results land a few seconds
  later, not immediately.
- **Check the eval expression itself before trusting an empty selector.** A
  trailing invocation typo (`JSON.stringify(...)()`) throws, and it surfaces as
  "the selector returned nothing" rather than a syntax error. Print the raw
  return once and read it before parsing.
- **One fresh tab per query.** Reusing a tab across many searches eventually
  wedges the renderer; open, sample, close.
- **Volume is bounded by the surface.** The Explore dropdown yields only a
  handful of accounts per term, and hashtag URLs redirect to an image-first
  search page with no usable text. Plan around many distinct search terms, not
  depth on one.

## Ranking repeatable views

Report the **median** of the ten most recent non-pinned Reels as the
repeatability signal, alongside the arithmetic mean that the workbook gate
uses. A high mean with a low median means one breakout carried the account; a
high median means the audience shows up consistently. Prefer creators whose
median clears roughly 10K — that is the user's working preference for a
promotable audience, not a replacement for the gates.

## Recording the results

Record the handle, displayed followers and source, discovery Reel permalink and views (or sample size and maximum), ten recent Reel permalinks and counts, arithmetic mean and threshold, published bio email, linked offers and third-party promotions, and a decision with outstanding checks.
