---
name: legacy-fintech-ui-migration
description: Modernize older fraud, risk, payment, or admin interfaces safely with single or parallel coding agents without dropping hidden validation rules or breaking analyst workflows. Load this skill when migrating legacy frontends to React, Remix, Next.js, or TypeScript.
---

# Migrating Legacy Fintech & Risk Consoles With Agents

Older fraud consoles and payment admin tools usually carry years of unwritten rules inside the UI layer: fields that only appear for one payment processor, permission checks tucked inside template helpers, minor-unit rounding logic, and bookmarked URL query parameters that analysts rely on every morning.

Telling an agent `"Rewrite this legacy app in modern React"` produces clean-looking screens that quietly drop half those rules. Follow these five steps instead.

## Step 1: Inventory the Old Code Before Writing Anything New

Do a read-only pass over the legacy module first and write down a plain checklist covering:
- **Routes, query params, and bookmarks:** Every URL path and query parameter format currently in use.
- **Role checks & conditional fields:** Which buttons or inputs hide/disable by role, country, currency, or payment processor.
- **Exact network payloads:** Every endpoint, request body, header (CSRF, idempotency, merchant/tenant ID), currency unit conversion, and error code.

## Step 2: Commit the Shared Foundation Once

Before running parallel agents on individual pages, land one foundation commit with:
- Typed API schemas validated against real legacy responses.
- A component mapping table (`legacy widget -> approved design-system component`) so five agents do not solve the same table or modal five different ways.
- A route-level feature-flag shell so you can switch one page at a time and fall back to the old route instantly if something breaks.

## Step 3: Give Parallel Agents Strict File Boundaries

If multiple agents work on different routes at the same time:
- Give each agent its own folder slice (`routes/fraud-rules/*`, `routes/disputes/*`, `routes/payout-holds/*`).
- Do not let parallel agents edit shared app shells, auth wrappers, or theme files in the same wave. Hand each agent its Step 1 checklist for that route.

## Step 4: Test Payload & URL Parity

"It compiles and renders" is not enough to cut over a risk tool:
- Write Playwright tests checking that the new page sends the **exact same API request payload** (field names, integer cents, headers, timezone format) as the old page for the same user input.
- Test old bookmarked URLs (`?case_id=...&status=pending`) and verify `403`, `422`, and `504` error responses.

## Step 5: Roll Out With an Escape Hatch

- Put each migrated route behind a feature flag and give internal operators a small `"Switch back to classic view"` link during rollout with an optional 1-click reason tag (`missing field`, `filter mismatch`, `too slow`). Analysts will tell you within an hour if an unwritten workflow rule was missed.

## Quick Review Checklist

- [ ] Was a written list of routes, permissions, conditional fields, and API payloads extracted from the old code before rewriting?
- [ ] Do existing analyst bookmarks and URL query parameters still work on the new route?
- [ ] Do Playwright tests verify outgoing API payloads (including minor-unit math and headers) against legacy fixtures?
- [ ] Can each migrated route roll back behind a feature flag without redeploying the whole app?
