# Reviewer 4: engineering review (mechanical/thermal, optics background)

Scope: the design path (11 design models, optimiser, pilot reflector, S1 audit, known faults), the earlier 48-card heat benchmark, and whether the physics in Table 7 and the failure kinds holds up. I checked the code in `flbds/v10`, `flbds/v11/cards`, `flbds/physics`, and the result files named below. I ran short CPU checks only. I did not read any other review.

## 1. Summary

The paper asks whether giving a language model a biological example helps it write engineering concepts that are both feasible and new. There are two paths. In the design path, a photo is identified, a language model matches the organism to a requirement card and a design model, and an optimiser (differential evolution, maximising the worst normalised margin) sets the design variables. Closed-form equations then check each requirement. In the concept path, Qwen2.5-72B writes free-text concepts that language-model judges score for physics and novelty. The main result is negative. No concept was confirmed as both feasible and new, none of the automatic measures passed its pre-set pass marks, and organisms act as instructions (design fixation) rather than as information. A supporting result is that language models set numbers poorly and an optimiser does better.

## 2. Scores

- **Originality: 4.** Using closed-form physics checks, a far-principle control and dated inventions together is new for evaluating AI bio-inspired design.
- **Soundness of method: 2.** The concept-path design is careful. The design path, though, rests on design models that are mostly unvalidated, and one of them (the heat exchanger) accepts designs that are physically impossible by orders of magnitude.
- **Strength of evidence: 3.** The negative innovation result is well supported. The claim that the optimiser helps, and the pilot reflector numbers, are weaker than the text suggests.
- **Statistics: 3.** The tests are appropriate and honestly labelled. However, the 48-card paragraph mixes two conditions (see Must fix 1).
- **Clarity and self-containedness: 4.** Terms are defined well (Table 2). The design path is compressed into one paragraph.
- **Honesty about limitations: 4.** The unfixed faults are disclosed. A few are mis-located or understated.
- **Related work: 3.** Adequate for the design-creativity side. There is nothing on engineering design-optimisation baselines or on surrogate-model validation.
- **Reproducibility: 4.** The code, traces and summaries are present. The pre-fix audit counts and the pilot run used superseded code (see Must fix 2 and Should fix 5).

## 3. Recommendation

- **Venue:** borderline. From the engineering side, the claims about the design path must be weakened before submission.
- **IP course:** good. With the fixes below, it would be excellent.

## 4. Strengths

- The optimiser is used as a tool and not as a claim. "Optimise every compatible model" is reported honestly as 100% by construction.
- The S1 audit found two real faults:
  - the phase-change material (PCM) properties were combined into impossible pairs;
  - the quarter-wave closed form was misused off quarter-wave and with the low-index layer facing the light.
  Both were fixed by switching to an exact transfer-matrix method (TMM). I checked the TMM code in `opt_bragg_structural_color.py` against the Macleod characteristic matrix, and it is correct.
- The paper lists unfixed faults openly and calls the heat-exchanger gain provisional.
- The failure taxonomy in Section 5.6 is physically sound in most cases. For example, I estimated that buoyancy-driven air at about 0.3 m/s gives a drag on a 3 mm drop roughly 100 times smaller than the contact-angle-hysteresis pinning force.

## 5. Must fix

1. **§5.2, 48-card benchmark, and the abstract: two optimiser conditions are mixed.**
   - "68% with the optimiser alone (96)" is the OPTONLY condition: 65 of 96, 67.7%.
   - The planned test "+11 points, CI −4 to +26, Holm p = 0.37" and "all 49 of the optimiser's failures" both belong to the OPT condition: the language model picks the template and the optimiser sets the numbers, 95 of 144, 66.0%, with 49 designs that passed the screen but failed the scorer. OPTONLY has 31 such failures.
   - Source: `docs/v10/results_72b/analysis.md`, where OPT−L3 is +0.111 [−0.042, +0.264], Holm 0.3703.
   - Note that 68 − 55 = 13, not 11, so a careful reader will notice.
   - **Fix:** report 66% (144 runs) next to its test, or state both conditions and which one was tested.

2. **§3, pilot reflector numbers are from the superseded equations.**
   - The numbers in the paper match the trace in `docs/v11/dataset_samples/pipeline_example_B06_morpho/trace.json`: n 1.92/2.16, d 57.4/56.8 nm, 11 pairs, closed-form peak 465.8 nm, R 0.819, stop band 35 nm.
   - With the repo's own exact model (`exact_peak`, incident n0 = 1.0, substrate ns = 1.5, low-index layer facing air), the same design gives:
     - peak 478.8 nm, which is 8.8 nm from target against a ±10 nm tolerance;
     - R = 0.66;
     - full width at half maximum (FWHM) 72 nm against an 80 nm limit.
   - So it still passes, but with a 1.2 nm wavelength margin. A deposition error of about 0.3% in optical thickness would fail it.
   - The quarter-wave check makes sense physically. Quarter-wave thicknesses would be 61/54 nm. R = 0.82 is what the closed form gives with the high-index layer facing air, and flipping the stack in the TMM gives 0.818. The index pair is plausible (for example Si₃N₄/HfO₂ against Ta₂O₅/ZrO₂). The low contrast is forced by the 80 nm bandwidth limit: TiO₂/SiO₂ would give a stop band of about 150 nm.
   - **Fix:** report the exact-model numbers (about 479 nm, R ≈ 0.66), or rerun the pilot. State that the result is a nominal design with no tolerance analysis.

3. **§5.2 and §7: the heat-exchanger model admits impossible designs, so "provisional" is too weak.**
   - I ran the current optimiser on P-THM-04. It returned:
     - one tube with hydraulic diameter 4.8 cm and length 5 cm, whose wetted area is 0.0075 m², but a declared heat-transfer area A = 0.73 m² (about 100 times the wetted area);
     - U = 4,155 W/m²K at Re ≈ 1,760 (laminar), where h ≈ Nu·k/D ≈ 46 W/m²K.
   - The product UA is therefore overstated by about 10⁴. The +86-point heat-exchanger gain, which is the entire source of the optimiser's +11, comes from this.
   - Excluding heat exchangers, the optimiser was equal or worse than physics feedback: membrane 0, PCM −22, radiative cooling −19.
   - **Fix:** say this in §5.2 and the abstract. Treat the 48-card optimiser comparison as uninformative, not as "68%".

4. **Conclusion: "the parts that worked used … the optimiser and the physics equations".**
   - This is not established for the physics equations:
     - 7 of 11 design models are unaudited;
     - 45 of the 82 E3/E4 variants (P-STR-01/02/03) use only the two unaudited structural models;
     - the heat-exchanger model is broken (item 3).
   - **Fix:** "the optimiser found designs that pass the design models; the design models themselves are only partly validated".

5. **§5.2, the audit sentence.**
   - For heat exchangers and radiative cooling, the "more detailed calculation" is the v10 scorer, which uses the same ε-NTU and quartic equations as the design model (`s1_audit.py` calls `FAMILIES[...].hidden_eval`).
   - The 0 false passes is therefore a consistency check, not validation. It did not catch the faults found later.
   - **Fix:** say that only the reflector (against TMM) and the PCM model (against a 1-D melting simulation) were checked against an independent calculation.

6. **§5.2, a fault is attributed to the wrong component.**
   - The v11 radiative-cooling design model does check the lumped net cooling: `thm_radiative_cooling.py` includes the `lumped_net_radiative_cooling_W_m2` constraint from the v10 screen.
   - The check is missing from the v10 scorer (`tpl09_radiative.eval_tpl09`), which was the final scoring in the 48-card benchmark and the reference in the audit.
   - This also means the radiative-cooling "loss" of −19 is confounded. The scorer dropped net cooling, which favours language-model designs, and added inner-leakage limits that the optimiser's screen lacked.
   - **Fix:** correct the sentence and add this caveat.

## 6. Should fix

1. **§3/§4, variant ground truth is heuristic.** A variant's "infeasible" design model is only one that differential evolution failed to satisfy: two seeds, maxiter 80, margin gap ±0.02 (`build_variants.py`). 9 of the 82 infeasible models come within 5% of feasibility. Say that infeasibility is not proven. A language model that "chose wrong" might have chosen a model that is feasible but was missed.
2. **Axial-conduction correction (`tpl08_countercurrent.py`).** The form ε/(1+λε(1−Cr)) does more than jump at Cr = 1: it removes the degradation as Cr → 1, which is exactly where axial conduction matters most. It is also not Kroeger's relation. Describe it as wrong, not just discontinuous.
3. **Honeycomb core shear (unaudited, and binding on P-STR-01).**
   - The model uses min(0.5ρ*τ_y/√3, E_s(t/l)³) and gives 86 kPa at ρ* ≈ 1.2%.
   - Data sheets for 5052 aluminium honeycomb of similar density list several hundred kPa (about 0.5–0.9 MPa), so the model looks several times too conservative.
   - The intracell-dimpling term uses (2t/s)², which is 4 times Norris's (t/s)².
   - Either could decide which structural model is labelled feasible in E3/E4. Audit these before relying on the structural variants.
4. **PCM fix over-restricts.** The cap at the paraffin value (172 MJ/m³) excludes real salt hydrates near 28 °C: CaCl₂·6H₂O is about 300–325 MJ/m³, and Glauber's salt about 370 MJ/m³ at 32 °C. Rephrase "properties no real material has" as "inconsistent with the paraffin assumed by the scorer". Note that the cap makes PCM conservative, which shifts the PCM-versus-radiative-cooling labels.
5. **Reproducibility of the audit.** `s1_audit_summary.json` holds only post-fix counts. The figures "241 of 498" and "31 of 33" appear only in `experiments.md`. Keep the pre-fix outputs, or give the commit to rerun.
6. **"Checks every requirement" (§1, Table 1).** This means every requirement written on the card. For the blue coating, angle dependence, durability and cost are not modelled. Add "on the card".

## 7. Nice to have

- State the optimiser settings: popsize 20 per variable, maxiter 120, Sobol initialisation, a single seed, and margins normalised by each limit. Note that max-min on relative margins is scale-dependent and is not a tolerance analysis.
- Add a short sensitivity or Monte Carlo tolerance check on the reflector, and on one thermal design.
- Table 7: the gradient-density film is correctly rated 0, but mention compliant coatings (Kramer) as the real nearby idea, which is modulus and damping rather than density.

## 8. Claims check

| Claim | Supported? | Why |
|---|---|---|
| Language models set design numbers poorly (24% / 55% / 68%) | Partly | E3 one-attempt rates (0.3–12.8%) and the factor-of-1.4 thickness error in the pilot are convincing. The 48-card optimiser figure mixes conditions and depends on a broken heat-exchanger model. |
| Optimiser + physics equations check every requirement (contribution 1) | Partly | Only on the card. 2 of 11 models are independently validated, and the heat-exchanger model accepts impossible designs. |
| Pilot: optimiser met every requirement (peak 4 nm off, R 0.82) | Partly | Still passes under the exact TMM, but at 8.8 nm and R 0.66, with almost no margin. |
| Audit found and fixed two faults | Yes | Matches `experiments.md`. Post-fix counts match `s1_audit_summary.json` (1 false pass in 468, reflector). The heat "0 false pass" is not independent validation. |
| Organism fixation 96–100% | Yes (not re-derived) | By construction, following the organism succeeds about half the time. Stated. |
| No feasible-and-new concept found | Yes, for the samples | The physics in Table 7 and the four failure kinds is mostly right. Two items are overstated (below). |
| "Magnets on glass": the effect cannot act | Partly | `n39/review.csv` #33: the second rater gives 1 and cites field-switched adhesion of magnetic-particle elastomers to non-magnetic objects (Testa et al. 2020). Table 7's reason column gives only the first rater's view. Say "does not act directly; indirect stiffness-switching exists". |
| The parts that worked include the physics equations | No | See Must fix 4. |

## 9. Questions for the author

1. Will you rerun the pilot and the 48-card benchmark with the current design models, with the heat exchanger tied to its geometry (A = πDL·n_channels, U from a Nusselt correlation)?
2. Of the 82 variants, how many change label if differential evolution runs with 5 seeds and maxiter 300?
3. Why choose free continuous refractive indices instead of a material list with dispersion? Would a TiO₂/SiO₂ or Si₃N₄/SiO₂ list still meet the 80 nm bandwidth?
4. What independent calculation would you use to audit the lattice and honeycomb models: finite-element analysis, or manufacturer data?
