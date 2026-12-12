# R1: Originality and significance, literature, relevance (round 4, 12 Dec 2026)

## Scores
- **(1) Originality and significance: 3/5.** The evaluation controls are new for AI bio-inspired design. But the headline question is left unanswered, and the title promises more than the paper delivers.
- **(2) Command of the literature: 3/5.** The references I checked exist and are mostly described fairly. The paper understates earlier work that judges novelty against existing solutions, and it leaves out two closely related studies.
- **(5) Relevance: 3/5.** Useful to people who build or evaluate AI design tools. However, the requirement cards hand the generator the known solution, which weakens E5 and contradicts the paper's own Lesson 4.

## Strengths
1. **Far principle** (Section 4, "Hypothesis and controls") targets a real confound, "biology helps" against "any distant idea helps", that [34] could not separate. Restated known solutions as negative controls and pass marks fixed in advance (Table 6) are rare in this literature.
2. **Honest negative reporting.** Table 6 shows the failures openly, Section 5.5 refuses to use measures that failed, and Section 5.4 states the 5.8% upper bound instead of claiming zero.
3. **Anchoring result** (Section 5.3: 96–100% across two models) is clear and relevant to fixation research [30].
4. **References exist as stated.** Checked against Crossref, arXiv, ACL Anthology and MDPI: [5], [7], [9], [10], [13], [15] (Xiao, Hassan, Layton, Linsey, McAdams, DOI 10.1115/1.4072315), [16], [17], [23], [24], [26], [27], [28], [29], [31] (online 2025, issue 2026), [34]. The descriptions of [10] (novelty 7.1 vs 3.9, feasibility 5.7 vs 6.8), [16], [26], [27], [28] and [34] (bio > near p = 0.012; bio vs distant p = 0.088) match the sources.
5. **The cards are realistic.** Each is tied to a standard or published source (`flbds/v11/problems.py`, `source` field: ETSI EN 300 019-1-4, WHO PQS E003, ASHRAE TC 9.9, IEC 61215).

## Weaknesses

**W1 (must-fix): The cards are not solution-neutral, and the generator saw the known solution's design variables.** Section 4 "Data", Section 6, Section 7 "Prompt".
- Titles and statements name the working principle: P-OPT-02 "structural-colour coating"; P-MT-02 "gas-permeable hydrophobic membrane"; P-ADH-01 "reusable dry pads"; P-ADH-02 "releasing by peeling"; P-FLD-01 "micro-replication"; P-WET-01 "non-wetting". By my count, 13 of the 23 titles or statements name the working principle.
- `scripts/v12/e5_generate.py` (lines 171–174) gives the generator every variable name, so all 23 cards reveal their design type: `min_foil_thickness_m` and `min_strut_diameter_m` (honeycomb, lattice), `max_mesh_area_m2`, `target_apparent_angle_deg`, `min_solid_fraction`, `min_pore_diameter_m`, `min_layer_thickness_m`.
- Several cards are sourced from the bio-inspired product itself (Stickybot, the JPL gecko gripper, Morphotex, AeroSHARK). So a new effect that also meets the card is nearly ruled out by design, and the known-organism condition is close to circular.
- The 23 cards cover only 11 design types (three each for riblets, adhesion and optics), so "seven domains" overstates how broad the set is.
- *Fix:* state these counts in Section 4. Make the cards the first explanation in Section 6, not "may also explain". If possible, use the existing index-method effect tags to compare how often new effects are proposed on neutral cards and on cards that name a principle (one sentence).

**W2 (must-fix): The title does not match what the paper delivers.** The abstract's last sentence and Section 6 say the title's question could not be answered. "Blinded Ratings" reads as human ratings, and "Physics Models" applies only to the design path. *Fix:* for example, "Can We Tell Whether Biology Helps a Language Model Invent? Testing Feasibility and Novelty Checks for AI Bio-Inspired Design", and write "blinded AI ratings" throughout. List the delivered contributions first: the controls, and the finding that the automatic checks fail.

**W3 (must-fix): Earlier work on novelty against existing solutions is understated.** Section 1 says novelty "is usually judged by a few people from memory". In the SAPPhIRE tradition, ideas are compared with existing solutions found by search ([5], [34]), [23] automates part of this, and Ranjan, Siddharth & Chakrabarti (AI EDAM 32(4):390–414, 2018, DOI 10.1017/S0890060418000148) assess novelty and requirement satisfaction together, which is close to "feasible and new". *Fix:* "In design studies novelty is coded against existing solutions found by search [5, 34], partly automatically [23, Ranjan]; this has not been tested for AI-generated bio-inspired concepts with controls." Add to the Table 1 caption: "AI systems only."

**W4 (should-fix): The nearest precedent for the far principle is not cited.** Lenau, Keshwani, Chakrabarti & Ahmed-Kristensen, "Biocards and level of abstraction", ICED 2015, pp. 177–186: abstract biocards of the same phenomenon gave higher novelty than concrete ones (about +0.3 on a 1–5 scale, p < 0.01). The far principle goes further (biology fully removed, with a language model), but contribution (2) should cite this study and limit "not yet used" to AI systems. Dated inventions should be marked "adapted from [16]".

**W5 (should-fix): The zero result needs a base rate.** Sections 5.4 and 6. Human designers in [5] also did not reach the highest abstraction levels. Without a human or reference rate, "none feasible and new" is expected rather than informative. *Fix:* add one sentence relating the result to [5], and in Table 5 report the rater's graded novelty score (0–6, already collected) for each source, not just the yes/no outcome. This gives a measurable comparison without new data.

**W6 (should-fix): Some citations are inaccurate.**
- [17] is cited for "simple methods can beat a language model" (Section 2). The TRIZBench abstract presents retrieval as support for justifications, not as a simple method that beats LLMs. Give the table, or drop the clause.
- [11] "raters were told to ignore numbers": I could not confirm this. Give the page.
- [5] "small and borderline": the abstract reports higher average novelty with biocards; only the share of highly novel concepts was not significant. Say exactly that.
- [29] is missing Faez Ahmed as an author, and its title is shortened.
- "Feasibility is rarely checked": [10] and [28] had experts rate feasibility. Write "rarely checked against physics or numbers".

**W7 (should-fix): Contribution (1) is not new in kind.** Loops in which a language model proposes a design and a solver checks it already exist (Makatura et al., arXiv:2307.14377; Jadhav & Farimani, arXiv:2404.17525, which feeds finite-element results back to the model). Cite one, and claim only the link through physical effects.

**W8 (should-fix): Not all lessons in Section 6 are supported.** Lessons 1 and 2 are supported (E2; judges gave novelty 6 to physically wrong concepts, Section 5.4). Lesson 3 could not be tested by the paper, so word it as a recommendation. Lesson 4 is backed only by an anecdote, the paper's own cards break it, and it is established practice (solution-neutral problem statements, Pahl & Beitz). Either support it with the W1 analysis or label it as a recommendation with a citation.

**Who would use this paper:** builders of AI bio-inspired design tools (the controls and pass marks) and design-creativity researchers (the anchoring result). Practitioners would not: the design path covers 11 known design types, and the concept path produced nothing usable. Name the intended reader in one sentence in Section 1.

## Summary
- Scores: originality/significance 3, literature 3, relevance 3.
- Top must-fix: requirement cards name the known solution, and the generator saw its design variables (W1); retitle to match the inconclusive result (W2).
- Top strength: far-principle and restated-known-solution controls with pass marks set in advance, reported honestly when they fail.
