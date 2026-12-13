# Round 6 summary: methodology audit against the code, plus six-criteria review (13 Dec 2026)

Two auditors explored the codebase (M1 design path E1–E4; M2 concept path E5–E7); one reviewer (C) scored the six criteria.

| | Method | Validity | Other |
|---|---|---|---|
| M1 design path | 3 | 3 | |
| M2 concept path | 4 | 2 | |
| C six criteria | 3 | 4 | originality 3, literature 3, relevance 3, clarity 3; major revision |

**Reproduction:** every number both auditors recomputed matches. `analyse_v12_fair.py`, `e5_analyse.py`, `r_physics_check.py` reproduce the committed JSON byte for byte; `r_compare.py` reproduces every value; 289 unit tests pass (1 skipped); all 82 variant certificates pass; reflector equations match an independent method to 2e-14.

## Confirmed by the main session in the code
1. **Novelty rule vs definition (M2).** `r_common.py:336-351`: score = smallest "highest differing element" over same-function papers; "new" = 3 or more. A concept sharing the effect but differing in phenomenon, input or state change scores 4–6 and counts as new. Table 2 says "differs at least in its physical effect". Fix Table 2 wording (or rescore on CPU).
2. **Far principle B19 (M2).** Solution card: multilayer reflector, metallic structural colour. Far principle: twisted stack, circular polarisation, which is a different mechanism. Other far-principle texts also reword or add detail.
3. **Restated known solutions keep their own paper (M2).** `e5_controls.py:4` by design; makes "0 of 151" easy. Paper must say so.
4. **"241 of 498" (M1).** Only in prose (`docs/v12/experiments.md:693`); the committed `s1_audit_summary.json` is the post-fix audit only.
5. **"One design type fits 35 of 37" (M1).** True within each heat base card (18/18, 9/10, 8/9), not overall (20 storage / 17 radiative). My round-5 sentence is misleading; M1 also finds the 72B choice follows card wording and list order.

## Other must-fix (not rechecked here)
- Storage fault "fixed" only partly: conductivity still free (0.3–13 W/mK for pure paraffin); labels survive when tied (M1).
- Human check should target the headline: the 10 concepts rated new-but-wrong and a sample of the 110, plus the 39 flagged (M2, C).
- Pass marks for E5, E5-R, E5-R2 entered git with their results; only round-3 and E5-P are verifiably prior (M2).
- Novelty ratings (110) used the older overall rubric, not the five physics questions (M2).
- Effect list has 76 entries, not 77 (M2).
- [8] Fu et al. compared near/far patents, not biology (C). Subtitle "Physics Equations" applies only to the design path (C).
- E4/E3a nulls should read "could not be tested", not "found no benefit" (C).
- 115 vs 117 development ratings; 275 vs 277 rating rows (C).
