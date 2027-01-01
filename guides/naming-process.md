# A working naming process

Namecraft Studio is a light process, not a gate. Scale it to the assignment: a reversible internal label can move quickly; a public-facing, long-lived, or multilingual name deserves stronger testing and screening.

## 1. Frame the job

Capture the object, purpose, audience, use contexts, lifespan, relevant languages and regions, parent-organization relationship, source facts, decision owner, required approvers, consulted reviewers, any veto authority, tie-break priority, and decision date. Separate **hard gates**, **preferences**, **evidence**, and **unknowns**. State assumptions; ask only for an answer that would change the work.

For public-name research, record the screening status as **requested and authorized**, **required and authorized**, **deferred**, or **out of scope**. A strategic round does not itself authorize sending candidate strings to external search services.

## 2. Find the source

Build an evidence chain from a concrete project truth to a human significance or tension, then to what the name could help people notice, feel, do, or remember. Reject generic associations that could fit any organization. Decide which meaning belongs in the name and which can live in explanatory copy.

## 3. Open routes

Create two or three territories with different sources or naming strategies. State each route's thesis, source, naming move, intended effect, and trade-off. The seed tool supports `project`, `program`, `event`, `product`, `campaign`, `series`, and `space`. A lane prints a framing note but does not change lens selection; `--subject` labels output and does not change the random lenses. Multi-card batches are selected for axis diversity when possible. Keep only ideas that fit the brief.

A route is ready when its candidates have a specific reason to exist and differ from candidates in other routes. If none does, return to the source material instead of polishing weak options.

## 4. Compare and test

Apply hard gates before any ranking. Compare survivors with the rubric in [`evaluation-and-decision.md`](evaluation-and-decision.md); attach a reason and confidence to judgments. Keep preferences and evidence distinct. Read finalists aloud, ask an intended-audience listener to repeat and spell the name when practical and authorized, and place every candidate into the same real-use phrases and contexts. Check expected-size legibility, distinction without color or decorative styling, diacritics/capitalization, and assistive or constrained-input fallback forms. Record observed results; do not present desk impressions as audience research.

For high-stakes or multilingual use, follow [`language-and-screening.md`](language-and-screening.md) when screening is marked authorized and in scope. Record sources, dates, queries, findings, open risks, owners, due dates, and dispositions. Preliminary searching is not legal clearance.

## 5. Decide and hand off

Present a focused shortlist and explain its real differences. If asked to recommend, name the best fit, its trade-off, and the strongest alternative. If none passes a hard gate, reopen the brief or territories; if evidence does not separate finalists, show the tie and use the agreed priority. Preserve the approved spelling, capitalization, pronunciation, descriptor/endorsement, approval roles, and outstanding checks with an owner, due date, and disposition.

| Round | Fit for | Typical work | Output |
|---|---|---|---|
| Quick | Reversible, low-stakes internal use | Essential constraints; 1–2 routes; a few candidates | 3–5 names with clear trade-offs |
| Standard | Public-facing naming (default) | Brief; about 3 territories; comparative rubric; practical tests | 5–9 names, with evidence status and next checks |
| Strategic | Long-lived, prominent, portfolio-defining, or multi-market use | Architecture; deeper routes; authorized language and collision research on finalists; specialist review plan | Decision packet with recommendation when requested, risks, and review plan |

## Tool boundaries

`tools/seed.py` opens prompts, not names. It records only direction fingerprints locally for random runs; seeded and `--no-history` runs do not read or write that history. Duplicate `--keep` axes are rejected. If no fresh direction can satisfy the keeps and history, the tool returns a concise error rather than a traceback.

`tools/audit_candidates.py` checks CSV shape and input integrity only. It trims and casefolds header names, flags normalization collisions and extra row cells, rejects malformed CSV and invalid UTF-8, and detects candidate duplicates after whitespace, case, and canonical Unicode normalization. Warnings return 0, candidate-row errors return 1, and input/schema errors return 2. It does not assess meaning, pronunciation, territory, quality, cultural fit, search distinctiveness, trademark status, or legal availability.
