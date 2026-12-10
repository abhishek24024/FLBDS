# Experimental-design review: experiments.html (v12 companion)

Scope: every experiment in `docs/v12/paper/experiments.html`, checked against `docs/v12/experiments.md`, `docs/v10/findings_log.md`, `scripts/v12/run_e3_e4_blind.py`, `scripts/v12/build_variants.py`, `flbds/v10/runner.py`, `flbds/v11/certify.py`, `docs/v12/novel_concepts_reading.md` and the paper. The criterion used throughout is the author's: hold everything constant and vary one or two things, with a cited reason.

## Global

- **"Same in every experiment" box is wrong in four places.** (a) The language model in the design path is not constant: E3 Part A uses Qwen2.5-72B, and E3 Part B and E4 vary it (7B/32B/72B). (b) The judges are not shared. phi-4 appears only in E5, gpt-oss only in E6–E7, and the E2 pilot was scored by a Qwen2.5-72B judge (experiments.md, E2 pilot). (c) There is no single optimiser setting. E3 Part A used `flbds/v10` (maxiter 30, popsize 10, linear scale), while the E3B/E4 variants were certified with `flbds/v11` (popsize 20, maxiter 40/80, log scale for wide ranges; `build_variants.py` L101–107). experiments.md L52 itself says "The pilot used a linear scale." (d) Repeats are not uniformly 3: E3 Part A's optimiser-alone row has 2, E3B/E4 have 4, E7 takes 10 votes, and BioCLIP runs once. Replace the box with a per-experiment line of models and settings.
- **The opening sentence ("everything the same except one or two things") does not hold for the close reading or for E7's old-vs-new check.** Each bundles several changes (see below). Either call these "checks", or list every difference.

## E1 (recognition)
- **Control:** mostly clean. However, "Kept the same: a list of 181 candidate names" is false for the "asked openly" condition. Two factors are being varied: who names the organism, and whether a list is given. Say so.
- **Shows:** the "may have been trained on iNaturalist" caveat does more than make the rates optimistic. It biases the comparison itself in favour of BioCLIP. Say that the +14.7 genus gap may be inflated. Also, the 6.6-point result is exploratory (the paper says so); the companion does not.
- **Reason and citations:** fine.

## E2 (known use, pilot)
- **Control:** the kept-constant list leaves out the scorer. A Qwen2.5-72B judge did a loose keyword match, not the three-part rule; there were 3 repeats and one photo per organism. Photo vs name is a fair manipulation for separating memory from perception. State that this is the reason the contrast was made.
- **Shows:** "which E1 then fixed" overclaims. E1 showed that BioCLIP names organisms better. E2 was never rerun with BioCLIP names, so it is untested whether known-use recall improves. Change this to "which E1 addresses".

## E3 Part A (benchmark)
- **Confound 1: feedback is confounded with budget.** Physics feedback gets up to 3 repairs, about 2.8 times the tokens of one attempt (384 vs 135 tokens per run). The control that addresses this exists in the logs but is not reported. Best-of-8 independent samples reached 38.2% against 54.9% for feedback. In the allocation study, 3×8 repairs reached 70.8% against 41.0% for 24 one-shot attempts (`findings_log.md` L66–87). Report one of these; without it, "+31 points" could just be "more tries".
- **Confound 2: one "matching" organism does not match.** The organism-match factor is compromised: the phase-change-storage "matched" card is elephant-mud evaporation, not latent storage (`findings_log.md` L32). That affects a quarter of the cards behind "+2.8 points".
- **Unstated constants.** The language model was given the design model in every condition (experiments.md L225). As written, the row "Optimiser alone, told the right design model" implies the others were not told. The optimiser-alone row comes from a separate CPU run with 2 seeds.
- **Why vs Shows.** The Why asks "whether the language model is needed at all", but the Shows never answers it. The answer is in the data: optimiser alone vs language model plus optimiser was +1.7 points, p = 0.44.
- **Simplicity.** "Part A: earlier benchmark" clashes with "We rebuilt the test fairly". Name it "rebuilt benchmark (48 cards; cards that random designs pass easily were rejected)".

## E3 Part B (design-model choice)
- **The numbers contradict the table.** The table is pooled, and pooled differences from random are −6.4, +7.6 and +13.7. The text says "9 worse … 6 and 16 better", which are the base-card means (paper §5.2). Say which is which.
- **A false statistical claim.** "With 6 base cards no difference can be significant" is wrong: the exact sign-flip minimum is p = 0.031. The correct statement is that no test can survive Holm over 3.
- **Measurement differs between rows.** Rows 1–2 are scored by the design model; rows 3–5 by lookup. The footnote discloses this, which is good. But "Language models set numbers poorly even with feedback" is confounded with choice in Part B, because a wrong choice fails whatever the numbers. Report feasibility given a correct choice, or rest this claim on Part A only.
- **The prompt is not constant.** Rows 1–2 add variable ranges and ask for numbers (`run_e3_e4_blind.py` L76–97). List this under Changed.
- **Rows 4–5 are not runs.** The 50.0% is the expected value by construction. Say so.
- **Why:** no citation is given for comparing the language model against trivial rules. The protocol's own reason (a lookup table beat language models in TRIZBench) belongs here.

## E4 (organism as source)
- **"The optimiser sets the numbers" is not what happened.** As in E3B, every row is scored by lookup against how the variant was built; the optimiser was not rerun (paper §5.2). E4's feasibility is therefore exactly choice accuracy. Add the E3 footnote.
- **Control:** source order and design-model order are balanced by seed, and no prompt depends on the answer. This is good design and deserves one line. The pooled "One organism (average of the two)" hides the matched and mismatched arms. Show both, since the Why is about whether the organism leads to the right model.
- **Why:** the engineered-analogue condition has no stated reason. Wilson et al. (2010) compared biological with engineered examples; cite them for it.
- **Shows:** justified.

## E5 (concepts)
- **Unstated confound: partial blinding.** Concepts name biology in 54% of nature-sentence, 30% of far-organism, 18% of known-organism and 7% of no-source concepts (experiments.md L403), so neither the judges nor the rater were fully blind to source. State this. Also state that prior art is retrieved per concept (10 pool + 4 Crossref), so it varies with the concept text.
- **Shows:** justified and appropriately limited. Simplify "probably below 5.8%" to "95% upper bound 5.8%". Add that the rater had already seen the titles of the 31 judge-passed concepts.
- **Why:** good. Optionally balance Fu 2013 and Chan 2015 with Chan et al. 2011 (J. Mech. Des. 133(8):081004; verified via Crossref), where far analogies did help.

## E6 (novelty check)
- **"Changed: Method" understates the difference.** J and G also differ in corpus (14 papers against 18,980) and in development effort: G was revised over three rounds, while J was frozen in round 3 (experiments.md L505). Both also share the old one-question physics gate, which belongs under "kept the same".
- **The judge and the rater saw different inputs.** Judges see the ~30-word rewrite without the card's numeric targets; the rater read the original text (paper §5.5). This is a confound in every agreement row.
- **Selective table.** The pre-registered physics row (κ ≥ 0.6, result 0.26) failed and is omitted. Readers of "pass marks written down before scoring" will assume every row is shown.
- **Shows contradicts the table.** "G … failed because three old inventions … stayed undecided" ignores that G also fails the style row shown just above, and the physics row. "Patents would likely fix this" is untested; change it to "might". Give the denominator: right on 12 decidable of 15.
- **Also worth one line:** J with gpt-oss alone passed the new-effect row (3 of 5) but called 30% of known concepts new.

## E7 (physics check)
- **Not one change.** The old and new checks differ in prompt isolation (no papers), question decomposition, sampling (temperature 0 against 0.7), and voting. The κ gain cannot be attributed to any single one of these. Say "the bundle".
- **Input confound.** As in E6, the judge has no numeric targets but must answer the size question, while the rater had the numbers. gpt-oss's most common "no" is to size (experiments.md L653).
- **Reference not independent.** The five questions were derived from the rater's own failure categories ("the five ways a mechanism fails in my ratings so far"), which favours the new check over the old one when both are scored against that rater.
- **Shows: "better than the old one".** The two κ intervals overlap (0.36–0.70 against 0.21–0.55) and no paired test was run. Say "higher (0.54 vs 0.38; no paired test)". The development set (0.49 vs 0.34) agrees in direction, so it is fine to mention.
- **Why.** The real trigger is missing: the E6 physics check was unstable (7% of verdicts flipped between identical runs) and failed κ. Zheng et al. (2023) is the right citation for counting split votes as ties (as the paper uses it), not for run-to-run variance. For majority voting over samples, cite Wang et al. 2023 (self-consistency, ICLR).

## Close reading (39 concepts)
- **Not a controlled comparison.** Three things differ between the readings: rater instance, blinding, and web search. Call it a check and list all three.
- **The table does not sum to 39** (23+9 and 17+6). Add a "sound but difficult / misses card" row. The first reader's own file says "an opinion, not a measurement … do not quote these counts as results" (`novel_concepts_reading.md` L5). Reflect that.
- **"Agreed that none is new" overstates.** The second reader was unsure on 5 (all physically wrong). The correct statement is that neither found a feasible new one, and the 5 without cited prior art were physically wrong (the paper says this; the companion omits it). Also state that the selection used the old one-question physics verdict (κ 0.26).

## Audit of design models
- **"Changed: design model" is forced.** This is a validity check of each model against a reference, and the reference differs per model. Rename it, and move it before E3. It ran on 23 Nov, before E3B/E4 on 26 Nov but after E3A.
- **The Shows stops short of its own Why.** The Why says every E3–E4 "feasible" depends on these models. The Shows should then say that of the four E3B/E4 models, only storage was independently checked, the radiative-cooling check reused the same equations, and the lattice and honeycomb panel models are unchecked (45 of 82 variants). It should also state that E3A ran before the fixes. Report the reflector's 20 remaining false fails as well.

## Must fix
1. **"Same in every experiment" box.** Problem: it is false (language models and judges vary by experiment, the v10 and v11 optimiser settings differ, and repeat counts vary). Fix: a per-experiment model/settings line.
2. **E3 Part A.** Problem: feedback is confounded with extra attempts and tokens; the "matched" PCM organism describes evaporation; "LM given the design model" is unstated. Fix: report Best-of-8 (38.2%) or 24×1 (41.0%) as the budget control, disclose the PCM mismatch, and list the given design model under Kept the same.
3. **E3 Part B Shows.** Problem: "9 worse / 6 and 16 better" contradicts the pooled table (−6/+8/+14), and "no difference can be significant" is false (minimum p = 0.031). Fix: label the numbers as base-card means and write "none can survive Holm".
4. **E4 Kept the same.** Problem: "the optimiser sets the numbers", but every row is scored by lookup. Fix: add the E3 footnote and state that feasibility here equals choice accuracy.
5. **E6 and E7.** Problem: judges saw the rewrite without numeric targets while the rater read the original. Fix: list this under Changed/Kept, and note its effect on the size question and on κ.
6. **E6.** Problem: "Changed: Method" hides corpus size and unequal development rounds; the failed physics pass-mark row is omitted; the Shows says G failed only because of old inventions, though the table shows a style failure. Fix: list the corpus and the rounds, add the physics row, and correct the Shows.
7. **Audit Shows.** Problem: it does not state the consequence for E3–E4. Fix: say that only storage was independently checked among the E3B/E4 models, and that lattice and honeycomb (45 of 82 variants) are unchecked.
8. **Close reading.** Problem: three simultaneous differences are presented as one; the rows do not sum to 39; "agreed none is new" ignores 5 "unsure". Fix: relabel it as a check, add the missing row, and state that the 5 unsure were physically wrong.

## Should fix
1. **Intro.** Problem: the "one or two things" claim. Fix: qualify it for E7 and the close reading.
2. **E1.** Problem: the list is not constant across conditions, and the iNaturalist contamination favours BioCLIP. Fix: state both, and mark the result exploratory.
3. **E2 Shows.** Problem: "which E1 then fixed" is untested. Fix: "which E1 addresses".
4. **E3 Part A.** Problem: the Why asks whether the language model is needed but there is no answer, and the "earlier/rebuilt" label is confusing. Fix: add optimiser alone vs language model plus optimiser (+1.7, p = 0.44) and the 2-seed separate run; rename the part.
5. **E3 Part B.** Problem: "set numbers poorly even with feedback" is confounded with choice, and the prompt differs between rows. Fix: report feasibility given a correct choice; list the prompt under Changed; cite TRIZBench in the Why.
6. **E4.** Problem: the matched and mismatched arms are hidden, and there is no reason for the engineered analogue. Fix: show both arms; cite Wilson 2010.
7. **E5.** Problem: blinding is partial. Fix: give the biology-word rates; write "95% upper bound 5.8%".
8. **E6 Shows.** Problem: "Patents would likely fix this". Fix: "might"; give 12/15 as decidable.
9. **E7.** Problem: "better" has no paired test; the check was built from the rater's own failure types; the Why omits the E6 instability; the Zheng citation is misused. Fix: soften, disclose, add the trigger, and cite Wang et al. 2023 for voting.
10. **Audit.** Problem: the "Changed" framing and its placement. Fix: rename it a validity check and move it before E3.
