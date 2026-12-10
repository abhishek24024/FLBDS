# Reviewer 2 (statistics / experimental methods)

## 1. Summary

The paper asks whether giving a language model biological inspiration helps it produce engineering concepts that are both physically feasible and new. It has two parts. In the design path, the system identifies an organism (BioCLIP 2), matches it to a requirement card and a design model, and an optimiser sets the numbers; E3–E4 compare who sets the numbers and who chooses the model, on 82 variants of 6 base cards. In the concept path (E5), Qwen2.5-72B writes 2,070 free-text concepts from five sources of inspiration. Judges score these for feasibility and novelty, and the judges themselves are tested against pre-set pass marks using restated known solutions, dated inventions and blinded ratings from an AI rater (Claude). The headline is negative. No feasible-and-new concept was found, with a Clopper–Pearson upper bound of 5.8% on 0/50 random concepts as rated by Claude. No automatic measure passed all its marks, so the biology question is left open. The paper is unusually candid, and most of its numbers reproduce from the repo. My main problems are three: verdicts were relabelled after the fact, one comparison is guaranteed by how the variants were built, and the paper mixes up which arm was tested in the thermal benchmark.

## 2. Scores (1–5)

- **Originality 4.** The far-principle control and the validation of the measures against pass marks are new for bio-inspired design evaluation.
- **Soundness of method 3.** The controls are well designed, but the E3/E4 outcome is partly fixed by how the variants were built, and the AI reference rater is not independent of the study.
- **Strength of evidence 3.** The negative claims are supported within their stated scope; the E3 "optimiser beats feedback" result is not real evidence (see M2).
- **Statistics 3.** Exact tests, Holm correction and an honest unit of analysis are good. They are undercut by a post-hoc "inconclusive" rule, unstated Holm families and an arm mismatch.
- **Clarity and self-containedness 4.** The glossary is excellent. Table 4's caption and the statistics paragraph in §4 misdescribe what was computed.
- **Honesty about limitations 4.** Very candid overall, but the amber relabelling (M1) softens two pre-registered failures.
- **Related work 3.** Adequate for a 6-page paper. (Not my focus.)
- **Reproducibility 4.** Data, keys, checksums and scripts are all in the repo. Every number I recomputed matched (§8).

## 3. Recommendation

- **Venue/workshop:** borderline. It becomes weak accept once M1–M3 are fixed; all three are text and table fixes, not new experiments.
- **IP course:** good, bordering on excellent for rigour and candour.

## 4. Strengths

- The unit of analysis (base card) is declared, and the paper correctly says that 6 units cannot reach significance. Base-card numbers replace the pooled variant numbers in the text.
- Exact paired sign-flip tests, with a t-interval for 6 units instead of a percentile bootstrap. The paper notes that the bootstrap is too narrow here.
- The 0/50 result is correctly bounded with Clopper–Pearson (5.8%). The bound is correctly scoped to "what this rater would call", and the paper does not put a bound on the selected sets (0/57, 0/39).
- Ratings were committed by checksum before scoring. Held-out sets were used once. Agreement between rater instances is reported as a reference.
- Source comparisons in E5 are explicitly downgraded to descriptive because the measure failed. That is the correct logic.

## 5. Must fix

**M1. Table 6 and §5.5: the "inconclusive" (amber) category is post hoc, undisclosed and applied asymmetrically.**
- In the protocol (`docs/v12/experiments.md`, E5-P pass marks and E5-R3 results), κ 0.54 and AUC 0.668 are both marked in bold as **fails**. The κ mark reads "≥ 0.6 (bootstrap 95% interval reported)": the decision is on the point estimate.
- The paper relabels both as amber, "pass mark inside the 95% CI". That softens two pre-registered failures.
- The same rule is not applied to rows that pass:
  - 159/175 = 90.9% against ≥ 90% has a Clopper–Pearson CI of 85.6–94.7%, which contains 90.
  - 4/46 (CI 2.4–20.8%) and 3/46 (1.4–17.9%) against ≤ 10% both contain 10%.
  - 0/10 incremental inventions against ≤ 1 of 10 has an upper limit of 31%.
- **Fix:** report κ and AUC as fails, as pre-registered. If an "inconclusive" band is wanted, say it was added after scoring and apply it to every row, including the passes. Under that rule, the physics check would pass none of its marks with confidence.

**M2. §5.2 and Table 4: the optimiser rows are not optimiser runs, and the (d)-versus-(b) comparison is largely fixed by how the variants were built.**
- In `scripts/v12/analyse_v12_fair.py` (`e34`), the outcome for (c) and (d) is `y = choice == feasible_models[0]`. The optimiser is not rerun.
- The value is 1 whenever the model picks the design model on which the optimiser succeeded while the variants were being built (two seeds). Row (d) is therefore choice accuracy, with optimiser success fixed at 100%.
- Rows (e), (f) and "optimise every model" are lookups or constants. (f) is set to 0.5 per variant, and "optimise every model" is set to 1.0. They are not "328 runs per cell".
- So "the optimiser beat physics feedback by 35/11/35 points" compares choice accuracy with choice accuracy times the language model's success at setting numbers, and the optimiser is guaranteed to succeed. The sentence "they favour it by construction" understates this.
- **Fix:**
  - Rewrite Table 4's caption so it says which rows are computed and which are runs.
  - State that optimiser success given the right choice is 1 by construction.
  - Either drop the (d)-versus-(b) contrast or rerun the optimiser with fresh seeds.
  - Move the "optimiser helps" claim in the abstract onto the thermal benchmark alone.

**M3. §5.2 and abstract: the thermal benchmark mixes up arms, and one planned test is not reported.**
- In `docs/v10/results_72b/analysis.md`, the planned test "optimiser against physics feedback" is **OPT** (feedback, then optimiser; 66.0%, 144 runs) against L3: +11.1 points [−4.2, +26.4], Holm p = 0.370.
- The paper quotes 68% "with the optimiser alone (96 runs)", which is the OPTONLY arm (67.7%). OPTONLY minus L3 would be +12.8 points, not +11.
- "All 49 of the optimiser's failures" are OPT's 49 failures (144 − 95). OPTONLY had 31 failures out of 96.
- The Holm family had three planned tests. The third, L3_BIOMATCH against L3_BIOMISMATCH (an organism that matches against one that doesn't), was +2.8 points, Holm p = 0.56. It is not reported, although it bears directly on RQ3/RQ4.
- **Fix:**
  - Report the tested arm (66.0%) alongside the number of runs, or test OPTONLY.
  - Attribute the 49 failures to the correct arm.
  - Report the biology planned test and name the three-test Holm family.

**M4. §4, unit of analysis and Holm families.**
- §4 says "the unit of analysis is the base card". In fact the units are species (E1, n = 52), requirement cards (E5, n = 23; thermal benchmark, n = 48, clustered 12 per family) and base cards only for E3/E4.
- No Holm family is named anywhere. "None survives Holm" is true only if a family has at least 2 tests: one planned test at p = 0.031 would be significant. The analysis code computes no Holm correction for E3/E4 at all.
- **Fix:** give the unit and the Holm family for each experiment, in one sentence each. Say that, after correction, E3/E4 had zero power to reach significance by design.

## 6. Should fix

- **§5.4, style AUC.** "AUC 0.67–0.77" sits in the paragraph about the *original* judges, but those values are after rewriting. The original judges saw unrewritten text, for which the AUC was **0.905** (`r3/r_compare.json`, `style_auc.before_rewrite`). Table 6 also leaves out the requirement-matched AUC, 0.768, which is a clear fail. Report 0.905 for the original check and both 0.668 and 0.768 in Table 6.
- **§4, "275 blinded ratings".** The 115 development ratings are 60 blinded plus 57 Qwen candidates minus 2 that overlap. The 57 were rated **unblinded** (§5.4). Say "275 ratings, 218 blinded".
- **Omitted pre-registered rows.**
  - E5-R3's "shared physics check against the rater, κ ≥ 0.6" was 0.26, a fail.
  - E5-P's "undecided ≤ 5%" was 2.8%, a pass.
  - Either add both to Table 6 or say in a footnote that rows were left out.
- **Reference rater asymmetry.** The second rater instance is significantly stricter: 47 against 35 invalid, with all 12 disagreements in one direction (exact McNemar p = 0.0005). The judge's κ against the second rater is 0.49 (`p/physics_check.json`). Report both and note that κ 0.76 hides a difference in how severe the two raters are.
- **κ and undecided handling.** κ is 0.541 with undecided counted as invalid (pre-registered), 0.585 on decided cases only, and 0.574 with undecided counted as valid. State this, because the choice moves κ to within 0.02–0.06 of the mark.
- **Judge against rater gap.** Support "still short of 0.76" with a paired bootstrap. I get Δκ = 0.22 (95% CI 0.02–0.41), which is just significant.
- **Rater sensitivity is unknown.** The 0/50 bound means little unless the rater can recognise an innovation. Run the rater blind on the 5 held-out new-effect dated inventions and report how many it calls new.
- **Blinding check.** In the 60-concept sheet, the rater guessed 8 of 10 controls correctly (`e5_ratings_claude.csv`, `guess_known_solution_control`) and flagged 2 titles as seen before. The paper says one was on the sheet. Report both.
- **Power for E5.** The CI half-width for far organism against none is about 2 points, so the minimum detectable effect is about 3.4 points after Holm, roughly a tripling of a 1% base rate. Say so. Even a valid measure could only have detected a large biology effect.
- **Table 6, J's undecided counts.** J had 3 undecided new-effect inventions and 5 undecided rater-known concepts, but only G's undecided count is shown. Show both.

## 7. Nice to have

- **§5.1:** say that the −6.6 points is a mean over species. The pooled photo difference is 5.6 points (96.7 against 91.1).
- **Table 5:** "identical to prior art" is 7/10 for the far organism against 1/10 for the far principle (Fisher p = 0.02, uncorrected, one of many possible pairs). Either comment on it as exploratory or say nothing should be read from it.
- **§5.3:** mention the 72B's position bias (it chose the first-listed model 81% of the time with no source), and explain how balancing the order removes it.
- **§5.2:** give t-intervals for every (d)-versus-(b) contrast, not only the 32B, or none of them (see M2).

## 8. Recomputations and claims check

**Recomputations (all matched unless noted):**
- **Clopper–Pearson 0/50, one-sided 95%:** 5.82%, which matches. The 50 concepts come from 50 distinct sessions on 21 cards, so clustering is negligible.
- **Minimum two-sided sign-flip p with 6 units:** 2/64 = 0.031, which matches.
- **E3 base-card differences from `analysis_fair.json`:**
  - (d) − (b): +35.5, +10.7, +35.3, which matches.
  - (d) − (f): −8.7, +6.4, +15.7, which matches.
  - Organism against none (72B): −13.4; nature sentence against none: +10.7 and +6.4. Both match.
  - t-CI for the 32B (d) − (b): −28.5 to +49.8, which matches "−29 to +50".
- **Held-out physics κ from the raw CSVs and judge JSONL:** judge 0.541 (bootstrap 0.36–0.70); raters 0.756 (0.62–0.88); 10 of 35 wrong concepts passed; 8 valid concepts failed and 3 left undecided. All match.
- **159/175:** 138/151 controls plus 21/24 inventions, which matches.
- **E5:** 1.5%, 1.3% and κ 0.162 match. Far organism against none is +1.21 [−0.7, 3.4], raw p 0.376, Holm 1.0, which matches.
- **C1:** 27/39 agree; κ recomputed from the marginals (23/16 against 17/22) is 0.398, which matches. Counts 14 + 29 − 4 = 39 match.
- **Validation set sizes:** 2,245 = 2,070 + 151 + 24, and 275 = 115 + 60 + 100. Both match.
- **Thermal benchmark:** 24.3%, 54.9% and 67.7% match. The +11 points and the 49 failures belong to the OPT arm, not OPTONLY: **mismatch** (M3).
- **AUC:** 0.668 matches. The §5.4 attribution is wrong (0.905 before rewriting).

**Claims check:**

| Claim | Supported? | Why |
|---|---|---|
| LMs set numbers poorly; feedback +31 points | Yes | Thermal benchmark, Holm p = 3×10⁻⁵, positive in all 4 families |
| Optimiser beats feedback (E3) | No | Fixed by how the variants were built (M2); the thermal planned test is not significant |
| Organism fixation 96–100% | Yes | Direct counts; descriptive |
| Biology does not improve choice | Partly | No power with 6 base cards; the planned biology test in the thermal benchmark is unreported (M3) |
| No feasible-and-new concept | Partly | Holds within the scope stated; the rater's sensitivity is never tested |
| Bound of 5.8% | Yes | Correct, and correctly scoped |
| No automatic measure passes | Yes | Stronger than stated: κ and AUC are fails, not "inconclusive" (M1) |
| Physics check κ 0.54 vs 0.76 | Yes | Paired Δ 0.22 (0.02–0.41); depends on which rater is the reference |

## 9. Questions for the author

1. Was the "pass mark inside the CI = inconclusive" rule written down before scoring? If not, why apply it only to rows that fail?
2. Why was the optimiser not rerun in E3/E4 with fresh seeds? What is its success rate on the correct model with new seeds?
3. Why is the planned BIOMATCH-against-BIOMISMATCH test missing from the paper?
4. How does the rater score the 5 held-out new-effect inventions when blind?
5. Which Holm family does "none survives Holm" in E3/E4 refer to?
