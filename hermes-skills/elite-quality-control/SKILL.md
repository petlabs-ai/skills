---
name: elite-quality-control
description: Use when scoring and blocking defective Shorts edits.
---

# ELITE_QUALITY_CONTROL

**Use when:** checking individual shots or the complete edit. Apply `policies/excellence.md`; identify evidence rather than rewarding completion.

1. Confirm technical status from `technical-qc.json`, then independently review the script against claims, consistency and factual causality of visuals, first two seconds, opening-to-payoff delivery, pacing, narration clarity, subtitle content and timing, and audio balance. Record timecodes and concrete evidence.
2. Score accuracy /20, storytelling and engagement /20, visual quality /20, narration and sound /15, editing and pacing /15, originality and channel consistency /10. Write a reason per score. Use `python -B -m studio score <review.json>` with `templates/editorial-review.template.json` as the format. An 85/100 score means ready for owner review, not audience validation or publishing approval.
3. Put critical inaccuracies, unusable audio, severe visual problems, or unresolved rights violations in `critical_defects`; any item is a hard rejection. Report observed cost separately from estimates and from simulation values. Compare two targeted fixes only when the defect admits genuinely different solutions, then test the smallest one.
4. Deliver review decision, MP4 and source/rights notes, score breakdown, cost and affected shot/line IDs. Compare pre/post fixes against the original defect. A fixture without narration or scientific claims gets technical QC only; do not fabricate editorial scores for it.

## Publication gate (separate from quality)

For “Improve my thumbnail” and “Prepare for upload,” follow Release packaging in `workflows/production.md`. Compare two or three accurate title/cover pairings at mobile size and deliver a review-only packet. For Shorts, keep a strong in-video frame and use a custom vertical image only when the owner confirms the account option. For long-form, evaluate separate landscape artwork. No packet or QC score authorizes upload.

For offline packaging, analytics exports, and comment-to-editorial review, use [cross-platform package and comment review](references/platform-feedback-review.md). Quality approval does not authorize publishing. Before any upload, record:

- **Educational value:** the script teaches one checkable mechanism; the visual demonstrates it; the hook does not promise a result the video does not deliver.
- **Originality:** original script and own or properly licensed assets; no recycled footage, no identical upload across channels, no mass-produced variants, no misleading titles or thumbnails, no artificial engagement, views or subscribers.
- **Rights:** source, licence, model/version, prompt version, asset ID and watermark/provenance status for every image, clip, voice, music and effect. Record the license that permits commercial use on the channel. Do not treat a consumer subscription grant as a commercial licence.
- **Disclosure:** YouTube's AI-generated content disclosure where required, plus visible on-screen credit for generated media if the channel standard requires it. Never claim a synthetic asset is real footage.
- **Monetization eligibility:** verify the current rules in YouTube Studio rather than assuming them. From 1 February 2027 the Shorts Creator Pool requires 10M qualified Shorts views over the preceding 90 days to earn from it each month; updated YPP terms must be accepted by 31 January 2027. Missing the Shorts threshold does not remove the channel from YPP. Treat this as a reporting constraint, not a reason to inflate output or views.
- **Analytics:** read qualified views, retention, subscriber change and cost per finished video through an authorized account. Do not use unauthorized scrapers or share channel credentials.

**Verify:** A complete evidence-backed review exists; rejected material is not sent as publish-ready. Never alter the acceptance threshold or publish without owner approval.
