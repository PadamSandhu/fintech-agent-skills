# Prompts 14-26: Fraud Friction, Chargeback Consoles & Risk Copy

Paste any of these into **Codex, Claude Code, Cursor, Antigravity, or ChatGPT**. Pair with `skills/adaptive-fraud-friction-ux`, `skills/dispute-chargeback-review-ui`, and `skills/explainable-risk-decisions`.

---

### Prompt 14: Four-Path Checkout & Payout Risk Verification
```text
Right now our risk check in [PATH] only handles pass or fail. Refactor it into four distinct UI states:
1. `allow`: go straight through with no extra steps
2. `soft_challenge`: inline passkey, 3DS2, or device check that keeps everything the user already typed
3. `hold`: temporary review screen explaining what clears the hold and how long review takes
4. `block`: neutral decline message with a real support route for legitimate edge cases.
Double-check that entering and finishing `soft_challenge` never wipes form fields or cart items.
```

### Prompt 15: Giving False-Positive Blocked Customers a Way Forward
```text
Look at our declined-payment and account-hold views in [PATH].
When a legitimate customer triggers a velocity or travel rule, showing "Declined, try again" just makes them click retry five times and lock their account harder. Block identical retries when repeating the same card/payout will hit the same rule again, keep their draft intact, and point them to a step that can actually clear it (passkey check, verified bank transfer, or phone callback).
```

### Prompt 16: Stripping Fraud-Rule Leaks From Customer Error Messages
```text
Check every error serializer, GraphQL/REST response mapper, and alert banner in [DIRECTORY] for rule-tipping leaks.
Find any customer-visible message or browser JSON payload that exposes raw risk scores, velocity cutoffs, VPN/emulator flags, or internal rule IDs. Replace customer responses with safe mapped messages while keeping the detailed signal breakdown strictly on internal analyst endpoints.
```

### Prompt 17: Chargeback Case View & Single Evidence Timeline
```text
Build a chargeback review screen in React + TypeScript for analysts and merchant ops.
Include:
1. A pinned top bar with case ID, plain-English translation of the card-network reason code (like Visa 10.4), disputed amount + fees in `tabular-nums`, and a live SLA timer showing both hours left and the exact UTC deadline.
2. One combined timeline ordering login/3DS proof, payment capture, shipping tracking, customer messages, and prior refunds.
3. Positive trust history placed right next to risk flags so reviewers see both sides.
4. An evidence checklist tailored to that reason code that flags missing required files before submit.
```

### Prompt 18: Keeping AI Fraud Summaries Grounded in Raw Events
```text
Review our AI-generated fraud case summary component in [COMPONENT_PATH].
Analysts should never be nudged into rubber-stamping an unverified summary. Add three safeguards:
1. Every factual claim in the summary must link or scroll directly to the raw transaction or session event behind it.
2. Show the model version, when it was scored, and positive trust signals alongside the risk flags.
3. When an analyst overrides the model recommendation, capture a quick 1-click reason tag (`known_travel`, `verified_business_buyer`, `confirmed_takeover`, `friendly_fraud`).
```

### Prompt 19: Separate Risk Explanation Payloads for Analysts, Merchants, and Customers
```text
Write a typed TypeScript mapper for automated risk decisions with three separate output types:
- `internal_analyst`: model signals, rule version, historical baseline, and raw event links (with PANs and SSNs masked by default)
- `merchant_admin`: general signal category (`AVS/CVV mismatch`, `3DS failed`, `High BIN dispute rate`) plus practical next steps
- `end_customer`: safe verification or recovery steps with zero covert fraud signals.
Add unit tests checking that internal fraud telemetry never leaks into the merchant or customer serializers.
```

### Prompt 20: Separating Fraud Holds From Credit Adverse-Action Notices
```text
Check our decision screens and notification templates in [PATH] where both fraud checks and credit/BNPL underwriting happen.
Make sure fraud holds and regulated credit denials never share the same generic decline template. Credit underwriting denials need exact principal reasons mapped from the scoring model's reason dictionary (never free-text LLM guesses) plus required bureau and reconsideration details. Fraud blocks must stick to safe security messaging without naming detection rules.
```

### Prompt 21: Keyboard Triage & Bulk Exposure Checks for Risk Queues
```text
Add keyboard navigation (`j`/`k` to move rows, `Space` to select, quick preview drawer) to our risk queue table in [PATH].
Sort by dollar exposure x deadline urgency by default. Whenever someone triggers a bulk accept, bulk refund, or bulk challenge across selected rows, pop open a summary showing total row count, combined dollar value, and a warning if multiple card-network reason codes are mixed in the selection.
```

### Prompt 22: Protecting Bank-Account & MFA Changes Against Account Takeover
```text
Harden the settings flow in [PATH] where users change payout bank accounts, email addresses, MFA devices, or webhook URLs.
Require a fresh passkey/OTP step-up check before revealing or editing payout bank details, show a clear hold/cooling-off notice when risk is elevated, notify the *old* verified email or phone immediately, and include an obvious `"I didn't make this change -> Freeze payouts"` action in that alert.
```

### Prompt 23: Fraud-Rule Threshold Diff & Backtest Preview
```text
Build a threshold editor for risk managers updating fraud rules across payment processors.
Before enabling the `Publish Rule` button, show a side-by-side `old -> new` diff next to a 7-day backtest summary (how many extra checkouts would be blocked or challenged, estimated review queue volume, and dollar volume touched). Require a short operator note explaining why the cutoff changed.
```

### Prompt 24: Clearer Order Receipts to Cut Friendly-Fraud Chargebacks
```text
Design a transaction detail drawer aimed at stopping "I don't recognize this charge" disputes from legitimate buyers.
Show the recognizable store brand next to the exact bank statement text (`APPEARS ON STATEMENT AS: ...`), itemized line items, local purchase time, delivery proof, and a direct `Need help or a refund?` button that resolves issues faster than calling the card issuer.
```

### Prompt 25: Backup Verification Path When Primary Step-Up Fails
```text
Check our step-up verification modal in [PATH] for legitimate users who cannot complete the default challenge (like a traveler without SMS roaming or an office desktop without Touch ID).
Stop looping forever on the same failed method. Count failed attempts, keep the transaction draft alive, and switch cleanly to an approved backup verification option or a manual hold with a clear reference number and response window.
```

### Prompt 26: Keeping Risk Consoles Usable During Partial Outages
```text
Check what happens on our fraud/dispute review page in [PATH] when core ledger data loads fine, while third-party device enrichment or the AI summary service times out.
Instead of crashing the whole page into an error boundary, show a clear stale/unavailable banner on just the affected panel (`Device enrichment offline · cached 18m ago`), disable one-click auto-approvals that rely on missing signals, and keep raw transaction review working.
```
