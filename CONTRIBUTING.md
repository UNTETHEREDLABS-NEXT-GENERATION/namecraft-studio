# Contributing

Keep this toolkit useful to people naming real projects under real constraints. A change should improve the brief, creative range, candidate usability, screening honesty, or ease of use—not merely add another naming formula.

## Before opening a change

- Preserve the owner's requirements and the collaborative tone in `SKILL.md`.
- Keep candidate generation distinct from legal, domain, or cultural clearance.
- Avoid universal rules about what makes a name good; explain when a technique is useful.
- Keep tools deterministic where requested and local state out of the repository.
- Prefer the Python standard library unless an added dependency materially improves the tool.

## Validate

```bash
python3 -m unittest discover -s tests -v
python3 tools/seed.py --lane project --subject "sample project" --seed 10
```

Describe the user-facing improvement, trade-offs, and checks performed.
