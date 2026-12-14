# AGENTS.md

This repo contains **12 `SKILL.md` files** and **50 prompts** for building and reviewing payment, fraud-prevention, risk-console, and AI-agent interfaces.

## Using This Repo From a Coding Agent

1. **Install into another project:**
   ```bash
   ./scripts/install-skills.sh --target all --dest /path/to/target-repo
   ```
   Or copy the folders you need from `skills/` into `.codex/skills/`, `.claude/skills/`, `.cursor/skills/`, or `.agent/skills/`.

2. **Load the matching skill before writing or reviewing code:**

   | What You Are Working On | Skills to Read First |
   | :--- | :--- |
   | AI agent permission modals, OAuth/AAuth/UMA grants, spend limits | `skills/agent-consent-screens/SKILL.md`, `skills/delegated-auth-boundaries/SKILL.md` |
   | Active agent settings, spend meters, pause/revoke switches | `skills/agent-kill-switch-revocation/SKILL.md` |
   | Checkout or login verification, declined payments, account-takeover checks | `skills/adaptive-fraud-friction-ux/SKILL.md`, `skills/explainable-risk-decisions/SKILL.md` |
   | Chargeback responses, merchant dispute views, fraud analyst queues | `skills/dispute-chargeback-review-ui/SKILL.md`, `skills/explainable-risk-decisions/SKILL.md` |
   | Checkout, payouts, transfers, refunds, timeout retries, batch approvals | `skills/idempotent-payment-states/SKILL.md`, `skills/irreversible-action-confirmations/SKILL.md` |
   | Activity timelines, admin logs, CSV exports, masking card/bank numbers | `skills/tamper-evident-audit-trails/SKILL.md` |
   | React/TypeScript components, screenshot-to-code tasks, accessibility checks | `skills/design-system-token-guardrails/SKILL.md`, `skills/screenshot-to-code-verification/SKILL.md` |
   | Rewriting older risk or admin apps, splitting work across multiple agents | `skills/legacy-fintech-ui-migration/SKILL.md` |

3. **Prompt files:**
   - `prompts/01-agent-consent-and-auth.md` (Prompts 01-13)
   - `prompts/02-fraud-and-risk-ux.md` (Prompts 14-26)
   - `prompts/03-payment-state-guardrails.md` (Prompts 27-38)
   - `prompts/04-verified-ui-and-migration.md` (Prompts 39-50)
