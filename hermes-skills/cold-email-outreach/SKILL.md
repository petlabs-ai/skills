---
name: cold-email-outreach
description: "Use when sending cold outreach that must get replies."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Email, ColdOutreach, Deliverability, Compliance, Campaigns]
    category: email
    related_skills: [creator-partner-pipeline, email-inbox-triage, humanizer]
---

# Cold Email Outreach

## When to Use

- Drafting or sending cold outreach that must get replies, especially creator
  and partnership pitches.
- Deciding send volume, follow-up cadence, or deliverability setup.
- Checking an outreach message against legal requirements.

Expert-level cold outreach: deliverability, message craft, legal compliance,
and the sending cadence. Full theory in
`C:/Users/HP/creator-outreach/docs/COLD-EMAIL-MASTERCLASS.md`.

## Always-On Rules

- **Send only within explicit batch or standing campaign approval.** Dry-run is the default; `--send` is the only path that delivers. Every recipient must pass the sourcing, contact-route, suppression and provider checks.
- **Interested replies and sample requests are the metrics.** Count them per unique accepted first touch. Separate negative replies, bounces and auto-replies. No follow-up without checking the full thread and current opt-outs. A failed or stale reply scan is unknown, not zero. Pause scaling if there is no interest in the first small tranche; audit recipient fit, channel, and offer before sending more.
- **Volume follows the ramp.** A new domain sending 600 on day one is spam.
- **No link and no attachment in message one.**
- **One owner per recipient.** Never email and DM the same person.
- **Two follow-ups, then stop.** Three touches total, four to five days apart.

## Sending

```bash
# 1. build the campaign file (JSONL: handle, email, subject, body, route, creator_tz)
python scripts/send_campaign.py --campaign pipeline/campaign.jsonl          # dry run
python scripts/send_campaign.py --campaign pipeline/campaign.jsonl --send  # deliver
```

Requires `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `SMTP_FROM`.
The harness skips handles in `pipeline/outreach_state.json`; also compare normalized addresses against the append-only log and check Sent before retrying an ambiguous failure. Keep wrong-address or duplicate sends in the historical tally and suppress them separately. For JSON roster repairs, preserve the existing records, stage and validate the full result, and check unique handles and coverage against the send log; do not overwrite a roster with a partial reconstruction.

## Gmail setup

Use an **app password**, never the main Gmail password. See
`C:/Users/HP/creator-outreach/docs/GMAIL-OUTREACH-SETUP.md` for the exact steps
(2-Step Verification → App passwords → Mail/Other). Then verify:

```bash
python scripts/smtp_check.py
```

Consumer Gmail's current Program Policies prohibit unsolicited commercial mail (https://support.google.com/mail/answer/16734397). Volume caps, personalization, a public address, or a working SMTP login do not change that rule. Use this mailbox to monitor replies and for wanted correspondence, not new unsolicited pitches. Before using any other sending channel, confirm that it expressly permits the outreach and that the recipient and jurisdiction checks pass. Keep residential addresses out of outreach; use a legitimate business mailing address where required.

## Creator reply monitoring

- Prefer the authorized Gmail connector for live checks. Verify `GET_PROFILE` shows the intended campaign address before reading any mail. Compare Sent against the send log; search sender, original subject, and delivery failures across Inbox, archives, and Spam (use `include_spam_trash`). When exact queries return zero in a small dedicated campaign mailbox, cross-check incoming metadata with a broader non-self query and check pagination, then open only relevant threads. Count Sent as provider evidence of sending, not proof of delivery. Keep test messages and duplicates out of the first-touch count.
- The local `python scripts/check_replies.py` is a separate IMAP fallback; Gmail connector authorization does not configure it. Require a successful exit and a fresh `pipeline/replies/scan.json` before trusting empty arrays. If IMAP fails for missing configuration, do not read or copy secrets, substitute another account, or report zero replies. Use the connected mailbox where authorized. Verify an actual read by any scheduled monitor separately, even if its scheduler status is `ok`.
- For the lifetime send count, sum `counts_by_day` in `pipeline/outreach_state.json` and cross-check it against successful rows in `pipeline/outreach_log.jsonl`. The `sent` map is keyed by handle and may not preserve the historical total.

## Message Structure

1. One specific line about their work — a real post, not a compliment.
2. One idea that follows from that post.
3. The offer in numbers.
4. One yes/no question.
5. Opt-out line.

50–150 words. Subject under 40 characters. Templates live in
`templates/outreach/`.

## Tone

Expert, warm, specific. Never desperate, never "I'd be honoured", never
flattering for its own sake. The reader should feel you did the work.

## Ramp

| Days | Per day |
|---|---|
| 1–7 | 20 |
| 8–14 | 35 |
| 15–21 | 50 |
| 22+ | 75 |

Reaching 600/day requires multiple warmed domains and mailboxes, not a higher
setting. See the masterclass, section 2.

## Compliance

- **GDPR/UK/PECR:** lawful basis documented; Article 14 privacy notice in the
  first email; published business email is the safe route.
- **CAN-SPAM:** accurate from/subject, ad identification, physical address,
  opt-out honoured within 10 business days.
- **CASL:** opt-in; published business address only where relevant to role.
- **FTC:** commission and free product are material connections; disclosure
  belongs in the agreement and in the outreach.

## Verification

- [ ] Dry run reviewed before any `--send`.
- [ ] Cap respected; `outreach_state.json` shows the day's count.
- [ ] No link in message one; opt-out present.
- [ ] Bounce under 5%, spam complaints near zero.
