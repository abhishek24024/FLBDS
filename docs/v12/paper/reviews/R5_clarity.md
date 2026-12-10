# Reviewer 5: clarity and self-containedness

First pass: paper.html only, read as a professor from another engineering department would. Second pass: docs/v12/paper/experiments.md, plus a few lines of docs/v12/experiments.md to settle two number conflicts.

## 1. Summary

The author built two pipelines around a language model. The design path goes from a photo to a species identification (BioCLIP 2), then to a requirement card and one of 11 equation-based "design models", whose variables an optimiser sets. The concept path has Qwen2.5-72B write free-text concepts from 23 requirement cards, under five "sources" (none, a nature prompt, a known organism, a far organism, and the far organism's mechanism with the biology removed). Physics and novelty checks then judge those concepts. Findings: language models set design numbers poorly. When shown an organism, they copy its design model whether or not it fits, which is design fixation. No concept from any source was confirmed as both feasible and new. Neither automatic check passed the pass marks set before scoring, so whether biology helps stays open. The paper is unusually honest. Its main weakness is that several core terms, above all "feasible", work differently in different sections, and some numbers cannot be reconciled from the page.

## 2. Scores

| Criterion | Score | Reason |
|---|---|---|
| Originality | 4 | The far-principle control and the dated-invention and restated-solution validation sets are new for this literature. |
| Soundness of method | 3 | The controls are well designed, but the reference ratings come from one AI model that also designed the protocol, and the E3–E4 cards favour the optimiser by construction. |
| Strength of evidence | 3 | The negative claims are supported. "The optimiser works" rests on a test that was not significant and on design models that predate the audit. |
| Statistics | 3 | Tests and intervals are defined well, but the paper states the wrong unit of analysis for E1 and E5, and pooled and per-card numbers are mixed without saying so. |
| Clarity and self-containedness | 3 | The Table 2 glossary is a real asset, but "feasible", "requirement" and the novelty "level" are not used consistently, and several denominators are unexplained. |
| Honesty about limitations | 5 | The paper reports unfixed faults, contamination of the rater and failed pass marks itself. |
| Related work | 4 | Compact, relevant and well tied to the controls; Table 1 is useful. |
| Reproducibility (from the paper alone) | 3 | The prior-art source, the classifier behind the AUC, the model behind the benchmark and the rater's version are missing; the repository fills most of these gaps. |

## 3. Recommendation

- **Venue:** borderline, leaning weak accept once the must-fix items are done. The negative result is useful and carefully hedged.
- **IP course:** good, close to excellent. The rigour and honesty are excellent for an undergraduate project, but a reader outside the field trips on the term problems below.

## 4. Strengths

- A glossary with one term per idea (Table 2), grouped by role. Most terms are introduced in plain words, for example "optimiser (a search program)" and κ explained as "0 is chance".
- Table 3 maps each research question to its experiment, what changes, what is measured and the run size.
- Pass marks are set before scoring and shown next to the results (Table 6). Exploratory and planned tests are labelled separately.
- The abstract and conclusion state the negative result plainly and do not overclaim the biology question.
- Section 5.6 and Table 7 show concrete failure kinds, which makes the negative result easy to grasp.

## 5. Must fix

1. **"Feasible" has three working meanings** (Table 2; Figure 1b; Sections 5.4, 5.5 and 5.6).
   - In the design path it means the design model says every requirement is met.
   - For concepts, Table 2 defines "physically valid" as a rating of 1 or 2, but "innovation" needs "feasible".
   - The original judges needed a rating of "fully feasible" (2) plus "fits the requirement" (experiments.md, E5 "Measured"). Section 5.4 uses "buildable today", which is the same 2.
   - The rebuilt physics check returns valid, invalid or undecided (experiments.md, E5-P), not 0/1/2, yet Figure 1b says it "rates feasibility 0, 1 or 2".
   - Section 5.6 separates "physically valid" from "meeting their requirement card".
   - **Fix:** define "feasible (concept)" exactly as "physically valid AND meets the card" (or whatever was actually used), state which rating threshold each section uses, and correct Figure 1b.

2. **Numbers that cannot be reconciled from the page** (Section 5.2, Table 4, Section 5.4).
   - "All 49 of the optimiser's failures" sits next to "68% with the optimiser alone (96)", which implies about 31 failures. docs/v12/experiments.md (pilot part 1) shows the 49 belong to "physics feedback, then optimiser" (66.0% of 144). That condition is never mentioned in the paper. **Mismatch.**
   - The text gives +11 for optimiser against feedback, while the abstract's figures give 68 − 55 = 13. Table 4 implies −6, +8 and +14 for choice against random; the text says −9, +6 and +16. The text's figures are per base card and the table's are pooled. State this in the Table 4 caption, or add a column with the per-card numbers.
   - Section 5.4 gives "AUC 0.67–0.77", but Table 6 gives 0.67 (CI 0.62–0.72). The 0.77 is the requirement-matched AUC (docs/v12/experiments.md, round 2), which the paper never defines.
   - Section 5.4 cites "κ = 0.16 (Table 5)", but Table 5 contains no κ.

3. **The novelty measurement is not self-contained** (Table 2 "New"; Sections 2, 5.4 and 5.5; Table 6).
   - "SAPPhIRE novelty level 3 or above" and "the highest novelty level" are never defined. Give the level scale, mapped to the seven elements.
   - The source of the 18,980 papers is never given. The repo shows Crossref was used for the 4 per-concept papers; the 10-paper pool and the indexing for G are unexplained. Say which database and how papers were selected.
   - "Graph method": say why it is called a graph, and where the list of functions comes from.
   - "J": Section 5.5 says "a language model reads", but the Table 6 caption says two models must agree, and it differs from the original J (phi-4 + Qwen3-VL-32B). Name the models in the text.
   - Table 6: the denominator 46 ("concepts the rater judged not new") and the 2,245 concepts (= 2,070 + 151 + 24) are unexplained.
   - Table 3 calls the novelty experiment "E5-R … Novelty check (R)", but "R" is never used again. Use J and G or explain R.

4. **The design-path headline omits key conditions** (abstract (1); Section 5.2). The "earlier benchmark" (24/55/68%) is not in Table 3. Its language model is never named (experiments.md says Qwen2.5-72B). The language model was *given* the design model there. The run also predates the audit that found 31 of 33 phase-change-storage passes were false (experiments.md, S1). Add these facts to the paragraph, and note in the abstract that it is a pre-audit pilot.

5. **The conclusion does not fully match the results** (Section 9).
   - "One open-weight 72B model … nor improve the choice of a design model": E4 used three models (7B, 32B, 72B).
   - "The parts that worked used no generative language model: … the optimiser and the physics equations": the planned optimiser-versus-feedback test was not significant, the optimiser did worse on two families, three faults in the equations remain unfixed, and the language model with physics feedback did gain 31 points.
   - Reword to what was shown.

6. **Wrong unit of analysis** (Section 4: "The unit of analysis is the base card"). This is true for E3–E4 only. E1 is paired over species and E5 over the 23 requirement cards (experiments.md, shared settings and E5). State the unit for each experiment.

## 6. Should fix

**Terms used with two meanings, or two words for one idea:**

- **"Requirement"** means both one target or limit ("met every requirement") and the whole card. Examples: abstract "23 requirements"; Section 5.3 "meet the requirement"; Section 5.4 "5 not meeting the requirement"; the Table 7 header "(requirement)". Use "requirement card" for the card.
- **Names for the same measure:** abstract "the best physics check" and "our best automatic measures"; Section 5.5 "rebuilt"; Table 6 "old / rebuilt"; Section 5.4 "original novelty check". Use "original" and "rebuilt" throughout. The old physics check is never described; experiments.md says it was "one answer inside the long novelty prompt".
- **"Known":** the abstract's "adopted its design" and Section 6's "steered the model toward its known use" both mean "chose that organism's design model". "Known use" is a separate Table 2 term. Section 5.4's "42 known" means "has prior art". Rephrase both.
- **"Pilot"** names two things: E2 and the Section 3 reflector example. The reflector example ran before the equations were corrected, and 241 of 498 reflector passes were false. Say whether the example still holds.
- **"Five sources":** the Table 2 "Source" entry lists a different five (it includes the engineered analogue) from E5's five (it includes the known and far organisms). Split the entry into "E4 sources" and "E5 sources".
- **"Organisms" in E4** ("one or both organisms", "both organisms") is undefined, because Table 2 defines only the known and far organisms. Experiments.md explains each organism points to one of the variant's two design models. Say so, and say why following one "succeeds about half the time by construction".
- **"Rater: identical to prior art"** (Table 5) is an undefined category next to "new" and "not new"; experiments.md calls the second "judged known".
- **"Attempts × rounds"** (Table 4) is undefined; relate it to the Table 2 definition of physics feedback.
- **"Brief"** replaces "requirement card" in experiments.md. That file is not the paper, but keep the two aligned.

**Undefined acronyms, names or references:**

- **"IP project report"** (header): expand it. In a paper about prior art, readers will read "IP" as intellectual property.
- **SAPPhIRE:** expand the acronym.
- **Model names:** "VL" is never explained. Qwen, phi-4 and gpt-oss-120b have no developer or citation.
- **Statistics:** "AUC" is never expanded, and the word classifier behind it is undefined. "Bootstrap" is never explained.
- **Section 5.1:** "the same list" refers to a list the text has not introduced; it is the 181 candidate names. Also give the language model's species accuracy and say there were 3 seeds, since 83.1% of 150 is not a whole number.
- **Section 4:** "sheet", "the 31 concepts both judges passed" (passed what?) and "the same 100 held-out concepts" (first mention of the 100) need a word of introduction each.
- **Section 5.5:** say how the five yes/no answers combine into one verdict, and what a "split vote" is.
- **Table 3 caption:** "The experiments file" is an unnamed outside document. Name it with its path, or remove the reference.
- **Title:** "Physics Models" never appears in the body, which says "design models" and "physics equations".

**Tables and figures:**

- **Table 6, amber rule:** the caption says amber marks a pass mark inside the 95% CI, but this is not applied consistently. 4/46 has a 95% CI of about 2–21%, which contains 10%. 159/175 has a CI of about 85.6–94.7%, which contains 90%. Both are shown as passes.
- **Table 6, omitted rows:** experiments.md also lists the round-3 "shared physics check κ ≥ 0.6: 0.26" row (failed) and "undecided ≤ 5%: 2.8%" (passed). Add both or explain why they are left out.
- **Table 6, print:** red and amber disappear in grey print, so add a symbol as well.
- **Table 4** leaves out method (c), "chooses from all design models", where the 32B reaches 67.1% (experiments.md). Add it, or say it is omitted. Also state that the "Language model chooses" row chooses only among *compatible* design models, and that E4 uses this method with the optimiser setting the numbers.
- **Table 7:** "best first" needs its criterion. The column "Physics, two ratings" should say which rating is which (unblinded first, web-searching second).

**Other wording:**

- **Section 5.4:** "50 random concepts" were stratified at 10 per source. Say "10 random per source".
- **Section 5.6:** say what the other 7 concepts are (23 + 9 of 39).
- **E1 overrule effect:** 96.7 − 91.1 = 5.6 pooled, against 6.6 in the text (per species). The 91.1% figure is not in the paper; report it and say the 6.6 is per species.

## 7. Nice to have

- **Section 5.5:** a missing comma after "(… at a useful size)" makes the sentence hard to parse.
- **Abstract, grammar:** "none of the 39 our best automatic measures flagged" should read "none of the 39 concepts that our best automatic measures flagged".
- **Abstract, length:** shorten the 60-word sentence in it.
- **Table 2, "mechanism":** define it, or state that it means "a structure plus its physical effect".
- **Section 2:** "simple methods can beat a language model [17]" is vague; say at what.
- **Figure 1:** say what the colour legend marks.

## 8. Claims check

| Claim | Supported? | Why |
|---|---|---|
| Language models set design numbers poorly | Yes | 0.3–12.8% in one attempt (Table 4) and 24% on the benchmark, though the benchmark was pre-audit and the model was given the design model. |
| An optimiser beats physics feedback | Partly | Positive in all cases, but the planned test gave p = 0.37, the cards were selected with the optimiser, and the gain is limited to heat exchangers, whose model has known faults. |
| An organism acts as an instruction (fixation, 96–100%) | Yes | Large, consistent effect. Matches experiments.md, E4. |
| Biology does not improve the choice of design model | Partly | No significant effects with 6 base cards; underpowered rather than shown to be zero. |
| No concept is feasible and new | Partly | Rests on one AI rater; 0/50 gives an upper bound of 5.8% (checked: Clopper–Pearson 0.058); 0/39 flagged; unvalidated measures. Worded carefully. |
| Physics and novelty cannot yet be judged automatically | Yes | Table 6 failures match experiments.md (E5-R and E5-P values all matched). |
| Whether biology helps remains open | Yes | Correctly hedged. |
| "The parts that worked used no generative language model" (Section 9) | No | See must-fix 5. |

Numbers checked against docs/v12/paper/experiments.md:

- **Matched:** E1 (84.0, 96.7, 83.1, 61.8, 6.6), E2 (71%, 100%), E3 (Table 4; 35/11/35; −9/+6/+16), E4 ranges, Table 5, the 57-concept screen, E5-R (1/5, 2/5, 4/46 = 8.7%, 3/46 = 6.5%, 1/151, AUC 0.668), E5-P (0.38, 0.54, 0.76, 6.7%, 90.9%, 35/10, 65/8), C1 (23/9, 17/6, κ 0.40, 34 of 39), S1 (241/498, 4,400).
- **Mismatched:** the "49 failures" belong to a different condition (see must-fix 2); the unit of analysis (must-fix 6); AUC 0.77 (must-fix 2); omitted Table 6 rows (should fix).

## 9. Questions for the author

1. Exactly which rating threshold counts as "feasible" for the original judges, for the rebuilt check, and for the rater?
2. Which database supplied the 18,980 papers, and how was a paper tagged as "serving the function"?
3. Is the 24/55/68% benchmark still meaningful after the phase-change-storage fault (31 of 33 false passes)?
4. What is the denominator 46 in Table 6, and why was the round-3 physics κ of 0.26 left out of Table 6?
5. Why was method (c) left out of Table 4, given that the 32B scores higher with it?
