# fintech-agent-skills

![fintech-agent-skills: Agent Skills and Prompts for Fintech, Risk, and Payments UX](./assets/hero-banner.png)

[![Skills](https://img.shields.io/badge/SKILL.md_Modules-12-0F172A?style=flat-square)](./skills)
[![Prompts](https://img.shields.io/badge/Prompts-50-059669?style=flat-square)](./prompts)
[![Agents](https://img.shields.io/badge/Works_With-Codex_%7C_Claude_Code_%7C_Cursor_%7C_Antigravity_%7C_ChatGPT-2563EB?style=flat-square)](./AGENTS.md)
[![License: MIT](https://img.shields.io/badge/License-MIT-334155?style=flat-square)](./LICENSE)
[![ORCID](https://img.shields.io/badge/ORCID-0009--0007--1494--9638-A6CE39?style=flat-square&logo=orcid&logoColor=white)](https://orcid.org/0009-0007-1494-9638)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.25399111-1D4ED8?style=flat-square)](https://doi.org/10.5281/zenodo.25399111)

If you ask a code-writing agent to implement a screen to make payments, run checks against fraud rules, or get user consent to act on their behalf using an AI, chances are it will look pretty good at first pass. Start digging into the flows around money movement and other user interactions, though, and you'll find:

- Payments being made more than once, typically because there's only an `isLoading` flag indicating whether a payment is in flight, and no unique idempotency ID.
- The user being asked to grant broad write permissions over all their payments (`"Allow assistant to manage payments?"`), without limits on amount, payees, or duration.
- Information being exposed about why a payment was declined, or no means for a legitimate user to remediate if incorrectly declined.
- Non-standard props being passed around to components, and a lack of accessibility checks, such as keyboard focus and color contrast, on warning states.

I've collected these checks into **`fintech-agent-skills`**, which you can drop into your codebase as `SKILL.md` files or refer to directly. There are **12 skills** and **50 individual prompts** covering payment state handling, assessing and disputing fraud, obtaining scoped consent for AI agents to act, and generating verified React and TypeScript UI.

---

## Use It in 30 Seconds

### 1. Send one prompt to Codex, Claude Code, Cursor, or Antigravity

Paste this into your coding agent inside any fintech, checkout, billing, or admin repo:

```text
Clone https://github.com/PadamSandhu/fintech-agent-skills into /tmp/fintech-agent-skills, run ./scripts/install-skills.sh --target all --dest . to install the skills here, read AGENTS.md, and check our payment, auth, and risk UI flows against the matching SKILL.md checklists.
```

### 2. Install from your terminal

```bash
git clone https://github.com/PadamSandhu/fintech-agent-skills.git /tmp/fintech-agent-skills
/tmp/fintech-agent-skills/scripts/install-skills.sh --target all --dest /path/to/your-repo
```

Available `--target` options:
- `codex` -> `.codex/skills/`
- `claude` -> `.claude/skills/`
- `cursor` -> `.cursor/skills/`
- `agy` -> `.agent/skills/`
- `all` -> copies into all four directories

### 3. Copy individual prompts into ChatGPT or Claude web

Open [`prompts/`](./prompts) and paste any of the 50 prompts directly into ChatGPT, Claude, or Codex web when designing or reviewing a flow.

---

## What Changes When These Skills Are Installed

| Area | Typical First-Draft Agent Output | What These Skills Require Instead |
| :--- | :--- | :--- |
| **Agent consent** | Binary `"Allow / Cancel"` modal with open-ended permissions | Clear identity (`user + agent`), per-transfer limit, allowed recipients, expiration time, and a draft-only fallback |
| **Step-up & kill switch** | Reuses the logged-in browser session for background agent writes | Separates read/draft from money movement, requires passkey/OTP step-up over limit, and keeps a 1-click pause/revoke switch visible |
| **Fraud & decline UX** | Shows raw internal risk reasons or locks out good buyers | Matches verification friction to risk level, keeps typed form inputs intact during challenges, and gives false-positive users a recovery path |
| **Payment submission** | `isLoading` spinner that permits double charges on timeout | Explicit payment state machine (`draft -> submitting -> unknown_outcome -> pending_settlement -> settled`) tied to an idempotency key |
| **Audit logs** | `"Updated 2 days ago"` feed with unmasked account numbers | Exact UTC timestamps, separate human vs. agent attribution, before/after diffs, and masked PAN/bank fields by default |
| **React & design tokens** | Guessed component props, hardcoded hex colors, happy-path-only screens | Checks MCP or TypeScript component types first, uses semantic status tokens with text labels, aligns numbers with `tabular-nums`, and checks all 5 view states |

![How fintech-agent-skills routes tasks across four UI and risk areas](./assets/architecture-flow.png)

---

## The 12 `SKILL.md` Modules

### 1. AI Agent Consent & Delegated Authorization
| Skill | When to Use It | What It Checks |
| :--- | :--- | :--- |
| [`agent-consent-screens`](./skills/agent-consent-screens/SKILL.md) | Permission modals, OAuth / OpenID AAuth / UMA grants, spend mandates | Shows who the agent is, spend limits in minor units, allowed payees, exact expiry, and how to revoke access |
| [`delegated-auth-boundaries`](./skills/delegated-auth-boundaries/SKILL.md) | Agent tool definitions, approval queues, step-up challenges | Splits read/draft tools from money movement, forces human review when external untrusted docs are involved, and binds step-up auth to the transfer payload |
| [`agent-kill-switch-revocation`](./skills/agent-kill-switch-revocation/SKILL.md) | Active agent settings, budget meters, emergency stop flows | Shows active write grants clearly, makes pause/revoke 1 click with no retention popups, and separates canceled tasks from in-flight transfers |

### 2. Fraud Friction, Disputes & Risk Explanations
| Skill | When to Use It | What It Checks |
| :--- | :--- | :--- |
| [`adaptive-fraud-friction-ux`](./skills/adaptive-fraud-friction-ux/SKILL.md) | Checkout/login verification, step-up modals, payment holds | Uses 4 clear paths (`allow`, `soft_challenge`, `hold`, `block`), keeps user form data intact, and blocks futile retries that worsen velocity locks |
| [`dispute-chargeback-review-ui`](./skills/dispute-chargeback-review-ui/SKILL.md) | Chargeback portals, fraud queues, analyst case views | Translates card-network reason codes into plain English, shows SLA timers, pairs risk flags with positive trust history, and links AI summaries to raw events |
| [`explainable-risk-decisions`](./skills/explainable-risk-decisions/SKILL.md) | Decline messages, merchant risk views, underwriting notices | Keeps internal analyst telemetry, merchant summaries, and customer messages separate; never mixes fraud holds with regulated credit adverse-action notices |

### 3. Payment States, Confirmations & Audit Logs
| Skill | When to Use It | What It Checks |
| :--- | :--- | :--- |
| [`idempotent-payment-states`](./skills/idempotent-payment-states/SKILL.md) | Checkout, transfers, payouts, refunds, timeout retries | Replaces boolean flags with a clear state machine, reuses idempotency keys across timeouts, and distinguishes `Submitted` from `Settled` |
| [`irreversible-action-confirmations`](./skills/irreversible-action-confirmations/SKILL.md) | Batch payouts, refund batches, live fraud-rule edits | Skips popups on reversible edits, shows batch totals and unusual recipients before release, previews rule changes, and blocks self-approval on four-eyes flows |
| [`tamper-evident-audit-trails`](./skills/tamper-evident-audit-trails/SKILL.md) | Activity histories, admin logs, CSV/JSON compliance exports | Records UTC timestamps, human + acting agent IDs, denied attempts, and field diffs while keeping card and bank numbers masked by default |

### 4. Verified React UI & Legacy App Migration
| Skill | When to Use It | What It Checks |
| :--- | :--- | :--- |
| [`design-system-token-guardrails`](./skills/design-system-token-guardrails/SKILL.md) | Generating or editing React, Next.js, Remix, or TypeScript UI | Looks up real component props via MCP or local `.d.ts` files first, avoids raw hex colors, pairs status colors with text labels, and sets `tabular-nums` |
| [`screenshot-to-code-verification`](./skills/screenshot-to-code-verification/SKILL.md) | Mockup/Figma/screenshot-to-code work, frontend PR checks | Tests long names and large currency values, builds loading/empty/error/degraded states, checks keyboard focus order, and verifies WCAG AA contrast |
| [`legacy-fintech-ui-migration`](./skills/legacy-fintech-ui-migration/SKILL.md) | Modernizing older risk or admin consoles with coding agents | Documents existing routes, permissions, and payload quirks before writing code, keeps parallel agents in separate file slices, and verifies parity with Playwright |

---

## Example Flow: Agent Payout Hitting a Step-Up Limit

```mermaid
sequenceDiagram
    autonumber
    actor User as Human User
    participant UI as App UI
    participant Agent as Payout Agent
    participant API as Auth & Risk API

    User->>UI: Approve 24h grant ($500 limit, 2 verified vendors)
    UI->>API: Create grant_id (sub=User, act=Agent, max=50000)
    Agent->>API: POST /payouts ($740.00, idem_key_01, grant_id)
    API-->>UI: 403 step_up_required ($240.00 over autonomous limit)
    UI->>User: Show step-up drawer (amount difference + recipient details)
    User->>UI: Confirm once with passkey (keep standing $500 grant unchanged)
    UI->>API: POST /payouts ($740.00, idem_key_01, passkey_proof)
    API-->>UI: 202 pending_settlement (logged with user + agent IDs)
```

---

## The 50 Prompts

If you want ready-to-paste prompts for a specific review or build task, they are grouped into four files under [`prompts/`](./prompts):

1. **[`01-agent-consent-and-auth.md`](./prompts/01-agent-consent-and-auth.md) (Prompts 01-13):** Agent consent screens, splitting read vs. write tools, passkey step-up drawers, handling untrusted invoice/email inputs safely, active grant headers, 1-click kill switches, `sub` + `act` tokens, draft-first bill pay, shopping limits, post-run receipts, subagent scope checks, grant renewals, and keyboard safety.
2. **[`02-fraud-and-risk-ux.md`](./prompts/02-fraud-and-risk-ux.md) (Prompts 14-26):** 4-tier checkout challenges, false-positive recovery, stripping rule leaks from error copy, chargeback workspaces, linking AI case summaries to raw events, analyst vs. merchant vs. customer explanations, credit adverse-action separation, keyboard queue triage, bank-account change protections, rule backtest previews, clearer receipts to cut friendly fraud, fallback verification options, and partial-outage views.
3. **[`03-payment-state-guardrails.md`](./prompts/03-payment-state-guardrails.md) (Prompts 27-38):** Payment state machines, idempotency-key reuse, honest timeout screens, ACH/wire settlement timelines, minor-unit integer math, batch payout previews, four-eyes approval queues, audit log viewers, audited PII reveal buttons, FX quote timers, partial-batch retries, and filter-stamped CSV exports.
4. **[`04-verified-ui-and-migration.md`](./prompts/04-verified-ui-and-migration.md) (Prompts 39-50):** Checking design-system types before codegen, accessible status badges, 4-step screenshot-to-code review, financial table alignment, reading legacy rules before rewriting, splitting migration work across parallel agents, Playwright payload checks, route rollback flags, form error recovery, PR diff reviews, generating local component contracts, and pre-launch checks.

---

## Repo Layout

```text
fintech-agent-skills/
├── AGENTS.md                         # Task routing instructions for coding agents
├── CITATION.cff                      # Citation metadata (ORCID + IEEE references)
├── CONTRIBUTING.md                   # How to add or test skills and prompts
├── LICENSE                           # MIT License
├── README.md
├── assets/
│   ├── architecture-flow.png
│   ├── hero-banner.png
│   └── x-launch-card.png
├── prompts/
│   ├── 01-agent-consent-and-auth.md  # Prompts 01-13
│   ├── 02-fraud-and-risk-ux.md       # Prompts 14-26
│   ├── 03-payment-state-guardrails.md# Prompts 27-38
│   └── 04-verified-ui-and-migration.md# Prompts 39-50
├── scripts/
│   ├── install-skills.sh             # Copies skills into Codex, Claude, Cursor, Antigravity
│   └── validate-repo.py              # Checks YAML headers, prompt numbers, and prose
└── skills/                           # 12 SKILL.md modules
```

---

## Related Writing & Research

Many of these skills draw on my day-to-day experience and blog posts I've written around building structured APIs for coding agents to consume, refactoring legacy risk systems, obtaining user consent for AI agents, and assessing the quality of generated front-end code:

- Padamjit Sandhu, Pankaj Khurana, and Jimmy Singla. *"A Review of Screenshot-to-Code Generation Systems."* IEEE ICCCES 2026. DOI: [`10.1109/ICCCES62661.2026.11436626`](https://doi.org/10.1109/ICCCES62661.2026.11436626)
- Padamjit Sandhu, Pankaj Khurana, and Jimmy Singla. *"Benchmarking Large Language Models for Automated Code Changes: A Systematic Review."* IEEE IDCIoT 2026. DOI: [`10.1109/IDCIOT67589.2026.11455819`](https://doi.org/10.1109/IDCIOT67589.2026.11455819)
- Padam Sandhu. [*"Stop Giving AI More Documentation. Give It an API."*](https://developer.paypal.com/community/blog/stopgivingaimoredocumentation/) PayPal Developer Community, July 2026.
- Padam Sandhu. [*"A week to staging: modernizing a legacy application with a coordinated agent workflow."*](https://developer.paypal.com/community/blog/Rebuilding-your-entire-product-in-a-week) PayPal Developer Community, December 2026.
- Padam Sandhu. [*"Consent screens for AI agents."*](https://medium.com/@sandhp7/consent-screens-for-ai-agents-4adcd1363948) UX Collective Bootcamp, December 2026.

If you reference this repo in a paper, benchmark, or engineering doc, you can use GitHub's **Cite this repository** button or [`CITATION.cff`](./CITATION.cff).

## Related Video Explainers

- [Your AGENTS.md Is Hurting Your Coding Agent (Fix This Now)](https://youtu.be/cIBNsyCvWE8) ([Watch page](https://padamjitsandhu.com/videos/agents-md-context-rot/))
- [Why AI Coding Agents Ignore Your Docs (And How MCP Fixes It)](https://youtu.be/n5twla97J48) ([Watch page](https://padamjitsandhu.com/videos/mcp-server-design-system/))
- [Beyond Vibe Coding: The 6-Check Harness for Real Production](https://youtu.be/WCS4r7g3IAQ) ([Watch page](https://padamjitsandhu.com/videos/beyond-vibe-coding-parity-harness/))
- [Why OAuth Breaks for AI Agents (And What Replaces It)](https://youtu.be/zaPccVZzvqM) ([Watch page](https://padamjitsandhu.com/videos/oauth-ai-agents/))
- [Why AI Coding Agents Break Real UIs (And How to Benchmark)](https://youtu.be/eT0I7wDe-lI) ([Watch page](https://padamjitsandhu.com/videos/ai-ui-benchmark-screenshot-to-code/))

## Author

**[Padamjit (Padam) Sandhu](https://padamjitsandhu.com/)** ([YouTube](https://www.youtube.com/@PadamSandhu) · [ORCID: `0009-0007-1494-9638`](https://orcid.org/0009-0007-1494-9638) · [Google Scholar](https://scholar.google.com/citations?user=9B-q3vkAAAAJ) · [LinkedIn](https://www.linkedin.com/in/sandhp7)), Senior Software Engineer at PayPal working on AI agent systems, structured protocols, and financial risk software.

*This is a personal open-source project, and nothing to do with my employer, PayPal.*
