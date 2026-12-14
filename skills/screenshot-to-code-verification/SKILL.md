---
name: screenshot-to-code-verification
description: Review screenshot-to-code, Figma-to-React, and agent-generated frontend PRs for layout fragility, missing loading/error/empty states, keyboard focus bugs, and low contrast. Load this skill whenever turning mockups into code or reviewing UI changes.
---

# Verifying Screenshot-to-Code & Generated UI

A design mockup or screenshot almost always shows one clean happy-path frame with short fake names and `$120.00` balances. When coding agents turn a single screenshot into React code, the same four problems show up over and over: brittle pixel positioning, missing error and loading views, broken keyboard tabbing, and low-contrast yellow warning badges.

Run through these four checks before calling a UI task done.

## 1. Layout Under Ugly Real-World Data

- Use real semantic landmarks (`<header>`, `<main>`, `<nav>`, `<section>`, `<table>`, `<dialog>`) with flex or grid, never hard-coded `position: absolute` pixel offsets copied from a mockup frame.
- Test the layout with realistic fintech strings:
  - A 60-character legal business name (`INTERNATIONAL CONSOLIDATED LOGISTICS HOLDINGS LLC`)
  - Nine-figure amounts (`$14,892,400.50 USD`)
  - Both a `360px` phone screen and a `1280px` analyst laptop set to `125%` zoom

## 2. The Five Views Every Data Screen Needs

A screenshot shows one state; production needs five:
1. **Loading skeleton** (holds space so the page does not jump around)
2. **True empty state** (no transactions exist yet)
3. **Filtered empty state** (rows exist, just zero match the active search; include a `Clear filters` button)
4. **Field & form errors** (wired to the input with `aria-describedby` and `aria-invalid="true"`)
5. **Partial service failure** (for example, ledger balances load while risk enrichment times out; show a stale-data note on that panel instead of crashing the whole screen)

## 3. Keyboard & Focus Order

- Use real `<button>`, `<a>`, and `<input>` elements, never `<div onClick={...}>`.
- Modals, step-up drawers, and confirmation dialogs must keep focus inside while open, dismiss cleanly on `Escape` (unless locked mid-submit), and return focus to the button that opened them.
- Announce new form errors and risk holds with `role="alert"` or `aria-live="polite"`.

## 4. Compile, Render, and Check Contrast

- Run `tsc --noEmit` and existing tests first.
- Open the rendered page in a real or headless browser at desktop and mobile sizes instead of trusting JSX by eye.
- Check WCAG 2.1 AA contrast (`>= 4.5:1` for normal text, `>= 3:1` for large text and input borders). Pay extra attention to amber/yellow `Pending` badges on light backgrounds, which fail contrast constantly.

## Quick Review Checklist

- [ ] Does the layout hold up with 60-character merchant names, large balances, and `360px` / `1280px` screens?
- [ ] Are loading, empty, filtered-empty, validation-error, and partial-outage states all handled?
- [ ] Can you complete the entire flow using only `Tab`, `Shift+Tab`, `Enter`, and `Escape`?
- [ ] Do all badges and alerts (especially amber/yellow warning states) pass WCAG AA `4.5:1` contrast?
