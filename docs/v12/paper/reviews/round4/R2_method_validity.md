# Round 4 review R2: method (3) and validity (4)

## Scores
- **(3) Method: 3/5.** Pass marks were set in advance and the controls are well designed, but every reference label comes from the AI that designed the protocol, and the held-out sets and E3–E4 are too small to decide much.
- **(4) Validity: 3/5.** The numbers are correct and the negative conclusion is hedged. But one headline result rests on a faulty benchmark without saying so, and the paper leaves out blinded data it already has.

## What I checked
Every number below matches the data in `docs/v12/results/` and `docs/v10/results_72b/`:
- Table 4, the 5.3 ranges and anchoring rates (96–100% and 77–80%).
- Table 5, the confirmatory test (+1.2 points; Holm-corrected p = 1.0, raw p = 0.38) and the 5.8% bound.
- Every row of Table 6, plus the 10/35 and 8+3/65 errors.
- The 42/10/5 split of the 57; the 39 = 14 + 29 − 4 overlap and κ = 0.40.
- The 24/55/66/68/38% rates and their p-values.

The code matches the text on the physics check (`r_gpu.py`), the index rule (`r_common.novel_g`) and the card-level sign-flip test with Holm correction (`e5_analyse.py`).

## Strengths
- **Pass marks really were written first.** The git history shows the E5-R3 rules (bb9db1b, 28 Nov) before the scores (7e78038, 4 Dec), and the E5-P rules (0724648) before the E5-P results (2ef22d4). Table 6 marks failures in red.
- **The far principle (Section 4) is the right control.** It removes only the biology.
- **E4 was rebuilt so no prompt contains the answer** (`run_e3_e4_blind.py`).
- **The card is the unit of analysis**, with Holm correction. Sections 5.5 and 7 are frank, and failed measures are not used for claims.

## Weaknesses

**M1 (must-fix). The AI reference rater** (Section 4; Tables 5–6; Section 5.4). Every label comes from one model. It wrote the judges' physics questions, recognised 8 of the 10 restated controls, judged prior art from memory, and its version was not recorded. Its reliability runs from κ 0.76 down to 0.40. On the 100 held-out concepts the second instance called 47 physically wrong against the first's 35; the paper does not report this. Minimum fix with 2–3 people:
- (a) Two engineers rate the 100 held-out physics concepts with the same five questions (about 3 hours each). Report human–human, human–Claude and judge–human κ, and re-score the κ ≥ 0.6 pass mark against the human majority.
- (b) One person checks that the 34 prior-art links for the 39 flagged concepts show the same effect for the same function, and checks the physics of the 10 concepts rated new.
- Report the 47-versus-35 split next to κ 0.76.

**M2 (must-fix). The physics-feedback gain rests partly on faulty design types** (Abstract; Sections 5.2 and 9). Section 5.2 calls the optimiser comparison inconclusive because its gain came from the faulty heat-exchanger model. The 24% → 55% feedback result gets no such caveat, yet its largest gain is radiative cooling (+58 points; `docs/v10/results_72b/analysis.md`), whose benchmark ignores the required net cooling. Heat exchangers add another +14. On the two sound types (membrane and storage, 24 cards) the gain is 37.5% → 62.5%. Report that in Section 5.2, and add "on a benchmark with known faults" to the Abstract and Section 9.

**M3 (must-fix). Use all the blinded ratings** (Abstract; Section 5.4). The 60 held-out novelty ratings (`e5r3_ratings_claude.csv`: random and blind) also contain no feasible and new concept. Pooled with the 50, that is 0 of 110: a 95% bound of 2.7%, not 5.8%. All 10 concepts rated new were physically wrong. Write "none of 110".

**S1 (should-fix). An unreported exploratory signal** (Table 5; Section 6, "We could not detect any effect of biology"). The rater called 7 of 10 far-organism concepts identical to prior art, against 1 of 10 for the far principle. Across both blinded sets the figures are 16/22 against 5/22 (Fisher p = 0.002: unplanned, uncorrected, AI-rated). Far-principle concepts were also less often buildable today (14/42 against 22/42). Add one sentence calling this exploratory: with the biology present, concepts stayed closer to known solutions, which fits the E4 anchoring.

**S2 (should-fix). The restated-known control is easier than it looks** (Section 4, Table 6). Each control's own source paper stays in its prior art (`e5_controls.py`, docstring), so a check passes just by recognising a paraphrase. Say so. Rerun the index method with the source paper removed: CPU only, and `e5_retrieve.py` already supports `exclude`. Report the requirement-matched wording AUC (0.77) next to 0.67.

**S3 (should-fix). The definition does not match the code** (Table 2, "Feasible"). The paper says "judged to meet its card", but the code accepts fit ≥ 1, which means "partly" (`e5_analyse.py` line 53; `r_compare.py` `shared_ok`). Change the wording to "at least partly meets".

**S4 (should-fix). E3–E4 cannot reach significance by design** (Sections 5.3 and 9). With 6 base cards, the smallest Holm-corrected p is at least 0.094, and one organism is right half the time by construction. "Did not improve … for any of three models" overstates: for the 7B model, both organisms gave +1.8 points. Write "showed no sign of improving; only very large effects were detectable". Name the three planned tests. With no single-engineered-example arm, the anchoring is not shown to be specific to biology.

**S5 (should-fix). Power and naming of tests** (Sections 4, 5.4 and 7). At about 1.5%, the card-level CI is about ±2 points, so even a doubling would be missed; say so. Give the 95% CI for 2 of 5 new-effect inventions (5–85%). Name the test: "paired sign-flip test over cards; bootstrap CI".

## Summary
Scores: (3) method 3/5; (4) validity 3/5.
Top must-fix: the AI reference rater. Have two human raters re-rate the 100 held-out physics concepts, check the 34 prior-art links, and report the 47-versus-35 split between rater instances.
Top strength: pass marks written before scoring (shown by git timestamps), the far-principle control, and every number I recomputed matches the data.
