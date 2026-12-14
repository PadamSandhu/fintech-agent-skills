---
name: agent-kill-switch-revocation
description: Build active agent grant headers, remaining budget meters, 1-click pause and revoke switches, and post-revocation in-flight payment summaries. Load this skill when building agent settings pages, status banners, or emergency stop controls.
---

# Agent Pause, Revocation & In-Flight Cleanup

Approving an agent is only half the flow. If a user notices an agent retrying a bad payout or misreading an invoice, shutting it off needs to take one click and tell them clearly what happened to payments that were already on the way.

## Keep Active Write Grants Visible

When at least one agent has live permission to move money or change settings:
- Show a small status pill in the account header (`2 Active Agent Grants · $320 / $1,000 used` in `tabular-nums`).
- Clicking it should open the active grants list directly without making the user hunt through three levels of settings menus.

## What Belongs on Each Grant Card

- **Status:** `Active`, `Paused`, `Expired`, or `Revoked`.
- **Remaining budget:** `$680.00 left of $1,000.00 7-day limit` plus when it resets or expires.
- **Most recent action:** What the agent last did, when it ran, and a link to that log entry.
- **Pause vs. Revoke:**
  - `Pause`: freezes new runs right away so the user can inspect things without losing their setup.
  - `Revoke`: kills the grant token permanently.
- **Emergency stop:** If multiple agents can hold write access, include a top-level `Revoke All Write Access` button that works in one click. Do not put "Are you sure you want to lose AI productivity?" popups in front of an off switch.

## Be Honest About Payments Already in Flight

If a user revokes an agent while an ACH transfer or payout batch is already submitted, a plain `"Agent revoked"` toast is misleading. Break the result screen into three clear groups:

1. **Canceled before sending:** Queued or scheduled agent runs that were stopped cleanly.
2. **Already submitted (pending settlement):** Transfers that reached the payment rail before revocation, with a `Cancel` or `Recall` action if the rail still allows it.
3. **Recently settled:** Completed transfers from the last 24 hours under that grant so the user can spot anything unexpected right away.

## Common Mistakes to Catch

- Marking a grant `Revoked` in the UI optimistically before the server confirms it. If the network call fails, show a clear red retry banner because the user thinks the agent is off.
- Revoking the token while leaving background cron jobs or webhooks active.

## Quick Review Checklist

- [ ] Can the user pause or revoke an active write agent in one click from the main app shell?
- [ ] Is the kill switch free of retention popups or multi-step surveys?
- [ ] Does the revocation confirmation separate stopped future tasks from transfers already pending settlement?
- [ ] Does the UI wait for a confirmed server response before showing `Revoked`?
