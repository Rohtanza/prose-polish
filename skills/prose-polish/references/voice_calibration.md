# Voice Calibration

Without a sample, the best available output is *generic good prose* — clean, varied, unremarkable. With a sample, the output can sound like the person who is going to sign it. That difference matters more than any individual pattern fix, because an author's voice is part of their identity as a writer, not decoration on top of it.

Calibration is **personalization, not disguise.** The aim is text the author recognizes as theirs.

## Collecting samples

Ask once, plainly, and proceed without one if the author would rather not:

> If you have 2–3 pieces of your own writing, I can match your voice instead of producing generically clean prose. Optional.

**What makes a usable sample**

- 3+ samples give a reliable profile. 1–2 give a rough one — say so rather than overfitting to a single piece.
- Must be the author's own writing. Not co-authored sections they didn't draft.
- Same register as the target, ideally. A person's email voice and their journal voice are different people; calibrating a paper against their Slack messages produces something worse than no calibration.
- Same language as the target.
- Same discipline preferred, not required.

Accept pasted excerpts, files, or a pointer to earlier text in the conversation.

**Watch for a contaminated sample.** If the "sample" is itself AI-drafted, calibrating against it reproduces exactly the patterns you were asked to remove. Signs: uniform sentence length, the pattern-7 vocabulary, tricolons everywhere. If a sample looks generated, say so and ask for older writing.

## Six dimensions

Extract these, then write them down before rewriting. An unwritten profile drifts within a paragraph.

**1. Sentence rhythm.** Mean length, spread, and pattern. Does the author alternate short and long, or hold a steady pace? Record as: `mean 22, sd 8, alternates 8-word punches with 35-word complex sentences`.

**2. Paragraph shape.** Mean sentences per paragraph, and whether it shifts by section. `mean 5, range 3–7, shorter in methods`.

**3. Vocabulary and formality.** Their preferred hedges (`suggests` vs `indicates` vs `appears to`), preferred connectives (`However` vs `Yet` vs `In contrast`), reporting verbs for citations (`found` vs `demonstrated` vs `argued`), and where they sit on formality. Also note what they *avoid* — some writers never use `utilize`, some never open with `There is`.

**4. Citation integration** (scholarly and professional). Narrative ratio: how often `Smith (2024) found` versus `(Smith, 2024)`. Density per paragraph. Placement: context-setting at the paragraph head, or evidence-backing at the tail.

**5. Structural habits.** Do they open sections with a claim or with context? Do they use subheadings heavily? Signpost or jump straight in? Do they end sections with synthesis or stop at the last piece of evidence?

**6. Quirks.** The idiosyncratic things: a favourite transitional phrase, a habit of one-sentence paragraphs, parenthetical asides, semicolon fondness, a recurring metaphor domain, a tendency to define terms in dashes. These carry more identity per token than anything else and are the first thing lost in a generic rewrite.

## Applying the profile

**Replace, don't just delete.** Removing an AI pattern leaves a hole. Fill it with the author's habit, not with a neutral default. If they favour `Yet` and the draft says `Moreover`, the answer is `Yet` — not the removal of the connective.

**Match downward as readily as upward.** If the author writes `stuff` and `things`, do not upgrade them to `elements` and `components`. If they write short flat sentences, do not gift them elegant subordination. Calibration that only ever makes the text fancier isn't calibration.

**Their quirks outrank the pattern catalog** — within limits. If the author genuinely loves em dashes and uses four per page across every sample, that's voice, not pattern 14. Keep them. The catalog describes machine defaults; a documented human habit overrides it.

**Discipline convention outranks their quirks.** If a sample uses first person throughout but the target journal requires third, the journal wins. Note the conflict rather than silently resolving it.

**Integrity outranks everything.** E1–E7 are not negotiable against voice. An author whose sample shows a habit of confident unhedged assertion does not thereby authorize you to strip hedges from the current draft.

## Reporting

State the profile in two or three lines before the rewrite, so the author can correct a misread:

> From your samples: mean sentence around 24 words with wide spread, `However` and `Yet` for contrast, narrative citation about 40% of the time, sections open with a claim rather than context, and you use short one-sentence paragraphs to close an argument. I'll write to that.

If no sample is available, say so once and fall back to the register profile defaults in `register_profiles.md`.
