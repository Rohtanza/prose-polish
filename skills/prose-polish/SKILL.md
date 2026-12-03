---
name: prose-polish
description: "Rewrite text to remove AI-generated writing patterns while preserving exactly what it claims. Fixes 31 documented patterns: significance inflation, AI vocabulary, copula avoidance, negative parallelisms, rule of three, synonym cycling, em dash overuse, throat-clearing, signposting, chatbot artifacts, generic conclusions. Also reshapes sentence rhythm, discourse flow, and specificity. Register-aware (scholarly, professional, conversational) with per-section targets. Every rewrite is bounded by integrity invariants (no claim-strength drift, no dropped hedges, no altered numbers or citations, no fabricated experience) and verified by a deterministic checker script. Use whenever text should read better or sound less machine-made, even without the word \"humanize\". Trigger on: humanize, make this sound human, less AI, AI slop, de-AI, too AI-sounding, rewrite naturally, sounds robotic, polish my writing, tighten this draft, edit my paper, clean up my manuscript, did ChatGPT write this."
license: MIT
metadata:
  author: "Muhammad Rehan (@Rohtanza)"
  author_url: "https://github.com/Rohtanza"
  version: "1.1.0"
  repository: "https://github.com/Rohtanza/prose-polish"
---

# Prose Polish

Text drafted or heavily edited by a language model has a recognizable shape: even sentence rhythm, a vocabulary of safe abstractions, tricolons everywhere, significance asserted rather than shown, and a relentless authoritative flatness. This skill fixes that.

It has one non-negotiable constraint. **The rewrite must still claim exactly what the original claimed.** Stylistic editing corrupts meaning by subtle modification rather than deletion — a dropped modal, a verb nudged one rung up the causal ladder, a citation drifting onto a neighbouring sentence. None of it looks like damage. All of it changes what a reader will believe. So every technique here operates inside the invariants in `references/integrity_invariants.md`, and a deterministic script verifies the result.

## Scope

Better prose is the goal. Text that reads as human is the by-product, because the properties that make writing good — varied rhythm, concrete nouns, earned claims, a real voice — are the same properties whose absence makes writing feel machine-made.

Two things this skill will not do, because they damage the author:

- **Fabricate authorship.** No invented anecdotes, opinions, credentials, or experiences the author didn't report. These are the most effective humanizing devices available and they are false statements about a real person, published under their name. See E3.
- **Glyph tricks.** No zero-width characters, no homoglyph substitution, no invisible watermark defeat. These do nothing for a reader, corrupt search and screen readers, and are treated as misconduct in exactly the settings where people are tempted to use them. See E5.

If someone's concern is that their *own* writing gets flagged by a detector, this skill helps and the false-positive problem is real — detectors flag non-native English, formulaic technical writing, and heavily-edited drafts at high rates. Suggest they also keep draft history or version-control the document, which is the evidence that actually resolves a dispute.

If the goal is to submit machine-written work where that's prohibited, editing the prose doesn't change the authorship question. Say so once, plainly, without a lecture, and offer what does help: rewriting from their own notes, or drafting disclosure language if the venue allows AI assistance with attribution.

---

## Process

Follow all seven steps. Steps 5 and 6 are the ones that catch what a first pass misses.

**1. Read and classify.**
Identify genre, audience, and register (scholarly / professional / conversational — see `references/register_profiles.md`). Note any section structure. Infer rather than interrogate; ask only if genuinely ambiguous.

**2. Establish the invariant baseline.**
Read `references/integrity_invariants.md`. Before touching the text, inventory what must survive: numbers, citations, hedges, claim-strength verbs, required declarations, defined terms. If working from files, save the original — the checker needs both versions.

**3. Calibrate voice, if a sample exists.**
Read `references/voice_calibration.md`. Extract the six-dimension profile and write it down before rewriting. An unwritten profile drifts within a paragraph.

**4. Scan for patterns.**
Read `references/patterns.md`. Check against all 31. Note which apply — several look like padding but are load-bearing, and the catalog marks those exceptions.

**5. Rewrite.**
Apply the core techniques below at the register's settings. Fix every flagged pattern. Preserve every invariant.

**6. Audit — two gates.**
Run the adversarial self-audit *and* the integrity check. Both. See below.

**7. Revise and deliver.**
Fix everything both gates found. Present per the output format.

For anything over ~500 words, apply the long-document strategy before starting step 5.

---

## Core techniques

Four dimensions. Address all four — vocabulary alone is not enough, and it's the one people stop at.

### Vocabulary: break the default

A model picks the highest-probability word at each position. The result is prose assembled entirely from defaults: fluent, forgettable, and interchangeable with every other model's output on the same topic.

**Interrogate the flagged vocabulary.** The table in `references/patterns.md` §7 lists the high-frequency offenders. None is banned. When you meet one, ask whether it's the most precise word here or merely the first one available.

**Replace downward, not sideways.** Reach for the plainer, more concrete word — not a same-register synonym. `Crucial` → `important`, or cut it entirely. `Delve into` → `examine`. `Utilize` → `use`. A thesaurus swap at the same altitude changes nothing.

**Specificity is the highest-value edit available.** Generic → particular does more work than every other technique combined. "A complex technical problem" → "a race condition that only fired under load." Specific detail is unpredictable because it comes from the world rather than from the distribution over plausible continuations. It's also just better writing.

**But do not reach for odd words to be odd.** In technical or scholarly prose an unusual synonym reads as an error, not as voice. Precision outranks novelty. This is where naive humanizing does visible damage.

**⚠ Never let a vocabulary swap move a claim.** `Suggests` → `shows` is not a synonym substitution; it's two rungs up the ladder (E1). `Associated with` → `drives` is a different paper. When a flagged word carries epistemic weight, it isn't vocabulary — it's a claim, and it stays.

### Rhythm: vary the structure

Uniform sentence length is the most mechanically measurable defect after vocabulary, and the one writers are least able to hear in their own drafts.

**Targets are register-specific.** Get them from `references/register_profiles.md`. Conversational wants extreme variance and fragments. Scholarly wants variation inside a narrower band and no fragments at all. A methods section wants uniformity and should be left alone — procedural text is *supposed* to be metronomic.

**Break syntactic parallelism.** Three consecutive sentences opening `The [noun] [verbed]` reads as a template even when each sentence is fine. Vary the opening structure, not just the length.

**Vary paragraph length aggressively.** A two-sentence paragraph after a nine-sentence one creates emphasis for free. This is underused at every register, including scholarly.

**Prefer active voice, without mechanically de-passivizing.** `The results were analyzed` → `We analyzed the results` is an improvement. `The samples were stored at -80°C` is correct as written — nobody cares which technician opened the freezer. Passive is right when the actor is unknown, irrelevant, or when the object is the sentence's real topic.

### Discourse: connect through content

Machine text bolts paragraphs together with transitional adverbs while maintaining weak conceptual continuity. Human text does the reverse — messy connectives, strong idea threads.

**Cut formal transitional adverbs at paragraph openings.** `Furthermore`, `Moreover`, `Additionally`, `Consequently`. These are the most mechanical scaffolding available. Density limits are per-register.

**Connect through concept instead.** Pick up an idea, term, or question from the previous paragraph and reference it concretely. This is harder than dropping in `Moreover` and it's the entire difference between text that coheres and text that merely proceeds.

**Let some transitions be abrupt.** Not every paragraph shift needs signalling. Sometimes the next thought just starts.

**⚠ Keep roadmap sentences in academic introductions** ("Section 2 reviews the literature"). Reviewers expect them. See E7.

### Voice: recover what's there

Machine text is uniformly authoritative and emotionally flat. Real writing shows a mind working — doubt, emphasis, a willingness to say which finding matters and which is thin.

**Recover, don't invent.** This is the distinction that makes the technique safe. Most AI-drafted text has flattened out whatever real stance the author had. Find it and give it room. If the source says a result was unexpected, keep that. If it registers a reservation, don't smooth it into neutrality.

**What's available by register:**

| | Scholarly | Professional | Conversational |
|---|---|---|---|
| First person | `we` where the field allows | yes | yes |
| Direct assessment of one's own findings | yes, argued | yes | yes |
| Stated uncertainty | yes — it's already required | yes | yes |
| Contractions | no | house style | yes |
| Parenthetical asides | no | sparingly | yes |
| Fragments for rhythm | no | rarely | yes |
| Opening with `But` / `And` | no | sparingly | yes |

**⚠ Never fabricate a reaction, an opinion, or an experience** (E3). "That number surprised me" is enormously effective and completely unavailable unless the author actually said it. If a passage genuinely needs a human anecdote, ask for one.

**Uncertainty is not a device here.** In scholarly writing, hedges are load-bearing claims about evidence. Do not add them for texture and do not remove them for confidence. E1 and E2 govern; the voice dimension does not.

---

## Long documents

Past roughly 500 words, do not rewrite in one pass. Long single-pass generation regresses toward the same statistical defaults you're removing, because the growing context fills with your own output.

1. **Segment.** Break into 3–6 logical sections. Note each one's core claim and the invariants it carries.
2. **Rewrite independently.** Treat each section as a fresh task. Re-apply the techniques from the top rather than continuing a rhythm.
3. **Vary deliberately between sections.** If section 1 ran short and punchy, let section 2 breathe. Within register limits and honouring the per-section targets — the Methods section stays uniform regardless.
4. **Thread the concepts.** Surface style varies; the argument stays continuous. Each section picks up the previous one's thread through content.
5. **Assemble and smooth only the seams.** Read the joins. Fix what's jarring. Do not homogenize — the variation is the point, and a final smoothing pass will quietly undo it.
6. **Check invariants on the whole document**, not section by section. Citation drift happens at the joins.

---

## The two gates

Run both. They catch different failures, and a rewrite that passes one and fails the other is not finished.

### Gate 1 — Adversarial self-audit

Read your own output as a hostile reviewer. Be specific; "could be more varied" is not a finding.

1. **Length uniformity.** Any run of 3+ sentences within a 5-word band? Flag each.
2. **Parallel syntax.** Consecutive sentences sharing a grammatical shape, independent of length?
3. **Surviving vocabulary.** Words from §7 that made it through. Also anything that reads as polished-but-empty even if it's not on the list.
4. **Transition density.** Count formal transitional adverbs against the register limit.
5. **Register consistency.** Anything violating the profile — a contraction in a paper, jargon in a blog post?
6. **Flatness.** Does the whole thing sit at one pitch? Real writing shifts emphasis.
7. **Structural predictability.** Outline your output. If every section outlines identically, pattern 31 is present.

### Gate 2 — Integrity check

Mechanical first, then read for what the script can't see.

```bash
python3 scripts/check_invariants.py original.md revised.md
```

Reports differences in numbers, citations, hedges, claim-strength rungs, and glyphs. `--strict` exits 1 on any finding; `--json` for machine-readable output.

If the text isn't in files, write both versions to a temp path and run it there. Do not skip this on the grounds that the edit was light — light edits are exactly where a rounded number slips through unnoticed.

**A difference is not automatically a defect.** An author who asked you to strengthen a conclusion has authorized that rung movement. Report every finding, attribute it to the instruction that caused it, and reverse anything unauthorized. What the checker prevents is the *silent* version.

**Then read for what the script is blind to** (E6): negation, comparison direction, quantifier scope, conditionals, and where attribution boundaries fall. All of these survive a clean checker run. Never report a clean run as a fidelity guarantee.

---

## Output format

1. **Rewrite** — the edited text.
2. **Integrity check** — checker result, plus any E3/E6/E7 issues found by reading. State clean explicitly when it is.
3. **Audit findings** — brief specific bullets from gate 1, naming the dimension.
4. **Final version** — revised, both gates addressed. Omit if the first version already passed both; don't manufacture a revision to fill the section.
5. **Changes** — what changed and why. Short. Include when the author is likely to want to review or defend the edits, which for scholarly work is always.

Lead with the text. The author wants the prose, not the process.

---

## Worked example

**Register:** scholarly. **Source:**

> Great question! Here's the discussion section.
>
> This groundbreaking study serves as a compelling testament to the transformative potential of adaptive scheduling in distributed systems, marking a pivotal moment in the evolution of cluster management. Our comprehensive analysis delves into a multifaceted landscape of performance considerations, showcasing robust improvements across a range of metrics.
>
> The results suggest that adaptive scheduling may be associated with reduced median latency in our sample of 42 deployments, with a 17.3% improvement observed (Okonkwo et al., 2019). It's not just about raw speed; it's about unlocking a fundamentally new paradigm of resource utilization. These findings are preliminary; the observational design cannot establish causation.
>
> Despite challenges typical of emerging approaches, the field continues to thrive. The future looks bright. Let me know if you'd like me to expand!

**First rewrite:**

> Adaptive scheduling reduced median latency across the 42 deployments we observed. The improvement was 17.3% (Okonkwo et al., 2019), and it held across all three cluster sizes we tested.
>
> The mechanism appears to be queue-depth sensitivity rather than raw throughput. Schedulers that sample queue depth before assignment avoid the head-of-line blocking that fixed-interval schedulers accept as a cost of simplicity.
>
> These findings are preliminary. The observational design cannot establish causation, and the deployments were not randomly selected — all 42 opted into the monitoring programme, which plausibly selects for teams already attentive to latency.

**Gate 2 — integrity check:**

```
numbers      count  '42'  1 -> 2
hedges       dropped 'may' x1 · dropped 'in our sample' x1
claim rungs  dropped '2-associated' x1 · added '1-consistent' x1
citations    ok        glyphs  ok
```

Read that carefully, because it is the whole reason this gate exists. The first rewrite is better prose and a **worse paper**. The source said adaptive scheduling *may be associated with* reduced latency; the rewrite says it *reduced* latency. That is a modal dropped and two rungs climbed, and it happened while doing something that felt purely stylistic — cutting flab from an overhedged sentence. Nobody proofreading for style would catch it. The scope hedge went the same way, and `appears to` arrived as a new rung-1 verb on a mechanism claim the source stated more firmly.

**Gate 1 — audit findings:**
- *Structural predictability:* three paragraphs each running claim → mechanism → caveat.
- *Length uniformity:* two adjacent 24-word sentences in paragraph 2.
- *Surviving vocabulary:* none.

**Final version:**

> Adaptive scheduling may be associated with reduced median latency. In our sample of 42 deployments the improvement was 17.3% (Okonkwo et al., 2019), and it held across all three cluster sizes we tested.
>
> Queue-depth sensitivity, not raw throughput, is the likely mechanism. Schedulers that sample queue depth before assignment avoid the head-of-line blocking that fixed-interval schedulers accept as a cost of simplicity.
>
> These findings are preliminary. The observational design cannot establish causation, and the deployments were not randomly selected: all opted into the monitoring programme, which plausibly selects for teams already attentive to latency. A controlled comparison would need to hold that selection constant.

Re-check: `numbers ok · citations ok · hedges ok (one added: 'plausibly') · claim rungs ok · glyphs ok`. Reading pass clean on negation, scope, and attribution. The prose is still direct — the fix was not to restore the flab, but to keep the modal and the scope while cutting everything around them.

**Changes:**
- Cut chatbot artifacts, significance inflation (`testament`, `pivotal moment`), promotional vocabulary (`groundbreaking`, `compelling`), pattern-7 terms (`delves`, `multifaceted`, `landscape`, `showcasing`, `robust`, `comprehensive`), the negative parallelism, the formulaic challenges sentence, and the generic conclusion.
- **Preserved:** `17.3%` unrounded, `42`, the citation on its original claim, `may`, `associated with`, `in our sample`, `preliminary`, `cannot establish causation`.
- **Added nothing.** The queue-depth mechanism and the opt-in selection limitation came from the paper's results and methods sections. Had they not been in the source, that content would have been a question for the author, not an invention.

---

## Reference map

| File | Read when |
|---|---|
| `references/integrity_invariants.md` | **Always**, at step 2. E1–E7 and what the checker can't see. |
| `references/register_profiles.md` | Step 1. Three profiles, per-section targets, discipline exceptions. |
| `references/patterns.md` | Step 4. All 31 patterns with before/after and exceptions. |
| `references/voice_calibration.md` | Step 3, when a writing sample exists. |
| `scripts/check_invariants.py` | Gate 2. Stdlib only, no install. |

## Sources

Pattern catalog derived from [Wikipedia: Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), maintained by WikiProject AI Cleanup. The claim-strength ladder, protected-hedging categories, token-conservation approach, and fold-before-split normalization come from academic writing-integrity practice, where the failure mode of round-trip document editing — corruption by subtle modification rather than deletion — is well documented.

---

**Author:** Muhammad Rehan ([@Rohtanza](https://github.com/Rohtanza)) · MIT License · https://github.com/Rohtanza/prose-polish
