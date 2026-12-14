---
name: agent-consent-screens
description: Design and review consent screens for AI agents handling payments, account actions, or financial data. Load this skill when building OAuth, OpenID AAuth, UMA, or agent permission modals, spend approval cards, or autonomous workflow setup screens.
---

# Consent Screens for AI Agents

Standard OAuth consent screens were built for predictable software apps. They break down when you put them in front of an AI agent. A checkbox that says `"Allow assistant to manage payments"` does not tell the user *when* the agent will act, *how much* it can spend, or *who* it is allowed to pay.

A user looking at an agent consent screen needs to be able to answer one question right away: **"What exact actions am I allowing this agent to take for me, and how do I turn it off?"**

## Four Things Every Agent Consent Screen Must Show

Do not ship a plain `"Allow / Cancel"` prompt for write or money-movement access. Bind these four limits in both the UI and the request payload:

1. **Who is asking and who is approving:** Show the signed-in user alongside the specific agent name, version or publisher, and task description.
2. **Hard dollar limits:** Show exact amounts in minor units on the wire and formatted with explicit currency codes on screen:
   - Per-transfer maximum (for example, `$500.00 USD`)
   - Total window budget (for example, `$2,000.00 USD per 7 days`)
3. **Allowed recipients or merchants:** List the specific verified payees, accounts, or merchants included in the grant. Do not default to "any recipient."
4. **Clear expiration time:** Show both the duration (`24 hours`) and the exact local date and time when access ends. Agent write access should not default to "forever."

## Data Shape

Keep grant limits typed and explicit instead of passing loose boolean flags:

```ts
export interface AgentGrantRequest {
  principalId: string;
  agentId: string;
  agentName: string;
  permissions: Array<'read_balances' | 'draft_payout' | 'send_payout'>;
  limits: {
    currency: string;
    maxPerTransferMinor: number; // integer cents, never floats
    maxWindowMinor: number;
    windowHours: number;
  };
  allowedPayeeIds: string[];
  expiresAtIso: string;
  stepUpOverMinor: number;
}
```

## Practical UI Details

- **Let users tighten the scope inline:** Give people controls right on the card to lower the dollar cap, shorten the time window, or switch `"send payouts"` down to `"create drafts only"` instead of forcing a hard take-it-or-leave-it choice.
- **Plain-English summary above the button:** Render one clear sentence built from the current values:
  > *"This agent can send up to $500.00 per transfer ($1,500.00 total) to 2 verified vendors until Dec 15, 2026 at 3:00 PM CST."*
- **Specific button text:** Name the limit on the primary button (`Approve 24h Grant`), not `Continue` or `Allow`.
- **Tell people where the off switch lives:** Mention right on the card where to pause or revoke access later (`Settings > Active Agent Grants`).

## Common Mistakes in Agent-Generated PRs

- Pre-checking transfer permissions next to read-only permissions.
- Tucking spend limits and recipient lists inside a collapsed "Advanced" section.
- Storing currency caps as floating-point numbers instead of integer cents.
- Treating a chat reply (`"yes, pay it"`) as a substitute for a structured approval card when real money moves.

## Quick Review Checklist

- [ ] Are the user, agent name, per-transfer cap, window total, recipient list, and expiration time all visible without expanding hidden menus?
- [ ] Can the user switch the request to `draft_payout` only?
- [ ] Does initial keyboard focus stay off the `Approve` button so an accidental `Enter` press does not grant payment rights?
- [ ] Do all dollar figures include explicit ISO currency codes (`USD`, `CAD`, `GBP`)?
