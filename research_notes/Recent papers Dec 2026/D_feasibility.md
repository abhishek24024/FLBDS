# D. Feasibility checking (problem 2) and image-based reasoning (problem 6)

Searched 10 Dec 2026. I opened each paper below on its arXiv abstract page, NeurIPS page or ACL Anthology page. The arXiv API returned HTTP 429 (rate limit), so I used web search to find candidates. OpenReview showed a browser check, which I did not try to get past. The papers are ranked best first.

---

### 1. Calculation and rejection diverge in language models tested at known mechanical limits (plus its companion paper)
- **Authors / date / venue:** Shaoliang Yang and Jun Wang; arXiv preprint, v1 posted 28 Oct 2026. https://arxiv.org/abs/2610.38096
- **Companion paper:** *Language models can notice an impossible engineering problem yet still report it as solved*, the same authors, v1 posted 5 Oct 2026. https://arxiv.org/abs/2610.06668
- **Method and evidence:** The authors generated beam and disk problems with the load or speed set at a known percentage above or below the plastic collapse or burst limit. They checked each model's limit calculation in a separate question.
  - Across 12 models and 4,860 calls, some models rejected a design when asked only "is it feasible?" but accepted the same design when asked for a full answer marked "solved".
  - Three models accepted beams 10–30% past collapse even though they calculated the limit correctly elsewhere.
  - Rewording the decline instruction did not carry over reliably to new designs.
  - In the companion paper (30 pairs of valid and flawed problems, 14 models), 11 of the 12 missed rejections were cases where the model named the flaw but still marked the original problem "solved".
- **Code and data:** https://github.com/nbbllxx0/Certified-feasibility-margins. Code is MIT; data (items, answer keys, model replies) is CC BY 4.0. It includes generators, reference solvers, prompts, a grader and `reproduce_all.py`.
- **Problem:** 2 (also 3).
- **How we would use it:** Build a calibrated control set from our own 11 design types, which already come with physics equations.
  - For each design type, generate concepts at −30, −10, +10 and +30% from a hard limit, such as stress, power density or heat flux.
  - Keep the judge (gpt-oss-120b) and the 10 votes the same.
  - Compare three formats: (a) the current 5-question Linsey tree; (b) a single question, "feasible / infeasible only"; (c) a full design answer with a status label.
  - Measure the rejection rate on infeasible items, false alarms on feasible items, and agreement between the formats.
  - Report the exact prompt, as the authors recommend.
  - This gives a reference with a known answer, so the judge can be checked without the kappa against a model reference.
- **Effort:** S (their harness is reusable).
- **Risks:** Their items are simple mechanics problems; our concepts are qualitative and may not have a single sharp limit. Most of the tested models are closed-weight.

### 2. Estimating LLM Judge Error Rates and Outcome Prevalence with Limited or No Gold Labels
- **Authors / date / venue:** Yichi Zhang and Ignacio Martinez; NeurIPS 2026 workshop "Can We Trust the Judge?", Dec 2026 (the page shows no exact day). https://neurips.cc/virtual/2026/161252
- **Method and evidence:** The authors collected 52,500 decisions from seven open-weight judges (1B–32B parameters), using three prompt conditions and 10 samples per item.
  - Ten repeated ratings carried the information of only **1.06–1.81 independent ratings**.
  - Treating the repeats as independent gave intervals about 2.7× too narrow.
  - A binomial latent-class model covered the human-label value in 0 of 42 cells. A beta-binomial model brought coverage back to 0.90.
  - A small labelled sample is enough to estimate the gap between a judge's acceptance rates on correct and incorrect answers.
- **Code and data:** The abstract says all ratings and code are released. The NeurIPS page links only to OpenReview (`iT5QZlQlz8`), which I could not open.
- **Problem:** 2 and 4.
- **How we would use it:** On our stored votes (10 per concept), estimate the overdispersion between votes on the same item and the effective number of votes. Then replace the majority vote with a beta-binomial latent-class estimate. Use 30–50 concepts labelled by our 2–3 recruited humans as the gold set.
  - **Kept the same:** the judge and the concepts.
  - **Changed:** how votes are aggregated, and where the variation comes from (prompt paraphrases instead of resampling at the same temperature).
  - **Measured:** effective number of votes, interval coverage, and kappa against the humans.
- **Effort:** S.
- **Risks:** Code not yet located. Workshop paper, not peer reviewed in full.

### 3. Physics as the label for measuring and correcting materials reasoning in multimodal models (MatPCR)
- **Authors / date / venue:** Hasan Kurban et al.; arXiv v1 posted 10 Sep 2026, v2 22 Nov 2026. https://arxiv.org/abs/2609.12181
- **Method and evidence:** The checks need no labels. Six families of programmatic "oracles" test whether the numbers a model *states* in its reasoning obey physical constraints, for example diffraction geometry, microscopy scale and stability limits. The result is a Physical-Consistency Rate (PCR).
  - Over 9 models and 4,334 checkable records, PCR ranged from 0.556 to 0.778.
  - "Constraint-Grounded Self-Verification" (feeding violations back to the model) reduced violations in all 4 models tested and improved answers.
  - A trained verifier reached AUC 0.85 on its training distribution but did not transfer to held-out constraint families.
- **Code and data:** No code link. Licence CC BY-NC-ND 4.0, so we would reimplement the idea rather than reuse their material.
- **Problem:** 2 and 3.
- **How we would use it:** Require every generated concept to state 3–5 key quantities with units (force, power, flow, scale). Check each quantity with code oracles built from our 77 effect equations and 11 design-type equations: units, order of magnitude, and bounds from conservation laws.
  - **First experiment:** compare PCR with the current Linsey-tree verdict on the existing concepts, measured as kappa against the reference.
  - **Second experiment:** pass oracle violations back to Qwen2.5-72B for one revision. Measure the change in the share of concepts that are both feasible and new.
- **Effort:** M.
- **Risks:** Oracles find only the violation types they encode (the authors do not claim recall). Concepts with no stated numbers cannot be checked.

### 4. Shared Item-Level Error Limits the Aggregation of Small Language Models in Fermi Estimation
- **Authors / date / venue:** Carolina Fortuna and Blaz Bertalanic; arXiv v1 posted 12 Nov 2026. https://arxiv.org/abs/2611.16315
- **Method and evidence:** The authors split log10 error into an item-level part and a residual, over 2.51M answers from 15 open-weight models (3B–72B) on realFP, Science Olympiad and guesstimation questions.
  - The item-level part accounts for a median **0.906** of error variance.
  - A team of 30 agents cuts error by a median 1.7%.
  - Debate reduces disagreement within the team by 93% but leaves the item-level error unchanged.
  - Temperature changes team error by at most about 1%.
  - Models compress their estimates toward about 10^6.
- **Code and data:** None listed. Licence CC BY 4.0.
- **Problem:** 2 (order-of-magnitude checks).
- **How we would use it:** This explains why our 10 votes do not stabilise the verdict. Run their variance decomposition on our existing feasibility votes (item versus residual), split by model.
  - If the item-level share is high, more votes or more debate will not help. That is the case for moving to computed checks (paper 3) and known-limit control items (paper 1).
  - Also test whether order-of-magnitude estimates inside concepts drift toward round values.
- **Effort:** S.
- **Risks:** The tasks are Fermi questions, not design verdicts, so the result may transfer only in part.

### 5. Rubric Judgments Lack Uncertainty: Conformal Weighting for LLM Evaluation (URW)
- **Authors / date / venue:** Licheng Pan et al.; arXiv v1 posted 15 Oct 2026. https://arxiv.org/abs/2610.21214
- **Method:** The method needs no training. Each binary rubric criterion is judged with a fixed set of paraphrased templates, which gives a soft uncertainty per criterion. Split-conformal p-values then turn that uncertainty into a weight for the criterion.
- **Evidence:** The abstract reports better pairwise preference accuracy and better downstream RL alignment, but gives no numbers.
- **Code and data:** None listed.
- **Problem:** 2.
- **How we would use it:** Our Linsey tree is a 5-criterion binary rubric. Give each of the 5 questions K = 5 paraphrases and compute an uncertainty per question. Down-weight or abstain on uncertain questions, then measure kappa and the rate of verdict flips between repeated runs. This combines well with paper 2.
- **Effort:** S–M.
- **Risks:** No released code, and the abstract reports no effect sizes.

### 6. PhysDesignBench: Can AI Agents Perform Real-World Physics Engineering Design?
- **Authors / date / venue:** Ali Momeni et al.; arXiv v1 posted 29 Nov 2026. https://arxiv.org/abs/2611.40007
- **Method and evidence:** 26 end-to-end tasks (16 open-ended design, 10 reimplementations of published devices) in electromagnetics, multiphysics and photonics. Agents work within limited simulation budgets, and an independent evaluator rebuilds and scores each final submission.
  - Across 11 agent configurations, the best normalized score was 0.474 and the best engineering pass rate was 19.2%.
  - The paper names a failure mode: agents fail to check whether the requirements are jointly feasible.
- **Code:** https://github.com/Physics-Automation/physdesignbench; I did not check the repository's licence or contents.
- **Problem:** 2 and 3.
- **How we would use it:** Borrow two design choices: (a) an independent re-evaluation step that recomputes performance from the submitted parameters rather than trusting the agent's own claim; (b) a "joint feasibility" check across all requirement cards of a concept, not one requirement at a time. Apply both to our optimiser output. We would not run their simulators.
- **Effort:** M.
- **Risks:** Their domains (EM, photonics) differ from ours, and the simulators may be commercial.

### 7. When Do Biological Reasoning Models Use Their Biological Inputs?
- **Authors / date / venue:** Ada Fang et al.; arXiv v1 posted 1 Oct 2026. https://arxiv.org/abs/2610.00898
- **Method and evidence:** The authors perturb one input at a time, create conflicts between evidence sources and probe representations. Models followed the text over the biological input in 97.9–99.7% of conflicts, and shuffling the DNA barely changed accuracy.
- **Code and data:** None listed. Licence CC BY 4.0.
- **Problem:** 6.
- **How we would use it:** Before claiming that "the photo helps", test whether the photo-to-concept path actually uses the photo.
  - (a) Swap the photo for a different species while keeping the text the same.
  - (b) Create conflicts by pairing photo A with the BioCLIP label of species B.
  - (c) Blank the photo.
  - Measure the change in the concept's physical effect, its SAPPhIRE novelty score, and its embedding distance.
- **Effort:** S.
- **Risks:** The models studied are DNA, protein and cell models, not vision-language models. Only the method transfers.

### 8. How Finely Can Vision-Language Models See Biology? (Bio-VQA)
- **Authors / date / venue:** S M Rayeed et al.; arXiv v1 posted 3 Nov 2026; accepted to WACV 2027. https://arxiv.org/abs/2611.05559
- **Method and evidence:** 1.86M questions over 217K images, testing 18 open-weight VLMs (3.75B–38.4B parameters).
  - Taxonomic accuracy falls from 0.72 at phylum to 0.12 at scientific name.
  - At scientific name, the best general VLM scored 0.269 against BioCLIP-2's 0.544.
  - On trait size, 15 of 18 models were no better than a baseline that predicts one fixed number.
- **Code and data:** No link on the abstract page.
- **Problem:** 6 (also 5).
- **How we would use it:** It supports keeping BioCLIP 2 for species recognition, and it argues against asking a VLM to read quantitative traits (size, spacing) from the photo. In the photo path, take mechanism parameters from literature retrieval, not from the image. Also test our chosen VLM on a Bio-VQA subset at genus level, using less famous organisms.
- **Effort:** S.
- **Risks:** The dataset release was not confirmed.

### 9. Decomposing LLM-Judge Uncertainty to Target Expert Labels
- **Authors / date / venue:** Ryan Lail; arXiv v1 posted 6 Sep 2026. https://arxiv.org/abs/2609.06444
- **Method and evidence:** A small Bayesian model splits a judge's uncertainty into epistemic (the judge does not know) and aleatoric (experts genuinely disagree). On ChaosNLI it removed 83% more error than total uncertainty, but the author notes that simply escalating the least-labelled items did as well.
- **Code:** https://github.com/composo-ai/judge-uncertainty-decomposition. Licence CC BY 4.0 for the paper; the code licence was not checked.
- **Problem:** 4.
- **How we would use it:** Choose which concepts our 2–3 human raters label: those with high epistemic uncertainty. Compare against random selection.
- **Effort:** S.
- **Risks:** Short paper with a single dataset, and a naive baseline that matches it.

### 10. LLM-Assisted Optimization for Simulation-Based Redesign (WAFER)
- **Authors / date / venue:** Chan-Eui Song, Jeremy J. Michalek and Christopher McComb; arXiv v1 posted 29 Oct 2026; submitted to J. Mech. Des. https://arxiv.org/abs/2610.39275
- **Method and evidence:** Three ways of combining an LLM with black-box solvers (warm start, variable fixing, ReAct). They matched the baselines' rate of finding feasible designs with about 80% fewer simulator calls.
- **Code and data:** https://github.com/Chani-song/WAFER and a Hugging Face dataset; no licence stated.
- **Problem:** 3 (the optimiser stage).
- **How we would use it:** Use LLM warm-starts for our optimiser on the 11 design types, and measure feasible designs found per evaluation.
- **Effort:** M.
- **Risks:** Only one case study (an EV battery pack).

---

## Top 3 to implement
1. **Yang & Wang known-limit control set (2610.38096)** gives feasibility items with known answers built from our own equations, and tests "feasibility-only" questions against the Linsey tree.
2. **Zhang & Martinez beta-binomial aggregation (NeurIPS 2026 workshop)**, run together with **Fortuna & Bertalanic's variance decomposition (2611.16315)**. This measures how much our 10 votes are really worth and replaces the majority vote.
3. **MatPCR-style programmatic oracles (2609.12181)** check the quantities a concept states against our effect and design-type equations, and feed violations back to the generator.

## Near-misses checked and rejected
- PLE: Physical-Engineering's Last Exam (2610.30537, 21 Oct 2026): long professional deliverables (27M tokens per task), no code; too heavy for us.
- PhysDox (2606.05003): physical-feasibility auditing; outside the date window (June 2026).
- Experiments or Outcomes? Probing Scientific Feasibility in LLMs (ACL 2026 short, July 2026): outside the window and no numbers in the abstract.
- Frontier-Eng (2604.12290, NeurIPS 2026): April 2026; optimizes artifacts that already work.
- Bioinspired123D (2603.29592): March 2026; generates geometry, not a feasibility check.
- "Learning from Life" review (Preprints.org 202611.2385, Nov 2026): narrative survey with no method.
- Reliability without Validity (2606.19544), SCOPE (2602.13110), Rating Roulette (2510.27106): older than the window. Paper 2 above covers the same ground.
- AID-SR continuum robots (2609.08220): tied to the MuJoCo simulator. Not opened.
- NeutronGym (2610.03631), WorldSolver (2610.08720), Ideation Arena (2608.29696): not opened, or off-topic.
- J. Mech. Des. "Collaboration Between Two LLMs for Design Concept Generation" (148(12), Dec 2026) and "Explainable AI in Conceptual Design" (Oct 2026): publisher page not opened (search snippet only), so not included.
- FermiEval (2510.26995): 2025.
