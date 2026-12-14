---
name: delegated-auth-boundaries
description: Separate read/draft tools from money-movement permissions, trigger step-up authentication over limits, and pass both user and agent IDs on fintech requests. Load this skill when wiring agent tool calls, WebAuthn/passkey step-up drawers, or delegated auth tokens.
---

# Splitting Agent Permissions & Step-Up Checks

An AI agent acting for a customer or analyst should never inherit that person's full browser session. If an agent only needs to reconcile invoices or check balances, its token should not be able to move funds or add a new bank account.

## Three Permission Levels

Group every agent tool into one of three buckets before writing handlers or UI flows:

| Level | Typical Actions | How It Should Run |
| :--- | :--- | :--- |
| **1. Read or Draft** | Read transactions, tag expenses, prepare a payout draft, gather dispute files | Runs automatically with a narrow read/draft token |
| **2. Pre-Approved Write** | Pay a known vendor under the user's active spend cap | Checks active grant limits, runs, and posts a receipt |
| **3. Human Step-Up** | New payee, amount over limit, rule change, international wire | Pauses and asks the user to confirm with a passkey or hardware OTP |

## When to Pause and Ask the Human

Stop automatic execution and open a **Step-Up Approval Drawer** whenever any of these happen:

1. **Amount goes over limit:** Either a single transfer beats `stepUpOverMinor` or the rolling window total crosses `maxWindowMinor`.
2. **Unfamiliar recipient:** The bank account was added in the last 24 hours or has zero settled transfers with this user.
3. **Untrusted input in context:** The transfer details came from an outside file or message (a parsed invoice PDF, an inbound email, a webhook body, or a scraped web page). Prompt injection inside an invoice should at worst create a draft, never send a wire silently.
4. **Session mismatch:** The request comes from a new device or unexpected location compared to where the grant was approved.

## Keep Both Human and Agent IDs on Every Call

Do not hide agent actions behind the human user's ID alone:

- Pass three fields through your API context and UI confirmation state:
  - `sub`: the human user ID
  - `act`: the agent ID (and run ID)
  - `grant_id`: the specific consent grant allowing the call
- When a user completes a passkey or OTP check for a step-up transfer, tie that proof to the **exact transfer values** (`amount + currency + payeeId + idempotencyKey`) so the proof cannot be reused for a different amount or recipient.

## What the Step-Up Drawer Needs to Show

When an agent pauses for approval:
- Explain plainly **why** it paused (`$740.00 is $240.00 above your $500 automatic limit`, or `First payment to Acme Logistics LLC`).
- Give three clear buttons:
  1. `Verify & Approve Once` (approves this one payment without raising the standing cap)
  2. `Edit or Save as Draft`
  3. `Reject & Pause Agent`

## Quick Review Checklist

- [ ] Are read/draft tools separated from payment and account-change scopes?
- [ ] Do transfers parsed from external emails, PDFs, or web pages stop at `draft` or `step-up` instead of running silently?
- [ ] Is the passkey/OTP challenge tied to the exact amount, currency, payee, and idempotency key?
- [ ] Does `"Approve Once"` leave the user's standing grant limit unchanged?
