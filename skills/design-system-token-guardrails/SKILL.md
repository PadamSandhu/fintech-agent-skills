---
name: design-system-token-guardrails
description: Stop coding agents from guessing React component props, hardcoding hex colors, or misaligning numbers in fintech and enterprise apps. Load this skill before generating or editing React, Next.js, Remix, or TypeScript UI code.
---

# Checking Design-System Contracts Before Writing UI

Left to themselves, coding agents guess import paths, invent props that look plausible (`<Button variant="danger-soft" compact>`), and scatter raw hex colors across alert banners. In a payment or risk UI, made-up props break builds and inconsistent status colors cause operators to misread states.

## Look Up Real Types First

Before writing JSX or TSX:

1. **Check the source of truth:**
   - If a design-system **Model Context Protocol (MCP)** server is connected, query its component list, prop types, and token names first.
   - Otherwise, read the actual exports in the repo (`packages/ui`, `src/components`, `.d.ts` files, Storybook stories, or the theme CSS/token file).
2. **Do not guess prop names:** Check whether the component expects `variant` or `intent`, `disabled` or `isDisabled`, `iconLeft` or `leadingIcon`.
3. **Skip inline style overrides:** Avoid `style={{ ... }}` or `!important` hacks that wipe out focus rings, spacing scales, or dark/high-contrast theme tokens.

## Status Colors Need Text Labels Too

Never communicate a payment or risk state with raw hex codes or a colored dot by itself (around 1 in 12 men have red-green color-vision deficiency):

| State | Token Category | Pair Color With |
| :--- | :--- | :--- |
| **Settled / Verified / Active** | `status-success` | Check icon + clear word (`Settled`, `Verified`) |
| **Pending Rail / Hold / Deadline Soon** | `status-warning` | Clock or hold icon + detail (`Pending ACH`, `Due in 4h`) |
| **Blocked / Denied / Revoked** | `status-critical` / `status-danger` | Stop/alert icon + exact state (`Blocked`, `Revoked`) |
| **Draft / Paused** | `status-neutral` | Neutral tag (`Draft`, `Paused`) |

## Formatting Numbers in Financial Tables

People scan columns of dollar figures, scores, and countdowns vertically:
- Put `font-variant-numeric: tabular-nums` (`tabular-nums`) on every dollar amount, percentage, risk score, timer, and account last-4 column so digits line up cleanly.
- Right-align comparable money columns in tables, include ISO currency codes where currencies can vary, and pick one consistent negative format (`-$1,240.00 USD`).

## Quick Review Checklist

- [ ] Were every imported component and prop checked against MCP or local TypeScript definitions?
- [ ] Are raw hex colors (`#...`) kept out of feature components?
- [ ] Does every status indicator pair its semantic token with a clear text label (no color-only dots)?
- [ ] Do all money figures, timers, and numeric table columns use `tabular-nums`?
