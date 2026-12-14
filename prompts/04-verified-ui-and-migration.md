# Prompts 39-50: Verified React UI, Design Tokens & Legacy App Migration

Paste any of these into **Codex, Claude Code, Cursor, Antigravity, or ChatGPT**. Pair with `skills/design-system-token-guardrails`, `skills/screenshot-to-code-verification`, and `skills/legacy-fintech-ui-migration`.

---

### Prompt 39: Checking Design-System Types Before Writing JSX
```text
Before writing any React code for [FEATURE_NAME], check our connected design-system MCP server (or read the actual TypeScript prop definitions and theme tokens in [UI_PACKAGE_PATH]).
List the exact components, verified prop names, and status tokens you plan to use first. Do not guess prop names, hardcode hex colors, or add inline `style` hacks. Run `tsc --noEmit` when finished to verify every prop compiles cleanly.
```

### Prompt 40: Accessible Status Badges Without Color-Only Dots
```text
Review all payment, fraud, and agent-grant status badges across [DIRECTORY].
Replace raw hex colors and color-only dots with semantic status tokens (`status-success`, `status-warning`, `status-critical`, `status-neutral`) paired with clear text labels (`Settled`, `Pending ACH`, `On Hold`, `Blocked`, `Revoked`) and icons. Check that every badge meets WCAG 2.1 AA 4.5:1 contrast, especially yellow/amber pending badges on light backgrounds.
```

### Prompt 41: Four-Step Screenshot-to-Code Check for Fintech Screens
```text
Turn the attached UI screenshot/mockup into React + TypeScript components using our design system, then run four checks before finishing:
1. Layout: use semantic HTML and flex/grid (no brittle absolute pixel boxes), and test with 60-character company names and `$14,892,400.50 USD` balances.
2. Missing states: add loading skeletons, empty data view, empty filter-match view (`Clear filters`), inline field errors, and a locked submitting state.
3. Keyboard & ARIA: use real `<button>` and `<input>` elements, wire errors with `aria-describedby`, return modal focus on close, and apply `tabular-nums`.
4. Render check: open and inspect both `1440px` desktop and `375px` mobile widths.
```

### Prompt 42: Financial Data Table Alignment & Keyboard Navigation
```text
Clean up our transaction or risk queue table in [COMPONENT_PATH] so operators can scan numbers fast:
1. Put `tabular-nums` on every dollar column, score, percentage, timestamp, and ID.
2. Right-align money and numeric columns with consistent currency codes and negative-number formatting.
3. Keep sticky headers and row actions usable at `1280px` laptop width without horizontal clipping.
4. Make row navigation and action menus work cleanly from the keyboard.
```

### Prompt 43: Reading Legacy Rules Before Starting a Rewrite
```text
Do a read-only pass over our legacy UI module at [LEGACY_PATH] before writing any new code.
Write down a plain migration checklist covering:
1. Every route, URL query parameter, and bookmarked link format analysts currently use.
2. Every role/permission check and conditional field rule (including processor-specific or country-specific logic).
3. Exact API endpoints, request payloads, headers, minor-unit math, and error handling.
Stop after producing this checklist so we can review it before generating modern code.
```

### Prompt 44: Splitting a Legacy Migration Across Parallel Coding Agents
```text
Using the legacy checklist for [APP_NAME], put together a migration plan that multiple coding agents can work on without stepping on each other:
1. Define the single shared foundation commit to land first (typed API clients, old-to-new component mapping table, and route-level feature-flag shell).
2. Split routes into separate folder slices so two parallel agents never edit shared layout shells or token files at the same time.
3. List the Playwright payload and URL checks each slice must pass before merge.
```

### Prompt 45: Playwright Payload & Bookmark Parity Tests
```text
Write Playwright parity tests for our migrated route at [NEW_ROUTE_PATH] against the legacy checklist:
1. Confirm outgoing API requests send the exact same field names, integer minor units, idempotency headers, and timezone format as the old page.
2. Test old bookmarked URL query strings (like `?case_id=...&status=pending`).
3. Simulate `403`, `422`, and `504` responses to verify permission errors, field validation, and safe timeout handling.
```

### Prompt 46: Feature-Flagged Route Cutover With "Classic View" Fallback
```text
Wrap our migrated [ROUTE_NAME] page in a route-level feature flag so we can roll it out safely alongside the legacy console.
Give internal analysts a small `"Switch back to classic view"` link during rollout that lets them click one quick reason tag (`missing field`, `filter mismatch`, `slower workflow`, `display bug`) when switching back so we catch missed edge cases fast.
```

### Prompt 47: Fintech Form Pasting, Validation Timing & Error Focus
```text
Review our bank-account setup or payout form in [COMPONENT_PATH]:
1. Make sure pasting formatted values (IBANs with spaces, routing numbers, `$1,200.50`) cleans up smoothly instead of rejecting valid pastes or eating digits.
2. Validate on blur and submit instead of flashing red errors on the user's very first keystroke.
3. On submit error, move focus to an accessible error summary linked to each field via `aria-describedby` without clearing anything the user already typed.
```

### Prompt 48: Staff-Engineer PR Review for Fintech Frontend Diffs
```text
Review the `git diff` on this branch like a Staff Engineer on a payments and risk team.
Flag concrete `file:line` issues across four areas:
1. Money movement or state changes missing idempotency keys, timeout polling, pending-settlement states, or double-click protection.
2. AI agent actions missing spend/recipient/TTL bounds, step-up checks, or separate `user + agent` audit logging.
3. Decline or hold screens that leak fraud thresholds or trap false-positive customers with no way out.
4. Guessed design-system props, hardcoded hex colors, missing empty/error/loading views, or broken keyboard/contrast accessibility.
Order findings from highest production risk to minor cleanup.
```

### Prompt 49: Generating a Local Component Contract for Coding Agents
```text
Read through our UI component library in [UI_PACKAGE_PATH] and generate a concise `DESIGN_SYSTEM_CONTRACT.md` file tailored for coding agents.
For every exported component, list the exact import path, real TypeScript props, valid status variants, props that do NOT exist (common agent guesses), and short examples for forms, tables, dialogs, and alert banners so agents stop inventing props.
```

### Prompt 50: Pre-Launch Check Across Payments, Fraud, Agents & UI
```text
Run a pre-launch check across [APP_OR_FEATURE_PATH] covering four areas:
1. Agent permissions: spend caps in integer cents, allowed payees, expiry times, untrusted-input handling, and 1-click pause/revoke.
2. Fraud & risk UX: 4-tier verification flow, zero rule leaks in customer responses, false-positive recovery steps, and raw-event links on analyst summaries.
3. Payments & audit logs: idempotency-key state machine, minor-unit currency math, batch confirmation previews, and masked PAN/bank fields with `user + agent` attribution.
4. UI quality: verified design-system props, `tabular-nums`, all 5 screen states, keyboard tabbing, and WCAG AA contrast.
Return a short list of true ship-blockers separated from nice-to-have polish.
```
