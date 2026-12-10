# Reading list for the FLBDS paper

Papers grouped by the concept they give the project, in reading order. ★ = read first (the paper leans on it directly). Numbers in [brackets] are the paper's reference numbers; "not cited" means the idea is used but the paper does not cite it.

## 1. How design ideas are scored

| Paper | Concept you get from it | Where FLBDS uses it |
|---|---|---|
| ★ Shah, Vargas-Hernandez, Smith 2003, *Metrics for measuring ideation effectiveness*, Design Studies [1] | The four standard measures of ideas: novelty, variety, quality, quantity | The vocabulary of every evaluation; §2 and §4 |
| ★ Chakrabarti et al. 2005, *A functional representation for aiding biomimetic and artificial inspiration*, AI EDAM [2] | **SAPPhIRE**: describing a design by its 7 elements (parts, organs, effect, phenomenon, input, change of state, action) | How a "concept" is written down (Table 2) |
| ★ Sarkar, Chakrabarti 2011, *Assessing design creativity*, Design Studies [4] | **Degrees of novelty** on SAPPhIRE, used with Srinivasan & Chakrabarti [3] and Keshwani [5]: the more abstract the element where a design differs, the more novel (action highest, parts lowest); a new physical effect for the same function is level 3 | The definition of "new" (level ≥3, a physical effect not yet used for the function) |
| Srinivasan, Chakrabarti 2010, *Investigating novelty–outcome relationships*, AI EDAM [3] | Validates SAPPhIRE novelty against expert judgement | Why the novelty measure is trusted |
| ★ Linsey 2007, PhD thesis, UT Austin [22] | **Feasibility tree**: 0 = physically wrong, 1 = difficult, 2 = buildable | The physics rating of every flagged concept |

## 2. Does biology actually help? (controlled design studies)

| Paper | Concept | Where FLBDS uses it |
|---|---|---|
| ★ Keshwani et al. 2017, *Comparing novelty of designs from biological inspiration with brainstorming*, J. Eng. Design [5] | Biology cards gave slightly higher mean SAPPhIRE novelty than brainstorming (p = 0.051, borderline), but no more highly novel concepts | The hypothesis FLBDS tests; the SAPPhIRE novelty procedure; the 70% rater-agreement bar |
| ★ Wilson, Rosen, Nelson, Yen 2010, *The effects of biological examples in idea generation*, Design Studies [6] | Biological examples raise novelty **without** the fixation that engineered examples cause | Why E4/E5 have an "engineered analogue" control |
| Jansson, Smith 1991, *Design fixation*, Design Studies 12(1) [30] | **Fixation**: designers copy features of an example they are shown | What E4 found: models copy the organism 96–100% of the time |
| ★ Fu et al. 2013, *The meaning of "near" and "far"*, J. Mech. Des. [8] | **Analogical distance**: far sources can help or hurt; distance must be controlled | The "far principle without biology" control |
| Chan, Dow, Schunn 2015, *Do the best design ideas come from conceptually distant sources?*, Design Studies [21] | Counter-evidence: the best ideas often come from near sources | Why "far = better" is not assumed |
| Glier et al. 2014, *Evaluating the directed intuitive approach*, J. Mech. Des. [7] | The "just think about nature" instruction as a cheap baseline | The nature-sentence control |
| Vandevenne, Pieters, Duflou 2016, *Enhancing novelty with knowledge-based support*, Design Studies [9] | A BID tool study with a reported feasibility rater agreement (κ 0.86) | Reliability benchmark for the feasibility scale |

## 3. AI and language-model BID systems (the closest work)

| Paper | Concept | Where FLBDS uses it |
|---|---|---|
| ★ Zhu, Zhang, Luo 2023, *BID concept generation using GPT*, J. Mech. Des. [11] | First language-model BID generator, judged by humans | Table 1 comparison |
| ★ Kang et al. 2025, *BioSpark*, CHI [10] | LLM help with **transfer** (turning an organism into a design), with an example table marked for issues | Model for Table 7 and the failure list |
| Luu, Buehler 2024, *BioinspiredLLM*, Advanced Science [12] | A language model fine-tuned on biological materials papers | Table 1 comparison |
| Luu, Buehler 2026, *Bioinspired123D*, AI for Science [13] | Language model to 3D bio-inspired geometry | Table 1 comparison |
| Emuna et al. 2024, *Imitation of life: a search engine for BID*, AAAI [14] | Retrieving organisms by function from papers | Famous cases serve only as sanity checks (§2) |
| ★ Xiao et al. 2026, *AI-assisted BID: directed intuition in LLM outputs*, J. Mech. Des. [15] | Tests the nature instruction on language models | The nature-sentence source in E4 and E5 |
| Larraz, Corma 2026, *Human analogical guidance amplifies LLM performance*, Nature Communications [16] | Restricts a model to work published before an invention, and finds analogies help when a human picks them | Why the dated inventions are judged only against earlier work (§2); contrast with E3/E4 |
| Wang, Uzzi 2026, *TRIZBench*, Findings of ACL [17] | Benchmarking inventive problem-solving by language models | Related benchmark |

## 4. Judges and checking (can an automatic judge replace a rater?)

| Paper | Concept | Where FLBDS uses it |
|---|---|---|
| ★ Zheng et al. 2023, *Judging LLM-as-a-judge*, NeurIPS [18] | **LLM-as-judge**: agreement with humans, position and self-preference bias, ties | Why judges are validated against reference ratings; split votes counted as undecided |
| Du et al. 2024, *BlenderLLM*, arXiv [23] | Reporting judge agreement next to rater–rater agreement | How κ 0.54 vs 0.76 is presented |

## 5. Tools inside the system

| Paper | Concept | Where FLBDS uses it |
|---|---|---|
| Gu et al. 2025, *BioCLIP 2*, NeurIPS [19] | Image model that names organisms from photos | E1 recognition (genus 96.7%, species 84.0%) |
| Storn, Price 1997, *Differential evolution*, J. Global Optimization [20] | A simple optimiser for continuous numbers | The optimiser that sets the numbers in E3 (24% → 68% feasible on the thermal benchmark) |

## 6. Statistics used (none cited in the paper; short and worth knowing)

| Paper | Concept | Where FLBDS uses it |
|---|---|---|
| Cohen 1960, *A coefficient of agreement for nominal scales*, Educ. Psych. Measurement 20(1) | **Cohen's κ**: agreement beyond chance | Every judge-vs-rater and rater-vs-rater number |
| Brennan, Prediger 1981, *Coefficient kappa: some uses, misuses and alternatives*, Educ. Psych. Measurement 41(3) | **Free-marginal κ**, used when one answer dominates | Reading Vandevenne's 0.86 |
| Clopper, Pearson 1934, *The use of confidence or fiducial limits…*, Biometrika 26(4) | Exact bound on a rate when you saw 0 of n | 0 of 50 → at most 5.8% (one-sided 95%) |
| Holm 1979, *A simple sequentially rejective multiple test procedure*, Scand. J. Statistics 6(2) | Correcting p-values when testing many comparisons | E5 source comparisons (Holm p = 1.0) |

## 7. Added after the third-party review (closest non-BID evidence)

| Paper | Concept | Where FLBDS uses it |
|---|---|---|
| ★ Si, Yang, Hashimoto 2025, *Can LLMs generate novel research ideas?*, ICLR [25] | 100+ experts blind-rated LLM ideas more novel but slightly less feasible | The novelty–feasibility trade-off the E5 results repeat |
| Si, Hashimoto, Yang 2025, *The ideation–execution gap*, arXiv [26] | Once carried out, LLM ideas lost their lead | Why feasibility must be checked before novelty is credited |
| ★ Gupta, Pruthi 2025, *All that glitters is not novel*, ACL [27] | A quarter of LLM research ideas borrowed substantially from existing papers | The closest precedent for "flagged as new, actually known" (C1) |
| Ma, Grandi, McComb, Goucher-Lambert 2023, *Conceptual design generation using LLMs*, IDETC [28] | LLM concepts more feasible, crowd concepts more novel | Design-community precedent |
| Edwards, Tehranchi, Miller, Ahmed 2025, *AI judges in design*, arXiv [29] | Testing AI judges against expert–expert agreement | How judge agreement is reported (E5-P) |
| Luu et al. 2025, *Generative AI extracts structure–function relationships from plants*, arXiv [24] | Lab-tested LLM-generated bio-inspired materials | Why the paper says feasibility is *rarely*, not never, checked |

## If you only have a day

Read these six, in order: Shah 2003 → Sarkar & Chakrabarti 2011 → Wilson 2010 → Fu 2013 → BioSpark 2025 → Zheng 2023. Together they cover how ideas are scored, why biology is supposed to help, the controls you need, the closest AI system, and why automatic judges must be checked.

More detail per paper (sample sizes, raters, tests) is in `research_notes/BID evaluation methods/`.
