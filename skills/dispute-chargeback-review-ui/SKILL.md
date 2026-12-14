---
name: dispute-chargeback-review-ui
description: Design and build chargeback response portals, merchant dispute tools, and fraud analyst case-review queues. Load this skill when working on dispute timelines, evidence uploaders, analyst queues, or bulk case actions.
---

# Chargeback Portals & Analyst Case-Review Views

Analysts and merchant ops teams work against strict card-network deadlines. A dispute or fraud console fails its users when evidence is scattered across five tabs, when reviewers rubber-stamp a single AI risk score without checking raw records, or when a misclick bulk-accepts `$80,000` in disputes.

## Organizing a Single Case View

Build the screen around fast evidence checking rather than decorative charts:

1. **Pinned top bar:** Case ID, card-network code translated into plain English (`Visa 10.4 · Card-absent fraud`), disputed amount plus fee exposure (`tabular-nums`), and a live deadline timer (`38h 15m left · Due Dec 16, 2026 23:59 UTC`).
2. **One combined timeline:** Put login/3DS checks, payment capture, shipping/delivery proof, support emails, and prior refunds on a single UTC + local-time timeline so the reviewer sees the full story in order.
3. **Trust signals next to risk flags:** Show reasons to trust the buyer (3 prior settled orders on the same device, AVS/CVV match, passkey sign-in) right beside the anomalies (IP country change, high order value). Seeing only red risk badges nudges reviewers into false positives.
4. **Reason-code evidence slots:** Pre-fill the exact evidence items that Visa, Mastercard, or Amex require for that specific reason code (delivery tracking, refund policy acceptance, customer thread) and warn before submit if a required piece is missing.

## Keeping AI Case Summaries Honest

If you show an ML fraud score or an LLM-written case summary in the console:
- **Link every claim to the raw record:** If a generated brief says `"Account changed email 12 minutes before payout"`, clicking that line should highlight the exact account-change event in the log. Never ask an analyst to trust an unlinked summary.
- **Show score age and model version:** `Scored 4m ago · risk_v14.2`. Stale scores after new evidence arrives cause bad calls.
- **Capture a 1-click reason when an analyst disagrees:** When someone overrides the model recommendation, record a quick tag (`known_travel`, `verified_invoice`, `confirmed_takeover`, `friendly_fraud`) so risk teams can measure where the model is wrong.

## Queue Sorting & Bulk Action Safety

- Default sort queues by **dollar exposure x deadline urgency**, and support keyboard triage (`j`/`k` to move rows, quick preview, keyboard shortcuts that still confirm irreversible commits).
- Before running a bulk accept or bulk challenge, show the exact row count, total dollar sum across selected cases, and a warning if different network reason codes are mixed together.

## Quick Review Checklist

- [ ] Are card-network reason codes paired with plain-English explanations and matching evidence checklists?
- [ ] Do deadlines show both countdown time remaining and the exact timezone-labeled cutoff?
- [ ] Does every line in an AI-generated case summary link back to the underlying event record?
- [ ] Do bulk actions show total dollar exposure and item count before running?
