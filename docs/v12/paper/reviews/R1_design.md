# Reviewer 1: engineering design and bio-inspired design (BID)

## 1. Summary
The paper asks whether giving a language model biological inspiration helps it write engineering concepts that are both feasible and "new". "New" here means the concept uses a physical effect that no prior art uses for the same function. The study has two parts. The design path takes a photo, identifies the organism with BioCLIP 2, matches it to a requirement card and design model, and lets a differential-evolution optimiser set the numbers that physics equations check. E3 shows the optimiser and physics checks do the work, not the language model. E4 shows a single organism is adopted 96–100% of the time whether or not it fits. The concept path (E5) produces 2,070 free-text concepts from five sources, including a new "far principle" control: the far organism's mechanism with the biology removed. It then tries to build and validate automatic novelty and physics measures against restated known solutions, dated inventions and blinded ratings by an AI model, using pass marks written in advance. Neither measure passes. The blinded AI rater finds 0/50 concepts both feasible and new. Close reading of the 39 concepts the measures flagged finds them all known or physically wrong. The paper concludes that the main question cannot yet be answered.

## 2. Scores (1–5)
- **Originality: 4.** The far-principle control, restated-known-solution negative controls and dated-invention checks are new and useful for BID evaluation.
- **Soundness of method: 2.** The novelty construct makes the outcome almost certain to be zero, and the E4 design makes the organism uninformative and asks the model to use it, so neither tests "does biology help" as framed.
- **Strength of evidence: 2.** The negative and measurement claims are well supported. The "does biology help" and "fixation" claims are not (see §8).
- **Statistics: 4.** Exact sign-flip tests, Holm correction, Clopper–Pearson bounds and CIs on κ are used properly and honestly. The design is underpowered and leans on binary outcomes.
- **Clarity and self-containedness: 3.** Table 2 is helpful. The SAPPhIRE terms are renamed, "level 3" is never defined, and "feasible" has two thresholds.
- **Honesty about limitations: 5.** The report is unusually candid: rater non-independence, faults in the design models, and that the variants favour the optimiser.
- **Related work: 3.** What is cited is mostly accurate, but the claim that nobody has checked novelty against prior art overlooks SAPPhIRE-based automatic novelty assessment. The BID error and fixation literature is missing.
- **Reproducibility: 4.** Code, data, checksums and seeds are provided. The reference rater is an unversioned commercial model.

## 3. Recommendation
- **Venue:** weak reject in the current framing. It would be borderline to weak accept at a workshop if reframed as an evaluation-methods and negative-results paper (Must fix 1–3).
- **IP course:** excellent. The scope, controls and self-critique go well beyond the usual undergraduate project.

## 4. Strengths
- The far-principle control (E5) is the right idea for separating "biology" from "any distant stimulus". Design studies [6–8] lacked it.
- Restated known solutions and dated inventions judged only against earlier work give real negative and positive controls for novelty measures.
- Pass marks are written before scoring, and a failed measure is not used for claims. Design research rarely enforces this.
- E3 cleanly shows that numeric sizing should be taken away from the language model (Table 4, fixed and random baselines, upper bound).
- The failure taxonomy (Table 7, §5.6) is concrete and useful to tool builders.
- The numbers check out against the repository (see §8).

## 5. Must fix
1. **The novelty construct guarantees a floor effect (Table 2 "New"; §4; §5.4; abstract).**
   - *Problem:* "New" means an effect never used for the function in any published paper. That is historical, world-level novelty at the effect level. Sarkar & Chakrabarti [4] and Srinivasan & Chakrabarti [3] grade novelty by the SAPPhIRE construct at which a design differs from a reference set. Shah novelty [1] is relative to the pool of ideas. Neither demands that the effect be unknown to the world. "SAPPhIRE novelty level 3" is not a level defined in [3–5]. The code uses a 0–6 scale (`docs/v12/experiments.md` E5 "Measured").
   - *Consequences:* almost no concept, human or AI, would pass in well-studied functions such as adhesion, wetting and fog collection. All five conditions sit at zero, so "does biology help" cannot be answered by design, not merely because the measures failed. The second reader's "application-level gaps" (§5.6, e.g. piezo drop-shedding moved from camera covers to radomes) are the kind of transfer that BID studies and patent examiners usually count as novel.
   - *Fix:*
     - Give an explicit mapping table from SAPPhIRE constructs to the 0–6 scale.
     - Report the graded novelty you already collected (rater novelty 0–6 by source; Shah variety; the planned "source use") as the main comparison by source.
     - Calibrate the bar on human concepts or historical BID cases: how many would pass?
     - Put the strict definition in the title or abstract, e.g. "new physical effect for the function".
2. **E4 does not show "organism as instruction, not information" or "design fixation as in people" (§5.3, abstract claim 2).**
   - *Problem:* The organism is uninformative by construction: it points to one of two compatible models, and only one works. The prompt asks the model to fill in a `source_feature → engineered_feature` mapping (`scripts/v12/run_e3_e4_blind.py` l.80), and the solution card names the physical effect that equals one design model's principle. So 96–100% adoption is compliance with the task, not fixation in the Jansson–Smith [30] sense (copying flawed features against instructions). There is no single engineered-analogue condition, only "both". Wilson et al. [6] found biological examples cause *less* fixation than engineered ones, so the comparison that matters is missing.
   - *Fix:*
     - Add a one-engineered-analogue condition.
     - Add a prompt that explicitly allows the source to be rejected.
     - Rename §5.3 to "anchoring on a given source".
     - Drop "as seen in people", or qualify it with the missing control.
3. **The far organism vs far principle contrast is confounded, and there is no manipulation check (§4 "Hypothesis and controls"; Table 5).**
   - *Problem:* All 24 organisms (`flbds/v11/data/organisms.json`) are textbook BID cases: lotus, gecko, Namib beetle, morpho, and others. E2 shows the name alone retrieves the known engineering use 100% of the time. Removing the biology also removes the retrieval cue for that memorised application, so far organism vs far principle confounds "biological information" with "cue to a known engineering transfer". The prompt records `source_use` (`scripts/v12/e5_generate.py` l.183), but the paper never says how often concepts actually used the source.
   - *Fix:*
     - Report the source-use rate and the effect overlap with the source, per condition.
     - Measure analogical distance (e.g. embedding distance, as in Fu et al. [8]) instead of defining "far" by documented use.
     - Soften "never at matched distance" (§4).
     - Add less-famous organisms, as Open direction 2 already plans.
4. **The related-work claim of a gap is too strong, and key BID work is missing (abstract "none we found"; §2; Table 1).**
   - Siddharth, Madhusudanan & Chakrabarti, "Toward automatically assessing the novelty of engineering design solutions", *JCISE* 20(1), 2020, assesses SAPPhIRE novelty automatically against a patent database. It must be cited, and the gap restated as "with controls and for LLM-generated BID".
   - The paper cites Xiao et al. [15] only for the nature sentence. Xiao et al. found the nature prompt raised LLM novelty and variety, and that LLMs produced fewer novel ideas than humans. Both findings bear directly on E5 and should be discussed.
   - Also missing:
     - Helms, Vattam & Goel 2009 (BID errors, for Table 7)
     - Mak & Shu 2008 and Linsey et al. 2010 (fixation)
     - Siddharth & Chakrabarti 2018 (Idea-Inspire 4.0 evaluation)
     - Recent LLM-BID systems (AskNatureNet, Cui et al. RAG-BID, BIDTrainer)
     - Fiorineschi et al. and Miller et al. 2021 on whether novelty metrics are valid
5. **Two definitions of "feasible" for concepts (Table 2 vs §5.4/E5 primary rule).**
   - *Problem:* Table 2 makes innovation "feasible" with "physically valid = 1 or 2". The E5 primary rule needs feasibility 2 and fit ≥ 1. Which threshold the rater's "feasible and new" uses is not stated.
   - *Fix:* Use one definition everywhere and state it in Table 5's caption.

## 6. Should fix
- **The rater judges prior art from memory (§5.4).** An LLM that fills in prior art from its own knowledge can confabulate "known". The 0/50 result depends on that. Either re-rate the 5 "new" and a sample of "known" with a cited search (as the second rater did in §5.6), or state this bias next to the 5.8% bound.
- **A useful descriptive finding is hidden.** In the blinded sample, concepts rated identical to prior art were 7/10 for the far organism and 1/10 for the far principle (Table 5). This matches `e5_claude_vs_judges.json` `nov0`. It suggests organisms pull the model toward known solutions, which supports Must fix 3, and should be discussed in §6.
- **κ reference (§4, Table 6).** The second rater called 47/100 invalid against the first rater's 35 (`physics_check.json`), and the judge's κ against the second rater is 0.49. Report prevalence and raw agreement, and say that "0.76 between copies of one model" is not a human ceiling (already partly done).
- **SAPPhIRE terminology (Table 2).** Use the original names: Action (not "function"), State change, Phenomenon, Input, oRgans (conditions for the effect, not simply "properties"), Effect, Parts. The generator prompt already does this.
- **Linsey [22].** The 0/1/2 tree is usually cited from Linsey et al.'s journal papers (e.g. JMD 2011). Add that citation alongside the thesis.
- **Table 6** omits the passed "undecided ≤ 5%" mark (2.8%) and the novelty check's shared-physics κ 0.26 row given in `experiments.md`. Show all marks.
- **Ref [23] (BlenderLLM).** Its abstract shows no judge–human agreement analysis. Check that it supports "report judge–human next to human–human agreement", or drop it.
- **Ref [31] (AskNatureGPT).** Published online 2025 with print date 2026. Give the first author (Chen L.) and DOI.

## 7. Nice to have
- Add a human-generated concept set (even 2–3 students on 5 cards) as a baseline for the innovation rate.
- Score Shah quality and variety for E5 so the results can be compared with [6–9].
- Add patents to prior art (Open direction 1). The G method's undecided 1973–97 inventions show the paper-only index lacks coverage.
- Give the E1/E2 photo set's fame distribution.

## 8. Claims check
| Claim | Supported? | Why |
|---|---|---|
| Optimiser plus physics beats LM-set numbers (§5.2, Table 4) | Partly | Large pooled gaps. The planned optimiser vs feedback test is not significant (p = 0.37), the variants were selected by the optimiser, and known faults remain in the design models. The paper says all of this. Table 4 matches `experiments.md`. |
| LMs adopt a shown organism 96–100% regardless of fit (abstract 2, §5.3) | Yes (descriptively) | The adoption rate is supported. |
| …this is "design fixation as in people" / "instruction, not information" | No | The organism is uninformative by construction, the prompt requests a mapping, and there is no single-analogue control (Must fix 2). |
| No concept is feasible and new (abstract 3, §5.4) | Partly | True under the strict construct and an AI rater judging from memory. 0/50 gives a bound of 5.8% (recomputed: 1 − 0.05^(1/50) = 5.82%). |
| The 39 flagged concepts are all known or wrong (§5.6) | Yes | Matches `docs/v12/results/n39/review.md` (17 physics 0; 0 novel; 34 with cited prior art). The "6 valid and in brief" count could not be reproduced from the file's tallies. |
| Judges unreliable: 1.5% vs 1.3% controls, κ 0.16 (§5.4) | Yes | Matches `e5_analysis.json`, as do the per-source 1.0–2.2% rates and far vs none +1.2 (−0.7, 3.4), Holm p = 1.0. |
| Physics check κ 0.54 vs 0.76; 6.7% flips; 159/175 (Table 6) | Yes | Matches `p/physics_check.json`. |
| Whether biology raises the rate is open (abstract, §6) | Yes, but | It is open for a structural reason (floor effect), not only because the measures failed. Say so. |
| Earlier studies never compared biology at matched distance (§4) | Partly | Overstated. "Far" here is defined by documented use, not measured distance. |

## 9. Questions for the author
1. Using the 0–6 scores already collected, what is the mean rater novelty by source, and does far organism differ from far principle?
2. How often did concepts actually use the source (`source_use`), per condition?
3. How many of the 15 dated inventions, or famous BID products, would the rater call "new" at the time they were made, under the same rubric and from memory?
4. In E4, what happens if the prompt says "you may ignore the source"?
5. Why define "far" by documented use rather than a measured semantic distance?
6. Would a person given the same cards and five minutes produce anything that passes your "new" bar?

*References checked by web search: Xiao et al. 2026 JMD 148(12):124501 (Crossref, matches); AskNatureGPT JED 37(1):238–272 (Crossref, matches; online 2025); Bioinspired123D (AI for Science 2026, exists); Larraz & Corma Nat. Commun. 2026 (found in a university repository); TRIZBench Findings ACL 2026 (exists); Edwards et al. arXiv:2504.00938 and Si et al. arXiv:2506.20803 (exist); BlenderLLM arXiv:2412.14203 (exists, but its support for the claim is doubtful). Classic references [1–9, 20–22, 30] are consistent with the literature.*
