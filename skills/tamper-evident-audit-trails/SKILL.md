---
name: tamper-evident-audit-trails
description: Build financial audit log tables, human-plus-agent event timelines, masked PII drawers, and filter-stamped compliance exports. Load this skill when implementing activity histories, admin audit logs, or agent run histories.
---

# Financial Audit Logs & Masked Event Views

In payments and risk operations, an activity log is not a social feed. It is the record your team opens during an incident, a customer dispute, or a compliance audit. Coding agents often build "recent activity" lists that say `"Updated 2 days ago by User"`, hide failed attempts, or dump raw bank numbers into the DOM.

## Six Fields Every Audit Row Needs

1. **Exact timestamp:** Show an explicit UTC timestamp (`2026-12-14 14:22:09 UTC`) with millisecond ISO-8601 and local time on hover. Do not show `"2 days ago"` by itself.
2. **Full actor chain (human, agent, or webhook):**
   - Direct human action: `padam@company.com (passkey verified)`
   - Agent action: `Agent ap_reconciler_v2 for padam@company.com (grant grt_91c)`
   - Automated webhook: `Webhook stripe_settlement (evt_44b)`
3. **Clear action name & target link:** Use consistent `noun.verb` names (`fraud_rule.updated`, `payout.released`, `agent_grant.revoked`) linked to the affected record.
4. **Before / after diff:** For any setting, threshold, or status change, record the old value and the new value.
5. **Copyable trace IDs:** Include `requestId` and `idempotencyKey` so engineers can match a UI row to server logs right away.
6. **Outcome (including blocked attempts):** Log `succeeded`, `step_up_required`, `denied_policy`, and `failed`. A blocked payout attempt from an agent is often the most important event in the log.

## Keep Card and Bank Numbers Masked by Default

- Mask PANs (`•••• 4242`), bank account numbers (`•••• 8819`), tax IDs, and API keys everywhere by default, including JSON inspector drawers and CSV downloads.
- If a compliance role genuinely needs to view a full bank or tax number, put it behind an explicit per-field `Reveal` button that writes its own `pii.revealed` audit entry and re-masks automatically after 30 seconds.

## Exports That Hold Up in an Audit

- Let reviewers filter by **UTC time range**, **human user**, **agent ID**, **event type**, **target resource**, and **outcome**.
- Stamp CSV and JSON downloads with the active filter query, export timestamp, exporting user ID, and row count so a filtered slice never gets mistaken for the full ledger.

## Quick Review Checklist

- [ ] Can you tell right away whether a human, a delegated AI agent, or a system webhook performed each action?
- [ ] Are policy-denied and failed attempts visible and filterable alongside successful changes?
- [ ] Does every row show a timezone-explicit timestamp rather than bare relative text (`"3h ago"`)?
- [ ] Are PANs, bank numbers, tax IDs, and tokens masked by default in both the UI and exports?
