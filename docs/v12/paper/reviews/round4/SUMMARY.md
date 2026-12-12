# Round 4 summary: three reviewers, after the round-3 fixes (12 Dec 2026)

| Criterion | Round 3 | Round 4 | Reviewer |
|---|---|---|---|
| Originality and significance | 2 | 3 | R1 |
| Literature | 3 | 3 | R1 |
| Method rigour | 2 | 3 | R2 |
| Validity | 3 | 3 | R2 |
| Relevance to design | 3 | 3 | R1 |
| Clarity | 3 | 3 | R3 |
| **Average** | **2.7** | **3.0** | |

Every number R2 and R3 recomputed matches the data and the code.

## Must-fix, by theme
1. **AI reference rater** (R2). Two engineers rate the 100 held-out physics concepts with the five questions (about 3 h each); report human–human, human–Claude and judge–human κ; one person checks the 34 prior-art links for the 39 flagged concepts. Also report the 47-vs-35 "physically wrong" split between the two rater instances.
2. **Requirement cards give away the answer** (R1). 13 of 23 card titles or statements name the working principle, and the generator sees variable names (e.g. `min_strut_diameter_m`) that reveal the design type. Make this the first explanation of the zero result.
3. **Earlier benchmark** (R2, R3). Not in Table 3; its gain (24% → 55%) rests mostly on radiative cooling (+58 points), whose scorer ignores net cooling. On the two sound design types: 37.5% → 62.5%. Caveat in Abstract and §9, or drop it from the Abstract.
4. **Title** (R1). Promises an answer the paper does not give; "Blinded Ratings" reads as human ratings.
5. **Terms under two names** (R3): design type / model, physics check / physics verdict, original novelty check vs judge method, rater (Claude vs people), two definitions of feasible.
6. **Unreported data** (R2): the 60 held-out novelty ratings also have 0 feasible and new, so 0 of 110 (bound 2.7%, not 5.8%); far organism vs far principle "identical to prior art" 16/22 vs 5/22 (Fisher p = 0.002, exploratory).
7. **§5.6 counts** do not add up as written (R3); Figure 1 text and references too small in print (R3).

## Missing literature (verified)
- Lenau, Keshwani, Chakrabarti, Ahmed-Kristensen. Biocards and level of abstraction. ICED 2015 (OpenAlex, ePrints@IISc). Abstract biocards gave higher novelty than concrete ones: the nearest precedent for the far principle. Second paper by the professor.
- Ranjan, Siddharth, Chakrabarti. AI EDAM 32(4):390–414, 2018: novelty and requirement satisfaction judged together (R1, not rechecked here).
