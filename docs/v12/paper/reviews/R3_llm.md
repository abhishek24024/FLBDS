# Reviewer 3: LLM evaluation and LLM-as-a-judge

## 1. Summary
The paper asks whether giving a language model a biological source helps it write engineering concepts that are both feasible and new. A design path (BioCLIP 2, then Qwen3-VL-32B to pick the design, then a differential-evolution optimiser checked against physics equations) shows that language models set design numbers poorly and copy whatever organism they are shown (96–100%). A concept path has Qwen2.5-72B write 2,070 free-text concepts for 23 requirement cards under five sources. Automatic judges score them for physics and for novelty against retrieved papers. The judges are a 14-paper judge method J (phi-4/Qwen3-VL-32B, later gpt-oss-120b/Qwen3-VL-32B) and an 18,980-paper effect graph G, plus a 10-vote decision-tree physics check. They are checked against pass marks fixed in advance, using restated known solutions, dated inventions and blinded ratings by Claude. No automatic measure passes. The AI rater finds 0 of 50 random concepts feasible and new, and none of the 39 flagged concepts holds up. The biology question is declared open.

## 2. Scores (1–5)
- **Originality: 4.** Fixing pass marks in advance, the far-principle control and dated inventions are new for evaluating AI bio-inspired design.
- **Soundness of method: 2.** The controls are well chosen. But what the generator, the judges and the rater each see differs in ways the paper does not report (Must fix 1–2), and the prompt design may itself produce the negative result (Must fix 3).
- **Strength of evidence: 3.** E3/E4 and the "no measure passed" verdict are well supported. "No feasible and new concept" rests on one AI rater and one generator setup.
- **Statistics: 3.** Clopper–Pearson, t-intervals over 6 units and Holm are used correctly. The pass marks are not tied to the precision needed at a near-zero base rate.
- **Clarity and self-containedness: 3.** The glossary is careful but dense. Important pipeline facts (rewrite step, reasoning effort, FP8) are missing.
- **Honesty about limitations: 4.** The AI rater, the exposed titles and the same-family judge are disclosed unusually openly. A few framings are still generous (amber AUC, "blind to source").
- **Related work: 3.** The bio-inspired design and LLM-ideation work is covered. The LLM-as-judge literature is thin: self-preference and same-family bias, G-Eval/Prometheus-style rubric judges, judge calibration, and LLM novelty checking in AI-scientist systems are all missing.
- **Reproducibility: 3.** Code and ratings are public, and the checksums match. But the Claude version, model revisions, quantisation and the vLLM version are not recorded, so the reference cannot be rebuilt.

## 3. Recommendation
- **Venue:** borderline, leaning weak reject until Must fix 1–3 are done. A careful negative result about measurement is worth publishing, but the reader must be able to tell a "measurement failure" from a "prompt or setup artefact".
- **IP course:** good, at the upper end. The design of the controls and the self-criticism are excellent for the level.

## 4. Strengths
- Pass marks fixed in advance, held-out sets used once, and SHA-256 checksums on the ratings. I checked that `e5p_ratings_claude.csv` hashes to `cef6abf6…` and `_b` to `ac6b488a…`, and that both were committed (21:44 and 21:46, 4 Dec) before the physics output appeared (22:02).
- The far principle is matched in length: whole-block word ratio 0.98 (range 0.74–1.39), computed from `scripts/v12/e5_generate.py`.
- It reports judge–reference agreement next to reference–reference agreement, and admits the reference is two copies of one model.
- Self-consistency with abstention, as MT-Bench does for ties, plus a split-half stability check. Both are rare in the design literature.
- G is designed to recall well: each requirement is searched for function plus each of the 77 effects (`r_known_search.py`).
- The negative claims are scoped in the Conclusion ("one prompt to one open-weight 72B model").

## 5. Must fix
1. **§4 and §5.5, Table 6, Table 2 "Feasible": the judges and the rater rate different text and never see the numbers.**
   - `r_gpu.py` rewrites every concept with Qwen2.5-72B (the generator itself) into a template of about 30 words. `rewrite_prompt` in `r_common.py` says "no material grades, process names or numbers". The rebuilt physics check, J and G all see only this rewrite.
   - The rater sheets (`r3_blind_sample.py`, `e5_blind_sample.py`) show the original multi-field concept.
   - Both judge and rater get only the card's title and statement, never the numeric targets (`req = f"{p.title}. {p.statement}"`), but the "size" question asks whether the effect is "within a hundredfold of what the requirement needs". Size is gpt-oss's most common "no" (5,807 answers, `p/physics_check.json`).
   - So the κ = 0.54 is partly a gap in what each side is told, not only in judging ability. "Feasible: meets every requirement of its card" is not what is measured for concepts.
   - **Fix:** state the rewrite step and what each party sees in §4 or Figure 1b. Rename the concept-level outcome to something like "physically plausible (Linsey 0–2)". Ideally, rerun the physics check on the original text with the numeric conditions, on the same 100 held-out items. That is a short GPU job.
2. **§5.5 and Table 6: judge settings are not reported, and the self-consistency set-up is weak.**
   - gpt-oss-120b runs with system prompt "Reasoning: low". The judges and generator are FP8 checkpoints (`Qwen2.5-72B-Instruct-FP8`, `Qwen3-VL-32B-Instruct-FP8`). The physics votes are 10 samples at T = 0.7.
   - None of this is in the paper. Each of these choices directly drives the two failed marks (κ and the 6.7% split-half flip rate).
   - "Asks each question 10 times" is also wrong: the code samples the whole five-question answer 10 times (`n=10`).
   - **Fix:** report these settings. Add a one-row ablation with reasoning effort medium or high (and/or T = 0.3) on the 100 held-out items. Until then, "cannot yet be judged automatically" should read "could not be judged by these judges at these settings".
3. **§5.4, §6 "Why no innovation", §7: the negative result may be an artefact of the prompt and the requirement cards.** The paper should say so explicitly and test it at least once.
   - (a) The requirement cards name the existing design model. Every prompt lists variables such as `face_density`, `min_strut_diameter`, `min_layer_thickness`, `substrate_index`, `min_pore_diameter`, `max_mesh_area_m2`, `charge_hours`, `superheat_limit_K`, `T_sky_degC`. Titles include "structural-colour coating" and "membrane aerator". The "none" condition is therefore already anchored to known solutions, which works against "new".
   - (b) The generator must give 6 concepts, each with a different working principle. All 345 sessions returned exactly 6 (`e5_concepts_…jsonl`). Forced diversity pushes the later concepts toward ill-fitting effects.
   - (c) The generator is told to avoid existing solutions but is never shown prior art.
   - Together, (b) and (c) can produce "feasible and new pull apart" mechanically.
   - (d) Only a non-reasoning 2024 instruct model was tested, although gpt-oss-120b was run on the same hardware.
   - **Fix:** list (a)–(d) as threats to validity. Remove solution-specific variable names, or report that they are present. Run one cheap ablation: gpt-oss-120b (reasoning high), 1–2 best concepts per session, rated by the same blinded rubric on about 50 items. Also soften the Discussion's general claim that "effects nobody has used for a function usually cannot serve it", since nothing tests it.

## 6. Should fix
- **§5.4 AUC.** The original phi-4/Qwen judges saw raw text, where the wording AUC is **0.905** (`results/r3/r_compare.json`, `before_rewrite`). The 0.67–0.77 range applies only after the rewrite. Report 0.905 for the original control.
- **Table 6, AUC row.** The requirement-matched AUC is 0.768, a clear fail. In the first blinded sheet the rater picked 8 of the 10 controls, with no false guesses (`e5_ratings_claude.csv`). A TF-IDF classifier only sets a lower bound on how detectable the controls are to an LLM judge. Mark this row red, not amber.
- **Restated known solutions are an easy control.** Each comes from a pool paper whose own abstract is among the judged prior art 77.5% of the time (hybrid10 hit rate, `.scratch/v12/e5/job_e5.log`). Generated concepts have no such guarantee. Say this in §4.
- **"New" ≠ "new effect" in J.** `novelty_j` counts a concept as new when it differs at phenomenon, input or state change, even if the effect is shared. The level order (parts < organs < effect < phenomenon < input < state change) also departs from Srinivasan and Chakrabarti. phi-4 gives level 6 to 495 concepts. Make the Table 2 definition and J's rule match, or state the gap.
- **The 39 flagged concepts were gated by the old physics check.** In `r_compare.py`, `shared_ok` uses gpt-oss's in-prompt `physics_valid` (held-out κ 0.26), not the rebuilt check. This explains 23 of 39 being physically wrong. Say so in §5.6.
- **Report precision, not only error rates.** G's held-out false-positive rate is 3 of 46 (6.5%). At a base rate near 1%, that means most flags are false, and indeed 0 of 14 G flags held up. Derive future pass marks from a target precision at a plausible base rate.
- **Second rater.** gpt-oss against the second rater gives κ = 0.49. The two rater instances differ in prevalence (35 against 47 wrong) despite κ = 0.76. Report both.
- **"Blind to source" is only partly true.** Biology words appear in 8 of 20 nature-sentence and 5 of 20 far-organism concepts on the E5-P sheet, and 8 of 12 and 6 of 12 on E5-R3 (my regex count). Say "blind to the source label".
- **Rater exposure.** On the first sheet the rater marked **2** titles as seen before (rows 27 and 34). Only one is among the 31 the judges passed. The rater also wrote the rubric and the physics-check prompt minutes before rating: the prompt was committed at 21:39 and the ratings at 21:44. Disclose both, and say that κ partly measures agreement with the rater's own rubric.
- **E4 "design fixation" claim.** The choice prompt is headed "Source of inspiration" and requires a `source_feature → engineered_feature` mapping. The chooser cannot see design variables or numbers (`run_e3_e4.py`, `numbers=False`). Following the cue is close to an instruction-following artefact. Add "the source may be irrelevant" as a control, or soften the link to human fixation.
- **E3 budget.** Feedback gets 21 model calls, while the optimiser gets thousands of evaluations. State this, and scope the abstract's claim (1) to "non-reasoning instruct models without tools".

## 7. Nice to have
- Rerun the original E5 with a non-Qwen second judge.
- Put 2–3 human raters on the 100 physics items (the packet is ready).
- Deduplicate concepts within each card before computing rates.
- Add a generator that is shown the effects prior art already uses.

## 8. Claims check
| Claim | Supported? | Why |
|---|---|---|
| LMs set design numbers poorly (24/55/68%) | Partly | The numbers match experiments.md. The claim only covers non-reasoning instruct models without tools, and the planned test is not significant. |
| Larger models adopt the shown organism's design 96–100% of the time | Partly | Matches experiments.md. The prompt and output schema invite it (Should fix). |
| No concept both feasible and new (0/50, bound 5.8%) | Partly | The bound is computed correctly. It rests on one AI rater judging from memory, and on a generator setup that may suppress novelty (Must fix 3). |
| None of the 39 flagged concepts is new | Partly | The second rater searched the web, which helps. The flags were gated by the old κ-0.26 physics check. |
| No automatic measure passes its pass marks | Yes | Matches `r3/r_compare.json` and `p/physics_check.json`. The AUC row should be red, which only strengthens the claim. |
| Physics check κ 0.38 → 0.54 vs reference 0.76 | Yes (numbers) / Partly (meaning) | The numbers match. Judge and rater saw different text, with no numbers (Must fix 1), at reasoning "low". |
| J 1/5, 0/10, 4/46, 0/151; G 2/5, 0/10, 3/46, 1/151 | Yes | Matches `r3/r_compare.json` (J_both, G_graph held out). |
| The original judges agree at κ = 0.16 and pass 1.3% of controls | Yes | Matches `e5_analysis.json` (0.162, 0.0132). |
| Whether biology helps remains open | Yes | Stated with appropriate caution. |

## 9. Questions for the author
1. Why do the judges and the rater get the card without its numbers, while the generator gets them?
2. Why use gpt-oss at "Reasoning: low"? Was a higher effort tried before fixing the pass marks?
3. Why require exactly 6 distinct principles? What happens with 1–2 best concepts from a reasoning generator?
4. Do variables such as strut diameter and mesh area anchor "none" to the 11 design models?
5. Can the rater's model version be recovered from logs?
6. What base rate would G's 6.5% false-positive rate need to give 50% precision?
