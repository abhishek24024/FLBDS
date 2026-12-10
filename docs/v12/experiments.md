# FLBDS experiments

This file is the protocol. For each experiment it says:

- what the experiment tests;
- what is changed, what is measured, and what is kept fixed;
- how many runs it takes;
- how the results are compared.

It also records the results so far. The research proposal ([proposal.pdf](proposal.pdf)) explains the system and why the experiments matter.

Each experiment is written as a function:

> **measured outputs = f(what is changed | what is kept fixed)**

What is changed are the **independent variables**; what is measured are the **dependent variables**. Everything else is kept fixed, so any difference in the outputs comes from what was changed.

## Terms

These are the same terms, with the same meanings, as in the proposal.

| Term | Meaning |
|---|---|
| Physical effect | The physical law a mechanism relies on, for example thin-film interference. Effects come from one fixed list. They connect solution cards, requirement cards and design models. |
| Solution card | One biological mechanism: organism, structure, how it works, size, physical effect, and a quoted sentence from a published paper as evidence. Written in SAPPhIRE form (see novelty score). |
| Requirement card | One engineering need, with no biology: function needed, numeric targets and limits, operating conditions, source. |
| Design model | A family of engineered designs using one physical effect. It has design variables with allowed ranges, and equations that check every requirement. A design outside the conditions where the equations hold fails. |
| Compatible | A design model is compatible with a requirement card if the card supplies every operating condition the design model needs. |
| Margin | For one requirement, how far the design is inside (+) or outside (−) the limit, divided by the limit. |
| Feasible | Every margin is ≥ 0. |
| Choice-sensitive requirement card | It has at least two compatible design models, and at least one of them cannot meet it. Only here does the choice of design model matter. |
| Base requirement card; variant | A variant is a copy of a base requirement card with different numeric targets. Variants of one base card are averaged and count as one unit. |
| Mapping table | Each biological feature, the engineered feature it becomes, and the change of size. |
| Blueprint | The output: specification, mapping table, and a dimensioned schematic drawn from the checked numbers. |
| Known transfer | A documented biology-to-engineering case, for example blue morpho → pigment-free blue coating. |
| Prior art | Existing patents and papers that serve the same function as the requirement card. |
| Novelty score | SAPPhIRE describes how something works with seven elements, from most concrete to most abstract: (1) parts, (2) their properties (organs), (3) physical effect, (4) phenomenon, (5) input, (6) change of state, (7) action, the function. The novelty score is the highest element at which a design differs from its closest prior art, and 0 if none differs. |
| Feasible and novel | Feasible, and novelty score ≥ 3: the need is met with a different physical effect from existing solutions. |
| Open mode; fixed mode | Open mode: photo only, and the system chooses the requirement card. Fixed mode: the requirement card is given. |
| Source condition | The kind of inspiration given to the system: photo, name, matched organism, wrong organism, no source, "think about how nature solves this", or engineering analogue. |

## Settings shared by all experiments

**Models.** These stay the same unless an experiment changes them.

| Role | Model and settings |
|---|---|
| Vision-language model, which is also the language model | Qwen3-VL-32B-Instruct-FP8; temperature 0.7, top-p 0.9 |
| Species-recognition model | BioCLIP 2 |
| Judge model, a second language model (only where stated) | Qwen2.5-72B-Instruct-FP8; temperature 0. Same maker and family line (Qwen) as the vision-language model, so it is not an independent judge; E5 uses phi-4 for that |

**Optimiser.** Differential evolution with the same settings everywhere: 40 rounds of search, 12 candidate designs per design variable, random seed 1. It maximises the smallest margin and penalises designs outside the conditions where the equations hold. In planned runs, variables whose allowed range spans 50× or more are searched on a log scale, the same search used to check requirement cards (`flbds/v11/certify.py`). The pilot used a linear scale.

**Repeats.** Each condition involving a language model runs with 3 seeds. Fixed rules run once.

**Unit of comparison.** The organism (E1, E2) or the base requirement card (E3, E4). Seeds and variants are averaged within a unit first, so repeats never count as separate evidence.

**Tests.**

- A paired sign-flip test compares two conditions on the same units: exact when there are 16 or fewer units, otherwise 100,000 random flips.
- 95% bootstrap confidence intervals come from 5,000 resamples of units.
- Holm correction is applied across each experiment's confirmatory comparisons. Other comparisons are labelled exploratory.

**Fixed in advance.** Before an experiment's full data are generated, we write down:

- its primary measure;
- its confirmatory comparisons;
- its acceptance thresholds;
- the power calculation, based on the pilot data.

**Reporting.** Results are always shown separately for famous and less-famous organisms, and by engineering domain.

---

## E1: Recognition

**Goal.** From a photo, does the system identify the organism and explain its mechanism correctly? Where does the photo add information beyond the name?

**Function.** (organism correct, mechanism score, unsupported claims) = f(input, identifier, organism fame | vision-language model, prompt, settings)

| | |
|---|---|
| **Changed** | Input: photo / name / photo + name. Identifier, for inputs with a photo: vision-language model alone / species-recognition model first. Organism fame: famous / less famous. Fame is a grouping, not something we manipulate. |
| **Measured** | Organism correct at genus level. Mechanism score against the organism's solution card: 0 wrong, 1 partly right, 2 right. Share of biological claims not supported by any solution card. |
| **Kept fixed** | Vision-language model, prompt, settings, output format, and the list of candidate species given to the species-recognition model. |
| **Input → output** | Photo and/or name → organism name, visible structures, and mechanisms with their physical effect. |
| **Runs (planned)** | 100 organisms (50 famous, 50 less famous), 3 photos each, microscope images where available, 3 seeds. About 3,000 runs: 1,800 photo-only (2 identifiers), 900 photo + name, 300 name. |
| **Compared by** | Paired sign-flip test over organisms. Confirmatory, Holm over 2:<br>- photo + name vs name, on mechanism score, less-famous organisms only;<br>- species-recognition model first vs vision-language model alone, on organism correct. |

**Why this design.** Famous organisms are likely memorised, so the photo can only show its value on less-famous ones; [BARcode](https://arxiv.org/abs/2312.12681) notes that famous cases are easy. The name-only input controls for the model answering from text alone.

**Pilot (done, 20 Nov 2026).** 22 famous organisms, one photo each, 3 inputs × 3 seeds = 198 runs. The pilot had no solution cards, so the judge model scored mechanisms against the mechanism recorded for each known transfer. Data: `docs/v11/results/e1_perception.jsonl` and `docs/v11/results/bioclip_id_results.json`.

| Measure | Photo | Name | Photo + name |
|---|---|---|---|
| Organism correct | 64% | 100% | 98% |
| Mechanism score (0–2) | 1.17 | 1.86 | 1.73 |

- Photo was significantly below name on both measures (p = 0.004 and p = 0.0004).
- The species-recognition model ranked the right species first for 19 of 22 photos, and in the top 5 for 21. It chose from a list of 54 species: the study organisms plus look-alikes.
- **Reading:** for famous organisms the name already carries the answer, and identifying the organism from the photo is the weak point.

**Scale-up, part 1 (done, 23 Nov 2026, CPU): the species-recognition model on 150 photos.**

The photo set:

- 150 research-grade iNaturalist photos (CC0, CC BY or CC BY-SA) of 52 species, up to 3 photos each from different observers;
- 22 gold-set organisms and 30 others; 6 more species were requested but returned no usable photos;
- the candidate list has 181 names: every species plus up to 3 species of the same genus as look-alikes.

Scripts: `scripts/v12/fetch_inat_photos.py`, `scripts/v12/e1_bioclip.py`. Data: `docs/v12/results/e1_bioclip.json`; licences and attribution are in `docs/v12/results/e1_photos_manifest.json`.

| Group | Photos | Species right first | Species in top 5 | Genus right first |
|---|---|---|---|---|
| Gold-set organisms | 64 | 87.5% | 98.4% | 96.9% |
| Other organisms | 86 | 81.4% | 96.5% | 96.5% |
| All | 150 | 84.0% | 97.3% | 96.7% |

- **By how often each species is observed on iNaturalist (thirds of the photos):**
  - rarest third: 73.5% right first;
  - middle third: 86.0%;
  - commonest third: 92.2%.
- **Most misses are a look-alike in the same genus**, for example *Stenocara longipes* instead of *S. gracilipes*, or *Myxine limosa* instead of *M. glutinosa*.
- **Two misses jumped to an unrelated animal:** silver ant → sandfish, and humpback whale → an extinct hippo.
- **Reading:** identification at genus level is reliable even for unfamiliar organisms. Species-level identification weakens for rarely photographed species. This supports placing the species-recognition model first and letting the language model work at genus level when confidence is low.

**Scale-up, part 2 (done, 26 Nov 2026, GPU): four identifiers on the same 150 photos.** Qwen3-VL-32B, 3 seeds, 450 runs per condition that uses it. Data: `docs/v12/results/closed_*.jsonl`, `e1_vlm_*.jsonl` and `analysis_fair.json`.

| Identifier | Species right | Genus right |
|---|---|---|
| Species-recognition model alone | 84.0% | 96.7% |
| Species-recognition model first, language model decides | 77.8% | 91.1% |
| Language model choosing from the same 181 names | 61.3% | 83.1% |
| Language model, open question | 50.9% | 61.8% |

Paired over 52 species (differences in points, 95% interval):

- Species-recognition model vs language model with the same list: genus +14.7 (7.9 to 22.2), p = 0.0001.
- The list itself helps the language model: genus +20.7 (14.1 to 28.0), p < 0.0001.
- Letting the language model decide after the species-recognition model **lowers** genus accuracy by 6.6 (1.9 to 12.2), p = 0.018; species −5.3, not significant.
- **Reading:** use the species-recognition model's answer directly and don't let the language model override it. About half of the earlier gap (97% vs 62%) came from the language model being asked an open question, which is why the same-list condition was added.
- **Caution:** the correct name is always in the list, and the species-recognition model may have been trained on iNaturalist photos, possibly including these. These comparisons are exploratory: the planned E1 (100 organisms, mechanism score) has not been run.

---

## E2: Known-transfer check

**Goal.** Does the system link a mechanism to a correct engineering use? This checks correctness, **not** innovation. A rediscovered design matches an existing solution, so its novelty score is 0 by definition ([Shah et al. 2003](https://ecologylab.github.io/research/publications/ShahVargas-HernandezSmith2002.pdf); [Keshwani et al. 2017](https://researchonline.rca.ac.uk/3743/)).

**Function.** (correct@1, correct@5) = f(input, organism fame | known transfers, vision-language model, settings)

| | |
|---|---|
| **Changed** | Input: photo in open mode / the name with a memory-only question ("what is this organism known for in engineering?"). Organism fame: famous / less famous. |
| **Measured** | correct@1 and correct@5: whether the known transfer is the first suggestion, or among the top 5. A suggestion counts only if all three parts match the known transfer: biological feature, physical effect, and engineering use. Matching keywords is not enough. This strict rule follows [SCAR](https://aclanthology.org/2023.findings-emnlp.160). |
| **Kept fixed** | The set of known transfers, the vision-language model, settings, 5 suggestions, and the scoring rule. |
| **Input → output** | Photo, or name with the memory-only question → 5 suggestions, each a requirement card, design model and mapping table → each scored against the known transfer. |
| **Runs (planned)** | The 24 famous known transfers we already have, plus about 30 less-famous ones; where possible, some published after the language model's training data was collected. 2 inputs × 3 seeds, so about 324 runs. |
| **Compared by** | Bootstrap intervals over organisms. Confirmatory, Holm over 2, on correct@5 for less-famous organisms:<br>- photo vs memory-only;<br>- photo vs a trivial baseline (always suggest the most common engineering use of the mechanism's physical effect).<br>The difference between famous and less-famous organisms is reported as an estimate of how much comes from memory. |

**Why this design.** [BARcode](https://arxiv.org/abs/2312.12681) uses known cases only as a reality check. [Larraz & Corma (2026)](https://doi.org/10.1038/s41467-026-70873-7) make rediscovery meaningful by giving the model only literature published before the invention. Our less-famous and recently published cases serve the same purpose.

**Pilot (done).** Taken from the E1 runs: 22 famous organisms × 3 inputs × 3 seeds. The judge model checked whether the known transfer was among the top 5 suggestions. This was a looser keyword-level check, not the three-part rule.

| Measure | Photo | Name | Photo + name |
|---|---|---|---|
| correct@1 | 52% | 79% | 80% |
| correct@5 | 71% | 100% | 97% |

- In the 24 photo runs where the organism was misidentified, the known transfer was still in the top 5 42% of the time. Structures visible in the photo can point to function.
- **Reading:** for famous organisms, the name results mostly measure memory.

---

## E3: Design method

**Goal.** Do the designs meet their requirements, and which part of the system makes them do so? Who should set the numbers, and who should choose the design model?

**Function.** (feasible, share of requirements met, smallest margin, cost) = f(who sets the numbers, who chooses the design model | requirement card, solution card, optimiser settings, attempt budget)

| | |
|---|---|
| **Changed** | Six methods:<br>(a) The language model chooses a compatible design model and sets the numbers, in one attempt.<br>(b) As (a), with physics feedback: the margins are shown back to the language model, which revises the numbers. 3 attempts, each with up to 7 feedback rounds.<br>(c) The language model chooses freely among all design models; the optimiser sets the numbers.<br>(d) The language model chooses among compatible design models only; the optimiser sets the numbers. This is the proposed system.<br>(e) A fixed rule takes the first compatible design model; the optimiser sets the numbers.<br>(f) A random compatible design model; the optimiser sets the numbers.<br>Also reported as an upper bound: the optimiser run on every compatible design model, keeping the best. |
| **Measured** | Feasible (yes/no); share of requirements met; smallest margin; cost per feasible design (language-model tokens and optimiser evaluations). |
| **Kept fixed** | Fixed mode. The requirement card. The solution card (the matched organism, the same in every method). Optimiser settings. Vision-language model and settings. |
| **Input → output** | Requirement card + solution card → design (a design model plus numbers) → the design model checks every requirement. |
| **Runs (planned)** | About 100 choice-sensitive requirement cards (variants of at least 30 base cards). Methods (a)–(d) and (f) run 3 seeds each: 1,500 runs. Method (e) and the upper bound run once each: 200 runs. Methods (e), (f) and the upper bound need no language model. |
| **Compared by** | Paired sign-flip test over base requirement cards. Confirmatory, Holm over 3:<br>- (d) vs (b): optimiser vs physics feedback;<br>- (d) vs (e): language model vs fixed rule;<br>- (d) vs (f): language model vs chance. |

**Choice-sensitive requirement cards (built 23 Nov 2026).** 82 variants of the 6 base cards that have two compatible design models. Script: `scripts/v12/build_variants.py`; data: `flbds/v11/data/requirement_variants.json`.

- **How they were made.** Each variant's conditions were resampled until the optimiser, run twice, meets every requirement with one design model (smallest margin ≥ +0.02) and not with the other (≤ −0.02).
  - Conditions shared by both design models vary by up to ×1.6 around the base.
  - Conditions used by only one design model are drawn over their full allowed range.
  - A thermal top-up kept everything at the base except the storage model's own conditions.
- **Balance.** Heat: 19 favour storage, 18 favour radiative cooling. Panels: 25 favour the lattice, 20 the honeycomb.
- **Unevenness by base card.** Base card P-THM-03 only produced storage-feasible variants, and P-STR-03 only 7 variants. So the fixed rule (first compatible design model, alphabetically) is right on 45 of 82 variants (55%), not exactly half.
- **Status.** Run on 26 Nov 2026; results below.

**Why this design.** In [TRIZBench](https://aclanthology.org/2026.findings-acl.1798/), a simple lookup table beat direct prompting of language models at choosing inventive principles (from TRIZ, a classic method for inventive problem solving). So the language model must be compared with simple rules. The share of requirements met and the smallest margin show near misses that a yes/no result would hide.

### Results on the choice-sensitive cards (done, 26 Nov 2026)

**A first run was discarded.** Its "matched organism" was picked by looking up which design model can meet the requirement, so the source text contained the answer (100% feasible, against 58% with no source). That was an experimental error, not an effect of biology. `scripts/v12/run_e3_e4_blind.py` replaces it: no source is chosen using the answer, the order of the listed design models is balanced, and a test checks that prompts do not change when the correct and wrong design models are swapped.

82 variants of 6 base cards, 4 seeds (328 runs per cell), three language models. Feasible designs:

| Method (no source) | Qwen2.5-7B | Qwen3-VL-32B | Qwen2.5-72B |
|---|---|---|---|
| (a) Language model sets numbers, one attempt | 0.3% | 12.8% | 8.5% |
| (b) With physics feedback, best of 3 attempts × 7 rounds | 4.3% | 38.4% | 23.5% |
| (c) Free choice + optimiser | 41.2% | 67.1% | 51.5% |
| (d) Choice among compatible + optimiser (proposed) | 43.6% | 57.6% | 63.7% |
| (e) Fixed rule + optimiser | 54.9% | 54.9% | 54.9% |
| (f) Random compatible + optimiser | 50.0% | 50.0% | 50.0% |
| Upper bound: optimise both, keep the best | 100% | 100% | 100% |

- **The optimiser must set the numbers.** (d) beats (b) by 19 to 40 points in every model. This is consistent across models, but with 6 base cards the test cannot go below p = 0.031, and no comparison survives Holm. It is reported as description.
- **The language model barely chooses better than chance.** (d) vs (f): −6, +8 and +14 points. (d) vs the fixed rule: −11, +3 and +9. None is significant over base cards.
- **Restricting the choice to compatible models helps one model and hurts another** ((d) − (c): +2, −10, +12 points).
- **Recommended change (not yet made in the code).** Optimise every compatible design model and keep the best, instead of asking a language model to choose. With two compatible models this is 100% here, which is guaranteed by how the cards were built, so it is not evidence about accuracy; it only shows that the choice step loses designs for no benefit.

### Pilot part 1 (done): thermal benchmark

48 generated requirement cards in four heat-management families, Qwen2.5-72B, 3 seeds, 144 runs per method. The language model was given the design model. Data: `docs/v10/results_72b/`.

| Method | Feasible |
|---|---|
| One attempt | 24.3% |
| With physics feedback | 54.9% (+30.6 points vs one attempt, Holm p = 3×10⁻⁵) |
| Physics feedback, then optimiser | 66.0% |
| Optimiser alone | 67.7% (96 runs) |

Budget comparison: with 24 attempts in total, 3 attempts × 8 rounds reached 70.8%, against 41.0% for 24 independent one-shot attempts.

### Pilot part 2 (done): six domains, open mode

22 organisms × 3 seeds, 66 runs per source condition (photo / name / no source). Each run's chosen requirement card was then held fixed for the method comparison. Data: `docs/v11/results/e3_modeb.jsonl`, `e3b_polish.jsonl` and `e3c_choice_baselines.jsonl`; script `scripts/v11/e3c_choice_baselines.py`.

**Photo condition, 66 runs:**

| Method | Feasible | Share of requirements met | Median smallest margin |
|---|---|---|---|
| Language model chooses freely and sets numbers, up to 4 feedback rounds | 24.2% | 0.65 | −0.74 |
| (c) Language model chooses freely; optimiser starts from the model's numbers | 72.7% | 0.81 | +0.09 |
| (c) Same, optimiser not given the model's numbers | 72.7% | 0.81 | +0.07 |
| (e) Fixed rule + optimiser | 87.9% | 0.96 | +0.21 |
| (f) Random compatible design model + optimiser | 85.9% | 0.95 | +0.14 |
| Any of the 11 design models at random + optimiser | 14.1% | 0.15 | −1.00 |
| Always the design model compatible with the most requirement cards + optimiser | 18.2% | 0.21 | −1.00 |

**Reading:**

1. **The optimiser does the numeric work.** The language model's numbers did not help even as a starting point.
2. **The language model's free choice (73%) is far better than chance (14%) but worse than any compatible choice (86–88%).** Of its 18 failures:
   - 9 named a design model that does not exist;
   - 1 chose a design model that cannot meet the requirement;
   - 8 were on the adhesion design model, where the fixed rule also failed. The pilot's linear-scale search found no feasible design there, although the log-scale search used to check requirement cards does.
3. **There is little to choose.** 17 of 23 requirement cards have only one compatible design model, so (e) and (f) almost always pick the same one. Only 2 of 23 are choice-sensitive.

These results are descriptive, with no tests. Method (d) was not run in the pilot.

---

## E4: Does biology lead to feasible and novel designs?

**Goal.** For the same requirement card, does a matched biological mechanism lead to designs that are both feasible and novel more often than other sources of inspiration? This is the main experiment.

**Function.** (feasible and novel, novelty score, feasible, chose a design model that can meet the requirement, variety, grounding) = f(source condition | requirement card, compatible design models, method (d), vision-language model, settings)

| | |
|---|---|
| **Changed** | Source condition, 5 levels:<br>1. **Matched organism.** The solution card of an organism whose physical effect points to a compatible design model that *can* meet the requirement.<br>2. **Wrong organism.** The solution card of an organism whose physical effect points to a compatible design model that *cannot* meet it.<br>3. **No source.**<br>4. **"Think about how nature solves this".** An instruction with no card ([Xiao et al. 2026](https://doi.org/10.1115/1.4072315); [Glier et al. 2014](https://doi.org/10.1115/1.4026825)).<br>5. **Engineering analogue.** The same physical effect as the matched organism, described from an engineered product, with the same length and level of detail as the solution card. |
| **Measured** | **Primary:** feasible and novel.<br>**Secondary:**<br>- novelty score (0–7) against the 10 closest prior-art documents;<br>- feasible;<br>- chose a design model that can meet the requirement;<br>- variety across the 3 seeds (number of distinct physical effects and design models);<br>- grounding (share of biological claims supported by a quote). |
| **Kept fixed** | Fixed mode. The requirement card and its compatible design models. Method (d) from E3. Vision-language model and settings. The prompt, except for the source text. Source texts in conditions 1, 2 and 5 are kept within ±20% of each other's length. Condition 3 has no source text; condition 4 has one sentence. |
| **Input → output** | Requirement card + source → blueprint → physics check (feasible?) → SAPPhIRE comparison with the closest prior art (novelty score). |
| **Runs (planned)** | About 100 choice-sensitive requirement cards (at least 30 base cards) × 5 source conditions × 3 seeds = 1,500 runs. |
| **Compared by** | Paired sign-flip test over base requirement cards. Confirmatory, Holm over 3, all on feasible and novel:<br>- matched vs no source;<br>- matched vs "think about how nature solves this";<br>- matched vs engineering analogue.<br>Wrong organism is a negative control: it should score lower than matched, which shows whether the system follows biology blindly. |

**Why this design.** Controlled design studies compare a biological example with:

- no example;
- an engineered example ([Wilson et al. 2010](https://doi.org/10.1016/j.destud.2009.10.003));
- near vs far examples ([Fu et al. 2013](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf));
- a "think about nature" instruction ([Glier et al. 2014](https://doi.org/10.1115/1.4026825)).

None matched the distance of the non-biological example, so "biology helps" could not be separated from "any distant idea helps". Condition 5 makes that separation. Requiring both feasible and novel addresses the most repeated weakness in this literature: novelty gains without feasibility gains ([Vandevenne et al. 2016](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083); [BioSpark](https://arxiv.org/abs/2503.09838)).

**How to read the result.**

| Outcome | Meaning |
|---|---|
| Matched > all three comparisons | Biology adds something beyond a hint or an analogy. |
| Matched ≈ engineering analogue > no source | Knowing the mechanism helps, whatever its source; biology is one good source. |
| Matched ≈ no source | Biology does not help on these requirements. This is reported as such. |
| Novelty scores of 3 or more are rare in every condition | The full score distribution is reported instead of the primary measure. |

**Pilot evidence (indirect, done).** The pilot ran in open mode, with the language model setting the numbers, before the optimiser was added.

- **Feasibility.** Photo and no source on the same requirement card gave 24% vs 30% feasible, not significantly different (p = 0.63, 22 organisms).
- **Judged ratings.** The judge model compared blueprints with and without biology. It rated the biology blueprints more practical (+0.39, p = 0.003) but less novel (−0.51, p = 0.0008): famous bio-inspired designs are already standard practice.
- **Judge reliability.** The judge's two presentation orders agreed only 51% of the time on practicality and 70% on novelty (see S3).
- **Data:** `docs/v11/results/e3_analysis.json`, `docs/v11/results/j2_pairwise_judged.jsonl`.

**Results on feasibility (done, 26 Nov 2026).** Same runs as the E3 results, method (d), 328 runs per cell. Sources are chosen without knowing the answer. Novelty is not measured here, because the design models are known ones; E5 does that.

| Source | Qwen2.5-7B | Qwen3-VL-32B | Qwen2.5-72B |
|---|---|---|---|
| No source | 43.6% | 57.6% | 63.7% |
| "Think about how nature solves this" | 41.5% | 64.0% | 70.1% |
| One organism (either of the two, averaged) | 41.2% | 52.0% | 51.7% |
| Both organisms | 45.4% | 48.5% | 53.4% |
| Both engineering analogues | 57.0% | 50.9% | 58.8% |
| Random choice | 50.0% | 50.0% | 50.0% |

- **Matched-organism sources do not help, and tend to hurt.** Shown one organism, the 32B and 72B models pick that organism's design model 96–100% of the time (7B: 77–80%), right or wrong. An organism acts as an instruction, so the result is a coin flip.
- **The nature sentence** is +6 points in the two larger models (p ≈ 0.05, uncorrected, variants as units; p ≥ 0.13 over base cards) and −2 in the smallest. Not established.
- **Reading (the pre-written table):** matched ≈ no source. On these requirements biology does not improve the choice of a known design model.

---

## E5: Are the concepts new? (innovation)

**Status.** Rules written on 25 Nov 2026, before any score existed. This is the innovation test. E1–E4 as run so far measure recognition and choice between known design models; recreating a known solution is not innovation.

**Goal.** When the system may propose any working principle, how often is a concept feasible **and** new compared with published work, and does a biological source raise that rate?

**Function.** (feasible and novel, novelty score, feasibility, variety, distinct new concepts, source use) = f(source | requirement card, generator, prompt, settings)

| | |
|---|---|
| **Changed** | Source, 5 levels, none chosen using a correct answer:<br>1. **None.**<br>2. **Nature.** The sentence "consider how organisms in nature solve this".<br>3. **Known organism.** Already documented for this kind of requirement; expected to recreate known solutions.<br>4. **Far organism.** Documented for a different kind of requirement, drawn by seed.<br>5. **Far principle.** The same mechanism as 4 with the biology removed. Comparing 4 with 5 separates biology from "any distant idea". |
| **Measured** | **Primary:** share of concepts that are feasible and novel. A concept counts only if **both** judges give novelty ≥ 3, feasibility 2, fit ≥ 1, and **neither** names an existing solution with the same function and effect.<br>**Secondary:** novelty score 0–6 (higher elements differ; 7 cannot occur, because prior art is limited to the same function); share unknown (no same-function paper found); feasibility; distinct new concepts per requirement after removing near-duplicates across all sources; variety (Shah); whether the source was used. |
| **Kept fixed** | 23 requirement cards, generator (Qwen2.5-72B), prompt, at most 6 concepts per session, 3 seeds. The prior-art pool was collected before generation. |
| **Input → output** | Requirement + source → up to 6 concepts in SAPPhIRE form → closest prior art (10 from the fixed pool, 4 from Crossref) → judge compares element by element, blind to the source → novelty computed in code. |
| **Runs** | 23 × 5 × 3 = 345 sessions, 2,070 concepts. |
| **Compared by** | Paired sign-flip test over the 23 requirement cards, Holm over 3: far organism vs none; far organism vs nature; far organism vs far principle. |
| **Judges** | phi-4 (different model family from the generator) and Qwen3-VL-32B (same family; used only as the second judge). |

**Checks that decide whether novelty may be reported (S2).**

| Check | Accept if |
|---|---|
| Known solutions, rewritten as concepts (control set): share called feasible and novel | ≤ 10% |
| The two judges agree on novel (≥ 3) or not | ≥ 70%, and Cohen's κ reported |
| A person rates a blinded sample | Not done yet; until then every novelty number is provisional |

If a check fails, novelty is reported only as description and no "new design" claim is made.

**Change before scoring (26 Nov 2026, 02:30).** A known solution's own paper was among the 6 retrieved pool papers for only 69.5% of the control set, and a judge cannot recognise a recreation it is not shown. Retrieval now combines word matching (TF-IDF) with a text-embedding model (bge-large-en-v1.5) and shows 10 pool papers: 77.5%. No other setting was tried on it. About one recreation in four can therefore still look new because its paper was not found.

### E5 results (26 Nov 2026)

Data: `docs/v12/results/e5_analysis.json`, `e5_scores_*.jsonl`. 2,070 concepts, 1,716 of them distinct; both judges' outputs were all readable.

**Checks.**

| Check | Result | Passed? |
|---|---|---|
| Known solutions called feasible and novel (≤ 10%) | 1.3% (2 of 151) | Yes |
| Judges agree on novel or not (≥ 70%) | 62.1%, κ = 0.16 | **No** |
| Blinded rating of 60 concepts | No human raters; rated by Claude instead (below) | Partly: one AI coder |

**So no "new design" claim is made, and no source effect is claimed.** The numbers below are description.

| Source | Feasible and novel | phi-4: novel (≥ 3) | Qwen3-VL-32B: novel (≥ 3) |
|---|---|---|---|
| None | 1.0% | 43.7% | 14.0% |
| Nature sentence | 1.7% | 41.8% | 13.3% |
| Known organism | 1.2% | 40.6% | 12.8% |
| Far organism | 2.2% | 46.4% | 17.9% |
| Far principle | 1.4% | 43.2% | 18.8% |
| All | 1.5% (31) | 43.1% | 15.4% |
| Known solutions (control) | 1.3% | 22.5% | 2.6% |

- **Concepts pass about as often as known solutions do (1.5% vs 1.3%).** The result is within the test's own false-alarm level.
- **No source differs.** Far organism vs none +1.2 points (−0.7 to 3.4), vs nature sentence +0.5 (−1.4 to 2.7), vs far principle +0.7 (−1.2 to 2.9); Holm p = 1.0 for all three. Passing is so rare that this test could not detect a modest effect. Concepts without biology words give the same picture (1.0–2.1%).
- **The judges do not measure the same thing.** phi-4 rates feasible 98.6% of the time, so it does not separate anything. Qwen3-VL-32B is stricter on novelty but may be harsh: it gives 0 to 69% of scored concepts.
- **Reading the 31 that passed** (by Claude, not blinded, not a human rating): most are known, for example shape-memory, capillary, piezoelectric and magneto-rheological grippers, fractal and heat-pipe exchangers, variable-density honeycomb, and rotating-mesh fog collectors. Some are physically wrong: heating a panel to increase condensation, and riblets "reducing friction" to improve adhesion. None looks like a clear invention.

**Blinded rating by Claude (26 Nov 2026).** The user decided against human raters, so Claude rated the 60-concept sheet: 10 per source and 10 known-solution controls, shuffled. The rubric was the judges' own: closest known solution, novelty 0–6, feasibility 0–2, fit 0–2, plus a one-line reason. Ratings were saved (`e5_ratings_claude.csv`, SHA-256 `62367e08…`) before the key was opened. Comparison: `e5_claude_vs_judges.json`.

| | Claude | phi-4 | Qwen3-VL-32B |
|---|---|---|---|
| Novel (≥ 3) | 5 of 60 | 26 | 10 |
| Feasibility 2 | 36 | 59 | 37 |
| Feasible and novel | **0** | 26 | 3 |
| Agreement with Claude on novel, κ | — | 58%, 0.06 | 85%, 0.33 |
| Agreement with Claude on feasibility 2, κ | — | 62%, 0.05 | 82%, 0.62 |

- **No concept in the sample is feasible and novel.** The two that pass the judges' rule are a thermal-expansion edge gripper (known) and a known-solution control: a false positive.
- **Novelty of 3 or more came only with wrong physics.** All 5 concepts Claude rated novel are physically wrong, and the judges gave several of them 6: magnets repelling water, magnets holding glass, a vibrating membrane that opens pores underwater. Comparing elements rewards nonsense unless physics is checked first. In all, Claude judged 9 of 60 concepts physically wrong; phi-4 called 8 of those fully feasible.
- **phi-4 is no better than chance** against Claude on both novelty and feasibility. Qwen3-VL-32B is moderately consistent with Claude, but it is from the generator's model family.
- **The control set is too easy to recognise.** Claude picked 8 of the 10 controls from wording alone: papers restated as concepts are specific (named methods, materials) where generated concepts are generic. So the 1.3% control pass rate is weaker evidence than intended.
- **By source** (10 each, description only): concepts Claude rated identical to known work (novelty 0): known solutions 10, far organism 7, none 6, nature sentence 5, known organism 4, far principle 1. Physically wrong: 0–2 per source.
- **Limits.** One coder, and an AI rather than a person, so no inter-human reliability. The prior art is Claude's own knowledge, not a search. Claude had earlier seen the titles of the 31 concepts both judges passed; one of them is on the sheet (the thermal-expansion gripper).

**What this changes.**

1. The novelty measure must be repaired before the generator is improved; otherwise the system would be tuned to please a judge that does not work. Needed: a physics check **before** novelty (a concept that cannot work scores nothing); controls written in the same generic style as generated concepts; patents in the prior art; a positive control (real inventions compared only with work published before them); and replacing phi-4.
2. A single prompt does not produce inventions, whatever the source. The proposed next generator searches prior art, is shown its closest match, must change the physical effect, and is checked by physics. It is to be tested on the repaired measure.

**Known limits.** Blinding is partial: a concept's own words name biology in 54% of nature-sentence, 30% of far-organism, 18% of known-organism and 7% of no-source concepts, so results are also shown for concepts without such words. Prior art is papers only: patents and products are not searched, so true novelty is lower than measured. Feasibility here is judged; the physics check covers only concepts that match one of our 11 design models. Every session produced exactly 6 concepts, so quantity cannot separate the sources.


**Targeted screen (27 Nov 2026).** Claude also rated the 57 concepts that Qwen3-VL-32B called both novel and fully feasible, where an innovation is most likely to be (`e5_ratings_claude_qwen_candidates.csv`): 42 known, 10 wrong physics, 5 not meeting the requirement, **0 feasible and novel**. With the random sample this makes 0 of 107 concepts screened.

### E5-R: repairing the novelty measure (rules written 27 Nov 2026, before any new score)

| Fault found | Repair | Accept if |
|---|---|---|
| Wrong physics scored as highly novel | The judge first states the physical law, whether it acts in the claimed direction, and an order-of-magnitude check. Only concepts that pass get a novelty score; others count as not novel. | Agreement with Claude's blinded rating on physically valid or not: κ ≥ 0.6 |
| phi-4 no better than chance | phi-4 replaced by gpt-oss-120b (different maker); Qwen3-VL-32B kept as second judge | Each judge vs Claude on novel or not, 60-concept sheet: κ ≥ 0.4 |
| Controls recognisable from their wording | Every concept, generated or control, is rewritten into one fixed template by the same rewriter before judging | A cross-validated word classifier cannot tell controls from generated concepts: AUC ≤ 0.65 |
| No test that real inventions are recognised | Positive controls: about 25 dated inventions, judged only against prior art published before their date | ≥ 50% called feasible and novel (the memory check is ignored for them, since judges may know them) |
| Known solutions slip through | Restated known solutions (negative controls), rewritten as above | ≤ 10% called feasible and novel |

**Two novelty pipelines, compared (added 27 Nov 2026, before any score).** Both see the same rewritten concepts and the same physics check and feasibility ratings, taken from gpt-oss-120b. They differ only in how they decide novelty level ≥ 3 (a physical effect not yet used for this function):

- **J (judge).** A model reads the concept's 14 retrieved papers and compares SAPPhIRE elements, as in E5. Run with gpt-oss-120b and Qwen3-VL-32B.
- **G (graph).** gpt-oss-120b tags every prior-art paper of the requirement (its whole pool and every Crossref paper found for its concepts) with whether it serves the function and which effects it uses, chosen from one fixed list of about 70 physical effects. The concept's effect is tagged the same way. Novel = no paper serving the function uses that effect.

| Test set | Size | Measure | Accept if |
|---|---|---|---|
| Restated known solutions | 151 | called feasible and novel | ≤ 10% |
| Famous but incremental inventions (same effect as earlier work, e.g. daytime radiative cooling 2014, fog harp 2018) | 4 | called novel | 0 of 4 |
| New-effect inventions, against work before their date (e.g. gecko tape 2003, electroadhesive climbing 2008, liquid-infused surfaces 2011) | 5 | called novel | ≥ 3 of 5 |
| Claude's ratings (117 concepts) | 117 | physics valid, κ | ≥ 0.6 (shared check) |
| Claude's ratings, concepts Claude judged known and physically valid | about 85 | called novel | ≤ 10% |
| Style: controls vs generated, after rewriting | 2,221 | word-classifier AUC | ≤ 0.65 |

Also reported: agreement of J and G on all 2,070 concepts, GPU time of each, and the E5 source comparison with each pipeline. A pipeline that fails any row is not used for claims. The dated test sets are small, so they detect only gross failure.

If every check passes, the 2,070 concepts are rescored and E5's tests are rerun.

### E5-R results (27 Nov 2026, GPU job 9079)

All stages ran with almost every output readable (1 of 2,230 gpt-oss judgements unreadable; 8,348 papers tagged). Data: `docs/v12/results/r_compare.json` and `r_*.jsonl`; script `scripts/v12/r_compare.py`.

| Check (pass mark) | J gpt-oss | J Qwen | J both | G graph |
|---|---|---|---|---|
| Known solutions called feasible and novel (≤ 10%) | 2.6% | 2.0% | 0% | 0% |
| Incremental inventions called novel (0 of 4) | **2 of 4** | **1 of 4** | **1 of 4** | 0 of 4 |
| New-effect inventions called novel (≥ 3 of 5) | **2 of 5** (2 undecided) | **1 of 5** (3 undecided) | **1 of 5** | **2 of 5** |
| Concepts Claude judged known, called novel (≤ 10%) | **39%** | **25%** | **15%** | 8.7% |
| Shared physics check vs Claude (κ ≥ 0.6) | **0.28** for all | | | |
| Style after rewriting (AUC ≤ 0.65) | **0.70** for all (0.905 before) | | | |
| Concepts called feasible and novel | 8.5% | 4.4% | 2.2% | 1.0% (20) |

**No pipeline passes every check, so neither is used for claims.**

- **G (graph) has the fewest false alarms.** It passes every check on not calling known things new, which no J variant does. J and G agree on 86% of concepts (κ = 0.40).
- **Both fail to recognise real new-effect inventions.** J usually cannot decide, because none of the papers it is shown serves the same function. G fails because its "serves the function" tag is too loose: gecko tape (2003) was blocked by a 1955 paper on van der Waals forces between glass surfaces, and electroadhesive climbing (2008) by a 1967 paper on surface charging. One positive label was itself weak: gecko-adhesive grippers (2008–2012) predate the 2013 space-gripper case.
- **The shared physics check measured the wrong thing.** gpt-oss failed 36 concepts that Claude rated physically valid, mostly because the effect was too small for the requirement ("physics is valid but net cooling power is too low"). Its prompt asked for a magnitude check against the requirement, which mixes physics with fit. That is a design error in the prompt, not only in the model. It also failed 24% of restated known solutions.
- **The memory check is unreliable.** gpt-oss named made-up patents (for example "US Patent 9,123,456") as known solutions.
- **What G's 20 novel concepts are.** Read by Claude, not blinded: most are known outside our prior art (magneto-rheological, magnetic and capillary grippers, plastron membranes, thermally switchable adhesives). G calls them new only because the paper pool lacks them. 11 of the 20 come from the far-principle source; this is not tested and not claimed.

**Next repair, if pursued.**
1. Make "serves the function" strict: a paper counts only if it describes a device or method for the function, not a study of the effect.
2. Split the physics check into law and direction only, and report magnitude under fit.
3. Widen G's prior art beyond our paper pool (patents, or a much larger search), since its errors are now mostly coverage.
4. Collect more and better-dated positive controls.

### E5-R2: fixes before the rerun (written 27 Nov 2026, before any rerun score)

Pass marks and test sets are unchanged. Changes:

1. **Strict function tag (G).** A paper serves the function only if it describes or tests a specific device, material or method built to perform that function. Studies of a physical effect, biology, measurements or other functions do not count.
2. **Physics check = law and direction only (shared).** Whether the effect is large enough moves to fit.
3. **Wider prior art for G.** Per requirement, 200 more Crossref papers found by a hand-written function query that names no effect (`scripts/v12/r_function_search.py`). J keeps its 14 papers per concept by design.
4. **Stricter rewrite template.** Fixed lengths per field, generic engineering terms. Concepts were 39 words (controls) against 34 (generated).
5. **Reporting only.** The style check is also reported with generated concepts resampled to the controls' requirement mix; the pass mark stays on the original test. The gecko space-gripper case is also reported separately, because earlier gecko-adhesive grippers (2008–2012) make its "new effect" label doubtful. If any fails, the measure is not used for claims. Claude's ratings act as the reference because there are no human raters; this is a limit. Patents remain unsearched (no free patent search interface was available).

### E5-R2 results (27 Nov 2026, GPU job 9080)

All stages ran: 0 of 2,230 rewrites unreadable, 2 gpt-oss and 1 Qwen judgements unreadable, 12,457 papers tagged (8,348 in round 1). Data: `docs/v12/results/r2/` (`r_compare.json`, `r_*.jsonl`, and the function-search papers `r_function_papers.json`). Bold = fails its pass mark.

| Check (pass mark) | J gpt-oss | J Qwen | J both | G graph | G, round 1 |
|---|---|---|---|---|---|
| Known solutions called feasible and novel (≤ 10%) | 3.3% | 1.3% | 0% | 0% | 0% |
| Incremental inventions called novel (0 of 4) | **1 of 4** | **1 of 4** | **1 of 4** | 0 of 4 | 0 of 4 |
| New-effect inventions called novel (≥ 3 of 5) | **1 of 5** (3 undecided) | **0 of 5** (4 undecided) | **0 of 5** | 3 of 5 (1 undecided) | **2 of 5** |
| Concepts Claude judged known, called novel (≤ 10%) | **37%** | **18.5%** | **15.2%** | **17.4%** (16 of 92) | 8.7% |
| Shared physics check vs Claude (κ ≥ 0.6) | 0.68 for all (92% agree; round 1: 0.28) | | | | |
| Style after rewriting (AUC ≤ 0.65) | **0.669** for all (round 1: 0.701; requirement-matched: 0.768) | | | | |
| Concepts called feasible and novel | 8.3% | 2.4% | 1.2% | 1.7% (35) | 1.0% |

**No pipeline passes every check, so neither is used for claims.** G now fails two rows (one in round 1 by the new-effect mark, but that row was failed by all); J fails three or more.

- **The physics fix worked, with a caveat.** Splitting law and direction from magnitude raised agreement with Claude from κ 0.28 to 0.68. The fix was designed after reading the round-1 disagreements on these same 115 ratings, so 0.68 is an optimistic estimate.
- **The strict function tag fixed G's positives and cost it precision.** Electroadhesive climbing (2008) and liquid-infused surfaces (2011) are now called novel; gecko tape (2003) is undecided, because no tagged paper before 2003 serves the function. The doubtful gecko space-gripper case (2013) is called not novel, which fits the earlier gecko-adhesive grippers; without it G scores 3 of 4. But fewer papers now count as serving the function (2,867 of 12,457, against 3,498 of 8,348), so more known designs fall through.
- **What G's 16 misses are** (read by Claude, not blinded). About 11 are coverage gaps: capillary grippers, shape-memory alloy and polymer grippers, MR-fluid grippers and electroactive adaptive surfaces are known, but no paper among the 41 to 151 serving each requirement uses them. About 5 are concept mis-tags: a rotating fog mesh tagged as centrifugal separation (it still collects by impaction), and SMA grippers tagged by their actuator rather than by what holds the object.
- **The rewriter ignored the length rule.** `how_it_works` has a median of 11 words, not 25–30. Lengths are now matched (controls 26.4 words, generated 25.4; round 1: 33.8 against 28.9) and the style AUC fell to 0.669, but the requirement-matched AUC stays at 0.768. Controls and generated concepts differ in content (mainstream against unusual mechanisms), which no rewrite can remove. This row probably cannot pass as designed.
- **J is not improved by more fixes on its side.** It still cannot decide most dated positives, because its 14 papers per concept rarely serve the same function before the date, and gpt-oss still names known solutions loosely (37% of Claude-known concepts called novel).

**What this means for the 2,070 concepts.** Nothing is claimed. G's 35 feasible-and-novel concepts are not rated. Its errors in this round are mostly known designs missing from the papers, so most of the 35 are likely to be known as well. The estimate under E5 (most likely no real innovation, fewer than 1% with more than 95% confidence) stands. *(Correction, 6 Dec 2026: this estimate is a judgement, not a computed bound. The computed bound is 5.8%: 0 of 50 random generated concepts, one-sided 95%.)*

**Next steps, if pursued.** Every further fix is checked on the same 9 dated controls and 92 Claude ratings, so further rounds risk fitting the measure to its tests. Before any round 3:
1. Collect a fresh held-out set: at least 10 new dated new-effect inventions, at least 10 incremental ones, and about 60 more concepts rated blind by Claude. Score round 3 only on these.
2. Allow up to 2 effects per concept, and tag the effect that delivers the function, not the actuator.
3. Widen prior art by known-solution queries, for example a function query plus each listed effect. This finds papers for effects already in use, which is exactly G's coverage gap.

### E5-R3: held-out test (rules written 28 Nov 2026, before any round-3 score)

Rounds 1 and 2 used the same test sets for both diagnosis and scoring. Round 3 is scored on a held-out set that has played no part in any fix. Only pipeline G is developed further; J is rerun and reported, but not changed.

**Held-out set.**
- **New-effect inventions (5).** Each used a physical effect not used before for its function:
  - riblets, P-FLD-01, 1978 (Walsh & Weinstein, AIAA paper 78-1161);
  - electrostatic wafer chuck, P-ADH-02, 1973 (Wardly, Rev. Sci. Instrum. 44:1506);
  - ultrasonic squeeze-film wafer levitation, P-ADH-02, 1996 (Hashimoto, Koike & Ueha, J. Acoust. Soc. Am. 100:2057);
  - superhydrophobic self-cleaning surfaces, P-WET-01, 1997 (Barthlott & Neinhuis, Planta 202:1);
  - superhydrophobic wall drag reduction, P-FLD-02, 1999 (Watanabe, Udagawa & Udagawa, J. Fluid Mech. 381:225).

  I could not date more than 5 with confidence, so this is fewer than the 10 planned.
- **Incremental inventions (10).** Famous designs that use the same effect as earlier work for the same function:
  - Stickybot, P-ADH-01, 2008;
  - electroadhesive soft gripper, P-ADH-02, 2016;
  - candle-soot superamphiphobic coating, P-WET-01, 2012;
  - glass–polymer radiative-cooling metamaterial, P-THM-01, 2017;
  - BaSO4 radiative-cooling paint, P-THM-01, 2021;
  - AeroSHARK riblet film, P-FLD-01, 2022;
  - Mitsubishi air lubrication system, P-FLD-02, 2010;
  - multilayer polymer mirror film, P-OPT-03, 2000;
  - fog-mesh wettability and spacing design, P-MT-03, 2013;
  - octet-truss micro-lattice, P-STR-02, 2014.

  Built as before (`scripts/v12/r_dated.py --heldout`): pool papers before the year, plus Crossref papers before the year found by a function query that names no effect.
- **Claude's blinded ratings (60).** 12 generated concepts per source, drawn at random (seed 28) from concepts not rated before. I rate them from the concept text alone, before reading any pipeline output for them, and save the ratings with their SHA-256 before running the comparison.

**Changes to G (decided from round-2 errors on the development set only).**
1. **Concept tag.** 1–2 effects that deliver the function (what holds, reflects or lowers drag), not the effect that drives or switches it. A concept is novel only if no paper serving the function uses any of its effects.
2. **Known-solution search.** For each requirement and each of the 77 effects, 10 Crossref papers are found for "function query + effect name". They get the same strict tag, so effects already in use for the function are found directly.

**Pass marks (held-out set unless noted).**

| Check | Accept if |
|---|---|
| New-effect inventions called novel | ≥ 3 of 5 |
| Incremental inventions called novel | ≤ 1 of 10 |
| Shared physics check vs Claude, held-out ratings | κ ≥ 0.6 |
| Concepts Claude judged known and physically valid, called novel | ≤ 10% |
| Restated known solutions called feasible and novel (not held out) | ≤ 10% |
| Style after rewriting | AUC ≤ 0.65 (unchanged) |

- "Undecided" counts as not called novel. For the oldest cases (1973, 1978), Crossref has few earlier abstracts, so they may be undecided. Undecided cases are reported.
- The development set (the 9 earlier dated controls and 117 earlier ratings) is reported alongside, but has no pass mark.
- If every row passes, G is used for claims. If the style row is the only failure, G's results are reported as provisional, with the content difference between controls and generated concepts named as the confound. Otherwise nothing is claimed.
- If G is used, the 2,070 concepts are rescored, and I blind-rate every concept G calls feasible and novel (up to 60, mixed with an equal number of others) before any claim.

### E5-R3 results (4 Dec 2026, GPU job 9237)

All stages ran: 0 of 2,245 rewrites unreadable, 5 gpt-oss and 1 Qwen judgements unreadable. The known-solution search added 7,816 papers, and 18,980 papers were tagged in all; 3,177 serve their function. Data: `docs/v12/results/r3/`. Bold = fails its pass mark.

**Disclosure.** While testing `r_compare.py` on round-2 data on 28 Nov, I saw one held-out number before this run: round 2's physics κ against the held-out ratings, 0.22. The physics prompt was already fixed for round 3 and was not changed, so this could not steer any change. The rest of that dry-run output was deleted unread.

| Held-out check (pass mark) | J gpt-oss | J Qwen | J both | G graph |
|---|---|---|---|---|
| New-effect inventions called novel (≥ 3 of 5) | 3 of 5 (2 undecided) | **1 of 5** (3 undecided) | **1 of 5** | **2 of 5** (3 undecided) |
| Incremental inventions called novel (≤ 1 of 10) | 1 of 10 | 0 of 10 | 0 of 10 | 0 of 10 |
| Shared physics check vs Claude (κ ≥ 0.6) | **0.26** for all (80% agree; 95% CI −0.03 to 0.53) | | | |
| Claude-known and valid, called novel (≤ 10%) | **30.4%** (14 of 46) | 8.7% | 8.7% | 6.5% (3 of 46) |
| Restated known solutions called feasible and novel (≤ 10%) | 2.6% | 1.3% | 0% | 0.7% |
| Style after rewriting (AUC ≤ 0.65) | **0.668** for all (requirement-matched: 0.768) | | | |

| Development set (no pass mark) | J gpt-oss | J Qwen | J both | G graph | G, round 2 |
|---|---|---|---|---|---|
| New-effect inventions called novel | 2 of 5 | 0 of 5 | 0 of 5 | 3 of 5 | 3 of 5 |
| Incremental inventions called novel | 1 of 4 | 1 of 4 | 1 of 4 | 0 of 4 | 0 of 4 |
| Claude-known called novel | 30.4% | 18.5% | 10.9% | 6.5% (6 of 92) | 17.4% (16 of 92) |
| Physics κ vs Claude (115 ratings) | 0.39 (95% CI 0.13 to 0.63) | | | | 0.68 |
| Concepts called feasible and novel | 7.3% | 2.6% | 1.4% | 0.7% | 1.7% |

**G fails three rows (new-effect, physics, style), so by the rules above nothing is claimed** and the 2,070 concepts are not rescored for claims. No pipeline passes every row.

- **G's novelty logic was right on every held-out invention it could decide.** It called 2 of 2 decided new-effect inventions novel (ultrasonic wafer levitation 1996, superhydrophobic drag reduction 1999) and 0 of 10 incremental ones. All 15 effect tags were correct. The 3 undecided cases (electrostatic chuck 1973, riblets 1978, lotus glass 1997) have no tagged paper before their year that serves the function: Crossref holds 26–34 earlier abstracts for each, none on the function. The rules named this risk for 1973 and 1978 in advance and count undecided as not novel, so the row fails as written. The test is limited by old literature, not by G's lookup: genuinely new effects are mostly old, and indexed abstracts before about 1990 are sparse.
- **The two G changes fixed most known designs being called novel.** Claude-known concepts called novel fell from 17.4% to 6.5% on the development set and are 6.5% on the held-out set. The 3 held-out misses are coverage gaps: two capillary-adhesion grippers and an electroactive-polymer panel, all known, but no serving paper in the graph uses them.
- **The physics check is unstable, not merely weak.** The judge prompt and the rewrites (2,228 of 2,230 identical) are unchanged since round 2, and sampling is at temperature 0. Yet gpt-oss changed its physics verdict on 156 of 2,230 concepts (7%), including 7 of the 115 development ratings. That moved κ from 0.68 to 0.39, because only 19 of the 115 are physically wrong by Claude's ratings, and a few flips swing κ a lot. Round 2's pass was within this noise. The likely cause is that batched GPU inference is not bit-exact, and gpt-oss's long reasoning amplifies small differences.
- **Style is unchanged** (AUC 0.668; 0.768 with requirements matched). This is the content difference between mainstream controls and unusual generated mechanisms described in round 2.
- **J gpt-oss now passes the new-effect row** (3 of 5) but still calls 30% of known concepts novel, so it stays unusable.

**What this means for the 2,070 concepts.** G, the best measure so far, calls 0.7% of them feasible and novel (about 14). Its remaining errors are known designs missing from the graph, so most of these are probably known as well. Nothing is claimed, and the E5 estimate stands: most likely no real innovation, fewer than 1% with more than 95% confidence (a judgement; the computed bound is 5.8%, see the correction under E5-R2).

**Next steps, if pursued.**
1. **Physics.** Take a majority vote over 3–5 runs or several judges, and report the flip rate. Measure κ with a bootstrap interval; at 14–19 invalid cases a single κ is too noisy to pass or fail on.
2. **New-effect test.** Add post-1990 new-effect inventions, where earlier literature is indexed. Otherwise add pre-1990 papers from a source with older abstracts, and count "no earlier serving paper" as its own outcome, not a fail.
3. **Coverage.** Capillary adhesion and electroactive polymers still lack serving papers; the known-solution query for them should be checked by hand.

### E5-P: a decision-tree physics check (rules written 4 Dec 2026, before any score)

Round 3 showed two faults in the shared physics check. It is unstable: 7% of verdicts changed between identical runs. It is also narrow: it asks only whether the law is real and acts in the claimed direction, inside a long prompt that also compares 14 papers. The design literature (sources in `research_notes/BID evaluation methods/`) gives this replacement.

**How design studies rate feasibility.**
- **No BID paper checks physics automatically.** Feasibility is rated by people, so the method has to come from how their ratings are made reliable.
- **Fixed questions beat a single overall rating.** Linsey (2007) rates technical feasibility with two questions. "Is it technically feasible?" No scores 0. Otherwise, "Is it technically difficult for the context?" Yes scores 1, no scores 2. Vandevenne et al. (2016, Design Studies 46) had two judges apply this tree independently and reached free-marginal κ 0.86. Glier et al. (2012) and Kim et al. (2014) use the same scale. Overall quality ratings are the least reliable score (Fu et al. 2013: r ≈ 0.52 between raters), and Ma et al. (IDETC 2023) dropped quality for that reason.
- **Repeated judging, with disagreement treated as undecided.** EngDesign (NeurIPS 2025) runs 3 trials per task and reports how often all of them pass. Edwards et al. (2025) run each judge 3 times. MT-Bench (Zheng et al. 2023) counts inconsistent verdicts as ties.
- **Judges validated against raters, next to rater–rater agreement.** BlenderLLM reports judge–human κ 0.79 against human–human 0.88. Edwards et al. add bootstrap intervals and equivalence tests.

**The new check** (`r_common.physics_prompt`, `r_gpu.py physics`).
1. **Physics only.** A separate prompt sees the requirement and the rewritten concept, with no papers and nothing about novelty.
2. **Linsey's tree, with the first question split into five yes/no questions.** These are the five ways a mechanism fails in my ratings so far:
   - *mechanism:* a real effect produces the function;
   - *applies:* the effect acts on these materials and media;
   - *direction:* it pushes the quantity the claimed way;
   - *conservation:* it is consistent with energy and mass conservation and the second law in steady operation;
   - *size:* it is within about a hundredfold of what is needed.

   Any "no" means feasibility 0. If all five are yes, Linsey's second question gives 1 (difficult) or 2. The examples in the prompt are textbook cases, none taken from a rated concept.
3. **Ten sampled answers per concept** (temperature 0.7). A concept is valid if more than 5 of the 10 say valid, invalid if more than 5 say invalid, and otherwise undecided. An undecided concept cannot pass the feasibility gate. An unreadable answer is never counted as invalid (the old check counted it so).
4. **Stability** is measured without a second run: the majority of answers 1–5 is compared with the majority of answers 6–10.
5. **Two judges, run independently:** gpt-oss-120b (the primary, the same model as before, so only the method changes) and Qwen3-VL-32B. Their agreement is reported, and so is a panel that needs both to agree.

**Fresh held-out ratings.** The 175 earlier ratings shaped these questions, so they are reported only as a development set, and its κ is optimistic.
- 100 new generated concepts: 20 per source, seed 29, excluding all 175 rated before (`r3_blind_sample.py CONCEPTS OUT 20 29 e5p`).
- I rate them blind with the same tree, before any physics score exists, and save the ratings with their SHA-256.
- A second Claude rater rates the same sheet independently with the same tree. It runs in a fresh context and sees only the sheet and the tree. Its agreement with me is the rater–rater reference, as in Vandevenne's two judges.

**Pass marks** (gpt-oss majority vote, held-out ratings unless noted).

| Check | Accept if |
|---|---|
| κ vs my ratings, undecided counted as invalid | ≥ 0.6 (bootstrap 95% interval reported) |
| Verdict changes between the two halves of the votes | ≤ 3% of concepts (old check: 7% between runs) |
| Undecided concepts | ≤ 5% |
| Restated known solutions and dated inventions called valid (not held out) | ≥ 90% |

- Reported without a mark: κ against the second Claude rater, the Claude–Claude κ, judge–judge κ, the panel, decided-only κ, and the old check on the same 100 concepts.
- If all four pass, this becomes the physics gate for any later E5 scoring. It does not change the E5-R3 verdicts, which stand as recorded. If any fails, the gate stays unvalidated and no feasibility claim rests on it.
- Cost: one GPU job, about 2,245 concepts × 10 answers × 2 judges, likely 1–2 hours on one GPU.

### E5-P results (4 Dec 2026, GPU job 9258)

**Ratings and job.**
- My ratings were committed before the run (`e5p_ratings_claude.csv`, SHA-256 `cef6abf6…`): 35 of 100 physically wrong, 18 difficult, 47 buildable.
- The second rater's were committed before the run too (`e5p_ratings_claude_b.csv`, `ac6b488a…`): 47 wrong, 11 difficult, 42 buildable.
- The job ran in 25 minutes on one GPU, with 0 unreadable answers from gpt-oss and 2 of 22,450 from Qwen. Data: `docs/v12/results/p/`. Bold = fails its pass mark.

| Check (pass mark) | gpt-oss (primary) | Qwen | Old check (gpt-oss, round 3) |
|---|---|---|---|
| κ vs my held-out ratings (≥ 0.6) | **0.54** (95% CI 0.36–0.70; 79% agree) | 0.44 (0.24–0.62) | 0.38 (0.21–0.55) |
| Verdict changes between vote halves (≤ 3%) | **6.7%** | 1.4% | 7% between whole runs |
| Undecided (≤ 5%) | 2.8% | 0.7% | n/a |
| Known solutions and dated inventions called valid (≥ 90%) | 90.9% (159 of 175) | 92.6% | n/a |
| κ vs the second rater | 0.49 | 0.38 | |
| κ vs my development ratings (175) | 0.49 | 0.43 | 0.34 |

- **Rater–rater κ (me vs the second Claude rater):** 0.76 (95% CI 0.63–0.88; 88% agree). The second rater is stricter: 47 wrong against my 35.
- **Judge–judge κ (gpt-oss vs Qwen):** 0.64. A panel that needs both judges to agree reaches κ 0.52, with 12 of the 100 undecided.

**The new check fails two of the four marks, so the physics gate stays unvalidated** and no feasibility claim rests on it.

- **It is better than the old check, but not good enough.** On the same 100 held-out concepts, κ rose from 0.38 to 0.54, and on the development ratings from 0.34 to 0.49. It still falls short of the 0.6 mark and well short of the rater–rater 0.76, so the judge agrees with either rater less than the two raters agree with each other.
- **gpt-oss's errors run both ways.** Of my 35 wrong concepts it called 10 valid; of my 65 valid ones it called 8 invalid. Its most common "no" is to the size question.
- **Qwen is stable but too lenient.** Its halves flip only 1.4%, but it calls 16 of my 35 wrong concepts valid.
- **Stability fails as measured, but the full vote is steadier.** gpt-oss gives the same answer on all 10 samples for only 66% of concepts at temperature 0.7, so two 5-answer halves differ on 6.7%. A single half differs from the full 10-answer verdict on only 1.8%. The mark was set on halves, so the row fails as written.
- **Known designs pass.** 91% of restated known solutions and dated inventions are called valid. Their rewrites are short and generic, so they are mainly a test against false alarms.

**What this means.** The decision tree and voting improved agreement by about 0.16 κ, but an open-weight judge still does not rate physics as consistently as two careful raters. Feasibility counts from either check remain descriptive. The E5 estimate is unchanged.

**Next steps, if pursued.** The 100 held-out ratings have now been used, so any further change needs a fresh set.
- Run the judge at temperature 0 with several prompt orderings instead of sampling.
- Rate the five questions separately against the per-question answers, to find which question carries the disagreement. The size question is the likely one.
- Use the strongest available judge for physics only.

---

## Supporting checks

These validate the tools E1–E4 depend on. They do not answer a research question themselves.

### S1: Design-model audit

**Goal.** Does each design model pass good designs and fail bad ones?

**Function.** (false pass rate, false fail rate, agreement with a detailed calculation) = f(kind of design | design model, requirement card)

| | |
|---|---|
| **Changed** | Kind of design: known-good (taken from published data or products, with reported performance) / deliberately broken (each violates exactly one requirement, or the conditions where the equations hold) / random designs from the optimiser. |
| **Measured** | False pass: a broken design passes. False fail: a known-good design fails. Agreement of the pass/fail result with a more detailed calculation on the random designs:<br>- optics: an exact multilayer optics calculation;<br>- panels and lattices: a finite-element model;<br>- heat: the earlier numerical scorer.<br>Also simple rule checks, for example that a thicker face sheet never makes a panel less stiff. |
| **Kept fixed** | The design model's code and the requirement card. |
| **Input → output** | Design + requirement card → the design model's pass/fail and margins → compared with the expected result. |
| **Runs (planned)** | Per design model (11): 10 known-good, 10 broken and 20 random designs. 440 designs in total, CPU only. |
| **Accept if** | False pass ≤ 5% and false fail ≤ 10%. Otherwise the design model is fixed or excluded before E3 and E4. |

**First results (done, 23 Nov 2026, CPU).** The comparison covered the four design models that have a more detailed calculation, on all their compatible requirement cards. For each, 200 random designs and 200 near-optimal designs (the optimiser's best with small changes) were checked. Script: `scripts/v12/s1_audit.py`. Data: `docs/v12/results/s1_audit_summary.json`.

| Design model | Detailed calculation | Designs | Before fix | After fix |
|---|---|---|---|---|
| Radiative cooling | earlier numerical scorer | 1,200 | 0 false pass, 0 false fail | — |
| Counter-current exchanger | earlier numerical scorer | 800 | 0, 0 | — |
| Phase-change storage | earlier numerical scorer (1-D melting simulation) | 1,200 | **31 of 33 passes were false**, all on the capacity bound | 0, 0 |
| Multilayer reflector | exact transfer-matrix optics | 1,200 | **241 of 498 passes were false**; 80 false fails | 1 false pass, 20 false fails (wavelength-grid resolution) |

- **Phase-change storage.** The optimiser exploited a gap: material density and latent heat were separate design variables. It combined their maxima into 361 MJ/m³, more than any real material holds (paraffin about 172; the best salt hydrates about 298). Fix: a new requirement caps the volumetric latent heat at the paraffin value used by the detailed calculation.
- **Multilayer reflector.** The quarter-wave formulas are exact only when every layer is exactly a quarter wave. The design model allowed a 0.8–1.25 ratio, which moves the real peak by about 18 nm against a ±10 nm tolerance. The formulas also overstate reflectance when the low-index layer faces the light. Fix: the design model now computes the exact spectrum (transfer-matrix method, about 0.25 ms per design). The number of layer pairs was already rounded down to a whole number in the check.
- **Not yet audited.** The other seven design models (panels, lattices, riblets, adhesion, wetting, fog and plastron) still need their detailed calculations.

**Effect on the pilot.** With the fixed design models, and the optimiser searching wide ranges on a log scale, the comparison of methods on the 66 photo runs (pilot part 2 of E3) becomes:

| Method | Feasible |
|---|---|
| Language model's free choice | 85% |
| Fixed rule | 98.5% |
| Random compatible design model | 98.5% |
| Best compatible design model | 100% |

The language model's remaining failures are almost all design-model names that do not exist.

### S2: Novelty-score check

**Goal.** Does the automatic novelty score agree with an independent coding?

**Function.** (agreement) = f(coder | designs, prior art)

| | |
|---|---|
| **Changed** | Coder: the automatic SAPPhIRE comparison / a second, independent coder (preferably a person trained in SAPPhIRE; otherwise a model from a different family). |
| **Measured** | Percent agreement on the novelty score. Also a distractor check: prior-art documents that share wording with the design but not its mechanism must not lower the score. |
| **Kept fixed** | The designs and their prior-art lists. |
| **Input → output** | Design + its 10 closest prior-art documents → novelty score from each coder. |
| **Runs (planned)** | 60 designs (sampled evenly across E4's source conditions) × 2 coders. Plus 20 distractor documents. |
| **Accept if** | Agreement ≥ 70%, the threshold used in SAPPhIRE novelty studies ([Keshwani et al. 2017](https://researchonline.rca.ac.uk/3743/)). Otherwise novelty is reported only as a secondary measure. |

### S3: Judge check (only if judged ratings are reported)

**Goal.** Are the judge model's ratings stable enough to report?

**Function.** (order agreement, judge–person agreement) = f(presentation order, rater | design pairs, rating criteria)

| | |
|---|---|
| **Changed** | Presentation order: A then B / B then A. Optionally, the rater: the judge model / two external people. |
| **Measured** | Order agreement. A pair whose two orders disagree counts as a tie ([MT-Bench rule](https://arxiv.org/abs/2306.05685)). If people take part: agreement between the judge model and each person, next to agreement between the two people. Both are measured with weighted kappa, an agreement statistic that corrects for chance. |
| **Kept fixed** | The design pairs, the criteria and the judge model's settings. |
| **Input → output** | Two blueprints + one criterion → which is better, or a tie. |
| **Runs** | 50 design pairs × 2 orders per criterion; optionally 2 people × 50 pairs. |
| **Accept if** | Order agreement ≥ 80% on a criterion. Below that, the criterion is reported only as description. Pilot values: soundness 90%, novelty 70%, overall 59%, practicality 51%. |

---

## Order of work

1. Run **S1** and fix the design models.
2. Build **choice-sensitive requirement cards**. Vary the numeric targets of at least 30 base cards until each variant has a compatible design model that can meet it and one that cannot. Check each variant with the optimiser before use.
3. Build the **solution cards** and the **prior-art index**, then run **S2**.
4. Run **E1, E2, E3 and E4**, in that order. Write down each experiment's thresholds and power calculation before its full run.

## Names used in earlier documents

| Name here | Earlier name |
|---|---|
| Solution card | Mechanism card, biology card |
| Requirement card | Engineering problem, problem card |
| Design model | Physics card (code in `flbds/v11/cards/`) |
| Open mode / fixed mode | Mode B / Mode A |
| No source | NOBIO |
| E1 | E1, E1b |
| E2 | Rediscovery, part of E1 |
| E3 | V10 design loop; E3, E3b, E3c |
| E4 | RQ3 and RQ4; E2 judged blueprints |
| S1, S2, S3 | Card audits; prior-art novelty; judge order consistency |
