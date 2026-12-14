---
name: irreversible-action-confirmations
description: Build confirmation dialogs, batch payout summaries, fraud-rule diff previews, and four-eyes approval flows for actions that move money or affect live traffic. Load this skill when working on batch payouts, refund batches, rule deployments, limit changes, or key rotations.
---

# Confirmations for Irreversible Financial Actions

Putting `"Are you sure? [Cancel] [OK]"` popups on every minor button trains people to click `"OK"` without reading. Save confirmation dialogs for actions that cannot be undone, and use that screen to show the **exact dollar impact** or **before/after diff**.

## Match the Friction to the Consequence

| Action Type | Examples | What to Build |
| :--- | :--- | :--- |
| **Easy to undo** | Saving a draft, changing a queue filter, pausing an agent | Run right away + show an undo toast (no modal) |
| **Single irreversible move** | One refund, releasing a wire, rotating a webhook secret | Compact confirmation showing exact amount, fee/net split, and account last 4 (`••4821`) |
| **Batch or live-traffic change** | Batch payout, publishing a fraud threshold, editing fee tiers | Impact preview (total dollars, outliers, or backtest numbers) + four-eyes approval above threshold |

## What Belongs on a Batch or Rule Confirmation

Before enabling the final release button on a payout batch or live fraud rule, show:
1. **Total exposure:** Row count and currency sums in `tabular-nums` (`142 payouts · $184,920.50 USD total`).
2. **Unusual items in the batch:** Pull outliers to the top automatically (`3 first-time recipients`, `1 payout over $25,000`, `2 rows paying the same bank account`).
3. **Before/after diff for rules:** Show old vs. new parameter values next to recent historical impact when backtest numbers are available (`Block cutoff: 0.82 -> 0.70 · Would have challenged +1.4% of last 24h checkouts`).

## Four-Eyes (Maker-Checker) Approvals

When an action is above one operator's solo limit:
- Route the submit into `Waiting for Second Approver` instead of throwing a raw `403 Forbidden` banner.
- Show who created the request, their note explaining why, and the exact field diff.
- Block self-approval in both UI and backend (`creatorId !== approverId`), and clear any pending approval automatically if someone edits the draft afterward.

## Bad Patterns to Drop

- Asking operators to type the word `"CONFIRM"`. People type static words on autopilot. If a typed check is needed on a large batch, ask for the batch dollar total (`184920.50`) or recipient code so their eyes have to read the number.
- Letting a modal sit open for 20 minutes and submit stale FX quotes or changed queue rows without re-checking the batch hash.

## Quick Review Checklist

- [ ] Are reversible actions free of `"Are you sure?"` modals?
- [ ] Do batch payout and refund dialogs show total exposure and call out first-time or unusually large recipients?
- [ ] Do fraud-rule edits show a clear `old -> new` diff before publishing?
- [ ] Do four-eyes flows prevent self-approval and reset if the underlying draft changes?
