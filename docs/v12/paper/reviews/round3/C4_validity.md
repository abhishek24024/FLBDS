# C4 – Validity of the analysis, results and conclusions

**Score: 3 / 5.** The numbers are honest and reproducible, but three headline statements lean on evidence the paper itself calls faulty or too weak.

## What I recomputed (read-only scripts on `docs/v12/results/`)

All of the following reproduce exactly:
- Table 5 judge rates from `e5_analysis.json` (1.0, 1.7, 1.2, 2.2, 1.4, 1.3%). Rater columns from `e5_ratings_claude.csv` + key: 6/5/4/7/1/10 identical, 0 feasible and new, 5 rated new and all physically wrong, 8 of 10 restated solutions picked by wording.
- Section 5.4: 57 candidates split 42/10/5 (`e5_ratings_claude_qwen_candidates.csv`). Far organism vs none: +1.2, CI −0.7 to 3.4, Holm p = 1.0 (raw p = 0.38).
- Table 6 physics, from `p/r_physics_gpt-oss-120b.jsonl` + `e5p_*`: κ 0.541 (bootstrap CI 0.36–0.69), rater–rater κ 0.756 (0.62–0.88), 6.7% half-split changes, 2.8% undecided, 159/175, and 10 of 35 / 8 of 65 / 3 undecided.
- Table 6 novelty (`r3/r_compare.json`, J_both and G_graph). Table 4 and Section 5.3 (`analysis_fair.json`). Section 5.2 (`docs/v10/results_72b/analysis.md`). Section 5.6 (`n39/review.csv`: 17 wrong, 6 valid and meeting the card, 34 with prior art). The 115 development ratings = 60 + 57 − 2 overlap.
- "Below 5.8%" is correct as a **one-sided** 95% exact bound for 0/50. The two-sided bound is 7.1%.

Not reproduced: the wording-classifier CI 0.62–0.72, because I found no saved predictions.

## Strengths
- Every number I checked matches the data files (above).
- Card-level paired tests, Holm correction over three named tests (E5, earlier benchmark) and bootstrap κ CIs are all correct. The paper says outright that six base cards cannot reach significance (5.2).
- Faults are disclosed rather than hidden: the heat-exchanger gain is called uninformative (5.2), Table 4 row 3's gap is called "largely built in", and source comparisons are labelled descriptive once the judges failed (5.4).
- Section 9 says "could confirm", not "none exist".

## Weaknesses

1. **Must-fix – Abstract numbers come from a faulty benchmark.** The 24% → 55% comes from the pre-audit benchmark. Section 5.2 says that benchmark's radiative scorer ignores net cooling, and radiative panels give the largest feedback gain (+58 points; storage +17, membrane +33, heat exchanger +14). *Fix:* in the Abstract, say "on an earlier four-type benchmark". In 5.2, add one clause giving the gain without radiative and heat-exchanger cards (about +25 points from family means).

2. **Must-fix – Section 9, "the optimiser did not do significantly better".** The same benchmark lacked two limits in the optimiser, and every optimiser failure came from those missing limits (5.2). The heat-exchanger model is faulty too. This is not a fair test of the optimiser. *Fix:* "the optimiser comparison was inconclusive because of known faults".

3. **Must-fix – "No concept both feasible and new" (Abstract, 5.4, 6) is weaker than it reads.**
   - The 0/50 bound (5.8%) cannot rule out rates of 1–3%, which is where the judges put it (1.5%).
   - The 39 and 57 were picked by checks that found only 1–2 of 5 new-effect inventions, so they will miss most real positives.
   - The rater is one AI model, rating from memory against all published work. Nothing shows it would ever call a feasible new-effect concept new: there is no positive check of the rater itself.
   - The first reading of the 39 was unblinded and cited prior art from memory without checking.
   
   *Fix:* in the Abstract, add "under a strict bar (a physical effect new to the function)". In 5.4, add "this cannot exclude rates of 1–3%". In 5.6, give the web-checked second reading first.

4. **Should-fix – Table 4 row 3.** Comparing row 3 with rows 1–2 is unfair. Row 3 scores only the choice, assumes the optimiser succeeds, and the variants were selected because the optimiser solves them. *Fix:* delete "Row 3 exceeds physics feedback by 39, 19 and 40 points". Compare row 3 only with rows 4–5, which are scored the same way.

5. **Should-fix – Physics-check failure is a point-estimate call.**
   - κ 0.54 has CI 0.36–0.70, which includes the 0.6 pass mark, and it overlaps the rater–rater CI.
   - The half-split test measures 5-vote stability, but verdicts use 10 votes, so 6.7% overstates instability.
   - κ treats undecided as invalid. Treated as its own category it is 0.53; decided only, 0.59.
   - Judge vs the second rater instance is 0.49, because the two raters' invalid counts differ (35 vs 47).
   
   *Fix:* one sentence giving these facts.

6. **Should-fix – Unnamed planned tests.** E3–E4 refer to "three planned tests" without naming them. E1's "p = 0.018, not a planned test" sits among the three genus comparisons in `analysis_fair.json`. *Fix:* name the three tests per experiment in Section 4.

7. **Should-fix – "Beat eight independent attempts (38%)" (5.2) has no test.** The analysis tests BoN8 only against one attempt. *Fix:* say "exceeded", or report the paired test.

8. **Should-fix – Unmentioned pattern in Table 5.** Restated-as-known concepts were 7/10 for far organism but 1/10 for far principle (Fisher p = 0.02, unadjusted, n = 10). This bears on the main hypothesis. *Fix:* one exploratory sentence, flagged as unadjusted.

9. **Should-fix – Wording AUC.** `r_compare.json` also gives a requirement-matched AUC of 0.77. *Fix:* report it, or say why 0.67 is the right figure.

10. **Minor.** One undecided among the 35 wrong concepts is omitted in 5.5. "Range the true value probably lies in" is a loose definition of a CI. The CIs are not Holm-adjusted; say so.

E4's "did not improve" is fair: the one-organism effect is negative for all three models (−12, −6, −2). Saying so would be a modest, justified strengthening.

---
**Score:** 3/5. Numbers reproduce; three conclusions overreach their evidence.
**Top must-fix:** Abstract and Section 9 rest on the pre-audit benchmark (24%/55%, "optimiser not better"), whose radiative and optimiser faults the paper itself reports. Qualify both, and add "cannot exclude 1–3%" to the "none feasible and new" claim.
**Top strength:** Every checked number in Tables 4–6 and Sections 5.2–5.6 matches the saved data, with correct card-level paired tests, Holm correction and bootstrap κ intervals.
