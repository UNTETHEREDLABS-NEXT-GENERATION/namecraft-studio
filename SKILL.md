---
name: namecraft-studio
description: Use when developing, evaluating, or preliminarily screening names for a project, program, product, campaign, series, event, space, or creative initiative. Guides brief-to-shortlist work; do not use for ordinary copywriting or to rename an already-approved name unless asked.
---

# Namecraft Studio

A name must belong to the work, travel through real use, and remain useful as the work evolves. Optimize for fit and distinctiveness together: novelty without relevance is noise; clarity without character is forgettable. Make the decision easier without pretending taste, evidence, or legal certainty can be automated.

## Choose the depth

Scale the work to the decision, not to a fixed ceremony:

- **Quick pass:** For reversible, low-stakes internal use, capture the essential constraints, explore one or two genuinely different routes, and offer 3–5 candidates with clear trade-offs.
- **Standard round:** Default for a public-facing name: complete a brief, explore about three territories, compare a 5–9-name shortlist, and test likely use cases.
- **Strategic round:** For a long-lived, prominent, multi-market, or portfolio-defining name, map brand architecture, explore more source material and territories, plan language and collision research for finalists, and identify specialist reviews before adoption. Public screening still requires the authorization recorded in the brief; do not infer permission from the round's depth.

Do not inflate the process for a simple request. Do not compress away a hard constraint, a meaningful language risk, or a decision the owner needs to make.

## End-to-end workflow

### 1. Frame the naming job

Identify the thing being named, what it does, who encounters or says the name, where it appears, its lifespan, relevant languages and regions, its relationship to the parent organization and sibling initiatives, the decision owner, required approvers, consulted reviewers, any veto roles, tie-break priority, and decision date. Use `templates/naming-brief.md` when a durable brief will help; otherwise capture the same essentials in notes.

Separate the input into:

- **Hard gates:** Must-have or must-avoid terms, factual claims, spelling or character rules, naming architecture, language requirements, and format limits. A candidate that fails a confirmed gate is not rescued by a high score.
- **Preferences:** Tone, length, familiarity, word type, and other qualities the owner may trade off.
- **Evidence:** Facts from the brief, approved references, and confirmed audience or product context.
- **Hypotheses and unknowns:** Interpretations to test, not facts to repeat as truth. Ask only the question(s) whose answer would materially change the work; otherwise state a concise assumption and continue.

Create a short working brief before ideation: object, job, primary audience, use contexts, languages/regions, hard gates, top priorities, decision owner, and assumptions. Share it briefly when useful; do not make the owner reconfirm facts they already gave. If a key blocker remains—such as an unknown required language, audience, or brand relationship—ask before generating. For a sparse, low-stakes prompt, use explicit working assumptions rather than stalling.

Respect exact constraints and previously approved decisions. Do not invent audience research, history, etymology, product features, or brand attributes. Do not disclose an unpublished brief, audience, or business details to public services or third parties. When external screening is explicitly requested, use only candidate strings and necessary variants; if the candidate itself is confidential, surface that risk before submitting it.

**Ready to explore when:** the naming object and purpose are understood, hard gates are known or clearly labeled, and the most important audience/use context has a grounded assumption. If not, ask a focused question or state the blocker.

### 2. Find the name's source of meaning

Translate the brief into a short **evidence chain**: a concrete fact or phrase from the project → the human significance or tension it suggests → what a good name could help people notice, feel, do, or remember. Draw from the work's actual purpose, audience, material, place, practice, behavior, language, or change it enables. Keep the source specific enough that it could not describe any organization.

Separate what the name must explain from what surrounding copy can explain. A name need not carry the whole brief; it does need a credible reason to exist. Reject generic associations unless the project makes them specific.

### 3. Set the naming architecture

Before generating, establish whether this is a standalone name, an endorsed name (for example, “Name by UNTLBS”), a sub-brand, a product line, or one entry in a repeatable series. Decide what must remain consistent across related names and what can vary. Check that the proposed hierarchy is understandable when spoken and shown without a logo. Do not imply an affiliation, ownership, or endorsement that is not true.

### 4. Open distinct territories

Create territories as different strategic ideas, not buckets of synonyms. Each territory needs a thesis, a source in the evidence chain, the language or sound move, an example of the intended emotional or practical effect, and its main trade-off. Routes might be direct, image-led, phrase-based, place-based, action-led, tension-led, transformed, or coined; choose only routes that fit.

For a standard round, start with roughly three territories. If the first route is obvious, deliberately explore a contrasting route and a less literal route before converging. When useful, open a fresh angle with `python3 tools/seed.py --lane <project|program|event|product|campaign|series|space> --subject "..."`; use `--count 1-5`, repeat `--keep AXIS=TEXT` to hold a chosen lens, and use `--seed TEXT` for a reproducible unrecorded prompt. The lane prints a framing note but does not alter lens selection; `--subject` labels the output and is not used to select lenses. Multiple cards are deliberately spread across axes when possible. A seed is a lens, never a candidate or verdict.

Generate enough rough options to reveal the route, then curate. Favor conceptual range over a high raw count. Keep candidates that express the route in meaningfully different ways; remove near-duplicates, forced puns, ornamental misspellings, names that need a fabricated story, and options with no project-specific rationale. Keep a few productive outliers if they illuminate a real trade-off.

**Ready to compare when:** at least two routes differ in their source of meaning or naming strategy, and each retained candidate has a defensible connection to one route. If all candidates feel like synonyms or none fits the brief, return to the source material rather than polish a weak set.

### 5. Apply gates, then compare candidates

First remove candidates that violate a hard gate, misstate a fact, create a clearly misleading implication, or carry an unaddressed serious language or cultural concern. Mark an uncertain gate **needs verification** rather than silently passing it. If no candidate passes, say so and reopen the brief or territories; do not recommend the least-bad option as a winner.

For the remaining candidates, compare fit, distinctiveness, usability, room to grow, naming-architecture fit, and desired tone. Use the default rubric and anchors in [`guides/evaluation-and-decision.md`](guides/evaluation-and-decision.md), changing weights only to reflect the brief. A score is a disciplined conversation aid, not a measurement of taste or a prediction of success. Give every score a short reason and confidence level; mark unsupported impressions as hypotheses. Prefer a concise comparative rationale to false precision. Never let a total score overrule a hard gate or an important minority concern. Retain the owner's favored option as a comparator when useful, even if another candidate is recommended.

### 6. Stress-test in real use

Test finalists as language and as a small system, not only as a wordmark. Read each aloud once; if practical and authorized, ask a listener from the intended audience to repeat it and spell it without seeing it. Record observed pronunciation and spelling separately; do not call a desk check audience testing. Put every finalist into comparable examples:

- “Welcome to ___.”
- “I work with ___.”
- “___ by UNTLBS.”
- A schedule or event-listing line, plain-text message, and URL-like string.
- A plausible future extension or sub-program.

Check visual legibility at expected sizes; do not rely on color or styling alone to distinguish the name. Test diacritics and capitalization in real display and input contexts, and specify a practical fallback form when assistive technology or constrained input needs one.

Check first-hearing spelling, likely pronunciation, recall, autocorrection, useful abbreviations, plain-text legibility, screen-reader pronunciation where relevant, captioning, confusing category signals, plausible misreadings, and similarity to names the intended audience already knows. Styling should not be doing all the work. Distinguish desk judgment from actual testing; do not claim audience recall, search performance, or preference research unless it happened. Do not simulate a vote or invent participant reactions. For strategic names, propose a small, neutral test that gives each route equal context and asks what people understand, remember, and can spell—not only which they like.

### 7. Handle language, culture, and availability responsibly

For each relevant language or region, check pronunciation, spelling, grammatical fit, homophones, slang, secondary meanings, transliteration, and local context. Machine translation and dictionary lookups can surface questions but cannot establish cultural fit. For culturally specific or high-stakes usage, seek review from fluent, context-aware speakers or qualified linguists; do not claim a community endorses a name based on one informal opinion. See [`guides/language-and-screening.md`](guides/language-and-screening.md).

Only perform public availability research when the brief marks it **authorized and in scope**; a strategic round or general request to name something is not, by itself, permission to submit candidate strings to public services. If screening is deferred or out of scope, say so and identify it as a decision before adoption. When authorized, search exact forms and sensible phonetic, spelling, plural, translation, and transliteration variants in relevant official trademark registers, web and organization results, domains, and social platforms. Scope by jurisdiction, category, audience, and adjacent fields. Record query, source, date, result, unresolved similarity, owner, due date, and disposition. Describe observed search distinctiveness only in context: unrelated uses, category-relevant results, and likely audience confusion; a sparse search page is not proof of uniqueness. Label practical risks such as **collision**, **category ambiguity**, **geographic limitation**, **domain/handle unavailable**, or **needs counsel**. Preliminary searching can reveal conflicts; it cannot establish legal availability, protectability, or clearance. Never promise a domain or handle is available without checking it directly, and refer serious finalists to qualified trademark counsel.

The local CSV utility checks structure only: `python3 tools/audit_candidates.py <csv> [--max-chars N]`. Required columns are `name,pronunciation,territory,meaning`; header case and outer whitespace are ignored, and ambiguous duplicate headers are rejected. It flags extra row cells, malformed CSV, invalid UTF-8, blank fields, and candidate duplicates after whitespace, case, and canonical Unicode normalization. It does not judge naming quality, verify pronunciation or meaning, search the web, or clear a name. Warnings return 0, candidate-row errors return 1, and input/schema errors return 2.

### 8. Present a decision-ready shortlist

For each candidate, provide the exact preferred spelling and capitalization, a pronunciation guide when useful (always when not obvious to the target audience), territory, plain-language construction, its specific connection to the brief, a natural use example, one strength, one real trade-off or question, evidence status, and the next check. For every unresolved risk or check, name an owner, due date, and disposition (**accept**, **defer**, **revise**, or **reject**); do not leave an issue as an unowned vague note. Use the territory worksheet when helpful. Keep the set focused (usually 5–9 for a standard round) and materially varied; do not count trivial spelling variants as separate ideas.

Make distinctions easy to see: which option is clearest, most distinctive, most expressive, easiest to use, or has the best stretch—only where those claims are supported. If asked for a recommendation, give one, explain why it wins for this brief, name the cost of that choice, and identify the strongest alternative and when it would be better. If the owner asked to decide, do not quietly declare a winner. If evidence does not separate the finalists, show the tie and ask which priority should decide.

Use [`guides/evaluation-and-decision.md`](guides/evaluation-and-decision.md) for the comparison table, scorecard, and decision protocol. Use [`guides/language-and-screening.md`](guides/language-and-screening.md) for deeper multilingual, cultural, and availability checks.

### 9. Hand off cleanly

End with the decision needed, not a vague “thoughts?” Keep approved spelling, capitalization, punctuation, pronunciation, descriptor/endorsement, one-sentence description, and status of outstanding checks together so the choice survives handoff. Distinguish **desk-reviewed**, **listener-tested**, **preliminary-researched**, **owner-approved**, and **counsel-reviewed**; these statuses are not interchangeable. State the source and date for external findings. Keep the tone collaborative; the owner retains the decision.
