# Register Profiles

Most bad prose editing is good advice applied at the wrong register. "Use contractions, start sentences with *But*, add a parenthetical aside, drop a sentence fragment for rhythm" produces excellent blog copy and an unpublishable methods section. Fix the register first, then edit.

## Contents

- [Picking a register](#picking-a-register)
- [Profile A — Scholarly](#profile-a--scholarly)
- [Profile B — Professional](#profile-b--professional)
- [Profile C — Conversational](#profile-c--conversational)
- [Section-aware targets within a document](#section-aware-targets-within-a-document)
- [What every register shares](#what-every-register-shares)

---

## Picking a register

Infer from the text, then confirm if it's genuinely ambiguous. Do not ask when the answer is obvious from the document.

| Signal in the source | Register |
|---|---|
| Citations, IMRaD headings, a methods section, hedged findings | Scholarly |
| Grant proposal, thesis chapter, systematic review, conference submission | Scholarly |
| Report to stakeholders, policy brief, documentation, internal memo | Professional |
| Cover letter, executive summary, case study, whitepaper | Professional |
| Blog post, newsletter, personal essay, social copy, README intro | Conversational |
| Marketing page, talk script, forum answer | Conversational |

Register is not a quality ranking. Scholarly is not "better." Each has failure modes: scholarly drifts toward nominalization and passive fog, conversational drifts toward glibness, professional drifts toward jargon. The register determines which techniques are available, not how hard to work.

Mixed documents exist. A paper's Discussion tolerates more voice than its Methods. A README's intro is conversational while its API reference is professional. Set a base register and adjust per section.

---

## Profile A — Scholarly

Journal articles, theses, grant proposals, systematic reviews, technical reports with citations.

**Available**

- Plain verbs over nominalizations: `we measured` beats `measurement was performed`
- First-person plural where the discipline accepts it — most now do, and `we analyzed` is clearer than `the data were analyzed`
- Sentence-length variation within the ranges below
- Cutting throat-clearing, filler, and inflated significance claims
- Consistent repeated terminology (a virtue here, not a weakness)
- Direct statement of a limitation rather than hedge-stacking around it

**Unavailable**

- Contractions (except in reported speech or a quoted source)
- Sentence fragments for rhythm
- Opening a sentence with `But`, `And`, or `So`
- Rhetorical questions outside a framed research question
- Parenthetical asides in the author's voice
- Invented first-person anecdote or opinion (E3 forbids this at every register)
- Colloquialisms: `a ton of`, `kind of`, `pretty much`
- Deliberately unusual word choice for its own sake — precision outranks novelty, and an odd synonym in a technical sentence reads as an error

**Targets**

| Metric | Target |
|---|---|
| Sentence length | 12–35 words, mean around 22 |
| Consecutive same-length sentences | ≤ 4 within a 5-word band |
| Paragraph length | 3–8 sentences, varied |
| Em dashes | ≤ 3 per paper, prefer 0–1 |
| Semicolons | ≤ 2 per 1000 words |
| Formal transitional adverbs | ≤ 1 per 500 words |
| Contractions | 0 |

**The discipline exception.** A flagged term that is standard vocabulary in the target field is exempt and must not be swapped out. `Robust` in statistics (`robust standard errors`) is a technical term. `Paradigm shift` in philosophy of science is Kuhn's actual term. `Landscape` in ecology and `navigate` in wayfinding research are literal. `Significant` in a results section means *p* below threshold and cannot be softened to `notable`. When a flagged word is load-bearing terminology, leave it and move on — a false positive here does real damage.

---

## Profile B — Professional

Reports, policy briefs, documentation, memos, whitepapers, executive summaries.

**Available**

Everything in Scholarly, plus contractions where the house style permits, second person (`you`) in documentation, occasional one-sentence paragraphs for emphasis, `But` and `So` as sentence openers sparingly, and imperatives in instructional passages.

**Unavailable**

Invented anecdote or opinion (E3). Slang. Fragments as a habit rather than an occasional device. Snark.

**Targets**

| Metric | Target |
|---|---|
| Sentence length | 8–30 words, mean around 18 |
| Consecutive same-length sentences | ≤ 3 within a 5-word band |
| Paragraph length | 2–6 sentences, varied |
| Em dashes | ≤ 1 per 1000 words |
| Formal transitional adverbs | ≤ 2 per 1000 words |
| Contractions | as house style dictates |

---

## Profile C — Conversational

Blog posts, essays, newsletters, social copy, talk scripts.

**Available**

Everything above, plus: fragments for rhythm; `But`, `And`, `So` as openers at 10–15% of sentences; parenthetical asides; rhetorical questions; one-sentence paragraphs; contractions throughout; strong concrete idiom; abrupt topic shifts without transition words; the author's real uncertainty and real opinions where the source text supplies them.

**Still unavailable**

E3 holds at every register. A conversational piece under someone's byline may not contain experiences they did not have. This is the constraint people most want to break here, because fabricated anecdote is the single most effective humanizing device there is. Ask the author for a real one instead.

**Targets**

| Metric | Target |
|---|---|
| Sentence length | 3–35 words, high variance is the point |
| Consecutive same-length sentences | ≤ 2 within a 5-word band |
| Paragraph length | 1–5 sentences, aggressive variation |
| Fragments | ≥ 1 per 300 words |
| Formal transitional adverbs | 0 — use concept continuity instead |
| Contractions | throughout |

---

## Section-aware targets within a document

Rhythm should follow function. Uniformity is a defect in a discussion and a feature in a protocol.

| Section | Variation | Why |
|---|---|---|
| Title / headings | n/a | Sentence case, no gerund stacking |
| Abstract | Moderate | Factual, steady, every hedge protected under word-count pressure |
| Introduction | High | Short sentences to open, longer to build context |
| Literature review | Moderate | Steady analytical pace, short sentences for synthesis |
| **Methods** | **Low — leave it alone** | Procedural text is supposed to be metronomic. A reader following steps needs predictable rhythm. Do not inject burstiness here. |
| Results | Moderate | Short for key findings, longer for qualified description |
| Discussion | Highest | Short for emphasis, long for interpretation |
| Limitations | Moderate | Direct and unhedged about being hedged; never soften a limitation into a strength |
| Conclusion | Moderate | Specific claims only; generic uplift is pattern 28 |

---

## What every register shares

These are not stylistic preferences. They hold everywhere.

1. **All seven integrity invariants** (`integrity_invariants.md`). Register never relaxes E1–E7.
2. **Specificity beats abstraction.** A concrete noun outperforms a category noun at every level of formality.
3. **Cut throat-clearing.** `It is important to note that` is dead weight in a paper and in a tweet.
4. **One term per concept.** Synonym cycling confuses readers at every register.
5. **Match the claim to the evidence.** Overclaiming is a defect in a blog post too, it just isn't caught by a reviewer.
