---
name: explainable-risk-decisions
description: Show risk and decline reasons safely across internal analyst tools, merchant dashboards, and customer screens without leaking fraud thresholds or mixing fraud blocks with credit adverse-action notices. Load this skill when formatting risk reasons, decline messages, or underwriting explanations.
---

# Explaining Risk Decisions Without Leaking Rules

In fintech, three different people often ask *"Why was this flagged or declined?"*: an internal fraud analyst, a merchant admin, and the end customer. Giving all three the same payload either hides details an analyst needs, violates lending disclosure rules, or teaches a fraudster how to beat your checks.

## Three Audiences, Three Separate Payloads

Enforce separate response shapes on the server, not just hidden CSS fields in the browser:

| Viewer | What They Should See | What Must Stay Out of Their Payload |
| :--- | :--- | :--- |
| **Internal Analyst** | Top model signals, rule version, raw event links, historical baseline | Unmasked card PANs or SSNs (unless an audited reveal button is clicked) |
| **Merchant / B2B Admin** | General category (`3DS failed`, `Billing/IP country mismatch`, `High BIN dispute rate`) and policy tips | Cross-merchant graph signals or exact velocity cutoffs |
| **End Customer** | Clear next steps (for security holds) OR legally required principal reasons (for credit/underwriting decisions) | Covert fraud telemetry (`emulator score`, `typing cadence`, exact dollar/count cutoffs) |

## Never Mix Fraud Holds With Credit Adverse-Action Notices

Coding agents frequently reuse one generic `"Application / payment declined"` component for everything. Keep these two paths strictly separate:
- **Credit or lending underwriting denials:** Must show the exact principal adverse-action reasons mapped from the actual scoring model (plus bureau details and reconsideration steps where required). Never pass raw model features to an LLM to improvise a free-text excuse after the fact.
- **Fraud or account-security blocks:** Should give only safe verification instructions (`Confirm with your passkey or ID to continue`) without naming covert detection signals.

## Grounding Reasons in Real Dictionaries

- Map model feature codes (like SHAP reason codes) through a versioned, reviewed lookup table. Do not let a prompt invent free-form customer explanations on the fly.
- In analyst tools, state what was observed rather than overclaiming (`5 failed cards from this IP in 10m`, not `"Confirmed stolen cards"`, unless confirmed by issuer/network fraud reports).
- Every merchant or customer message on a non-final hold should answer: **"What can I do next if I am legitimate?"**

## Quick Review Checklist

- [ ] Do the API serializers return different schemas for internal analysts, merchants, and end customers?
- [ ] Are customer explanations pulled from approved reason-code mappings rather than free-text LLM generation?
- [ ] Are credit/underwriting adverse-action notices separated from fraud refusal screens?
- [ ] Does every recoverable hold tell a legitimate user what step clears it?
