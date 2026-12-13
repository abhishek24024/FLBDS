# Round 5 review F2: originality, literature, relevance, clarity

Reviewer: engineering design academic, not an AI specialist. I judged the 6-page `paper.pdf` as printed.

## Scores
| Criterion | Score | Verdict |
|---|---|---|
| (1) Originality and significance | 3/5 | The far-principle control and the tests of the novelty check are new for AI bio-inspired design. But the main result is zero against zero on a measure that failed, so the significance is mainly about method. |
| (2) Command and critical use of literature | 3/5 | Every reference I checked exists and is mostly described accurately. The anchoring finding ignores the closest bio-inspired design studies, and Table 1 is slightly unfair to [15]. |
| (5) Relevance to engineering design | 3/5 | Useful to researchers who evaluate AI ideation tools. It offers little to practitioners, and two of the four lessons repeat what the field already knows without saying so. |
| (6) Clarity and presentation | 3/5 | The numbers agree throughout, but the text is dense. The "one name per term" promise in Table 2 is broken in places, and there is one layout fault. |

## Strengths
- **Honest negative framing.** The last sentence of the abstract, Section 5.5 and the red pass-mark failures in Table 6 report failure plainly. That is rare in this literature.
- **The far principle** (Section 4, "Hypothesis and controls") separates "biology helps" from "any distant idea helps". I found no prior human or AI study that uses this control. It answers the confound left open by Keshwani and Casakin [34].
- **Pass marks set in advance**, with restated known solutions and dated inventions as checks (Table 6). Design-creativity researchers who automate novelty scoring could adopt this.
- **Section 5.6's four kinds of failure** (no effect on the materials, effect too small, breaks the requirement card, wrong actuator) are concrete and useful to a designer.
- **Numbers agree.** 23×5×3×6 = 2,070; 414 per source; the 2.7% bound for 0 of 110; 159/175 = 90.9%; 115+60+100 = 275; 14+29−4 = 39. Abstract, Table 5, Section 5.4 and the conclusion match.
- **References.** I verified [5], [13], [15], [16], [17], [23], [24], [29], [31], [34] and [35] on Crossref, ACL Anthology, arXiv and repositories. All exist. [17] is accurate: in TRIZBench, matrix lookup and TF-IDF beat direct LLM prompting on principle prediction. [24] matches Table 1: GPT-4o with Semantic Scholar keyword search, blinded experts and lab tests.

## Weaknesses

**W1 (must-fix). Table 1 is unfair to Xiao et al. [15].** The column "Control without biology" marks [15] "no", yet [15] compared a nature instruction with no instruction. That is the same contrast as this paper's "none" and "nature sentence" sources. *Fix:* rename the column "Same mechanism, biology removed". Cells then read "no" fairly, and the far principle is shown as the real difference.

**W2 (must-fix). The anchoring finding (Sections 5.3 and 5.4) ignores direct bio-inspired design precedents.** The paper compares it only with general fixation [30]. Two studies are closer:
- Cheong, Hallihan and Shu (2014), *Design problem solving with biological analogies: a verbal protocol study*, AI EDAM 28(1):27–47, doi:10.1017/S0890060413000486. Teams that recalled existing solutions cued by a biological example were least likely to transfer its strategy. This is your "16 of 22 far-organism concepts identical to prior art vs 5 of 22".
- Mak and Shu (2008), Research in Engineering Design 19(1):21–28, doi:10.1007/s00163-007-0041-y, on fixation on surface features of biological examples.

*Fix:* cite both in one sentence in Section 5.4, replacing or adding to [30].

**W3 (must-fix). The abstract is more confident than the text on physics feedback.** The abstract says models "improved when told which requirements failed". Section 5.2 says most of the gain was on radiative panels, "whose scoring is faulty", and the conclusion says "on an earlier benchmark with known faults". *Fix:* add "on an earlier benchmark with known faults" to the abstract sentence.

**W4 (should-fix). Use [16] properly.** Larraz and Corma's main finding is that human analogical guidance raised LLM performance about tenfold with retrieved context held fixed. That speaks directly to your question and is in tension with your null. You cite them only for date-restricted retrieval. *Fix:* add one clause in Section 2 or 6.

**W5 (should-fix). Cite the closest related work for E3a and the index method.**
- LLM plus physics feedback against an evolutionary optimiser was done by Jadhav and Barati Farimani, *Large language model agent as a mechanical designer*, arXiv:2404.17525.
- Siddharth et al. [23] already scored novelty against a database by SAPPhIRE level. Say in one sentence how the index method differs: effect tags rather than text similarity.
- Cui et al. (2026), Advanced Engineering Informatics 69:104017, claim feasibility gains for LLM bio-inspired design. They belong in Table 1 or Section 2.

**W6 (should-fix). Make the citation descriptions precise.**
- [5]: "small and borderline" should become "higher mean novelty, but no significant difference in the share of highly novel concepts".
- [35]: novelty was self-rated by students. Say so.
- [29]: the author list omits Faez Ahmed.
- [13]: add the article number 025004. [24]: add the year 2025.
- Several titles are truncated ([8], [10], [12], [29], [31]) and there are no DOIs. Journals expect full titles.

**W7 (should-fix). Table 2 says each term keeps one name, but some do not.**
- The abstract uses "automatic checks" and "23 requirements". Table 2 defines "automatic measure" and "requirement card".
- "Known solution" (Sections 4 and 6) is never defined next to "known use".
- "Feasible" has two meanings, one for designs and one for concepts.
- "The organism's design type" (Section 5.3) is undefined.

*Fix:* align the abstract with Table 2 and add "known solution" to Table 2, or soften the claim.

**W8 (should-fix). Several terms are not explained for design readers.**
- "Non-reasoning generator" (Section 7), "fingerprinted" (Section 4), and "low reasoning effort, temperature 0.7" (Section 5.5) are never explained.
- The 0.65/0.67 "classifier" figure in Table 6 needs one plain sentence.
- The novelty score lists six of the seven SAPPhIRE elements and silently drops "action". Say why: the card fixes the action.

**W9 (should-fix). The sample sizes are hard to follow.** The text uses 110 (50 random + 60 held out), 115 development (57 unblinded), 100 physics held out, 57 "most likely", and 39 flagged. A reader cannot tell which sets overlap. *Fix:* add one sentence or a row in Table 3 mapping each set.

**W10 (should-fix). Section 5.2 has gaps.** The "third planned test" (organism match vs mismatch) is missing from Table 3's E3a row. The "96 runs" for the optimiser told the right design type is unexplained, against 144 elsewhere.

**W11 (should-fix). The lessons (Section 6) should credit the field.** Lesson 1 is already stated in [3, 5]. Lesson 4 is the standard advice to write solution-neutral function statements (e.g. Pahl and Beitz, *Engineering Design*). *Fix:* say "consistent with" and cite. Do not present them as new.

**W12 (should-fix). The title does not match the concept results.** "Physics Equations" in the subtitle describes only the design path. The invention question (E5) was judged by a language model whose physics check failed. *Fix:* e.g. "…: a Negative Result with Physics Checks, Prior Art and AI Ratings".

**W13 (should-fix). Layout and print.**
- The heading "CHECKING THE MEASURES" is stranded at the foot of page 2, with its rows on page 3.
- Figure 1's red note "neither check passed its marks (5.5)" and the references are near the limit of legibility in print.
- The header ("Independent project report", GitHub username) breaks anonymity if the journal reviews blind.

## Relevance (criterion 5)
The main users are researchers who build or review AI bio-inspired design tools. For them, the far principle, the restated-solution control and the Section 5.6 failure kinds are worth adopting. Practitioners gain little: the design path only rebuilds 11 known design types, and no designer took part. Lessons 3 and 4 are honestly labelled as untested.

## Summary
Scores: originality 3, literature 3, relevance 3, clarity 3.
Top must-fix: cite Cheong, Hallihan and Shu (2014) and Mak and Shu (2008) for the organism-anchoring result, and rename Table 1's column so [15] is treated fairly.
Top strength: an honest negative result with a new far-principle control and pass marks set in advance.
