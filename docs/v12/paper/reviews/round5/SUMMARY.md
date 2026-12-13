# Round 5 summary: two reviewers, after round-4 fixes (13 Dec 2026)

| Criterion | R3 | R4 | R5 |
|---|---|---|---|
| Originality and significance | 2 | 3 | 3 |
| Literature | 3 | 3 | 3 |
| Method | 2 | 3 | 3 |
| Validity | 3 | 3 | 3 |
| Relevance | 3 | 3 | 3 |
| Clarity | 3 | 3 | 3 |

F1 reproduced almost every number from the data; F2 found every checked reference real.

## Must-fix
1. **The unplanned E5 comparison was read the wrong way round (F1; confirmed here).** Pooled blind ratings, "identical to prior art" / "physically wrong" out of 22: none 14 / 4, nature 11 / 4, known organism 11 / 5, far organism 16 / 2, far principle 5 / 8. The far principle is the outlier, not the organism: removing the biology (and plain-wording terms such as "Cassie state") gave concepts less often identical to prior art but more often physically wrong. Fix §5.4 and delete the E5 part of the anchoring claim in §6.
2. **E3b choice result** (F1, not rechecked here): on the three heat base cards one design type is right in 35 of 37 variants, so a fixed preference scores the same; the larger models' lead over random comes from those cards.
3. **Missing fixation literature** (F2; verified on Crossref): Cheong, Hallihan, Shu 2014, AI EDAM 28(1):27–47; Mak, Shu 2008, Res. Eng. Des. 19(1):21–28.
4. **Table 1** column "Control without biology" is unfair to Xiao et al. [15]; rename "Same mechanism, biology removed" (F2).
5. **Abstract**: "improved when told which requirements failed" needs "on an earlier benchmark with known faults" (F2).

## Should-fix
- "13 of 23" cards: F1 reads 9 clear and 8 arguable; say "by our reading".
- "Most of the gain was on radiative panels": it was 48%; say "the largest part".
- [29] missing fourth author (Faez Ahmed); [13] article number 025004; [24] year.
- Organisms scored below engineered analogues in E4 for all three models (descriptive clause).
- §5.6: the second rater saw the cards' numbers.
- Header shows GitHub username (breaks blind review).
