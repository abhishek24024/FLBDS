# Experiments and results

> **Read [experiments.pdf](experiments.pdf) instead** (source: `experiments.html`); it is the simplified, reviewed version sent with the paper. This file keeps implementation details and uses older names: design model = design type, E5-R = E6, E5-P = E7, J = judge method, G = index method, choice-sensitive card = variant.

This file accompanies the paper ([paper.pdf](paper.pdf)). For each experiment it gives:

- the goal;
- what was changed, what was measured and what was kept fixed;
- the number of runs;
- the input and output, and how results were compared;
- the result and what it means.

It uses the same terms as the paper (Table 2 there). The full protocol, every pre-written pass mark and the dated log of each run are in [../experiments.md](../experiments.md). The data are in [../results/](../results/).

Each experiment is written as a function:

> **what is measured = f(what is changed | what is kept fixed)**

**Shared settings**

- **Models:**
  - species recognition: BioCLIP 2;
  - language model in the design path: Qwen3-VL-32B;
  - concept generator: Qwen2.5-72B;
  - judges: phi-4, Qwen3-VL-32B and gpt-oss-120b.
- **Optimiser:** differential evolution with the same settings everywhere.
- **Seeds:** 3 seeds for every condition that uses a language model, unless stated.
- **Statistics:**
  - The unit is the organism (E1, E2) or the base requirement card (E3–E5); seeds and variants are averaged within it.
  - Comparisons use a paired sign-flip test, Holm correction and bootstrap 95% intervals.
  - Agreement is Cohen's κ.
- **Reference ratings:** an AI rater (Claude) rated concepts blind and committed the ratings before any comparison; there were no human raters.

---

## E1 Recognition

| | |
|---|---|
| **Goal** | Can the system name the organism from a photo, and which identifier should decide? |
| **Function** | genus correct, species correct = f(identifier \| photos, list of candidate names) |
| **Changed** | Identifier: species-recognition model alone / species-recognition model, then the language model decides / language model choosing from the same list / language model asked openly. |
| **Measured** | Genus correct; species correct. |
| **Kept fixed** | 150 photos; a list of 181 candidate names (every species plus same-genus look-alikes); prompt; settings. |
| **Runs** | 150 photos of 52 species (iNaturalist, open licences); 3 seeds for each language-model condition (450 runs each). |
| **Input → output** | Photo → organism name → compared with the true species. |
| **Compared by** | Paired over the 52 species. |

| Identifier | Species | Genus |
|---|---|---|
| Species-recognition model alone | 84.0% | 96.7% |
| Species-recognition model, then the language model decides | 77.8% | 91.1% |
| Language model, same list | 61.3% | 83.1% |
| Language model, open question | 50.9% | 61.8% |

**Inference.** Use the species-recognition model's answer directly. Letting the language model overrule it lowers genus accuracy by 6.6 points (95% CI 1.9–12.2, p = 0.018). Caution: the right name is always in the list, and the recognition model may have been trained on iNaturalist photos.

---

## E2 Known-transfer check (pilot)

| | |
|---|---|
| **Goal** | Does the system link a mechanism to its known engineering use? This tests correctness, not innovation: a recreated design is not new. |
| **Function** | known use in top 1, known use in top 5 = f(input \| known transfers, language model) |
| **Changed** | Input: photo / name / photo and name. |
| **Measured** | Whether the documented engineering use of the organism (for example blue morpho → pigment-free blue coating) is the first suggestion, or among the top 5. |
| **Kept fixed** | 22 famous organisms with documented uses; Qwen3-VL-32B; prompt; 5 suggestions. |
| **Runs** | 22 organisms × 3 inputs × 3 seeds = 198. |
| **Input → output** | Photo and/or name → 5 suggested uses → checked against the known use by a judge (keyword level). |

| | Photo | Name | Photo + name |
|---|---|---|---|
| Organism correct | 64% | 100% | 98% |
| Known use in top 1 | 52% | 79% | 80% |
| Known use in top 5 | 71% | 100% | 97% |

**Inference.** For famous organisms the name already carries the answer, so this mostly measures memory. The weak point from a photo is identifying the organism, which E1 fixed.

---

## E3 Who should set the numbers and choose the design model?

| | |
|---|---|
| **Goal** | Which part of the system makes designs feasible? |
| **Function** | feasible = f(who sets the numbers, who chooses the design model \| requirement card, optimiser settings, attempt budget) |
| **Changed** | Six methods, described in the table below. |
| **Measured** | Feasible (every requirement met, as computed by the design model). |
| **Kept fixed** | Each requirement card and its compatible design models; no source; optimiser settings; prompt. |
| **Runs** | 82 choice-sensitive cards (variants of 6 base cards, each with two compatible design models of which only one can meet it) × 4 seeds × 3 language models: 328 runs per method and model. |
| **Input → output** | Requirement card → design model + numbers → the design model checks every requirement. |
| **Compared by** | Paired over base cards. With 6 base cards the smallest possible p is 0.031, so no comparison survives Holm; the results are descriptive. |

| Method | Qwen2.5-7B | Qwen3-VL-32B | Qwen2.5-72B |
|---|---|---|---|
| (a) Language model chooses and sets the numbers, one attempt | 0.3% | 12.8% | 8.5% |
| (b) As (a), with physics feedback (3 attempts × 7 rounds) | 4.3% | 38.4% | 23.5% |
| (c) Language model chooses from all design models; scored by the variant's optimiser result (optimiser not rerun) | 41.2% | 67.1% | 51.5% |
| (d) Language model chooses from compatible design models; scored by the variant's optimiser result (optimiser not rerun) | 43.6% | 57.6% | 63.7% |
| (e) Fixed rule (first compatible model); optimiser | 54.9% | 54.9% | 54.9% |
| (f) Random compatible model; optimiser | 50.0% | 50.0% | 50.0% |
| Optimise every compatible model, keep the best | 100% | 100% | 100% (by construction) |

Rows (a)–(b) are real runs (328 per cell). Rows (c)–(d) count a choice as feasible when it names the design model the optimiser met the variant with when the variants were built (`ok_choice` in `scripts/v12/analyse_v12_fair.py`). Rows (e), (f) and the last row follow from the variant construction (no runs). The (d)-versus-(b) gap is therefore largely built in.

**Thermal benchmark (earlier).**
- **Setup:** 48 requirement cards, Qwen2.5-72B, 3 seeds.
- **Feasible:**
  - one attempt: 24.3%;
  - with physics feedback: 54.9% (+30.6 points, Holm p = 3×10⁻⁵ over the 48 cards; the cards are 12 from each of 4 families whose results differ, so this holds for these families only);
  - language model's design passed to the optimiser (OPT): 66.0% (144 runs);
  - optimiser told the right design model, no language model (OPTONLY): 67.7% (96 runs).
- **Planned test, OPT against feedback:** +11.1 points (95% CI −4.2 to +26.4), Holm p = 0.37, not significant. **Planned test of biology:** matching organism against mismatched, +2.8 points (−4.2 to +9.7), Holm p = 0.56. Source: `docs/v10/results_72b/analysis.md`. The gain came from heat exchangers; the optimiser did worse on phase-change storage (−22) and radiative cooling (−19). This run predates the S1 audit. Every optimiser failure (49 of 144 for OPT, 31 of 96 for OPTONLY) passed its own screen and failed the hidden scorer: the v10 screens lacked the storage-density bound and the inner-leakage limit that the scorer applies. The v11 design models add both, but the benchmark was not rerun.
- **Physics-model faults found later (9 Dec review, not yet fixed):** the radiative-cooling hidden scorer (`flbds/physics/tpl09_radiative.py`) never checks the required net cooling; the heat-exchanger design sets area and U freely, not from channel geometry (`flbds/v10/families.py`); the axial-conduction correction (`flbds/physics/tpl08_countercurrent.py`) jumps at Cr = 1. The heat-exchanger model allows about 100 times the tube's surface area (10 Dec review), so the heat-exchanger gain (+86) is uninformative.

**Inference.**
- **Over the 6 base cards** (the declared unit), (d) beats (b) by +35, +11 and +35 points (7B, 32B, 72B); the 32B difference has a 95% CI of −29 to +50 (t-distribution over 6 base cards; the earlier percentile bootstrap, −15 to +37, is too narrow for 6 units). Pooled over the 82 variants it is +19 to +40.
- **The language model's choice is not reliably better than chance:** (d) against (f) over base cards is −9, +6 and +16 points. With 6 base cards no sign-flip test can go below p = 0.031, so none survives Holm, and bootstrap intervals over 6 units are unreliable.
- **The cards favour the optimiser:** every variant was selected with the same optimiser.
- **Recommended (not yet in the code):** optimise every compatible design model and keep the best, instead of asking the language model to choose.

---

## E4 Does an organism help choose a design model that works?

| | |
|---|---|
| **Goal** | Given a requirement card, does a biological source lead to a design model that can meet it? |
| **Function** | feasible, chose the source's design model = f(source \| requirement card, method (d), language model) |
| **Changed** | Source: none; the nature sentence, "consider how organisms in nature solve this kind of problem"; one organism; both organisms; both engineered analogues (the same physical effects described from engineered products). |
| **Measured** | Feasible; how often the chosen design model is the one the organism points to. |
| **Kept fixed** | The same 82 cards; method (d); for each of 3 language models, the prompt apart from the source text; the order of design models is balanced, and a test checks that prompts do not give away the answer. |
| **Runs** | 328 per source and model, 3 models. |
| **Input → output** | Requirement card + source → design → feasible? |
| **Compared by** | Paired over base cards. |

| Source | Qwen2.5-7B | Qwen3-VL-32B | Qwen2.5-72B |
|---|---|---|---|
| None | 43.6% | 57.6% | 63.7% |
| Nature sentence | 41.5% | 64.0% | 70.1% |
| One organism (average of the two) | 41.2% | 52.0% | 51.7% |
| Both organisms | 45.4% | 48.5% | 53.4% |
| Both engineered analogues | 57.0% | 50.9% | 58.8% |

**Inference.**
- An organism acts as an instruction, not as information: shown one organism, the 32B and 72B models chose its design model 96–100% of the time (7B: 77–80%), whether or not it could work. This is design fixation, as seen in people (Jansson & Smith 1991).
- Because each organism points to one of the two design models, following it succeeds about half the time by construction.
- Biology did not improve the choice: one organism lowered the 72B's rate by 13 points; the nature sentence raised the two larger models' rates by 6–11 points; none is significant over 6 base cards.
- A first run was discarded because its "matched organism" had been picked using the answer.

---

## E5 Are the concepts feasible and new, and does biology help?

| | |
|---|---|
| **Goal** | When the generator may propose any working principle, how often is a concept feasible and new, and does a biological source raise that rate? |
| **Function** | feasible and new = f(source \| requirement card, generator, prompt) |
| **Changed** | Source, 5 levels, as in the table below. |
| **Measured** | Primary: feasible and new (both judges must rate it new, fully feasible and fitting the requirement, and neither may name an existing solution with the same function and effect). Secondary: each judge's novelty. |
| **Kept fixed** | 23 requirement cards; Qwen2.5-72B; prompt; 6 concepts per session; 3 seeds; 14 prior-art papers per concept: 10 from a pool collected before generation, 4 found on Crossref per concept. |
| **Runs** | 23 × 5 × 3 = 345 sessions, 2,070 concepts; plus 151 known solutions restated as concepts (control). |
| **Input → output** | Requirement + source → 6 concepts → each compared with its prior art by two judges (phi-4, Qwen3-VL-32B). |
| **Compared by** | Paired over the 23 cards, Holm over 3: far organism against none, against the nature sentence, and against far principle. |

The five sources:
1. **None.**
2. **Nature sentence:** "consider how organisms in nature solve this".
3. **Known organism:** one already used for this kind of need.
4. **Far organism:** one used for a different need.
5. **Far principle:** the same mechanism as the far organism, with the biology removed.

| Source | Judges: feasible and new | Blinded rater: feasible and new (of 10) |
|---|---|---|
| None | 1.0% | 0 |
| Nature sentence | 1.7% | 0 |
| Known organism | 1.2% | 0 |
| Far organism | 2.2% | 0 |
| Far principle | 1.4% | 0 |
| Known solutions (control) | 1.3% | 0 |

**Inference.**
- **Source comparisons are descriptive only**, because the judges failed their checks. Far organism against none was +1.2 points (95% CI −0.7 to 3.4); Holm p = 1.0 for all three comparisons. Whether biology raises the rate is unanswered, not answered "no".
- **The judges cannot be trusted.**
  - They pass concepts as often as restated known solutions (1.5% against 1.3%).
  - They agree with each other only at κ = 0.16.
  - They gave the highest novelty to physically impossible concepts.
- **Blinded rating of 60 concepts** (10 per source plus 10 controls): none feasible and new. For the 50 generated concepts, the one-sided 95% Clopper–Pearson upper bound is 5.8%. It bounds what this AI rater, judging prior art from its own knowledge, would call feasible and new, not the true rate.
- **Targeted screen of the 57 most promising concepts** (rated new and fully feasible by Qwen3-VL-32B; rated unblinded, prior art from memory): 42 known, 10 physically wrong, 5 not meeting the requirement, 0 feasible and new.

---

## E5-R Can novelty be measured automatically? (three rounds)

| | |
|---|---|
| **Goal** | Build a novelty measure that does not call known designs new but does recognise real new-effect inventions. |
| **Function** | pass or fail on each validation check = f(novelty method \| concepts, rewrite template, physics check, validation sets) |
| **Changed** | Novelty method:<br>- **J (judge):** a language model reads the concept's 14 papers.<br>- **G (graph):** every prior-art paper is tagged with whether it serves the function and which of 77 effects it uses; a concept is new if no serving paper uses its effect.<br>Rounds 1–3 fixed faults found in the round before. |
| **Measured** | Each validation check in the table below. |
| **Kept fixed** | 2,070 concepts plus controls, all rewritten into one template; pass marks written before each round's scores; round 3 scored only on a held-out set that played no part in any fix. |
| **Runs** | 3 rounds (GPU jobs 9079, 9080, 9237); 18,980 papers tagged in round 3. |
| **Input → output** | Rewritten concept + prior art → new or not → compared with each validation set. |
| **Compared by** | Pass marks per check; a method is used for claims only if it passes every check. |

The validation sets:
- 151 restated known solutions;
- dated inventions, each judged only against work before its date: 5 new-effect and 10 incremental, held out;
- 60 held-out blinded ratings.

| Held-out check (round 3) | Pass mark | J, both judges | G |
|---|---|---|---|
| New-effect inventions called new | ≥ 3 of 5 | 1 of 5 | 2 of 5 (3 undecided) |
| Incremental inventions called new | ≤ 1 of 10 | 0 | 0 |
| Concepts the rater judged known, called new | ≤ 10% | 8.7% | 6.5% |
| Restated known solutions called feasible and new | ≤ 10% | 0% | 0.7% |
| Shared physics check against the rater, κ | ≥ 0.6 | 0.26 | 0.26 |
| Controls told apart from concepts by wording (AUC) | ≤ 0.65 | **0.668** (95% CI 0.62–0.72; fails) | **0.668** (fails) |

**Inference.**
- No method passes, so nothing is claimed.
- **G is right on every invention it can decide.** That is 2 of 2 new-effect inventions and 0 of 10 incremental ones, with all 15 effect tags correct.
- **G fails because old inventions (1973–1997) have no indexed earlier paper on their function.**
- **J trades one failure for another.** J with gpt-oss alone calls 30% of known designs new; J with both judges passes that check but finds only 1 of 5 new-effect inventions.
- **The physics check was unstable:** 7% of verdicts changed between identical runs. That led to E5-P.

---

## E5-P Can physics be judged automatically?

| | |
|---|---|
| **Goal** | Make the automatic physics check agree with careful rating. |
| **Function** | agreement with the rater, stability, undecided share = f(check method, judge \| concepts, ratings) |
| **Changed** | Check method:<br>- old: one answer inside the long novelty prompt;<br>- new: a separate prompt with Linsey's decision tree, whose first question is split into five yes/no questions (mechanism, applies, direction, conservation, size), with the majority of 10 sampled answers.<br>Judge: gpt-oss-120b / Qwen3-VL-32B. |
| **Measured** | κ against the rater's held-out ratings; how often the two halves of the 10 votes disagree; share undecided; share of known solutions and dated inventions called valid. |
| **Kept fixed** | 100 fresh held-out concepts (20 per source, seed 29), rated blind by the rater and, independently, by a second rater before any score; rewritten concepts; tree wording. |
| **Runs** | One GPU job (9258): about 2,245 concepts × 10 answers × 2 judges. |
| **Input → output** | Requirement + concept → 5 answers + difficulty → valid, invalid or undecided. |
| **Compared by** | Pass marks written before scoring; bootstrap 95% intervals for κ. |

| Check | Pass mark | Result (gpt-oss) |
|---|---|---|
| κ against the rater, held out | ≥ 0.6 | **0.54** (0.36–0.70; fails: the mark is judged on the point value); old check 0.38 |
| Verdict changes between vote halves | ≤ 3% | 6.7% |
| Undecided | ≤ 5% | 2.8% |
| Known solutions and dated inventions called valid | ≥ 90% | 90.9% |
| Rater against second rater (reference) | — | 0.76 (0.63–0.88) |

**Inference.**
- The decision tree with voting raises agreement by 0.16 but fails 2 of 4 marks, so the physics gate stays unvalidated.
- gpt-oss errs both ways: of the rater's 35 wrong concepts it passed 10, and of the 65 valid ones it failed 8.
- Qwen is stable (1.4%) but too lenient: it passed 16 of the 35 wrong concepts.

---

## C1 What are the concepts the measures flagged?

| | |
|---|---|
| **Goal** | Read every concept a best measure called feasible and new, as a design reviewer would. |
| **Function** | physics (0–2), meets brief, new = f(reader \| 39 flagged concepts, requirement cards) |
| **Changed** | Reader:<br>- the rater, unblinded (it knew the concepts were flagged) and citing prior art from memory;<br>- a second rater (a separate AI agent), given the concepts shuffled and blind to the flags and to the first reading, who searched the web for prior art. |
| **Measured** | Physics on Linsey's scale; meets the brief; new; closest prior art. |
| **Kept fixed** | The 39 concepts (G's 14 and the 29 both judges passed, 4 in both), with their requirement cards. |
| **Runs** | 39 concepts × 2 readers. |
| **Compared by** | Counts; κ on works or not. |

| | First reading | Second reading |
|---|---|---|
| Physics wrong or far too weak | 23 | 17 |
| Physically valid and inside the brief | 9 | 6 |
| New effect for the job | 0 | 0 (prior art cited for 34; the other 5 do not work) |

**Inference.**
- The two raters disagree on a third of the physics calls (κ 0.40 on works or not), but agree that none of the 39 is new. The first reading is an unblinded opinion; the second is the one to cite.
- The second rater noted five possible application-level gaps (a known effect on a product where it may not yet be published), none a new effect.
- The failures are of four kinds:
  - an effect that cannot act on the materials;
  - an effect far too small;
  - a concept that breaks its brief;
  - an actuator mistaken for attachment.

---

## S1 Design-model audit

| | |
|---|---|
| **Goal** | Do the design models pass good designs and fail bad ones? |
| **Function** | false passes, false fails = f(design model \| designs, detailed calculation) |
| **Changed** | Design model (the 4 that have a more detailed calculation). |
| **Measured** | Designs passed by the design model but failed by the detailed calculation, and the reverse. |
| **Kept fixed** | 200 random and 200 near-optimal designs per requirement card. |
| **Runs** | 4,400 designs. |

**Result and inference.**
- **Phase-change storage:** 31 of 33 passes were false. The optimiser had combined material properties that no real material has.
- **Multilayer reflector:** 241 of 498 passes were false, because its equations were too approximate.
- **After the fixes:** 0 false passes and 1 false pass respectively.
- **Not yet audited:** the other 7 design models.

---

## Not yet run

- **E1 at full scale:** 100 organisms, half less famous, scoring the explanation of the mechanism.
- **E3 and E4 on more base cards:** at least 30, so that tests have power.
- **A generator that searches prior art first** and must change the physical effect, scored on fresh held-out ratings.
