# Round 5, reviewer F1: research method (3) and validity of analysis and conclusions (4)

**Scores.** (3) Method: **3/5**. (4) Validity: **3/5**.
**Verdict.** The numbers are almost all accurate and the negative headline is supported. One unplanned E5 result is read the wrong way round and then repeated in the Discussion. The E3b "choice" result rests on variants whose right answer hardly changes within a card.

## What I recomputed (read-only scripts on `docs/v12/results/`, `docs/v10/results_72b/`, the key files)
**Reproduced exactly (or to rounding):**
- **Abstract and 5.4:** 2,070 concepts (345 sessions × 6); 0 of 110 feasible and new (50 + 60 blind); one-sided bound 2.69% → 2.7%; all 10 rated new are physically wrong; judges give 6 to several of them; Table 5 rater column 14/11/11/16/5/10; Fisher 16/22 vs 5/22 p = 0.0022; 57 Qwen candidates → 42 known / 10 wrong / 5 off-card; 8 of 10 restated picked by wording; judges 1.5%, κ 0.16, far vs none +1.2 (CI −0.7 to 3.4, Holm p = 1.0).
- **Table 4 and 5.3:** all nine cells, 54.9% and 50.0%, −6/+8/+14 points, 96–100% (7B 77–80%), the ranges 44–64 / 42–70 / 45–53 / 51–59, −12 and +6 points.
- **5.2 (E3a):** 24%, 55%, +31 points (Holm p = 3e-5), 38%, 66%, +11 (CI −4 to +26, p = 0.37), 68%, +2.8 (p = 0.56); 37.5% → 62.5%; all 49 optimiser failures pass the screen and fail the final scoring.
- **E1 and E2:** 96.7, 84.0, 83.1, 61.8, 91.1, p = 0.018 (raw, correctly labelled unplanned); 71% and 100% (`docs/v11/results/pilot_analysis.json`).
- **Table 6 and 5.5:** 1/5, 0/10, 4/46, 0/151 (judge method); 2/5, 0/10, 3/46, 1/151 (index method); κ 0.38 / 0.54 (0.36–0.70), 0.76 (0.63–0.88); 6.7%, 2.8%, 159/175; 10 passed of 35, 8 failed and 3 undecided of 65. Undecided years 1973–1997 are correct. I re-ran the wording classifier and got AUC 0.668, bootstrap CI 0.62–0.71.
- **5.6:** 39 = 14 + 29 − 4; κ 0.40 (27 of 39 agree); 23/9 and 17/6; 5 "unsure" all physics 0.
- **Section 7:** 35 vs 47.

**Could not reproduce from the data:** the audit counts (4,400 designs; 241 of 498); "4 of 11 audited, 2 independently"; the heat exchanger's "about 100 times the surface area"; "all 15 effect tags correct" (stated only in `experiments.md`); "10 collected + 4 searched" papers per concept; Table 6's upper CI limit 0.72 (I get 0.71, a bootstrap-seed difference).

## Strengths
- **The numbers are accurate.** Almost every number traces to a file, and the pass marks for R3 and E5-P were committed before scoring (`bb9db1b`, 28 Nov; E5-P rules on 4 Dec), with the one leaked held-out number disclosed in the companion file.
- **5.5 / Table 6.** Failures are reported as failures, held-out sets were used once, and judge–rater κ is shown next to rater–rater κ.
- **5.2.** The E3a optimiser result is honestly called inconclusive because of the known design-type faults.

## Weaknesses
1. **Must-fix: 5.4 and Section 6 misread the unplanned E5 comparison.**
   - By source, "identical to prior art" is none 14/22 and far organism 16/22 (Fisher p = 0.75). The far principle is the outlier: 5/22 against none, p = 0.014. Far-principle concepts were also physically wrong far more often: 8/22, against 2/22 for the far organism and 4/22 for none.
   - So the data show that the far principle moved concepts away from prior art, mostly toward wrong physics. They do not show that the organism pulled concepts toward it.
   - "Toward its known use" (Section 6) is also wrong by construction: a far organism's known use serves a *different* function from the card.
   - The far-principle text is not just the organism with the biology removed. `PLAIN` in `e5_generate.py` also drops technical cue words: "Cassie state" becomes "trapped air", and "counter-current heat exchange" and "thin-film interference" are reworded. That is a second confound.
   - **Fix:** in 5.4, write "far-principle concepts were less often identical to prior art than any other source (5 of 22, against 11–16) and more often physically wrong (8 of 22)". In Section 6, delete "and, in one unplanned comparison, in E5". Add "and its technical terms" to the last Limitations sentence.
2. **Must-fix: the E3b choice result (Table 4 row 3; 5.2 "8 and 14 points better").** Within a base card the right design type hardly varies:
   - P-THM-03: PCM storage in 18 of 18 variants;
   - P-THM-01: radiative in 9 of 10;
   - P-THM-02: radiative in 8 of 9.

   The 72B's lead over random comes entirely from these three thermal cards (0.93, 0.75, 0.79). On the three structural cards it scores 0.47–0.50, which is chance. A fixed preference for one design type per card would score the same. **Fix:** add one sentence: "On the three structural cards no model beat chance; on the thermal cards one design type was right in 35 of 37 variants, so a preference, not a choice, can explain the gain."
3. **Should-fix: Section 6, "about half (13 of 23)".** No code or file gives this count. My own reading of `problems.py` finds 9 cards that clearly name the principle (FLD-01, ADH-01, ADH-02, WET-01, OPT-01, OPT-02, MT-01, MT-02, THM-05) and 8 arguable ones, so 13 is defensible but subjective. Also, the generator sees every numeric variable name (P-THM-01 lists both radiative and PCM variables). **Fix:** write "by our reading, 13 of 23 (list in the repository)".
4. **Should-fix: 5.2, "most of the gain was on radiative panels".** It was 0.58 of 1.22 summed family gains, i.e. 48%. **Fix:** "the largest part".
5. **Should-fix: Table 6, wording row.** It omits the requirement-matched AUC of 0.77, which is the fairer and worse figure. **Fix:** add "(0.77 with requirements matched)".
6. **Should-fix: 5.3 / Section 9, statistical unit.** With 6 base cards, nothing can be significant (minimum p = 0.031 before Holm). At the variant level, one organism lowered the 72B model's rate (p < 0.001), and both organisms did worse than both engineered analogues for 72B and 7B. "Did not significantly improve" is true but undersells this. **Fix:** in 5.3, add "and organisms were below engineered analogues for all three models (descriptive)".
7. **Should-fix: 5.6.** The second rater's sheet showed the card's numbers (`n39/concepts.md`), but 5.5 says raters saw no numbers. State this difference.

## Do the Abstract, Section 6 and Section 9 follow?
- **Abstract and Section 9:** yes. They are suitably hedged, and the 2.7% bound is correctly scoped to "this rater".
- **Section 6:** overclaims on the E5 organism effect (item 1).

## Controls and pass marks
- **Restated known solutions:** a weak negative control. The wording AUC is 0.67–0.77, and they were reused across development rounds. Already disclosed.
- **Dated inventions:** 5 new-effect cases held out is too few, and the rule counting "undecided" as not new decides the index method's failure. This is stated honestly.
- **Pass marks:** sound and dated.

## Minimum fix for the AI reference rater
- **Who:** two people with engineering degrees, working blind and independently.
- **What:** use the existing E5-P rubric (five yes/no physics questions plus Linsey's difficulty question) on a random 50 of the 100 held-out physics concepts. Then answer "new effect for this function? (web search allowed)" for the 39 flagged concepts.
- **Effort:** about 3 hours each.
- **Report:** human–human κ, human–Claude κ, and human–judge κ, and replace "AI-rated" in the Abstract with the human result.
- **A third person** resolves disagreements only.

---
**Scores:** Method 3/5, Validity 3/5.
**Top must-fix:** the unplanned E5 result (16/22 vs 5/22) shows the far principle diverging toward wrong physics, not the organism steering toward prior art (none is 14/22). Correct 5.4 and delete the E5 claim in Section 6.
**Top strength:** nearly every number reproduces exactly from the released files, and the pass marks were fixed before held-out scoring.
