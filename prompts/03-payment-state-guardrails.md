# Prompts 27-38: Payment State Machines, Batch Confirmations & Audit Logs

Paste any of these into **Codex, Claude Code, Cursor, Antigravity, or ChatGPT**. Pair with `skills/idempotent-payment-states`, `skills/irreversible-action-confirmations`, and `skills/tamper-evident-audit-trails`.

---

### Prompt 27: Replacing `isLoading` Booleans With a Payment State Machine
```text
Take a look at the payment submit form in [PATH]. Right now it uses separate `isLoading`, `isError`, and `isSuccess` booleans that can race on slow networks.
Replace them with a single discriminated-union state machine covering:
`draft` -> `submitting` -> `needs_step_up` -> `timeout_checking` -> `pending_settlement` -> `settled` | `failed_can_retry` | `failed_final`.
Lock the submit button synchronously before the first `await`, and write unit tests covering each transition.
```

### Prompt 28: Fixing Idempotency-Key Reuse Across Timeouts
```text
Check how our checkout, payout, or refund client in [PATH] creates and rotates idempotency keys.
Fix any spot where clicking retry mints a brand-new UUID right inside the click handler. Create the key once for the current payment draft, reuse that exact key if the network drops or returns HTTP 502/503/504 while polling status, and only mint a new key after a confirmed non-executed error (`422`) or when the user changes the amount or recipient.
```

### Prompt 29: Honest Timeout Screen That Prevents Double Charges
```text
Build the UI state shown when a transfer or checkout request times out and we do not know yet if the server processed it.
Never show "Payment failed, try again" when the outcome is unknown. Tell the user we are checking status with the payment rail, show the reference ID, warn them not to send a duplicate payment elsewhere while it checks, and wire the `Check Status` button to poll using the original idempotency key.
```

### Prompt 30: Showing `Submitted` vs. `Settled` on Bank Rails
```text
Update our post-submit confirmation and transaction detail views for ACH, SEPA, wire, or cross-border payouts in [PATH].
Stop showing a big green "Money Sent!" screen the second the API returns `202 Accepted`. Show a clear rail progress bar (`Submitted` -> `Risk Cleared` -> `Sent to Bank Rail` -> `Settled` or `Returned`) with the expected settlement window and bank cutoff note until settlement actually clears.
```

### Prompt 31: Moving Currency Math Off Floating-Point Numbers
```text
Scan all money inputs, fee math, and formatters in [DIRECTORY] for floating-point rounding bugs (`0.1 + 0.2`) and missing currency precision rules.
Store and send all amounts as integer minor units (accounting for zero-decimal currencies like `JPY` and three-decimal currencies like `KWD`) paired with an ISO 4217 currency code. Format display values consistently with `Intl.NumberFormat` and `tabular-nums`.
```

### Prompt 32: Batch Payout & Refund Impact Confirmation Dialog
```text
Build the confirmation dialog before releasing a batch payout or batch refund.
Calculate and show:
1. Total row count and exact currency totals (`tabular-nums`).
2. Automatic callouts for unusual rows (`first-time recipients`, `two payouts going to the same bank account`, `single transfer over $10,000`).
3. A batch-hash check so an operator cannot approve an old modal if underlying rows changed while it was open.
For batches over [THRESHOLD], ask the user to type the exact batch dollar total rather than a mindless word like "CONFIRM".
```

### Prompt 33: Four-Eyes (Maker-Checker) Approval Flow
```text
Add a four-eyes approval flow for large treasury payouts or live fraud-rule edits in [PATH].
When a change is above one person's solo limit, move it into `Waiting for Second Approver` instead of failing with `403`. Show who created it, when, their note, and the exact field diff. Block the creator from approving their own request in both UI and API, and clear pending approvals automatically if anyone edits the draft.
```

### Prompt 34: Financial Audit Log Viewer With Human + Agent Attribution
```text
Build an audit log table and detail drawer in React + TypeScript.
Every row needs: an explicit UTC timestamp (with local time on hover, never bare "2d ago" text), who did it (`human user`, `AI agent + grant_id on behalf of user`, or `system webhook`), action name, link to the affected record, and outcome (`succeeded`, `step_up_required`, `denied_policy`, `failed`). In the side drawer, show `before` / `after` field diffs plus copyable `requestId` and `idempotencyKey`.
```

### Prompt 35: Masking PANs & Bank Numbers With Audited Reveal
```text
Check all transaction tables, user profile screens, JSON log drawers, and CSV export helpers in [DIRECTORY] for exposed sensitive numbers.
Mask card PANs, bank account numbers, tax IDs/SSNs, and API secrets everywhere by default. Where compliance staff have permission to view a full bank or tax number, add a per-field `Reveal` button that calls an audited reveal endpoint and re-masks the value automatically after 30 seconds.
```

### Prompt 36: Live FX Quote Countdown & Rate-Refresh Check
```text
Build an international transfer confirmation card with a live FX quote expiration timer.
Show send amount, exchange rate, fees, exact recipient payout, and seconds left on the locked rate (`00:42`). When the timer hits zero, disable `Confirm Transfer` immediately, keep the user's form inputs, fetch the updated rate, and highlight the price difference (`+$1.40` or `-$0.85`) before re-enabling submit.
```

### Prompt 37: Handling Partial Batch Failures Safely
```text
Build the results screen for when a 100-row payout or refund batch finishes with mixed results (for example: 94 succeeded, 4 failed validation, 2 timed out).
Do not put a naive "Retry Batch" button on screen that re-sends the 94 completed rows. Group rows by outcome, lock completed and pending-settlement items, let the operator fix the 4 validation errors inline, and create a new retry batch containing only the confirmed safe-to-retry rows.
```

### Prompt 38: Filter-Stamped CSV & JSON Compliance Exports
```text
Update our transaction and audit-log export dialog in [PATH] so downloaded files stand up in an audit.
Show active filters, timezone (`UTC`), and total matching rows before download. Include a header block or companion manifest recording who exported the file, exact UTC generation time, the active filter query, and whether results were truncated so a filtered slice never gets misread as a full ledger.
```
