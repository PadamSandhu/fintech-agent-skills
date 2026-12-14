# Contributing

Pull requests from engineers, designers, risk analysts, and security folks are welcome.

## What Makes a Good Addition

1. **Tie rules to real production bugs:** Every skill or prompt should prevent a concrete failure in payments, fraud/risk tools, agent permissions, or frontend code generation. Skip generic coding advice.
2. **Keep `SKILL.md` headers valid:** Each file under `skills/<skill-name>/SKILL.md` needs YAML frontmatter with `name` (matching the directory name) and `description` (explaining when an agent should load it).
3. **Write like an engineer talking to another engineer:** Keep sentences short and direct. Avoid buzzwords and vague filler.
4. **Run the validator before opening a PR:**
   ```bash
   python3 scripts/validate-repo.py
   ```
