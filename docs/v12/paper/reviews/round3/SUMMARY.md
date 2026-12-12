# Round 3 summary: the paper judged on the journal's six criteria (12 Dec 2026)

Six independent reviewers, one per criterion. Reports: C1–C6 in this folder.

| Criterion | Score | Top must-fix |
|---|---|---|
| C1 Originality and significance | 2/5 | Title asks "does biology help?" but the answer is "open"; reframe around the evaluation, and show the "new effect" bar can be met at all |
| C2 Command of the literature | 3/5 | Table 1 is unfair (Luu et al. did check novelty against the literature; image column favours us; Xiao missing); far-principle claim ignores Keshwani & Casakin 2024 |
| C3 Method rigour | 2/5 | AI rater shares the judge's five questions and also wrote them; nobody saw the card's numbers; need 2–3 human raters on the held-out sets |
| C4 Validity of results | 3/5 | Abstract's 24%→55% and "optimiser not better" come from the pre-audit benchmark with known faults; "none feasible and new" cannot exclude 1–3% |
| C5 Relevance to design | 3/5 | Requirement cards name the famous solution (not solution-neutral), a competing explanation of the null result; Section 6 lessons say nothing about practice |
| C6 Clarity and presentation | 3/5 | Abstract numbers not traceable to Table 3; SAPPhIRE order inconsistent; "physics check" and "feasible" have two meanings; Section 5.2 is where readers get lost |

Average 2.7/5. Recommendation implied by the six: major revision.

## Checked by the main session
- Keshwani & Casakin (2024), *Biomimetics* 9(6):344, doi:10.3390/biomimetics9060344, exists: biological analogies beat near-engineering ones on novelty, but not distant-engineering ones. This is the professor's own paper and is directly on the far-principle question. Must be cited in Sections 2 and 4.
- `e5p_rating_rubric.md` uses the same five physics questions as `r_common.PHYSICS_QUESTIONS` (shortened). Confirmed.
- The rater sheets give each card's title and statement only, never its numeric targets. Confirmed. The paper's "the rater read the full text" is true only of the concept text.
- Luu et al. (arXiv 2508.06591) score novelty with GPT-4o plus a Semantic Scholar keyword search (their Section 4.4). Table 1's "no" under novelty is wrong.

## Raised by two or more reviewers
1. AI-only reference ratings (C1, C3, C4): get 2–3 human raters on the 100 physics and 60 novelty held-out concepts, with the card's numbers shown.
2. The strict "new effect" bar may make the null result inevitable (C1, C4, C5).
3. SAPPhIRE element order differs between Section 2 and Table 2 (C2, C3, C6).
4. Abstract's 24%/55% from the earlier, faulty benchmark (C3, C4, C6).
5. Too much in six pages; move Sections 5.1–5.2 or parts of them to the experiments file (C1, C5, C6).
6. Missing prior work: Keshwani & Casakin 2024 (C1, C2).
