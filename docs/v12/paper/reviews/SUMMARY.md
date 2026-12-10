# Independent evaluation of the paper (10 December 2026)

Five reviewers each read the paper (commit fd57521) on their own, with read access to the repository. None saw the others' reports or the earlier third-party review. The shared brief is in `BRIEF.md`, and the full reports are in `R1_design.md` to `R5_clarity.md`.

Before the main findings were accepted, they were rechecked against the code and results (see the "Checked" column).

## Scores (1–5)

| | R1 design | R2 statistics | R3 language models | R4 engineering | R5 outside reader | Mean |
|---|---|---|---|---|---|---|
| Originality | 4 | 4 | 4 | 4 | 4 | 4.0 |
| Soundness of method | 2 | 3 | 2 | 2 | 3 | 2.4 |
| Strength of evidence | 2 | 3 | 3 | 3 | 3 | 2.8 |
| Statistics | 4 | 3 | 3 | 3 | 3 | 3.2 |
| Clarity, self-contained | 3 | 4 | 3 | 4 | 3 | 3.4 |
| Honesty about limitations | 5 | 4 | 4 | 4 | 5 | 4.4 |
| Related work | 3 | 3 | 3 | 3 | 4 | 3.2 |
| Reproducibility | 4 | 4 | 3 | 4 | 3 | 3.6 |
| **Venue** | weak reject (borderline–weak accept if reframed) | borderline → weak accept after text fixes | borderline, leaning weak reject | borderline | borderline, leaning weak accept | **borderline** |
| **IP course** | excellent | good–excellent | good (upper end) | good | good–excellent | **good, close to excellent** |

All five reviewers agree on four points:
- The far-principle control, the restated known solutions and the dated inventions are new for this field.
- The paper is unusually honest about its limitations.
- The negative innovation result holds within its stated scope.
- The weak points are the design-path claims, and some definitions and numbers that do not match the code.

## Must fix: text and table changes (no new runs)

| # | Problem | Found by | Checked |
|---|---|---|---|
| 1 | **§5.2 and abstract mix two conditions in the 48-card benchmark.** "68% (96 runs)" is optimiser alone. The planned test (+11, Holm p = 0.37) and the 49 failures belong to "physics feedback, then optimiser" (66.0%, 144 runs). The same Holm family also contains an unreported planned biology test: organism that matches the card against one that does not, +2.8 points, Holm p = 0.56. | R2, R4, R5 | Yes: `docs/v10/results_72b/analysis.md` lines 12–25 |
| 2 | **Table 6 calls κ 0.54 and AUC 0.67 "inconclusive"; the pass marks were set on the point estimate.** Commit 2ef22d4 (4 Dec) recorded both as fails. The amber rule was added on 9 Dec and applied only to failing rows; by the same rule 159/175, 4/46 and 3/46 would also turn amber. Restore both to fail, or apply the rule to every row and say it was added after scoring. | R2 | Yes: `git show 2ef22d4` |
| 3 | **Table 4 and §5.2: the E3/E4 "optimiser" rows are not optimiser runs.** Rows (c)/(d) score whether the language model chose the design model the variant was built to need (`ok_choice` in `scripts/v12/analyse_v12_fair.py:24`). Fixed rule, random and "optimise every" are a lookup, 0.5 and 1.0. "328 runs per cell" is wrong for those rows, and "optimiser beat feedback by 35/11/35 points" is largely fixed by how the variants were built. | R2 | Yes: lines 24–54 |
| 4 | **What judges and rater see is not stated.** Qwen2.5-72B (the generator) rewrites every concept into a ~30-word template without numbers before the rebuilt checks judge it. The rater rated the original text. Neither gets the card's numeric targets. gpt-oss-120b runs with "Reasoning: low"; the votes are sampled at temperature 0.7 and the whole five-question answer is sampled 10 times. | R3 | Yes: `scripts/v12/r_gpu.py` lines 4, 68, 84 |
| 5 | **The terms "Feasible" and "New" are not precise.** Concepts use three thresholds (fully feasible = 2 in the original judges; valid/invalid/undecided in the rebuilt check; 1–2 = physically valid), and Figure 1b says "0, 1 or 2". "SAPPhIRE level 3" is this project's own 1–6 scale (parts 1 … change of state 6), not a level from Sarkar & Chakrabarti; J also counts differences at phenomenon, input and change of state. | R1, R3, R5 | Yes: `scripts/v12/e5_score.py:19` |
| 6 | **E4 "design fixation" is partly instruction-following.** The prompt labels the source "Source of inspiration" and asks for a source-feature → engineered-feature mapping. Reframe as anchoring on a given source, not Jansson–Smith fixation. | R1, R3 | Yes: `scripts/v12/run_e3_e4_blind.py:80` |
| 7 | **The conclusion overclaims for the design path.** "The parts that worked used no generative language model" sits badly with a non-significant optimiser test and the +31-point gain from physics feedback. "One 72B model" is wrong for E3–E4 (three models). For heat exchangers and radiative cooling, the audit compared v10 equations with themselves; only the reflector and phase-change storage were checked independently. | R4, R5 | Partly (audit claim from R4's reading of `s1_audit.py`) |
| 8 | **The unit of analysis is stated wrongly.** §4 says "base card"; E1 is paired over species, E5 over 23 cards, the benchmark over 48 cards. Holm families are never named. | R2, R5 | Yes, by reading §4 against the scripts |
| 9 | **The pilot reflector numbers come from the old closed-form equations.** The exact calculation gives a peak 8.8 nm off (limit 10), R = 0.66, not 0.82. | R4 | Not rerun here (R4 ran the repo's `exact_peak`) |
| 10 | **Small number and pointer errors.** "AUC 0.67–0.77" for the original judges (they read raw text, AUC 0.905); "κ = 0.16 (Table 5)" (no κ in Table 5); the 46 and 2,245 denominators are unexplained; the 39 flagged concepts were gated by the old physics check (κ 0.26), not the rebuilt one; the 57 unblinded ratings are counted among the "275 blinded"; the rater had seen 2 titles, not 1; the prior-art source (Crossref) is not named; "IP" is not expanded. | R2, R3, R5 | Spot-checked |
| 11 | **Related work is too strong.** "None checks novelty against published work" overlooks Siddharth, Madhusudanan & Chakrabarti (JCISE 2020, automatic SAPPhIRE novelty against patents). Xiao et al. 2026's finding that the nature prompt raised LLM novelty is not discussed. | R1 | Not yet verified |

## Should fix: threats to state openly

- **Novelty floor.** "New" means an effect no published paper uses for the function. All sources sit at zero by construction, so "does biology help" cannot be answered with this bar. Report the graded novelty already collected by source, and state the strict definition up front. (R1)
- **Far organism against far principle.** All 24 organisms are textbook cases; removing biology also removes the cue to a known use. Report how often concepts used the source. (R1)
- **Prompt and cards.** The card variables shown to the generator name existing design models (strut diameter, layer thickness and so on); the generator must give 6 concepts; it is never shown prior art; only one non-reasoning 2024 model was tested. (R3)
- **Raters.** The second rater instance is stricter than the first (47 against 35 invalid, McNemar p = 0.0005). The rater's ability to recognise a real invention was never tested. (R2)
- **Heat-exchanger model.** It allows 0.73 m² of area on a tube with 0.0075 m² of surface and U ≈ 4,155 against about 46 for laminar flow, so the whole +11 is uninformative, not just provisional. The net-cooling fault is in the v10 scorer, not the v11 design model. (R4)

## New runs that would settle the open points (optional)

1. Rerun the 100 held-out physics items with the original concept text and the card's numbers, and with gpt-oss at medium or high reasoning effort. (R3)
2. One generator ablation: a reasoning model giving 1–2 concepts per session, about 50 rated blind. (R3)
3. E4 with a single engineered analogue and a prompt that allows the source to be rejected. (R1)
4. Rerun the E3/E4 optimiser with fresh seeds, or drop the (d)-versus-(b) contrast. (R2)
5. Fix the heat-exchanger geometry and rerun the 48-card benchmark. (R4)
