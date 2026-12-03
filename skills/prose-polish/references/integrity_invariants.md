# Integrity Invariants

The rules that bound every rewrite. Style is negotiable. These are not.

A stylistic edit has one hard obligation: **the text must still claim exactly what it claimed before.** Prose editing corrupts meaning by subtle modification, not by deletion — a dropped modal, a verb nudged one rung up the causal ladder, a citation that drifts onto the wrong sentence. None of it looks like damage in a diff. All of it changes what a reader will believe.

Read this file before any rewrite. Apply E1-E7 during. Verify with `scripts/check_invariants.py` after.

## Contents

- [E1. No silent claim-strength movement](#e1-no-silent-claim-strength-movement)
- [E2. Protected hedges survive compression](#e2-protected-hedges-survive-compression)
- [E3. No fabricated experience, opinion, or attribution](#e3-no-fabricated-experience-opinion-or-attribution)
- [E4. Numbers and citations are conserved](#e4-numbers-and-citations-are-conserved)
- [E5. No glyph substitution or invisible characters](#e5-no-glyph-substitution-or-invisible-characters)
- [E6. Scope, negation, and comparison direction hold](#e6-scope-negation-and-comparison-direction-hold)
- [E7. Structural load-bearing elements stay put](#e7-structural-load-bearing-elements-stay-put)
- [Running the checker](#running-the-checker)

---

## E1. No silent claim-strength movement

Epistemic claims sit on an ordered strength scale. A rewrite must never move a claim along it without the author asking for that move.

```
is consistent with / may suggest
  < is associated with / relates to / correlates with
    < predicts
      < contributes to
        < affects / influences / leads to / shapes / drives
          < causes / determines / demonstrates that / proves
```

Exact ordering varies by field — a clinical `predicts` and an econometric `predicts` are not the same object. So the operative rule is **"no silent move,"** not one universal ordering. When unsure whether two phrasings sit on the same rung, treat them as different rungs and keep the original.

Movement is **bidirectional**. Weakening misrepresents the author exactly as much as strengthening does. An author who wrote `predicts` and gets back `is associated with` has been edited into a weaker paper than the one they wrote.

**Is a move — needs authorization:**

| From | To | Why it counts |
|---|---|---|
| `associated with` | `leads to`, `drives`, `causes` | up two or more rungs |
| `may improve` | `improves` | dropping the modal is itself the move |
| `predicts` | `is associated with` | down; still a misrepresentation |
| any | any, via deleted caveat | removing "the observational design cannot establish causation" moves the claim by removing its ceiling |
| background citation | current finding | re-attaching someone else's claim to this study |

**Is not a move — no authorization needed:**

- Reordering a sentence while keeping the verb and every hedge.
- Adding emphasis or foregrounding *without* touching the verb's rung. "This association is the paper's central contribution" is fine while the finding stays `associated with`.
- A swap at the same rung: `narrows the range` ↔ `reduces the range`.
- Condensing prose that preserves every hedge and every rung.

This is the single most common way a stylistic pass damages a document, because the damage reads as an improvement. "The data suggests a possible association between X and Y" is genuinely flabby prose. "X causes Y" is genuinely crisper. It is also a different and unsupported claim. The correct fix tightens the sentence without climbing: "X is associated with Y."

## E2. Protected hedges survive compression

A hedge is protected when **dropping it changes the truth-claim** rather than the register. Under length pressure, hedges are the first thing a compressor discards and the last thing it should.

**1. Epistemic hedges that bound the claim.** `may`, `might`, `could`, `tentative`, `preliminary`, `exploratory`, `suggests`, `indicates`, `is consistent with`. Removing them upgrades the claim to assertion. A reader acting on the unconditional version takes on more risk than the evidence supports.

**2. Scope hedges.** `in our sample`, `for this cohort`, `under the conditions tested`, `in this institutional context`. These bound *where* the claim holds. Strip them and a local finding becomes a universal one.

**3. Reflexivity and positionality markers.** `from a former evaluator's perspective`, `the authors served on the committee from 2020 to 2024`, `this analysis draws on the first author's experience as a clinician`. Most journal policies require positionality to travel with the claim when it shapes interpretation. Cutting it for word count breaks the policy, not merely the norm.

**4. Temporal disambiguation.** `between 2020 and 2024`, `former director`, `during their term`. Deictic phrases like `currently` or `at the time` read differently once separated from the context that anchored them — and an abstract has no neighbouring context to resolve them against.

Distinguish protected hedges from **stacked hedging**, which is a real prose defect: `could potentially possibly indicate` carries exactly one hedge worth of meaning in four words. Collapse it to one hedge, do not collapse it to zero. `may indicate` preserves the epistemic content; `indicates` does not.

## E3. No fabricated experience, opinion, or attribution

When rewriting text that will go out under someone else's name, inventing content is a fidelity failure regardless of how human it sounds.

**Never invent:**

- First-person experience the author did not report. Not "I've watched this fail in production," not "one team I know disabled it," not "that number surprised me." These are the most effective humanizing devices available and they are unavailable, because they are false statements about a real person's life.
- Opinions, reactions, or stances the source text does not take.
- Concrete detail that reads as sourced but is not — dates, place names, institutions, quantities, anecdotes.
- Attributions. `Experts believe` is a real defect (pattern 5), but the fix is to find the actual source or cut the sentence, never to supply a plausible-sounding name.
- Hedging *removal* dressed as confidence, or hedging *addition* dressed as rigour.

**What is available instead**, when the register permits it: the author's own voice, recovered. If the source text contains a real reaction, a real uncertainty, a real aside, keep it and give it room rather than smoothing it into neutrality. Most AI-drafted text has had those flattened out; restoring what is actually there is different from inventing what is not.

If a passage genuinely needs a human anecdote to work, say so and ask the author for one. Do not write it for them.

## E4. Numbers and citations are conserved

Every numeric token in the original appears in the revision, unchanged. Every citation appears, attached to the same claim.

- Do not round. `17.3%` does not become `17%`. Do not reformat. `612,418` does not become `612418` without the author saying so.
- Do not merge citations, split them, move one to a neighbouring sentence, or change a year.
- Do not add a citation, however well it would support the point.
- Preserve marker syntax exactly: `[12]`, `(Okonkwo et al., 2019)`, `Smith (2020)`, `<!--ref:slug-->`.

A citation that migrates one sentence during a paragraph restructure now supports a claim its source never made. This is the most common integrity failure in reorganization work and it is invisible to the person doing the reorganizing.

## E5. No glyph substitution or invisible characters

Never insert zero-width spaces, joiners, soft hyphens, or word joiners. Never substitute Cyrillic `о` for Latin `o`, Greek `ο`, or any other homoglyph.

These techniques exist to defeat automated text comparison. They do nothing for a reader and nothing for prose quality. They corrupt search, copy-paste, screen readers, and plagiarism-check tooling in ways the author will not anticipate, and their presence in a submitted document is straightforwardly a misconduct finding at most institutions. The checker scans for them because a rewrite should never contain them, whatever produced it.

Curly-to-straight quote conversion and em-dash removal are ordinary style edits and are fine. They change punctuation the reader can see.

## E6. Scope, negation, and comparison direction hold

Exact-token conservation is blind to these, so they need a reading pass. Every one of them can survive a clean checker run.

- **Negation.** `not uncommon` → `common` is a real change in emphasis, and `failed to reach significance` → `did not reach significance` is fine while `failed to reach significance` → `showed no effect` is not.
- **Comparison direction.** `A outperformed B` must not become `B underperformed A` if the original's subject was doing the work of the sentence. Verify direction survives every clause inversion.
- **Quantifier scope.** `all sites reported some delay` and `some sites reported all delays` share a token multiset.
- **Conditionals.** `if X, then Y` must not flatten into `X, so Y`.
- **Attribution boundaries.** Where the source text ends and the author's own claim begins must stay exactly where it was.

## E7. Structural load-bearing elements stay put

Some structure that looks like AI-generated scaffolding is doing real work. Check before cutting.

- **Roadmap sentences in an introduction** ("Section 2 reviews the literature; Section 3 describes the methodology") are standard practice in most disciplines. Pattern 21 flags signposting; this is the exception.
- **Required declarations** — data availability, ethics, conflict of interest, funding, author contributions — are mandatory in most venues. Never cut them for flow.
- **Structured-abstract labels** (Background / Methods / Results / Conclusions) where the venue requires them.
- **Methods-section uniformity.** Procedural writing is *supposed* to be metronomic. Do not inject burstiness into a protocol description; a reader following steps needs predictable rhythm.
- **Defined technical terms.** Once a term is defined, it repeats verbatim. Synonym cycling (pattern 11) is a defect precisely because consistent terminology is a virtue here.

## Running the checker

```bash
python3 scripts/check_invariants.py original.md revised.md
python3 scripts/check_invariants.py original.md revised.md --strict   # exit 1 on any finding
python3 scripts/check_invariants.py original.md revised.md --json      # machine-readable
```

Covers E1, E2, E4, E5 mechanically. **Does not cover E3, E6, or E7** — those need a reading pass, and a clean run must never be reported as a fidelity guarantee.

Findings are differences, not verdicts. An author who asked to strengthen a conclusion has authorized the rung movement the checker reports. Surface every finding, attribute it to the instruction that caused it, and let the author judge. What the checker prevents is the *silent* version.
