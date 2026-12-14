---
name: idempotent-payment-states
description: Handle payment submissions, idempotency keys, network timeouts, and pending-settlement screens without double-charging users. Load this skill whenever building checkout forms, transfers, payouts, refunds, or transaction status views.
---

# Payment State Machines & Idempotent Retries

One of the costliest frontend bugs in fintech comes from wiring a payment submit button to a simple `isLoading` boolean and a generic `catch` toast. If the user's Wi-Fi drops after the request leaves the browser, showing `"Request failed, click to try again"` with a fresh request ID sends the money twice.

## Use an Explicit State Union Instead of Loose Booleans

Model every money-movement screen with a single typed state union so impossible combinations (`isLoading && isSuccess`) cannot happen:

```ts
export type PaymentUiState =
  | { status: 'draft'; idempotencyKey: string }
  | { status: 'submitting'; idempotencyKey: string; submittedAtIso: string }
  | { status: 'needs_step_up'; idempotencyKey: string; method: 'passkey' | '3ds2' | 'otp' }
  | { status: 'timeout_checking'; idempotencyKey: string; pollCount: number }
  | { status: 'pending_settlement'; transactionId: string; expectedByIso?: string }
  | { status: 'settled'; transactionId: string; settledAtIso: string }
  | { status: 'failed_can_retry'; nextIdempotencyKey: string; message: string }
  | { status: 'failed_final'; referenceId: string; message: string };
```

## Rules for Idempotency Keys

1. **Create the key before submit:** Mint `idempotencyKey` when the user reaches the confirmation step, not inside the click handler on every click.
2. **Keep the same key when the outcome is uncertain:** On a client timeout, dropped connection, HTTP `502`/`503`/`504`, or HTTP `409 (in_progress)`, **keep the exact same `idempotencyKey`** and move into `timeout_checking` while polling status.
3. **Only rotate the key when you know nothing ran:** Generate a fresh key only when:
   - The server explicitly confirms the attempt was rejected before execution (`422` validation error or `failed_can_retry`), OR
   - The user edits the amount, currency, or recipient after a confirmed non-executed failure.

## What to Show on Timeouts and Slow Rails

- **Never say `"Payment failed"` on a network timeout.** Tell the user what is actually happening:
  > *"Checking transfer status with the payment network. Please do not send a second payment yet. Reference: `idem_8f3a...`"*
- **Do not say `"Money Sent!"` when a bank rail is still pending:** ACH, SEPA, wires, and cross-border payouts settle later. Label them `Submitted · Pending Settlement` with the expected settlement window until the settlement webhook arrives.
- **Lock the button before the first `await`:** Disable repeat clicks and `Enter` key repeats synchronously on activation.

## Quick Review Checklist

- [ ] Is the form driven by one state union rather than separate `isLoading` / `isError` flags?
- [ ] Do timeouts and `5xx` responses poll status with the original `idempotencyKey`?
- [ ] Does the confirmation screen distinguish `Submitted` from `Settled` on async bank rails?
- [ ] Are amounts stored and sent as integer minor units (`cents`) with an ISO 4217 currency code?
