#!/usr/bin/env python3
"""Validate SKILL.md frontmatter, 50 numbered prompts, assets, and plain-prose rules."""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

EXPECTED_SKILLS = [
    "agent-consent-screens",
    "delegated-auth-boundaries",
    "agent-kill-switch-revocation",
    "adaptive-fraud-friction-ux",
    "dispute-chargeback-review-ui",
    "explainable-risk-decisions",
    "idempotent-payment-states",
    "irreversible-action-confirmations",
    "tamper-evident-audit-trails",
    "design-system-token-guardrails",
    "screenshot-to-code-verification",
    "legacy-fintech-ui-migration",
]

PROMPT_FILES = [
    "prompts/01-agent-consent-and-auth.md",
    "prompts/02-fraud-and-risk-ux.md",
    "prompts/03-payment-state-guardrails.md",
    "prompts/04-verified-ui-and-migration.md",
]

REQUIRED_FILES = [
    "README.md",
    "AGENTS.md",
    "CITATION.cff",
    "LICENSE",
    "CONTRIBUTING.md",
    "assets/hero-banner.png",
    "assets/architecture-flow.png",
    "assets/x-launch-card.png",
]

BANNED_PROSE_PATTERNS = [
    r"\u2014",
    r"intersection of",
    r"programmatically",
    r"\bleverag\w*",
    r"\bdelve\w*",
    r"\bpioneer\w*",
    r"cutting-edge",
    r"transformative",
    r"visionary",
    r"serves as",
    r"\bdistill\w*",
    r"\broutinely\b",
    r"human-centered",
    r"high-stakes",
    r"\bseamless\w*",
]


def main() -> int:
    errors: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).is_file():
            errors.append(f"Missing required file: {rel}")

    for skill in EXPECTED_SKILLS:
        path = ROOT / "skills" / skill / "SKILL.md"
        if not path.is_file():
            errors.append(f"Missing skill file: skills/{skill}/SKILL.md")
            continue
        text = path.read_text(encoding="utf-8")
        m = re.match(r"^---\n(.*?)\n---\n", text, flags=re.DOTALL)
        if not m:
            errors.append(f"Missing YAML frontmatter in skills/{skill}/SKILL.md")
            continue
        fm = m.group(1)
        name_match = re.search(r"^name:\s*(\S+)\s*$", fm, flags=re.MULTILINE)
        desc_match = re.search(r"^description:\s*(.+)$", fm, flags=re.MULTILINE)
        if not name_match or name_match.group(1) != skill:
            errors.append(f"Frontmatter name mismatch in skills/{skill}/SKILL.md")
        if not desc_match or len(desc_match.group(1).strip()) < 40:
            errors.append(f"Frontmatter description too short in skills/{skill}/SKILL.md")
        if "## " not in text or "- [ ]" not in text:
            errors.append(f"Missing sections or review checklist in skills/{skill}/SKILL.md")

    found_numbers: list[int] = []
    for rel in PROMPT_FILES:
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"Missing prompt playbook: {rel}")
            continue
        text = path.read_text(encoding="utf-8")
        nums = [int(n) for n in re.findall(r"^### Prompt (\d{2}):", text, flags=re.MULTILINE)]
        found_numbers.extend(nums)

    expected_numbers = list(range(1, 51))
    if found_numbers != expected_numbers:
        errors.append(f"Prompt numbering mismatch: expected 01..50, found {found_numbers}")

    for md_path in ROOT.rglob("*.md"):
        content = md_path.read_text(encoding="utf-8")
        rel = md_path.relative_to(ROOT)
        for pat in BANNED_PROSE_PATTERNS:
            if re.search(pat, content, flags=re.IGNORECASE):
                errors.append(f"Found banned AI-prose pattern '{pat}' in {rel}")

    if errors:
        for err in errors:
            print(f"[FAIL] {err}", file=sys.stderr)
        return 1

    print(
        f"[PASS] Verified {len(EXPECTED_SKILLS)} SKILL.md files, "
        f"{len(found_numbers)} numbered prompts, assets, and humanized prose rules."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
