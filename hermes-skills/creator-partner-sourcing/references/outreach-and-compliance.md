# Outreach and Compliance

Depth for steps ⑥–⑦ of the procedure. Legal requirements vary by jurisdiction;
when the creator's location is unknown, satisfy the strictest regime you can
identify.

## Contact-route order

Use the route the creator states, in this order:

1. Email button or published business email in the bio.
2. Named manager or agency contact.
3. Link-in-bio page (Linktree, Beacons, Stan, bio.site) contact form.
4. Short DM asking for the preferred business contact.
5. Platform creator marketplace.

Record where each contact came from and when you checked it. Do not contact the
same creator through email, DM and a representative at once — assign one
conversation owner.

## Reply-rate benchmarks

Benchmarks for personalized outreach at small volumes, not bulk blasts. Treat
vendor figures as directional.

| Scenario | Cold email | Instagram DM |
|---|---|---|
| Self-managed, 10K–100K | 15–25% | 8–15% |
| Self-managed, 100K–500K | 10–18% | 4–10% |
| Managed (agency or manager) | 12–22% to the manager | 0–2% |
| Unverified or scraped addresses | 2–6% | n/a |
| Generic, non-personalized template | 0.5–2% | 0.3–1% |

Advanced, genuinely researched personalization averages roughly 17–18% replies
against 7–9% for templated mail, on a platform-wide cold-email baseline in the
low single digits. Verified addresses deliver roughly twice the reply rate of
unverified ones and keep bounce under 2%.

## Batch size and format

- Campaigns targeting 25 or fewer contacts outperform 250+ campaigns several
  fold. Top-performing campaigns often average only ~35 contacts.
- Keep the message to 50–150 words.
- Subject line under 40 characters; mobile truncates past that.
- Name one specific recent piece of content and what you liked about it — that
  line is what proves it is not a mail merge.
- State the offer plainly: a number for payment, a category for product, a
  percentage for commission. "Competitive rates" reads as mass outreach.
- Ask one yes/no question. "Can I send you one to try?" not "let's collaborate."
- In a DM, do not paste a link in the first message; DMs from non-followers land
  in a requests folder, so the first line must work in the preview.
- Follow up once or twice, 3–5 days apart, then stop.

## Timing

For replies rather than opens, Tuesday to Thursday in the 8–10am window in the
recipient's local time is the consensus window. Working-hours weekdays perform
similarly to each other; weekends can return more replies per email on much lower
volume. Measure replies, not opens — opens are inflated by privacy features.

## CAN-SPAM (United States)

- Applies to all commercial email, with no exception for business-to-business
  mail. A cold pitch to a creator's business address is covered.
- No opt-in requirement: you may send until the recipient opts out, but you must
  comply with the initiator requirements.
- Required in every commercial email: accurate from and subject lines, clear and
  conspicuous identification as an ad, a valid physical postal address, and a
  working opt-out honored within 10 business days.
- "Primary purpose" is decided by content; a message mixing commercial and
  transactional content is judged on which purpose predominates.
- Bought or scraped lists are risky specifically because you may mail someone who
  previously unsubscribed elsewhere.
- Some federal courts have held the definition of "electronic mail message"
  reaches messages sent to a social network user's inbox or feed.

## GDPR / UK GDPR / PECR (Europe)

- Public data is still personal data: a handle, bio, follower count and comments
  all relate to an identifiable person.
- You need a documented lawful basis, almost always legitimate interests
  (Article 6(1)(f)), which is a three-part test: a specific purpose, necessity,
  and a balancing test. Write down the assessment.
- Article 14: when you obtain personal data from somewhere other than the person,
  you owe them a privacy notice covering who you are, what you collect, why, on
  what basis, how long you keep it, and how to object. Put a short notice or a
  clear link in the first email.
- The Dutch regulator took a hard line on private scraping; the EU Court of
  Justice later held a commercial interest can be a legitimate interest if
  necessity and balancing are met. The test is passable, not assumed.
- CNIL's conditions for B2B prospecting without consent: a message tied to the
  recipient's professional activity, transparent information from the first
  message (identity, purpose, origin of the data), and an immediately accessible
  opt-out honored without delay.

## CASL (Canada)

Opt-in regime. Consent is generally required before sending, with limited
exceptions; a purchase creates implied consent for 2 years and an inquiry for 6
months. A conspicuously published business address can create implied consent
only when the message is relevant to the recipient's role.

## FTC disclosure (creators)

- Creators must disclose a material connection — affiliate commission, free
  product or gifting — clearly and conspicuously, near the link or
  recommendation.
- YouTube: written disclosure must appear above the "Show more" cutoff in the
  description; the paid-promotion checkbox applies to sponsored content, and is
  also needed if a video is both sponsored and carries affiliate links.
- Put the disclosure expectation in the outreach and in the written agreement. It
  is the campaign's compliance exposure, not only the creator's.

## Scraping and data access

- Violating platform terms is a contract issue, not a crime, but it can mean
  account bans and civil exposure.
- Instagram's official Graph API covers only Business or Creator accounts you
  manage or that have authorized you; the Basic Display API was retired. There is
  no official free endpoint for arbitrary public profiles.
- Logged-out scraping is rate-limited hard (roughly 200 requests per hour per
  residential IP; datacenter IPs are refused immediately) and needs residential
  proxies and TLS fingerprint matching to be reliable.
- YouTube's Data API is the sanctioned route for channel statistics: up to 50
  channels per call at 1 quota unit out of a 10,000 units/day default. Subscriber
  counts are rounded down to three significant figures above 1,000; check the
  hidden-count flag before trusting the value. Stored API statistics must be
  refreshed or deleted within 30 days. Use the uploads playlist rather than search
  to avoid the 100-unit cost of a search call.

## KPIs to track

Reply rate (target 20–30% for well-personalized mail), acceptance rate, bounce
rate (alarm above 5%), spam rate (target 0%), and 30-day activation.
