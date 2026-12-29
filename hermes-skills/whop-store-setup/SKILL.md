---
name: whop-store-setup
description: "Use when creating a Whop product, plan and checkout link."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [Whop, Checkout, DigitalProducts, Payments, RevenueSplit]
    category: productivity
    related_skills: [creator-partner-pipeline]
---

# Whop Store Setup

## When to Use

- Creating a Whop product, plan, or checkout link for a digital product.
- Deciding a revenue split, or re-running store setup safely.
- Checking whether a link is ready to send to a creator.

Create the product, plan, and checkout link for a creator's ebook. The script
is idempotent: re-running never duplicates a product or plan.

## Always-On Rules

- **Agree the split in writing before listing.** Never list at a split the
  creator has not accepted.
- **Never send a checkout link before the creator has approved a sample.**
- **Record the product and plan IDs.** Everything goes to
  `pipeline/whop_state.json`.
- **Dry run first.** `--dry-run` needs no API key.

## API Facts

- Base: `https://api.whop.com/api/v1` (sandbox:
  `https://sandbox-api.whop.com/api/v1`)
- Auth: `Authorization: Bearer <company API key>`
- Send `Api-Version-Date` and, on creates, an `Idempotency-Key`
- Product: `POST /products` with `account_id`, `title`, `visibility`
- Plan: `POST /plans` with `product_id`, `plan_type`, `initial_price`,
  `currency`, `release_method`, `visibility`
- Checkout: `https://whop.com/checkout/<plan_id>`
- Company ID (`biz_...`) is in the dashboard URL. The API key is under
  Developer → Company API keys and needs `plan:create` at minimum.

## Usage

```bash
export WHOP_API_KEY=apik_...
export WHOP_ACCOUNT_ID=biz_...          # or pass --account-id

python scripts/whop_store.py create \
  --title "The $300 Monthly Grocery Planner — Nicole edition" \
  --price 19.00 --split-creator 50 --creator-handle therealnicolesvenson \
  --dry-run

python scripts/whop_store.py create ...   # real run
python scripts/whop_store.py list         # recorded products
```

`--split-creator` and `--split-us` must total 100. The script refuses
otherwise.

## Splits

Two positions, never promised in the first email: 50/50, or 70/30 in the
creator's favour. Say the split is agreed up front, in writing. The Whop plan
price is the gross; the split is a separate settlement between you.

## Pitfalls

- **A plan is the price, not the split.** Whop does not split revenue to a
  second party automatically; the split is settled outside checkout.
- **Sandbox plans do not carry to production.** Recreate product and plan on
  the live business.
- **Do not send the link early.** It is the final step after approval.

## Verification

- [ ] Dry run matched the intended title, price, and split.
- [ ] Re-running produced no duplicate product or plan.
- [ ] `whop_state.json` holds `prod_...`, `plan_...`, and the checkout URL.
