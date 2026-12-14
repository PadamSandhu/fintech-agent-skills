# Prompts 01-13: AI Agent Consent, Permissions & Kill Switches

Paste any of these straight into **Codex, Claude Code, Cursor, Antigravity, or ChatGPT**. If you also install `skills/agent-consent-screens`, `skills/delegated-auth-boundaries`, and `skills/agent-kill-switch-revocation`, your coding agent will apply the matching checklists automatically.

---

### Prompt 01: Agent Spend-Limit Consent Screen
```text
We need a permission screen in [FLOW_NAME] before an AI agent can send payments for a user. Do not build a plain OAuth "Allow / Cancel" dialog.
Make sure a user looking at this screen can immediately see:
1. Who the agent is (name, version, what task it is running) alongside their own account.
2. Hard spend limits stored as integer cents: max per transfer and max total over the window, with explicit currency codes (like USD).
3. The exact verified recipients or merchants in scope (never default to "anyone").
4. When access expires automatically, shown as both duration and local date/time.
Let the user lower the dollar limit or downgrade the agent to "create drafts only" right on the card, and put a plain one-sentence summary of what they are approving directly above the primary button.
```

### Prompt 02: Splitting Read/Draft Tools From Money Movement
```text
Look through the agent tools and permission scopes in [DIRECTORY_OR_FILE].
Right now read access and write access are too tangled together. Group every tool into one of three buckets:
- Read or draft only (safe to run automatically)
- Pre-approved writes within an active spend grant
- Actions that must pause for human step-up confirmation (new payee, over limit, setting changes).
Split any combined read+write scope so an agent reconciling transactions or drafting invoices can never move money or edit bank details with that same token. Update the TypeScript types and auth checks to match.
```

### Prompt 03: Passkey Step-Up Drawer When an Agent Hits a Limit
```text
Build a step-up approval drawer in React + TypeScript for when an AI agent tries to make a payment outside its automatic limits.
Show plainly why the agent paused (for example, "$740.00 is $240.00 over your $500 limit" or "First payment to Acme Logistics LLC") and give the user three choices:
1. Verify with passkey and approve just this once (do not raise their standing limit)
2. Edit the amount or save as a draft instead
3. Reject and pause the agent.
Tie the WebAuthn challenge to the exact transfer fields (amount in cents, currency, payee ID, and idempotency key) so a passkey confirmation cannot be replayed on a different payout.
```

### Prompt 04: Blocking Silent Transfers From Untrusted Invoices or Emails
```text
Check our agent workflow in [FILE_OR_MODULE] where outside files (parsed invoice PDFs, vendor emails, webhook bodies, or scraped web pages) feed into payout tools.
Add a hard rule: if any external untrusted text entered the session, block automatic money movement even when the dollar amount is under the user's spend cap. Route those payouts to `draft_needs_review` or ask for live human step-up confirmation, and tag the approval card clearly so the user sees which external file triggered the request.
```

### Prompt 05: Active Agent Grants Pill & Remaining Budget Drawer
```text
Add a compact Active Agent Grants pill to our signed-in app header whenever at least one agent has live write or payment access.
Show the count of active grants and remaining budget (`tabular-nums`). Clicking it should open a drawer listing each agent's status, remaining window budget, expiration countdown, a link to its latest action log entry, a reversible `Pause` button, and a permanent `Revoke` button.
```

### Prompt 06: 1-Click Agent Kill Switch & In-Flight Payment Summary
```text
Build a `Revoke All Write Access` emergency off switch and the status screen shown right after revocation.
Keep retention popups and multi-step "are you sure?" friction out of the way. Wait for the server to confirm revocation before showing a green revoked state; if the network call fails, show a clear retry error so the user does not falsely assume the agent stopped.
On the confirmation view, break activity into three clear lists:
1. Queued or scheduled agent runs canceled before sending
2. Transfers already submitted and currently `pending_settlement` (with cancel/recall links where the payment rail allows it)
3. Settled transfers from the last 24 hours under that grant so the user can review them quickly.
```

### Prompt 07: Passing Both Human (`sub`) and Agent (`act`) IDs
```text
Check how our frontend API client and backend auth middleware in [PATH] identify requests made by an AI agent.
Stop running agent calls under a plain user session cookie alone. Pass `sub` (the human user), `act` (the agent ID and run ID), and `grant_id` (the consent grant authorizing the action) on every request, confirmation view, and error payload. Add unit tests proving that missing or expired `grant_id` values reject agent writes cleanly.
```

### Prompt 08: Draft-First Vendor Bill-Pay Queue
```text
We want an AI agent to prepare vendor payouts from incoming bills without giving it direct send rights.
Build a keyboard-friendly "Drafts Ready for Release" queue in React + TypeScript. Let the agent match invoices, fill out amounts, and attach the PDF, keeping every transfer in `draft_awaiting_approval`. On the review card, show extracted fields side-by-side with the invoice text and flag any bank account that differs from the vendor's last settled payment.
```

### Prompt 09: Consumer Shopping or Travel Agent Spending Mandate
```text
Build a setup card for a personal buying agent (like rebooking a flight or reordering supplies).
Include a hard max price, allowed merchants or categories, start/end dates, and a price-increase cutoff where the agent has to ask first. Add an interactive preview state showing what the user sees when the best option comes back $12 above their limit.
```

### Prompt 10: Receipt View for an Agent-Executed Payment
```text
Update our transaction receipt screen so payments initiated by an AI agent show clear provenance instead of looking identical to manual clicks.
Add a compact "Why this ran automatically" box listing which agent ran it, the `grant_id` and date the user approved that grant, how much budget remained afterward, whether the recipient was already on the verified list, and a 1-click `Pause future runs from this grant` link.
```

### Prompt 11: Preventing Privilege Creep Across Subagents
```text
Review our multi-agent handoff logic in [PATH] for confused-deputy bugs.
When a parent agent delegates work to a helper subagent, permissions must narrow (intersect), never widen. Confirm that if a subagent asks to run a financial write outside the parent's `grant_id`, it fails fast and shows a clear scope error in the UI rather than falling back to the logged-in user's general credentials.
```

### Prompt 12: Renewing an Expiring Agent Grant Safely
```text
Build an expiring-grant notice and renewal dialog for delegated payment agents.
Never auto-renew expiring write permissions silently in the background. When the user clicks renew, suggest a right-sized cap if their real 30-day transfer amounts were much smaller than their old ceiling, highlight any changed permissions in a clean before/after table, and require fresh sign-in proof.
```

### Prompt 13: Keyboard & Contrast Check on Agent Consent Modals
```text
Check our agent permission and step-up modals in [COMPONENT_PATH] for keyboard traps and accidental-approval bugs:
1. Opening the dialog must not pre-focus the `Approve` button where a stray `Enter` press approves money movement.
2. Focus trapping, `Escape` to close, and returning focus to the trigger button must all work.
3. Dollar limits, countdowns, and warning banners need `tabular-nums`, currency codes, and at least 4.5:1 WCAG AA contrast.
Fix anything that fails.
```
