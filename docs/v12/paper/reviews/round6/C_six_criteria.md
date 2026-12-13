# Round 6, Reviewer C: the journal's six criteria (13 Dec 2026)

Reviewer: engineering design academic (bio-inspired design, design creativity), not an AI specialist.

**How I read it.** The PDF could not be rendered on this machine (no PDF rasteriser), so I read the print source `docs/v12/paper/paper.html`. My layout judgements come from its print CSS, not from looking at the page. I checked claims against `flbds/v11/problems.py`, `docs/v12/experiments.md` and `docs/v12/results/`. I looked up references on Crossref, OpenAlex, ACL Anthology, arXiv and publisher pages.

## Scores

| # | Criterion | Score | One-line verdict |
|---|---|---|---|
| 1 | Originality and significance | 3 | The controls are a real contribution. The question in the title is not answered, and the subtitle promises physics equations that the concept path never uses. |
| 2 | Command of the literature | 3 | Every reference I checked exists and is mostly described accurately. But the paper re-derives design-research ideas it should cite. |
| 3 | Research method | 3 | Transparent and carefully controlled. But there are no human designers or human raters, the cards are not neutral about the solution, and E4 could not reach significance. |
| 4 | Validity of conclusions | 4 | Largely honest and the numbers agree. Two nulls are worded as findings when the design could not have detected an effect. |
| 5 | Relevance to design research | 3 | Useful to people who evaluate AI bio-inspired design tools. The lessons are either known already or untested. |
| 6 | Clarity and presentation | 3 | Dense. Table 2's promise of "one name per term" is broken several times, and the figure and reference text are too small in print. |

## 1. Originality and significance

**New compared with the closest work.** Xiao et al. [15] (verified: JMD 148(12):124501, 2026) compare a nature instruction with no instruction, and LLMs with people. Luu et al. [24] judge novelty with a model after a keyword search. Neither has a *far principle* (the same mechanism with the biology removed), *restated known solutions*, or *dated inventions* as tests of the measure itself. Together these three controls are the paper's original contribution, and other researchers could reuse them. Showing that automatic novelty and physics judges fail tests set in advance (Table 6) is also useful.

**Is the negative result significant?** Only partly. Zero out of 110 gives an upper bound of 2.7%, and the paper itself says a rate like the judges' 1.5% "cannot be excluded" (5.4). So the main result is inconclusive with a bound, not negative. Without a human-designer baseline on the same 23 cards, a design reader cannot tell whether zero is low. Keshwani et al. [5] found that even human designers rarely produce concepts at the highest abstraction levels.

**Title.** The question "Does Biology Help a Language Model Invent?" is fair, because the abstract answers "remains open". The subtitle is misleading: "Evaluating … with Physics Equations". Equations check only the design path (E3–E4), which by the paper's own account "cannot produce anything new" (Section 3). The invention question (E5) is judged by language-model checks that failed, without the cards' numbers (5.5).
- **must-fix:** change the subtitle, for example to "Controls for Feasibility and Novelty, and Why Automatic Judges Are Not Yet Enough", or add "(designs)" after "Physics Equations".

## 2. Literature

**Existence.** I verified 33 of the 37 references by title, venue and volume. Specific results:
- [5]: J. Eng. Des. 28(10–12):654–680.
- [7]: 071012.
- [11]: 145(4):041409.
- [13]: AI for Science 2(2):025004.
- [15].
- [16]: Nat. Commun. 17, art. 4822.
- [17]: Findings ACL 2026.
- [23]: JCISE 20(1):011001 (online 2019).
- [24]: arXiv 2508.06591.
- [29]: JMD 148(7):071704.
- [31]: J. Eng. Des. 37(1):238–272 (online 2025).
- [34]: Biomimetics 9(6):344.
- [35]: ICED15, pp. 177–186.
- [14], [19], [27], [28] were also confirmed.
- [1]–[4], [6], [8], [20], [21], [30], [33], [36], [37] match my own knowledge of these standard sources.

**Accuracy of the descriptions the paper relies on.**
- [34] matches: biology beat within-domain analogies (p = 0.012) but not cross-domain ones (p = 0.088).
- [35] matches, but the novelty there was *self-rated* by students. Say so.
- [5] is fair: mean novelty was higher, but the share of highly novel concepts was not significantly higher. "Small and borderline" is defensible. "Higher on average, not for highly novel concepts" is more exact.
- [10] matches: BioSpark had novelty 7.1 against 3.9 and feasibility 5.7 against 6.8, with 12 participants and 2 blind raters.
- [15] matches.
- [16] matches: Qwen-2.5-7B given only pre-1936 literature for a 1942 invention.
- [18] matches: answers that changed when the order was swapped were counted as ties.
- [24] mostly matches: the experts were blind only for the *procedures*, so "blind experts" in Table 1 overstates this slightly.
- [17]: the abstract supports "principle prediction benefits from exploiting TRIZ structure". I could not open the body to confirm "simple methods can beat a language model". Cannot verify.
- [36], [37] match.

**Wrong or incomplete citations.**
- **should-fix:** Section 4 says design studies "compared biology with … an engineered example" and cites [6–8]. Fu et al. [8] compared near and far *patents*, not biology. Cite [8] only for the claim that distance lowers novelty and quality.
- **should-fix:** [28] Ma et al. also found LLM concepts *more feasible* than crowd concepts. That finding directly supports "feasible and new pulled apart" (Section 6) and should be used.
- **should-fix:** give [16] its article number (4822) and [29] its full title.
- **cannot verify:** the SAPPhIRE order (parts < organs < effect < phenomenon < input < state change < action) "in the order of [3, 4]". Give a page number. In the novelty score, input sits above phenomenon, and readers from that school will check this.

**Is Table 1 fair?** Its columns are the ones this work wins. **should-fix:** add a column "Human raters or human baseline". Xiao [15], BioSpark [10], Zhu [11] and AskNatureGPT [31] have one; this work has none. Also add Cui et al., *Adv. Eng. Inform.* 69:104017 (2026, DOI 10.1016/j.aei.2025.104017; verified), which claims feasibility gains for LLM bio-inspired design.

**Missing work (all verified).**
- Helms, Vattam & Goel, *Design Studies* 30(5):606–622 (2009). Their list of errors in bio-inspired design (fixation, misapplied analogy) is the human version of the failure types in 5.6.
- Linsey et al., *JMD* 132(4):041003 (2010), on design fixation. This should sit next to [30] in 5.3.
- "Understanding Design Fixation in Generative AI", arXiv 2502.05870 (2025), the closest prior work on the "anchoring" result.
- Fiorineschi, Frillici & Rotini, *J. Eng. Des.* 33(1):39–63 (2021), on novelty judged before against after generation and on reference sets. This is central to "new against all published papers".
- Pahl & Beitz, *Engineering Design: A Systematic Approach* (3rd ed., Springer 2007). They state the requirement for a solution-neutral problem statement, which is Lesson 4.

## 3. Method

**Controls.**
- **Far principle:** well designed. It is the cleanest way I have seen to separate "biology helps" from "any distant idea helps". One weakness, which the paper names: removing the biology also removes the cue to the known use.
- **Restated known solutions:** a sound control in principle, but it fails its own wording test (AUC 0.67), so it cannot show what it is meant to show.
- **Dated inventions:** good idea, but the set is too small (5 new-effect inventions) and too old. Three of the five are undecided because indexes hold few pre-1990 abstracts, so the failed row says more about the test set than about the measure.
- **Pass marks:** set in advance for each round, which is commendable. But the log shows four rebuild rounds (R1, R2, R3, P), and one mark changed between rounds (incremental inventions went from "0 of 4" to "≤ 1 of 10"). **should-fix:** add one sentence to Section 4: "The measures were rebuilt over four rounds; Table 6 reports the last, on sets not used before; earlier rounds are in the companion file."

**Requirement cards (`flbds/v11/problems.py:98–462`).**
- The cards are realistic. Each cites a standard or a known product.
- They are not solution-neutral. P-OPT-02's *title* is "Fade-proof blue structural-colour coating", which names the effect. Other cards name the principle in their statements:
  - "reusable dry pads" (P-ADH-01);
  - "releasing by peeling" (P-ADH-02);
  - "gas-permeable hydrophobic membrane" (P-MT-02);
  - "passive film … micro-replication" (P-FLD-01).
- Every card's `source` (`problems.py:111–460`) is a known bio-inspired success: Stickybot, AeroSHARK, Morphotex, the JPL gecko gripper. The problems were therefore *chosen* where nature has already won, so a "new effect" must beat both biology and engineering.
- The paper's example "dry pads released by peeling" (Section 6) merges two cards (P-ADH-01 and P-ADH-02).
- **must-fix (cheap):** list the 13 principle-naming cards in the companion file. Then report the E5 rater and judge results split into the 13 cards and the 10 neutral ones. The data already exist.

**An AI reference rater.** For a design journal it is not acceptable as the *only* reference for a novelty claim. Two copies of one model agreeing (κ = 0.76) is not inter-rater reliability. The two copies also called 35 and 47 of the same 100 concepts physically wrong. The paper is admirably open about this (Sections 4 and 7).
- **must-fix:** have two or three engineers with domain knowledge rate, blind, the 39 flagged concepts and about 40 of the 110. Report their agreement with the AI rater. If that is impossible, say plainly in the abstract that the novelty result has no human check.

**A human-designer baseline is missing.** **should-fix:** add it to Section 7 as a named limitation, or run a small one (a few designers on 3–4 cards).

**Concept feasibility is judged without the numbers.** Feasibility in E5 means "meets its card at least in part", judged without the numeric targets (5.5). That is far weaker than the design path. State this in Table 2's definition of feasible.

**Power.** E4 has 6 base cards and "no difference can reach significance" (5.2). E5's planned test compares rates near 1.5% on 23 cards. **should-fix:** report the smallest difference each planned test could have detected.

## 4. Validity of conclusions

**Numbers agree across the paper.** I checked:
- 2,070 = 23 × 5 × 3 × 6;
- 110 = 50 + 60;
- 39 = 14 + 29 − 4;
- 57 = 42 + 10 + 5;
- Table 5: 22 concepts per source;
- the 2.7% bound;
- +1.2 points, CI −0.7 to 3.4, Holm p = 1.0 (`e5_analysis.json:343–353`);
- Table 4 against `analysis_fair.json`;
- "all ten rated new were physically wrong": 5 rows in `e5_ratings_claude.csv` and 5 in `e5r3_ratings_claude.csv`, all feasibility 0.

Two small mismatches:
- **should-fix:** the development set is "115" ratings in Section 4 but "117" in `experiments.md:428,547`.
- **should-fix:** Section 4 says 275 ratings, but the four rating files hold 277 rows (60 + 57 + 100 + 60). State whether the 10 restated controls are counted.

**Overclaiming.**
- **must-fix:** Section 6 says "Planned tests in E3a and E4 found no benefit from biology". Section 9 says an organism "did not significantly improve the choice … for any of three models". E4 could not reach significance by construction, and E3a ran on a benchmark with known faults. Write instead: "could not be tested with 6 base cards; point estimates ranged from −12 to +6 points."
- **should-fix:** add the sensitivity result that strengthens the headline. Requiring a rating of 2 does not matter, because all 10 concepts rated new scored 0. So "physically valid and new" is also 0 of 110.

**Underclaiming.** The far-principle pattern (5 of 22 concepts identical to prior art, but 8 physically wrong) fits what Mak & Shu [37] and Cheong et al. [36] saw in people: biological wording invites copying, and abstraction invites errors. It deserves one cautious sentence in Section 6 as a hypothesis.

## 5. Relevance

The main users are researchers who build or evaluate AI bio-inspired design tools: the controls, the dated-invention test and the pass-mark discipline transfer directly. Experimental design researchers gain a clean template for the "biology versus same mechanism" control. Practitioners gain little.

The four lessons:
- Lesson 1 is already known (Emuna [14] uses famous cases only as sanity checks).
- Lesson 2 (check feasibility before novelty) is supported only in the sense that the novel concepts were wrong. The *order* of checks was never tested.
- Lessons 3–4 are untested, as the paper says.
- **should-fix:** rename them "Recommendations", tag each "shown here" or "untested", and cite Pahl & Beitz for Lesson 4.

## 6. Clarity and presentation

**Table 2 claims each term has "exactly this meaning, under this name". It does not hold.**
- "nature instruction" (Table 1, Section 4) against "nature sentence" (Table 2).
- "automatic checks" (abstract) against "automatic measure" (Table 2).
- "known solution" (abstract, Section 6) against the defined "known use" and "restated known solution".
- "requirements" (abstract) against "requirement cards".
- "Feasible" carries two definitions in one cell (designs and concepts).
- "Restated known solutions" appears as a row under "Source" in Table 5, but it is not a source in Table 2.
- E6 and E7 are named in Table 3 and never again.
- **should-fix:** use a single name for each of these throughout.

**Layout (from the CSS).**
- Figure 1 text: an SVG font of 9.5–10.5 units, at 76% of 180 mm over a 700-unit viewBox, prints at about 5.3–5.8 pt. That is below the usual 7 pt minimum.
- References: printed at 6.9 pt with line-height 1.02.
- **should-fix:** widen Figure 1 to 100% or enlarge its fonts, and set references to at least 7.5 pt.

**Where a design reader gets lost.**
- Section 5.2 is one dense paragraph mixing three problem sets: 48 cards, 82 variants of 6 base cards, and 23 cards. Name the set at the start of each result.
- "p = 1.0" will puzzle design readers. Write "p = 1.0 after correction".
- Table 6's "0.67" needs "AUC" in the row label.

## Overall recommendation: **major revision**

The paper is honest, carefully logged and methodologically inventive. The far-principle and restated-known-solution controls deserve publication. But for a design journal, the central claim about invention rests on one AI model's judgement, with no human raters, no human-designer baseline, and requirement cards that name their solutions. The fixes for these are feasible:
- a small expert rating;
- the 13-versus-10 card split;
- reworded nulls;
- a corrected subtitle.

None of these lengthens the paper by much.

---
Scores: originality 3, literature 3, method 3, validity 4, relevance 3, clarity 3. Recommendation: major revision.
Top must-fix: no human check on the novelty claim. Have 2–3 domain engineers rate, blind, the 39 flagged and about 40 of the 110 concepts. Also correct the subtitle ("Physics Equations" applies only to the design path).
Top strength: the far-principle control (same mechanism, biology removed), plus restated-known-solution and dated-invention tests of the measures with pass marks set in advance.
