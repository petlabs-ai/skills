---
name: creator-partner-pipeline
description: "Use when running the creator-partner pipeline end to end."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Creators, Partnerships, Pipeline, Automation, Whop, Outreach, Ebooks]
    category: productivity
    related_skills: [creator-partner-sourcing, cold-email-outreach, whop-store-setup, humanizer]
---

# Creator Partner Pipeline

## When to Use

- Running the creator-to-ebook pipeline: source, vet, shortlist, hand off,
  set up the Whop store, and send the checkout link.
- Deciding what the next step is on this project, or what may and may not be
  sent without approval.
- Re-running scoring or store setup.

The end-to-end loop for turning a creator into a co-created ebook sold on
Whop: source, vet, gate, shortlist, get the user's pick, build with `@pobama`,
set up the store, then run the outreach to the checkout link.

The sourcing and vetting rules live in `creator-partner-sourcing`. The
sending rules live in `cold-email-outreach`. The store rules live in
`whop-store-setup`. This skill owns the loop and the handoffs.

## Always-On Rules

- **Confirm outreach scope, not each send.** A go-ahead to vet is not a go-ahead to contact. Honor explicit standing approval for the named campaign and gated batch size without re-asking about every recipient. It does not waive sourcing, channel, compliance, or stop gates, or authorize a Whop listing. Log each live recipient and pitch angle.
- **Agree the split in writing before anything is listed.** Never list a
  product at a split the creator has not accepted.
- **Never send a checkout link before the creator has seen a sample and
  agreed.** The link is the last step, not the pitch.
- **One owner per creator.** Never email, DM, and contact a manager about the
  same person.
- **Report what was sent.** Every turn, say whether anything went out.

## The Loop

① **Source.** Instagram Explore search terms describe the creator's content
   niche, never our product. Run `scripts/ingest_reels.py` on the captures.

② **Gate.** `python scripts/score_candidates.py --min-decision hold`.
   Decisions: `pass`, `hold`, `unverified`, `out_of_range`, `reject`. Keep
   pass and hold apart; a named lead never waives a gate.

③ **Shortlist.** Record the ranked lead evidence and the permitted route per lead. Without explicit campaign approval, present it and wait. With standing approval, process only the compliant, send-ready tranche and report the exact outcomes.

④ **On acceptance.** Freeze the deal terms (concept, price, split, what we
   build, what they approve, launch date) using `docs/HANDOFF-POBAMA.md`.

⑤ **Hand off to `@pobama`** with the frozen brief plus the three posts that
   prove demand. Outline first, then draft, then design.

⑥ **Build the store.** `python scripts/whop_store.py create ...` — idempotent,
   prints the checkout URL, records it in `pipeline/whop_state.json`.

⑦ **Send the link** with `templates/outreach/acceptance.md` in the project root
   (`C:/Users/HP/creator-outreach/templates/outreach/`). Then run the
   follow-up cadence in `cold-email-outreach`.

⑧ **Report back** to the user: handle, product, price, split, checkout link,
   and anything the creator still owes.

## Project Files

- `pipeline/config.json` — gates, thresholds, ramp, split options.
- `pipeline/candidates.jsonl` — normalised captures.
- `pipeline/shortlist.json` — scored output.
- `pipeline/whop_state.json` — products, plans, checkout links.
- `pipeline/outreach_state.json` — who has been sent, and the daily count.
- `pipeline/outreach_log.jsonl` — append-only send log.
- `scripts/ingest_reels.py`, `scripts/score_candidates.py`,
  `scripts/whop_store.py`, `scripts/send_campaign.py`.

## Pitfalls

- **600 sends a day is a fleet, not a setting.** It needs several warmed
  domains and mailboxes. One fresh account sending 600 on day one is spam.
  See `cold-email-outreach` and the ramp in `config.json`.
- **The strongest-view creators usually already sell something.** A plan,
  ebook, or cookbook of their own is a rejection, not a lead. Expect most of a
  good-view batch to be filtered out for this reason.
- **Discovery Reel and recent average are different gates.** A qualifying
  discovery Reel does not prove consistency; a strong recent average does not
  satisfy the discovery gate.
- **A public email is not consent.** Document the lawful basis and include the
  Article 14 privacy notice for EU/UK recipients.
- **Do not promise the split in the first email.** Say it will be agreed up
  front, in writing.

## Verification

- [ ] Every send fell within explicit batch or standing campaign approval, with verified channel and gate evidence.
- [ ] Every product has an agreed split recorded before listing.
- [ ] `whop_store.py` was re-runnable without creating duplicates.
- [ ] The report states handle, product, price, split, and checkout link.
