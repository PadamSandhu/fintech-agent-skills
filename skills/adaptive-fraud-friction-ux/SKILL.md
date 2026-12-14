---
name: adaptive-fraud-friction-ux
description: Build checkout, login, payout, and account-change verification flows that block fraud without locking out legitimate customers or leaking detection rules. Load this skill when working on step-up challenges, payment declines, holds, or account-takeover checks.
---

# Fraud Verification & False-Positive Recovery UX

Every fraud check has two ways to fail: letting an attacker through, or blocking a paying customer who happens to be traveling or paying a large invoice. Coding agents usually build risk checks as a simple pass/fail alert, which either skips step-up verification or dumps good customers onto a dead-end `"Transaction Declined"` screen.

## Four Outcomes Instead of Pass / Fail

Model risk responses across four distinct paths:

| Risk Result | What the User Sees | How the UI Should Behave |
| :--- | :--- | :--- |
| **Low risk (`allow`)** | Nothing extra | Go straight through |
| **Medium risk (`soft_challenge`)** | Quick inline verification | Ask for passkey, 3DS2, or known-device confirmation without wiping the form |
| **Uncertain / high value (`hold`)** | Temporary review hold | Explain what clears the hold and give a real timeframe (`Reviewed within 2 hours`) |
| **Confirmed abuse (`block`)** | Safe refusal message | Decline without naming internal rules, and keep a human support route for edge cases |

## Do Not Wipe the User's Work

- **Keep form inputs intact during a challenge:** Nothing frustrates a legitimate buyer faster than completing a 3DS or OTP check only to find their recipient details or cart cleared.
- **Stay in context:** Show the transaction amount and recipient inside the verification step so the user knows what they are confirming.
- **Offer a backup verification method when policy allows:** Travelers often cannot receive SMS codes, and shared office desktops may not have biometrics set up. Avoid trapping people in an endless retry loop on one broken method.

## Give Blocked Good Customers a Way Out

- If repeating the exact same card or payout click will hit the same velocity rule again, **disable identical retries**. Letting a frustrated buyer click `"Try Again"` six times in a row just burns through velocity limits and locks their account harder.
- Point them to an action that can actually succeed: verifying with a passkey, switching to a verified bank account, or requesting a callback on their registered phone.

## Never Tip Off Fraud Rules

- Do not print internal scores, velocity counts, VPN flags, or rule names in customer errors or browser JSON responses (`"Declined: IP mismatch + rule_42 score 0.91"`). Attackers read network tabs to find your exact cutoffs.
- Do not show `"Something went wrong, please try again"` on a deliberate risk block either. Be clear that the payment could not be completed automatically without handing over your rule logic.

## Quick Review Checklist

- [ ] Are `allow`, `soft_challenge`, `hold`, and `block` handled as separate UI states?
- [ ] Does the form keep all typed values while the user completes a verification challenge?
- [ ] Are repeat clicks blocked when retrying the exact same payment method is guaranteed to fail again?
- [ ] Have browser network responses and error banners been checked to make sure no fraud scores or rule names leak?
