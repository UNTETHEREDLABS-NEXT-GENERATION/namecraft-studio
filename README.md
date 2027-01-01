# Namecraft Studio

**A practical naming toolkit for creative work: from a grounded brief to a decision-ready shortlist, with trade-offs and checks made visible.**

Namecraft Studio helps creative teams name programs, projects, products, campaigns, spaces, events, and series. It pairs creative divergence with practical comparison: distinct territories, brief-specific evaluation, real-use stress tests, and honest language and availability screening.

## What's inside

- [`SKILL.md`](SKILL.md) — agent-ready workflow from brief through recommendation and handoff.
- [`guides/naming-process.md`](guides/naming-process.md) — the human-facing process, effort levels, and tool boundaries.
- [`guides/evaluation-and-decision.md`](guides/evaluation-and-decision.md) — hard-gate checks, anchored scoring rubric, shortlist calibration, and decision governance.
- [`guides/language-and-screening.md`](guides/language-and-screening.md) — multilingual/cultural review and permission-aware preliminary availability research.
- [`templates/naming-brief.md`](templates/naming-brief.md) and [`templates/naming-territory.md`](templates/naming-territory.md) — reusable worksheets.
- [`tools/seed.py`](tools/seed.py) — varied brainstorming lenses, an event lane, and axis-diverse multi-card output; random runs remember recent lens sets locally.
- [`tools/audit_candidates.py`](tools/audit_candidates.py) — validates shortlist CSV structure and input integrity without judging names.

Namecraft Studio was developed for UNTLBS's Ideation department. Its starting question—whether the first familiar idea is really the right one—was prompted by the public [antialgorithm project](https://github.com/mankidev/antialgorithm); the toolkit has its own naming workflow and tools.

## License

This repository is licensed under the GNU Affero General Public License, version 3 only (AGPL-3.0-only). See [LICENSE](LICENSE) for the complete terms.

## Quick start

Requirements: Python 3.10 or newer. The tools use only the Python standard library.

```bash
# Open a fresh angle for a project name
python3 tools/seed.py --lane project --subject "a late-night city arts program"

# Frame an event naming brainstorm
python3 tools/seed.py --lane event --subject "a one-night studio open house" --count 3

# Keep one language route fixed while exploring other lenses
python3 tools/seed.py --lane campaign --subject "a studio season" \
  --keep 'language_move=Use a familiar English word in an unexpected role'

# Check shortlist structure (not name quality or legal availability)
python3 tools/audit_candidates.py shortlist.csv --max-chars 24

# Run tests
python3 -m unittest discover -s tests -v
```

The seed tool's lane prints a framing note but does not change the selected lens set, and `--subject` labels the output only. It never produces candidate names. Random-run history stores direction fingerprints, not subjects or candidate names, at `$XDG_STATE_HOME/namecraft-studio/directions.jsonl` (or `~/.local/state/namecraft-studio/directions.jsonl`). Use `--seed` for a repeatable, unrecorded run or `--no-history` for a one-off random run.

The CSV checker accepts required headers `name`, `pronunciation`, `territory`, and `meaning` regardless of capitalization or outer whitespace; colliding normalized headers are rejected. It reports extra cells, malformed CSV, invalid UTF-8, blank fields, and duplicate candidate names after whitespace/case/Unicode normalization. Warnings return 0, candidate-row errors return 1, and input/schema errors return 2. It does not verify pronunciation, meaning, quality, cultural fit, web results, or legal availability.

## The method

1. Frame the job: audience, real uses, brand architecture, hard gates, preferences, evidence, decision roles, and unknowns.
2. Translate project facts into a specific source of meaning; do not invent brand or audience claims.
3. Explore distinct naming territories before converging on candidate wording.
4. Apply hard gates, then compare candidates with brief-specific weights and explicit confidence.
5. Stress-test in speech, plain text, visual/access contexts, search, signage, and plausible future extensions.
6. Research language and public-name collisions only when the brief authorizes screening; state exactly what was checked and what remains open.
7. Hand off a focused shortlist, recommendation when asked, and owned next steps.

Scale the depth to the stakes: a reversible internal label needs a lighter pass than a long-lived, public-facing, multilingual name. Preliminary web research is not trademark clearance; serious finalists should go to qualified counsel.

## Principles

- **Fit before cleverness.** A name should serve the people and work that will carry it.
- **Explore routes, not spelling variants.** Territories differ in source idea and strategy.
- **Make trade-offs legible.** A disciplined scorecard supports judgment; it does not replace it.
- **Respect language and culture.** Translation is not transcreation; check with informed speakers where it matters.
- **Screen honestly.** A local candidate-sheet check is not a web search, a trademark opinion, or legal clearance.
