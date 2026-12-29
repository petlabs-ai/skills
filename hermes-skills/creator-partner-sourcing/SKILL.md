---
name: creator-partner-sourcing
description: "Use when vetting creators for product partnerships."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Affiliate, Outreach, Influencers, Digital Products, Partnerships, Compliance]
    category: productivity
    related_skills: [grounded-citations, email-inbox-triage, himalaya, competitor-news-monitor]
---

# Creator Partner Sourcing

This skill covers sourcing and vetting. For the full loop — gates, shortlist,
hand-off to `@pobama`, Whop store setup, and outreach — load
`creator-partner-pipeline`.

Find and vet creators for audience-specific digital product co-creation or for affiliate promotion of an existing offer. Identify the model first; co-creation is not recruiting book sellers just because the deliverable might be an ebook.

## When to Use

- Recruiting creators to co-create a digital product for their own audience or to promote an existing offer as affiliates.
- Building or refreshing a partner shortlist, and vetting candidates before any
  contact is made.
- Deciding commission, cookie and offer terms for a creator program.
- Preparing outreach copy and checking it against email and privacy law.

Skip when the user wants only a one-off market statistic, or when they ask for
outreach to be sent without a prior research pass — that is not this skill.

## Always-On Rules

- **Research before outreach, always.** Build and score the list before any contact. Send only within explicit batch or standing approval for the named campaign. A go-ahead to check named leads permits vetting and drafting, not sending or waiving a gate. Report actual outreach, including recipient and pitch, or explicitly say nothing was sent.
- **Cite every number.** Reply rates, commission benchmarks, engagement
  benchmarks and contact-route statistics are the substance of this work and
  the user checks them. Use `grounded-citations`: register sources at retrieval
  time, cite inline, render the Sources block.
- **Deliver a written artifact**, not only chat prose — a markdown playbook or
  shortlist the user can keep and re-run.
- **Contact only through a route the creator published for business.** Do not guess private addresses, substitute a DM for a required bio email, or assume a published email establishes legal permission to send.
- **Apply the active brief without silently mixing thresholds.** For the Instagram workbook, use all five gates: 10K–100K followers, a relevant discovery Reel with 50K–200K views, mean views of the latest 10 Reels ≥ followers ÷ 10, a business email in the bio, and no creator-owned paid product found after reviewing public offers. If a separate brief sets a 20K floor, show which criterion a borderline lead meets. Keep pass, fail, and unverified distinct; a named lead does not waive a threshold.
- **Prefer licensed tools or hand-built lists over scraping.** Scraping is a
  contract and privacy exposure, not merely a technical problem.
- **Verify a credential read-only against the intended account before mutating
  anything with it.** One GET proves both that the credential works and which
  account it reaches; create, update, or delete only after the user confirms.
- **Derive before you ask.** If a value is readable from a system the user has
  already logged into, take it. Ask only for what cannot be derived — a postal
  address, a choice between two accounts, a password. Proceed on reversible,
  in-scope work without pausing for permission; stop at the approval gates.

## Procedure

① **Define the ideal partner in one line.** Niche, audience, follower band,
   **not yet selling a product of their own**, reachable. Write it before
   searching — it is the filter for every later decision.

② **Screen a small batch in one niche before scaling.** Use named leads directly when provided. For Instagram-first sourcing the primary
   surface is **Explore**: search `industry + keyword` that creators in that
   industry use in their own content, then filter the results. Run it alongside
   competitor disclosures and a marketplace or directory. Log every hit with
   where it came from. See `references/instagram-explore-filters.md` for the
   five filters and `references/vetting-and-sourcing.md` for the channel table.

③ **Score each creator 0–10 on five checks:** audience fit, engagement quality,
   fake-follower signs, past brand work, ad disclosure. Reject on any single red
   flag. Scorecard and benchmarks in `references/vetting-and-sourcing.md`.

④ **Apply the gates before recommending outreach.** Check profile size, bio contact and linked offers first; then audit post-level views for surviving or specifically requested leads. Record third-party product promotion separately from creator-owned paid offers. A plain product link is not proof of sponsorship, and a free resource is not a paid offer. Check for overlapping sponsorships before pitching an adjacent product.

⑤ **Define an offer specific to the creator’s audience.** For co-creation, use a real post to propose one product, state who builds it and who approves it, and leave any unagreed revenue split open. For an existing affiliate offer, decide rate, attribution window and access before making promises; see the benchmarks in the reference.

⑥ **Run the compliance check** for every jurisdiction the creators are in —
   email law differs sharply by region, and disclosure obligations attach to the
   campaign, not just the creator. See `references/outreach-and-compliance.md`.

⑦ **Prepare outreach under verified scope.** One personal line per creator,
   one yes/no ask, 50–150 words, verified address. Without explicit batch or standing campaign approval, present the batch and stop. Within standing approval, send only after all compliance and channel gates; log results and track replies.

## Pitfalls

- **'Already selling' cuts both ways — know which kind you mean.** A creator
  promoting *other* people's products (affiliate links, brand deals, promo
  codes) is a positive signal: they are open to monetisation and already
  understand the model. A creator selling a product of *their own* is a
  disqualifier: they have a product and do not need a partner. Filter on the
  second; use the first as a warmth signal. Separately, follower count is not
  the predictor — ranking on revenue per thousand views outperforms ranking on
  reach.
- **The Explore search term describes the creator's content niche, not your
  product.** "ebooks and digital products for their fans" is a product
  description and returns nothing usable — the audience follows the creator for
  the creator's topic, so that is what the search must target (`ai tools`,
  `side hustle`, `self publish`, `course creator`). Confirm the term with the
  user before scrolling; it is the single input that determines the whole list.
- **Generic templates collapse reply rates.** Specific, researched outreach
  returns roughly double to triple a templated send, and small batches beat
  large ones several-fold. Small and specific beats large and broad.
- **Vendor reply-rate figures are directional, not promises.** Several widely
  cited numbers come from outreach platforms' own datasets. Use them as targets
  and A/B them against your own results.
- **Warm beats cold decisively.** Existing customers and creators already
  mentioning the brand or a competitor convert several times better than cold
  outreach. Start warm even when the list is tiny.
- **Recruitment is a minority of the work.** Activation and retention are where
  programs fail; budget more effort for onboarding than for sourcing.
- **Rank co-creation leads by repeatable views and deal economics, not follower count alone.** Prefer larger accounts within the active brief when their typical relevant posts also get strong views. Use around 10K typical views as the user's working preference, not a confirmed hard cutoff or a replacement for workbook gates. Estimate conservative sales from promo views, clicks, and purchase conversion; compare break-even and our take after fees, refunds, costs, and the proposed revenue split. Treat 50/50 and 70/30 as negotiation options, not commitments; specify which party receives each share and what gets split.
- **Keep discovery and consistency separate.** A qualifying discovery Reel does not establish consistent reach, and a strong recent average does not satisfy the discovery gate. Use the arithmetic mean for the workbook gate; report the median only as supplementary context. Check pinned badges and date order before calling the first ten visible cards the latest ten; capture their permalinks and displayed views. If near-duplicate uploads drive the mean, leave them as separate posts under the workbook rule and disclose their concentration rather than claiming independent evidence of repeatable reach.
- **Scraping is a contract and privacy exposure.** Instagram exposes no official
  route for arbitrary public profiles and logged-out scraping is rate-limited
  hard. Use a licensed discovery tool or routes creators published themselves.
- **Disclosure attaches to the campaign.** Affiliate commission, free product and
  gifting are all material connections the creator must disclose — put it in the
  agreement, not just in the creator's caption.
- **An API key and a dashboard login can belong to different accounts.** A
  company key often authenticates against the parent business while the browser
  session sits inside a subaccount, so a listing can land in the wrong place.
  Run one read-only call with the key and confirm which account it reaches
  before creating anything.
- **Truncated bio captures produce addresses that look verified but cannot
  send.** A bio email cut off mid-domain ends in `...` in the capture and can
  pass into scoring data unchecked — re-fetch the full bio or the linked page
  (linktr.ee, personal site) to recover the complete address before it enters
  any campaign file. Consolidate every recovered address into one
  `contacts` file (handle, email, source_url, verified) instead of leaving
  them scattered across capture JSONLs; the next contact-recovery question
  should be one read, not a grep hunt. Write an address into that file only
  after grepping the fetched page for it; an address recalled from memory or
  inferred from a handle is not a contact and stays `unverified` until a
  source shows it. Store the fetched page URL as `email_source_url` in the same write — an address without a stored source cannot be re-checked at send time, so the send harness must refuse it. Verification without a stored source is a memory claim, and a memory claim re-sent as fact is how an unverified guess reaches a real inbox.
- **Separate a published contact route from its intended use.** Check the public bio and any first-party site it explicitly links to. A multi-link bio button can show the first domain without an HTML anchor; treat additional destinations as unchecked if the public menu cannot be opened. Verify the exact published purpose on the destination: a company inbox, booking address, or contact form is not a personal email or an invitation to unrelated outreach. Never use inferred addresses or mailbox probes as evidence.
- **Verify the author before attributing audience comments.** Search surfaces reels that mention the creator but were posted by someone else. Confirm the post’s publisher on the live URL, distinguish the visible sample from the displayed comment total, and exclude promotional replies when reporting substantive audience interest. A comment is not permission to find or use a private email address.
- **An email in hand is not gating done.** Web-sourced creators (blog "work
  with me" pages) carry real published addresses but skip the follower and
  own-product gates that Instagram-sourced leads face by default — run them
  through the same gates before they enter a shortlist, and mark
  follower/own-product status `unverified` in the deliverable until checked.
- **Split send-prep into parallel workstreams** — gating the web-sourced
 batch, recovering missing contact emails for gated-in leads, and auditing
 pipeline state are independent read-only jobs. Run subagents in parallel
 only when the task breaks into independent, well-specified read-only jobs;
 a subagent that dies from a session interrupt leaves no recoverable output,
 so for small tasks do the research directly with `web_search`/`web_extract`
 instead of spawning workers that each re-derive the same context.
- **Media-company sites wearing a creator face are not solo creators.** A polished
  blog with a persona ('Moneywise Moms / Gina') can be owned by an agency
  (contact page says 'Alviral d.o.o., Mostar') — the named creator may not read
  the inbox or control the deal. Check the contact/about page for a company
  entity before pitching; deprioritise when a media company runs the site.
- **The own-product gate shows up on linktrees, not bios.** 'Buy my ebook!',
 'My Shop', a membership checkout, or a cookbook product page in the creator's
 linktree disqualifies. Fetch the linktree and any '/shop' page before scoring
 — a clean bio with a monetised linktree is the common case, not the
 exception, in hobby-food niches.
- **A pledge is not an active paid subscription.** On Substack, check the actual subscribe page for active plans or checkout; merely offering pledges for a potential future paid launch is not a current paid product. Read the full live link page, including embedded storefront cards: their prices can be absent from search snippets and outbound-anchor lists. Recheck immediately before pitching.
- **A stan.store / affiliate link can belong to somebody else.** Before
 counting a storefront against a creator, open it: the linked page names its
 real owner, and a creator selling another person's course as an affiliate
 stays eligible.
- **TikTok virality moves creators out of band between sessions.** Nicole
  Svenson was 49.7K IG at capture and 571K TikTok a month later — re-check
  current platform counts at send time; growth between capture and send is
  normal for breakout creators.
- **Never test the send path against real contacts.** Exercise a new gate or
 harness change with a handle/address on a fake domain only: a synthetic test
 row that reuses a real creator's address turns a gate test into a real
 duplicate send. Dry-run first, then the block path, and never in the same
 command that has `--send` pointed at the live contacts file.
- **A duplicate that already went out is not corrected with more email.** Flag
 it in the state file and stop; resending or sending an apology adds noise to
 an inbox the creator may act on, so the next touch is the scheduled
 follow-up, nothing sooner.
- **Never handle a user's password or verification code.** When a mail provider
  needs an app password, have the user generate it themselves in the window you
  opened — Google re-authenticates on the sensitive app-password page even when
  already signed in. Store only the scoped app password, never the account
  password.

## Support Files

- `references/instagram-explore-filters.md` — the Instagram Explore five-filter
  procedure (views 50–200K, followers 10–100K, not selling their own product,
  Reels ≥ followers÷10, business email in bio) and how to get authenticated
  access to Instagram.
- `references/vetting-and-sourcing.md` — sourcing channel table, five-check
  scorecard, tier / engagement / fraud benchmarks, commission and cookie
  benchmarks.
- `references/outreach-and-compliance.md` — reply-rate benchmarks by channel and
  tier, message format rules, send timing, CAN-SPAM / GDPR / CASL / FTC
  requirements, contact-route order, KPIs.
- `templates/creator-shortlist.csv` — scoring-sheet columns to copy and fill.

## Verification

Before delivering a research pass, check:

- Every statistic carries an inline citation and the Sources block renders.
- Every address in a campaign file has a non-empty `email_source_url` in the
  contacts sheet; the harness's refusal of a source-less address is the gate
  working, not a bug to work around.
- Qualified leads pass every active gate. Put borderline or incomplete leads in a separate hold section with the exact blocker, evidence checked, and next step.
- No outreach was sent — the artifact is the deliverable.
