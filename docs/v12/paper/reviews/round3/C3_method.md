# C3 Review: appropriateness and rigour of the research method

**Score: 2 / 5.** The controls are well chosen, but the reference standard, the units of analysis and the validation sets are too weak to answer the questions asked. Several method details in the text also differ from what the code does.

## Strengths
- **Far principle (Sec. 4, "Hypothesis and controls").** Showing the same mechanism with the biology removed separates "biology helps" from "any distant idea helps". In `e5_generate.py`, far organism and far principle share one random draw per card and repeat, and their lengths match (26.7 vs 27.0 words on average). This is the paper's best design idea.
- **Negative controls and pass marks set in advance (Table 6).** Restated known solutions, dated inventions, held-out sets used once, and stopping when a measure fails are more rigorous than anything in Table 1. Reporting the wording-AUC failure against itself is honest.
- **E3 baselines (Table 4).** The fixed-rule and random rows, and the remark that row 3's lead is "largely built in", are the right baselines.

## Weaknesses

1. **must-fix: the reference rater cannot validate the judges (Sec. 4, "Reference ratings"; Sec. 7).** Claude designed the protocol and also gave the reference ratings. `e5p_rating_rubric.md` is the judge's physics prompt (`r_common.PHYSICS_QUESTIONS`), copied word for word down to its examples ("a magnet does not hold aluminium"). So E7 measures how far gpt-oss agrees with the author of its own prompt. The κ = 0.76 is two copies of one model working from one rubric. Even so, the copies differed by 12 points on the share they called physically wrong (35 vs 47 of 100). Judge agreement with the second copy was κ = 0.49 (`p/physics_check.json`), and the paper does not report it. **Minimum fix:** 2–3 engineers rate, blind, the 100 held-out physics concepts and the 60 held-out novelty concepts, with the card's numbers in front of them (about 6 hours each). Also have them confirm the new-effect/incremental label of each of the 15 dated inventions. Report human–human, human–Claude and judge–human κ, and re-score Table 6 against the human majority. Until then, delete "blinded AI reference ratings" from Table 1's claims.

2. **must-fix: nobody judged a concept against the card's numbers (Sec. 5.5; Table 2, "Feasible").** The paper says the judges saw only the title and statement "while the rater read the full text". But `e5_blind_sample.py`, `r3_blind_sample.py` and `e5_score.py` all give everyone, rater included, `title + statement` only. Only the generator saw the targets. "Judged to meet its card" and the "size" question cannot be judged without them. Rate again with the numbers shown (this can be combined with fix 1), or describe it accurately.

3. **must-fix: the unit of analysis is not independent (Sec. 4, Data; Table 3).** The 23 cards are 8 groups that share one variable set: 3 radiative/PCM, 2 heat exchanger, 3 structural, 3 riblet, 3 adhesion, 2 wetting, 3 optics, 2 membrane, 2 fog. Many statements name the known solution, e.g. P-OPT-02 "structural-colour coating" and P-FLD-01 "film … by micro-replication". E3–E4's 6 base cards are only two design choices (radiative vs PCM, honeycomb vs lattice). Their 82 variants are unbalanced (7–20 per base card), and the structural design types were never audited. Pair tests over the 8 groups (or use a mixed model), and say that E3–E4 test two choices.

4. **must-fix: the far organism is a random, mostly irrelevant hint (Sec. 4).** `far()` draws any organism with a different effect tag and never checks that its effect could serve the card at all. Hooks for radiative cooling is one example. "Far organism vs far principle" therefore compares two irrelevant hints, which favours a null result. Use far organisms whose effect is compatible with the card (Fu et al. [8]), or state this limitation.

5. **must-fix: the dated-invention test leaks (Sec. 4; Table 6).** Retrieval is limited to papers published before each invention, but the judges were trained after 1996–2008 and the J prompt asks for any "known" product. So J's 1 of 5 measures memory, which is the confound the paper itself raises when citing [16]. Report J without the memory field on dated items, and state the leak.

6. **should-fix: validation sets too small to decide pass/fail (Table 6).** With 5 new-effect inventions, a method with a true 60% hit rate fails "≥ 3 of 5" about 32% of the time. A κ of 0.54 with CI 0.36–0.70 is consistent with passing. Either judge pass marks on the CI or describe these as underpowered. The 0 of 50 result (upper bound 5.8%) cannot detect source differences of 1–3 points. Say so in Sec. 5.4.

7. **should-fix: blinding is partial.** Of the "blind" rows, 9/60, 16/60 and 15/100 name an organism or say "nature". Report this count, or redact before rating.

8. **should-fix: headline numbers come from code that has since been fixed (Abstract; Sec. 5.2).** The 24%/55% figures and the planned tests come from the pre-audit v10 benchmark, whose heat-exchanger model is known to be faulty. Rerun it, or label it "pre-audit, 4 design types" in the abstract.

9. **should-fix: small mismatches with the code.**
   - "Repeat" (Table 2): in E5 the seed also changes which organism is shown (`source_block`), so a repeat is not "the same run".
   - "Six concepts were required" (Sec. 7): the prompt says "at most 6".
   - The SAPPhIRE order differs between Sec. 2 (effect, input, phenomenon) and Table 2 (effect, phenomenon, input). The code follows Table 2.
   - Not recording the rater's model version makes the reference ratings impossible to reproduce.
   - The Sec. 5.2 benchmark code is in `docs/v10`, not `scripts/v12`. Say so.

## Summary
- **Score:** 2/5. The controls are good, but they are scored against a reference that is neither independent nor blind to the card's numbers.
- **Top must-fix:** 2–3 human engineers rate the held-out sets blind, with the card's numbers shown, and Table 6 is re-scored against them (the AI rater wrote the judge's prompt word for word).
- **Top strength:** the far principle, together with restated known solutions, dated inventions and pass marks set in advance.
