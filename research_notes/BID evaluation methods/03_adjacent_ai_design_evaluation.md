# 03 — How adjacent AI-for-design work is evaluated: engineering concept generation, CAD, physics-in-the-loop agents, analogy retrieval, and creativity/novelty metrics

Written 2026-11-22 for FLBDS (photo → mechanism → problem → physics-checked design → blueprint). It builds on `../FLBDS architecture simplification/02_verifier_feedback_loops.md`, `03_evaluation_methodology.md` and `05_physics_verification.md`. Links from those notes are reused where they apply. This note goes deeper on **how each paper's evaluation is built and reported**.

---

## 1. Scope and method

**Question.** How do AI systems that generate engineering designs, CAD, simulator-checked designs, analogies or ideas get evaluated? What is automatic, what is human, how are judges validated, and how are statistics reported? Which practices should FLBDS adopt, and what will reviewers compare it to?

**Sources.** Primary sources only: arXiv abstract/HTML/PDF, ACL Anthology, ASME/author PDFs, NSF PAR author copies, Nature (abstract-level), and the authors' Zenodo data description.
- OpenAlex and Semantic Scholar were tried for metadata. Both returned rate-limit errors (HTTP 429 / "budget used up") and contributed nothing.
- PDFs that the fetch tool could not decode were converted to text locally with `pypdf` and read directly: Ma et al. ×2, Zhu & Luo, TRIZBench, Hope et al., SOLVENT, SCAR, and the Arts et al. data description.
- HTML full texts were read through a fetch tool that extracts the content against a question. Numbers from those papers are as extracted. Where the tool flagged an internal inconsistency in a paper, I say so.

**Searches run (web).**
- Zhu & Luo generative transformers
- DesignGPT
- TRIZBench
- Bioinspired123D
- HALO nanophotonics agent
- SOLVENT
- SCAR
- patent-distance novelty for LLM ideas
- Arts/Hou/Gomez patent novelty
- Meincke idea diversity (×2)

Every other paper was reached directly from known arXiv IDs or links in the earlier notes.

**Tags.**
- **[V-full]**: full text retrieved and read this session. Where only part of a very long HTML page was read, this is marked "partial".
- **[V-abs]**: abstract or landing page only.
- **[K]**: from memory, unverified. None of the per-paper blocks use [K]. Two background items in §4 are marked [K].

**Counts.** 36 papers have blocks: 29 [V-full] and 7 [V-abs]. Eleven of the [V-full] papers are long HTML pages where the main text was read but part of the appendix was not; their blocks say "partial".

| Cluster | Papers |
|---|---|
| LLM engineering/conceptual design | 6 |
| TRIZ | 3 |
| Simulator-graded design benchmarks/agents | 10 |
| CAD/geometry | 5 |
| Analogy | 5 |
| Creativity/novelty/judges | 7 |

Three papers requested in the brief could not be fully verified:
- **Zhang, Han & Ahmed-Kristensen (ICED25).** Cambridge Core returned 403 this session. Its numbers are in note 03 (earlier session) and are not repeated here as new verification.
- **Meincke et al. (Nature Human Behaviour 2025).** Only the abstract-level page snippet was available; the full page redirected to a login.
- **Arts et al. (Research Policy 2021).** ScienceDirect returned 403. The measures are verified from the authors' Zenodo data description; the validation results are not verified.

---

## 2. Summary table

Eval-type codes:
- **A**: automatic metric vs reference
- **X**: executable/simulator/physics check
- **J**: LLM/VLM judge
- **H**: human expert/crowd rating
- **U**: user/ideation study
- **C**: comparison against human designers or humans as a baseline

| # | Paper | Year | Venue | Domain | Eval types | Benchmark size | Baselines | Metrics | Stats | Tag |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Makatura et al., LLMs in design & manufacturing | 2023 | arXiv | CAD/DfM/perf/inverse design | qualitative demos, some X (FEniCS, sim) | ~20+ text-to-design demos; 4 process-selection cases | none | none quantitative | none | V-full (partial) |
| 2 | Ma et al., Conceptual design generation w/ LLMs | 2023 | IDETC | concept generation | H, A, C | 12 problems; 600 rated solutions | crowd (MTurk) | 0–2 feasibility/novelty/usefulness; NGS cosine; convex hull | one-way ANOVA; Cohen's κ on 120 | V-full |
| 3 | Ma et al., Do LLMs produce diverse concepts? | 2025 | ASME JCISE | concept diversity | A, C | 5 problems; 4,000 LLM + 500 crowd | crowd; param/prompt sweeps | DPP, NGS, convex hull, centroid distance; logistic-regression separability | % change vs a held human half; no tests | V-full |
| 4 | Zhu & Luo, Generative transformers for concepts | 2023 | ASME JCISE | concept generation | A | 500 concepts per domain/model | GPT-2 FT vs GPT-3 few-shot | WMD vs references; TechNet min term relevancy | none | V-full |
| 5 | Ding et al., DesignGPT | 2023 | arXiv | multi-agent product design | U, H | 30 students | separate GPT-4+SD tools | 7-pt novelty/completeness/feasibility (CAT, 2 experts) | one-tailed t-test; r=0.90 raters | V-full |
| 6 | Siddharth & Luo, RAG with engineering design knowledge | 2023–24 | arXiv | patent fact extraction + RAG | A | 4,870 fan patents; 375k training examples | not stated (abstract) | token-classification accuracy | n/a | V-abs |
| 7 | Jiang & Luo, AutoTRIZ | 2024 | arXiv | TRIZ ideation | A vs textbook | 10 textbook cases × 100 runs | textbook analyses | entropy of contradiction choice; top-3 match | none | V-full |
| 8 | Chen et al., TRIZ-GPT | 2024 | arXiv | TRIZ | A vs literature | 34 + 84 + 10 post-cutoff cases | GPT-3.5 vs GPT-4; prompt variants | recall/precision; ada-002 cosine | means ± SD | V-full |
| 9 | Wang & Uzzi, TRIZBench | 2026 | Findings ACL | TRIZ on cases + patents | A, H (data audit) | 1,354 cases; 429 patents | matrix lookup, TF-IDF, embedding retrieval, LoRA | HasF1, PairF1@τ, Hit@3, Recall@3, evidence F1 | none | V-full |
| 10 | EngDesign | 2025 | NeurIPS D&B (checklist) | 9 engineering domains | X | 101 tasks / 473 items | 12 LLMs | pass rate, 0–100 score, robustness ratio | 3 trials; means only in main text | V-full (partial) |
| 11 | SciDesignBench | 2026 | arXiv | 14 sim-grounded domains | X | 520 tasks | 7 LLMs; random search | success at tolerance, parse/validity, best reward | per-domain SE | V-full |
| 12 | FEABench | 2025 | arXiv | FEA (COMSOL) | X, J | 15 gold + 200 large | 6 LLMs; prompting vs agent | executability, model-tree score, valid target, strict rel. error | mean ± SE | V-full (partial) |
| 13 | Ni & Buehler, MechAgents | 2023 | arXiv | FEA elasticity agents | X (qualitative) | not stated | none stated | none in abstract | none | V-abs |
| 14 | Lai et al., AnalogCoder | 2024 | arXiv | analog circuits (SPICE) | X | 24 circuits | 6 LLMs + ablations | pass@1/@5 (unbiased), # solved | n=15–30 trials | V-full |
| 15 | Yin et al., ADO-LLM | 2024 | ICCAD | analog sizing (LLM + BO) | X | 2 circuits | GP-BO, LLM-only, ICL ablations | FOM; # missed specs | single run | V-full |
| 16 | Liu et al., LLAMBO | 2024 | arXiv (ICLR reviewers thanked) | LLM-in-the-loop BO | X (objective) | 74–79 HPO tasks (inconsistent) | GP, TPE, SMAC, random | normalized regret, rank | 5–10 seeds, shared init | V-full |
| 17 | HALO | 2026 | arXiv | nanophotonics (RCWA) | X, A | 52 tasks | 3 planner configurations | closed-loop success, successes/M tokens, failure taxonomy | 1 run per cell | V-full |
| 18 | Lu, Malof & Padilla, agentic metamaterial design | 2025 | arXiv | metamaterial surrogate + inverse | X | 1 benchmark (ADM); 100 targets | human-expert models | forward/inverse MSE | 4 runs (best/median/worst) | V-full |
| 19 | Huang et al., self-evolving metasurface agent | 2026 | arXiv | metasurface inverse design | X | 50-task test splits, 3 regimes | starter skill file | SG (all margins ≥0), SE, CPF, BM (worst margin), cost | none | V-full |
| 20 | Alrashedy et al., CADCodeVerify / CADPrompt | 2025 | ICLR | text→CADQuery | A, J (VLM QA), H (subset) | 200 objects | 3D-Premise; geometric-solver oracle | PC distance, Hausdorff, IoGT, compile rate | median (IQR) | V-full |
| 21 | Khan et al., Text2CAD | 2024 | NeurIPS (spotlight) | text→CAD sequence | A, J, U | ~8k test × 4 prompt levels | DeepCAD+adaptor | primitive F1, CD, invalidity ratio; GPT-4V preference | none | V-full |
| 22 | Rukhovich et al., CAD-Recode | 2024–25 | arXiv | point cloud→CAD code | A | DeepCAD 8,046; Fusion360 1,725; CC3D 2,973 | 8 prior methods | CD, IoU, IR; CAD-QA accuracy | none | V-full (partial) |
| 23 | Du et al., BlenderLLM / CADBench | 2024 | arXiv | text→Blender script | J (validated), A | 700 (500 sim + 200 wild) | 12 LLMs | binary rubric criteria; syntax-error rate | κ judge–human vs human–human | V-full |
| 24 | Luu & Buehler, Bioinspired123D | 2026 | arXiv / AI for Science | bioinspired 3D code-as-geometry | X (Blender exec), H (author grading), J (critic) | 320 prompts | base Llama-3.2-3B; GPT-4o-mini, GPT-5-mini | 0–1 manual geometry score | none | V-full (partial) |
| 25 | Hope et al., Analogy mining | 2017 | KDD | product analogy retrieval | A, U, H | ~8,000 products; 2,500 test | TF-IDF, LSA, LDA, GloVe; random | P/R@top-k%; ideation good-idea rate | χ²; GLMM, 95% CI; Fleiss κ | V-full |
| 26 | Chan et al., SOLVENT | 2018 | CSCW (PACM HCI) | research-paper analogy retrieval | A, U (expert), H | 50 papers / 1,225 pairs | all-words baseline | Precision@K | descriptive | V-full |
| 27 | Yuan et al., SCAR | 2023 | Findings EMNLP | scientific system analogies | A, C | 400 analogies, 13 fields | LLMs; humans | concept/system mapping accuracy | none | V-full |
| 28 | Sourati et al., ARN | 2023–24 | arXiv (TACL per acks) | narrative analogies | A, C | 1,096 triples | random 50%; humans | accuracy by near/far partition | 3-run few-shot avg; κ for humans | V-full |
| 29 | Jiayang et al., StoryAnalogy | 2023 | EMNLP | story analogies | A, H, C | 24K story pairs | embeddings, LLMs | MCQ accuracy | n/a | V-abs |
| 30 | Si, Yang & Hashimoto, Can LLMs generate novel research ideas? | 2024 | arXiv | research ideation | H, C, J (tested) | 49 ideas × 3 conditions; 298 reviews | expert humans | 1–10 novelty etc. | Welch t + Bonferroni; mixed models | V-full |
| 31 | Si, Hashimoto & Yang, Ideation–execution gap | 2025 | arXiv | executed ideas | H, C | 43 executors | expert ideas | pre/post execution scores | p<0.05 | V-abs |
| 32 | Edwards et al., AI judges in design | 2025 | arXiv | sketch creativity rating | J vs H | ~875 test sketches | 2 experts, 3 novices | weighted κ, ICC, MAE, TOST, etc. | 9-test battery; 3 runs | V-full |
| 33 | Zheng et al., Judging LLM-as-a-judge | 2023 | NeurIPS D&B | judge reliability | J vs H | 80 Qs; ~3K expert votes | human–human | agreement; swap-consistency | descriptive | V-full |
| 34 | Panickssery et al., LLM evaluators favour own generations | 2024 | arXiv | self-preference | J | n/a | n/a | self-recognition vs bias | n/a | V-abs |
| 35 | Meincke, Nave & Terwiesch, ChatGPT decreases idea diversity | 2025 | Nat. Hum. Behav. (Matters Arising) | idea-pool diversity | A | re-analysis of prior experiments | human-only pools | % unique ideas @0.8 similarity | 37/45 comparisons significant (secondary report) | V-abs |
| 36 | Arts, Hou & Gomez, patent-text novelty | 2021 | Research Policy | patent novelty measures | A | all USPTO utility patents to May 2018 | traditional citation/class measures | new keywords/combos, backward/forward cosine | validation not verified here | V-abs |

---

## 3. Per-paper blocks

### A. LLM engineering and conceptual design generation

**1. Makatura et al. 2023, "How Can Large Language Models Help Humans in Design and Manufacturing?"** [V-full, partial: about 300k of 305k characters read across three passes]
- Links: [arXiv abs](https://arxiv.org/abs/2307.14377); [ar5iv full text](https://ar5iv.labs.arxiv.org/html/2307.14377)
- **System/task:** GPT-4 (ChatGPT interface, May–July 2023) probed across five stages: text→design (SVG/DXF, CSG, OpenJSCAD, OnShape, URDF), design space, design for manufacturing (DfM), performance prediction, and inverse design.
- **Evaluation design:**
  - Qualitative, organised as explicit research questions per stage, with a summary of capabilities and limitations against a Table 1 taxonomy.
  - Verification is mostly visual inspection of renders.
  - FEA (FEniCS) was run on a GPT-4-designed chair, with no comparison to measurement.
  - The quadcopter was checked against simulation only.
  - DXF files were "verified by human experts" after human correction.
  - Some counts: process selection was correct in 3 of 4 cases; McMaster-Carr part numbers were all wrong except one.
- **Sizes/baselines/seeds:** No baselines and no run counts. The authors note that responses to identical prompts "varied widely" across fresh chats.
- **Limitations:**
  - Acknowledged: GPT-4 cannot reliably verify its own output; frequent contradictions; spatial and coordinate-frame errors.
  - Noticed: no denominators for success; examples chosen by the authors (failures are shown, but there is no sampling frame).
- **Writing:** Each stage section poses questions, answers them with worked examples, and ends with a capability summary. This is a capability-audit format, not a benchmark.

**2. Ma, Grandi, McComb & Goucher-Lambert 2023, "Conceptual Design Generation Using Large Language Models" (IDETC)** [V-full]
- Links: [arXiv 2306.01779](https://arxiv.org/abs/2306.01779); [PDF](https://arxiv.org/pdf/2306.01779)
- **System/task:** GPT-3 (text-davinci-003, T=0.9) generates 100 solutions for each of 12 design problems. These are compared with MTurk crowdsourced solutions from a 2019 study.
- **Evaluation design:**
  - *Expert rating:* two design-methodology experts rated feasibility, novelty and usefulness on anchored 0–2 scales. Quality was dropped because prior work showed the lowest inter-rater reliability for it.
  - *Reliability:* Cohen's κ was computed on a 120-design subsample and described as "fair-moderate". The numeric κ is not given in the text.
  - *Scale and test:* 600 designs rated in total, compared by one-way ANOVA.
  - *Computational metrics:* SentenceBERT (all-MiniLM-L6-v2) embeddings; mean nearest-generated-sample cosine similarity to the crowd set; convex-hull volume as a novelty/coverage proxy.
- **Headline numbers:**
  - Few-shot was the most crowd-like (mean NGS similarity 0.804, SD 0.06).
  - The crowd had the largest hull (0.294) vs 0.186 for the "novel" adjective prompt.
  - Experts rated LLM solutions higher on feasibility and usefulness and lower on novelty (from the abstract; per-condition ANOVA statistics are shown in a figure).
- **Limitations:**
  - Acknowledged: computational metrics are not validated for usefulness or feasibility; GPT-3 repeats itself; there is no downstream ideation study.
  - Noticed: one LLM; one generation per prompt (SD is over few-shot example draws only); κ not reported numerically.
- **Writing:** Two RQs; expert results first, then computational tables (Table 3: similarity per prompt; Table 4: hull volume).

**3. Ma et al. 2025, "Do LLMs Produce Diverse Design Concepts? A Comparative Study with Human-Crowdsourced Solutions" (JCISE technical brief)** [V-full]
- Links: [author PDF](https://codesign.berkeley.edu/pdfs/papers/ma-llmdiverse-jcise.pdf); DOI [10.1115/1.4067332](https://doi.org/10.1115/1.4067332)
- **System/task:** GPT-4 (gpt-4-0613) produced 4,000 solutions over 5 problems × 8 temperature/top-p settings × 8 prompt strategies, at 50 per cell. These were compared with 100 crowd solutions per problem.
- **Evaluation design:**
  - *Metrics:* four set-level diversity metrics on 384-d SBERT embeddings: DPP; nearest generated sample; convex-hull volume (PCA to 13-d); mean distance to centroid (PCA to 20-d).
  - *Human reference:* the crowd set was split into two halves of 50 ("Human 50 v1/v2") so that LLM sets are compared at equal set size. Results are reported as % change vs one human half.
  - *Separability:* a post-hoc logistic regression (80/20 split) tests whether LLM and human embeddings are separable.
- **Headline numbers:**
  - Human sets were more diverse on every metric.
  - T=1/top-p=1 was the most diverse setting, with no monotonic temperature trend.
  - Critique-style prompting was the most diverse prompt strategy.
  - The classifier recalled every LLM solution but only 25–80% of human ones, depending on topic.
- **Limitations:**
  - Acknowledged: single model; specific topics.
  - Noticed: no significance tests or CIs; diversity metrics are sensitive to the embedding model and to PCA dimension. The human half-split is a nice set-size control.
- **Writing:** Heatmaps of % change per metric × condition × topic (Figs. 3–4) plus a confusion-matrix table.

**4. Zhu & Luo 2023, "Generative Transformers for Design Concept Generation" (JCISE)** [V-full]
- Links: [arXiv 2211.03468](https://arxiv.org/abs/2211.03468); [JCISE](https://asmedc.silverchair.com/computingengineering/article/23/4/041003/1150228/Generative-Transformers-for-Design-Concept)
- **System/task:**
  - Fine-tuned GPT-2 (355M, 20k steps) and few-shot GPT-3 (Curie).
  - Three tasks: domain-knowledge synthesis ("rolling toy" via cross-domain virtual experts), problem-driven synthesis, and analogy-driven synthesis (e.g., drones).
- **Evaluation design:**
  - Data-driven novelty only: Word Mover's Distance *maximised* against reference concepts (e.g., award-winning drone concepts), and a TechNet-based minimum term-pair relevancy within an idea (lower = more novel).
  - Unique-output rates per domain are reported.
  - The abstract mentions "human evaluation", but in the full text I found only author inspection of examples and no rated study.
- **Headline numbers:**
  - Far-domain GPT-2 experts produced lower TechNet relevancy (more novel) than near-domain ones. The pattern was weaker for GPT-3.
  - Generated drone concepts scored higher WMD than references (reference–reference WMD 3.159).
- **Limitations:**
  - Acknowledged: the TechNet metric is confounded by text length, and longer descriptions lower the minimum relevancy.
  - Noticed: "novelty" equals distance, with no usefulness check; no statistics; no baseline beyond model variants.
- **Writing:** One experiment per task with example tables and metric plots, then design guidelines.

**5. Ding et al. 2023, "DesignGPT: Multi-Agent Collaboration in Design"** [V-full]
- Links: [arXiv 2311.11591](https://arxiv.org/abs/2311.11591); [ar5iv](https://ar5iv.labs.arxiv.org/html/2311.11591)
- **System/task:** GPT-4 + Stable Diffusion agents in company roles (product manager, CMF designer, and so on) following a design SOP.
- **Evaluation design:**
  - 30 design students were randomised to DesignGPT or to separate SD+GPT-4 tools, for a 30-minute task.
  - Two experts (6 years' experience) rated novelty, completeness and feasibility on 7-point scales using the Consensual Assessment Technique (CAT). Inter-rater r = 0.90.
  - Analysis: one-tailed independent t-test.
- **Headline numbers:**
  - Novelty +11.06%, completeness +24.26%, feasibility +39.90%.
  - Completeness and feasibility were significant. Novelty was not reported as significant.
- **Limitations:**
  - Not acknowledged: no limitations section.
  - Noticed: small student sample; one-tailed test; percentages given without raw means; bundled intervention (UI + agents + SOP), so there is no attribution.

**6. Siddharth & Luo 2023–24, "Retrieval Augmented Generation using Engineering Design Knowledge"** [V-abs]
- Links: [arXiv 2307.06985](https://arxiv.org/abs/2307.06985)
- **System/task:** Extract {head :: relation :: tail} facts from patents, building 2.93M facts from 4,870 fan-system patents, and use them to guide LLM answers.
- **Evaluation:**
  - Relation identification reached "up to 99.7 %" accuracy (375,084 training examples).
  - The RAG benefit is claimed qualitatively in the abstract.
  - Baselines and statistics are not visible at abstract level.
- **Relevance:** This is the knowledge-grounding counterpart to FLBDS's card store. Reviewers in the Luo group's orbit will expect component-level extraction accuracy plus a downstream generation check.

**7. Jiang & Luo 2024, AutoTRIZ** [V-full]
- Links: [arXiv 2403.13002v2](https://arxiv.org/html/2403.13002v2)
- **System/task:** GPT-4 (1106) runs the full TRIZ pipeline: contradiction → matrix → principles → solutions.
- **Evaluation design:**
  - 10 cases from 7 textbooks.
  - Consistency: each problem was run 100 times, and the Shannon entropy of the identified parameter pairs was reported.
  - Accuracy: top-3 contradictions vs the textbook, as complete/half/no match; 7 of 10 cases matched or half-matched.
  - One in-depth qualitative case comparison.
  - No LLM judge and no expert rating of solutions.
- **Limitations:**
  - Acknowledged: the textbook is "not a golden standard"; hallucination risk; small, possibly biased case set; no objective effectiveness metric.
  - Noticed: textbook cases are likely in pretraining data; there is no contamination probe.
- **Good practice to note:** 100 repeats per problem with entropy is a clean way to report *decision consistency*. It maps directly to FLBDS card-choice stability across seeds.

**8. Chen et al. 2024, TRIZ-GPT** [V-full]
- Links: [arXiv 2408.05897v1](https://arxiv.org/html/2408.05897v1)
- **System/task:** A GPT-3.5/GPT-4 TRIZ pipeline compared across prompting strategies (basic, CoT, few-shot, CoT+few-shot).
- **Evaluation design:**
  - Contradiction recall/precision against literature answers (34 cases).
  - Solution cosine similarity to the original solution (ada-002 embeddings, 84 cases).
  - **Contamination control:** a second collection of 10 cases published after GPT-4's training cutoff.
  - No expert rating; the authors judged it impractical.
- **Headline numbers:**
  - GPT-4 CoT recall 0.691 on collection A, but 0.544 on the post-cutoff collection.
  - Solution similarity was flat at 0.82–0.83 across strategies (n.s.).
- **Limitations:**
  - Acknowledged: one-reference similarity is not feasibility or novelty; low precision; possible training overlap.
  - Noticed: the recall drop on post-cutoff cases is exactly the signal a contamination probe is meant to detect.

**9. Wang & Uzzi 2026, "Inventive Problem Solving with LLMs: A Benchmark for TRIZ Reasoning" (TRIZBench)** [V-full]
- Links: [ACL Anthology](https://aclanthology.org/2026.findings-acl.1798/); [PDF](https://aclanthology.org/2026.findings-acl.1798.pdf); [code](https://github.com/ellenzhuwang/trizbench)
- **System/task:** A benchmark of 1,354 TRIZ cases from 590 open documents plus 429 US patents. Three tasks: contradiction prediction, principle prediction, and grounded reasoning with sentence-level evidence.
- **Evaluation design:**
  - *Construction:* Gemini-2.5-pro extraction with schema and evidence checks. Two experts audited 200 cases: raw agreement 74.0% before adjudication; approved 163 and 154; rejected 4 and 2.
  - *Splits:* 80/20 at case/patent level.
  - *Decoding:* greedy for zero-shot. Invalid JSON was repaired once, and outputs still invalid were excluded (<1%).
  - *Metric validation:* PairF1 uses embedding matching at τ=0.65. The authors validated that threshold by manually checking 20 pairs, of which 95% were valid.
  - A 6-person calibration study on 5 cases.
- **Baselines:** Non-LLM baselines (TRIZ matrix lookup, TF-IDF, PatentSBERTa/BGE retrieval) alongside zero-shot/few-shot LLMs (Qwen3, Llama-3.1, Gemini-2.5-Pro) and LoRA.
- **Headline numbers:**
  - Contradiction-detection F1 up to 0.90 (LoRA), but PairF1 only 0.42–0.45 for Gemini.
  - **Principle prediction: direct LLM prompting (Hit@3 0.39–0.52 on cases) loses to the matrix lookup (0.67) and TF-IDF (0.69).** An LLM reranker over matrix candidates is best (0.71 cases / 0.59 patents).
- **Limitations:**
  - Acknowledged: source coverage bias; US-only patents; sparse labels.
  - Noticed: single runs, no CIs; a 20-item check for the matching threshold is small.
- **Why it matters:** The strongest single argument in this survey for **always including a trivial, structure-exploiting non-LLM baseline**.

### B. Simulator- or physics-graded design benchmarks and agents

**10. EngDesign 2025, "Benchmarking the Engineering Design Capabilities of LLMs"** [V-full, partial: first 100k of 171k characters]
- Links: [arXiv 2509.16204v2](https://arxiv.org/html/2509.16204v2) (earlier note 03 also cites the [NeurIPS page](https://neurips.cc/virtual/2025/poster/121598))
- **System/task:** 101 expert-authored tasks / 473 gradable items across 9 domains. Each task has an executable evaluation pipeline (SPICE, FEA, MATLAB) that outputs pass/fail, a 0–100 rubric score and a log.
- **Evaluation design:**
  - 3 trials per task per model.
  - Reports pass rate, average score, and a **reasoning-robustness ratio** (tasks where all 3 trials passed ÷ tasks where at least one passed).
  - Iterative-feedback study on a 71-task subset.
  - Manual multi-label failure taxonomy.
- **Headline numbers:**
  - o3 34.38% best; no model above 35%; Analog IC 0% for all models.
  - Robustness: o1 0.62, Gemini-2.0-Flash 0.20.
  - o3 reaches "almost 60%" after 10 feedback iterations.
  - Domain-knowledge and constraint-violation errors account for about 55–67% of failures.
- **Limitations:**
  - Noticed: means only in the main tables, with no CIs; per-domain n of 5–8 tasks; no contamination discussion found in the text read.
- **Writing:** A main leaderboard table, then a per-domain breakdown, the robustness ratio, the iterative curve and the failure pie charts. This is the template reviewers will know.

**11. van Dijk & Vrkic 2026, SciDesignBench** [V-full]
- Links: [arXiv 2603.12724](https://arxiv.org/html/2603.12724)
- **System/task:** 520 simulator-graded tasks (260 de novo, 260 optimisation) across 14 domains, including Heat Exchanger (LMTD / Dittus–Boelter / Kern correlations) and Reactor.
- **Evaluation design:**
  - *Generation and calibration:* programmatic goal samplers; L1–L4 difficulty via tolerance tiers (30/25/20/15% relative); a frozen manifest; per-task calibration artifacts (random-search reward distribution, solvability label).
  - *Sampling:* K=3 attempts at T=0.7.
  - *Turn budgets:* 1-turn, 5-turn (3×5) and 20-turn (1×20).
  - *Baseline:* random search with a 20-call oracle budget.
  - *Contamination control:* seed-range separation (benchmark seeds [0,100K), RL seeds [200K,10M)) and goal jitter. No ablation numbers are given for these safeguards.
- **Headline numbers:**
  - 20-turn de novo: Opus 4.6 76.0.
  - Heat Exchanger zero-shot de novo is 8.3–33.3% across models but 90–100% at 20 turns.
  - At 20 turns, Heat Exchanger *optimisation* drops to 40% for every model listed.
  - Random search "frequently fails completely" on structured biology domains (no numbers given).
  - Note: the 1-turn numbers I extracted (best 29.0%, Sonnet 4.5) differ from those recorded in note 02. Treat per-model 1-turn figures as unconfirmed.
- **Stats:** Per-domain SE only; no CIs or tests. The authors acknowledge that K=3 is low.
- **Limitations:**
  - Acknowledged: simplified simulators; no classical-solver comparison.
  - Noticed: the random-search baseline is described but not tabulated in the part read.

**12. Mudur et al. 2025, FEABench** [V-full, partial: first 100k of 151k characters]
- Links: [arXiv 2504.06260](https://arxiv.org/html/2504.06260)
- **System/task:** LLMs write COMSOL Multiphysics API calls to solve FEA problems. The agent samples 20 initial solutions, then corrects the best for 20 steps.
- **Evaluation design:**
  - 15 hand-verified "Gold" problems with numeric targets, and 200 "Large" problems without targets.
  - Metrics: executability (fraction of lines executed); model-tree similarity; *Valid Target* (an LLM judge decides whether the exported value genuinely solves the problem); strict relative error <10%.
- **Headline numbers:**
  - Executability 0.88 ± 0.03 with the multi-turn agent.
  - At most 2/15 valid targets; strict passes almost absent (one problem in each of two experiments).
  - One "pass" was a coincidence (COMSOL's 20 °C default).
- **Limitations:**
  - Acknowledged: tiny gold set; the LLM judge for target validity adds error.
  - Noticed: executability is a weak proxy for correctness. The study shows a large gap between "runs" and "right".

**13. Ni & Buehler 2023, MechAgents** [V-abs]
- Links: [arXiv 2311.08166](https://arxiv.org/abs/2311.08166)
- **System/task:** Multi-agent LLM teams write, run and self-correct FEM code for elasticity problems.
- **Evaluation:** The abstract claims are qualitative: agents correct each other across varied BCs, geometries and constitutive laws. No problem counts or metrics are visible at abstract level.

**14. Lai et al. 2024, AnalogCoder** [V-full, partial: first 100k of 115k characters; appendix A.8 error bars not read]
- Links: [arXiv 2405.14918](https://arxiv.org/html/2405.14918)
- **System/task:** Training-free GPT-4o agent that writes PySpice code for 24 analog circuits (15 basic, 9 composite), with a circuit tool library and a feedback design flow.
- **Evaluation design:**
  - Per-circuit-type functional checks via DC/AC/transient simulation.
  - **pass@k computed with the unbiased estimator** from n=30 trials (n=15 for expensive models).
  - "Number solved" = tasks solved at least once.
  - Component ablations (no tool library, no CoT, no design flow, SPICE instead of Python).
  - 3-fold cross-validation for the fine-tuned variant.
- **Headline numbers:**
  - AnalogCoder avg pass@1 66.1, pass@5 75.9, 20/24 solved, vs GPT-4o without the library at 54.2 / 58.9 / 15.
  - GPT-3.5 ablations: removing the context example drops pass@1 from 21.4 to 8.1.
- **Limitations:**
  - Noticed: functional checks verify topology, not specs (parameter optimisation is out of scope); seeds not stated.
- **Writing:** A main table of models × circuits (pass@1/pass@5) plus an ablation table. This is a clean code-benchmark style.

**15. Yin et al. 2024, ADO-LLM (ICCAD '24)** [V-full]
- Links: [arXiv 2406.18770](https://arxiv.org/html/2406.18770)
- **System/task:** GP-BO plus an LLM proposer for analog sizing (two-stage amplifier with 14 parameters; hysteresis comparator with 12), simulated in HSPICE.
- **Evaluation design:**
  - Figure of merit (FOM) from normalised specs, plus the number of missed specs.
  - Baselines: GP-BO for 20 and 80 iterations, LLM-only, and ICL ablations.
- **Headline numbers:** Amplifier FOM 3.52 with 0 missed specs, vs 2.10 for GP-BO-80 (1 missed).
- **Limitations:**
  - Noticed: **single runs with no seeds or variance**, which is fatal for comparing against a stochastic optimiser.
  - Noticed: the budget-matching claim conflicts with the listed iteration counts (ADO-LLM 105 simulations vs GP-BO-80 405).
  - Noticed: the FOM weights are hand-chosen, and the authors note the FOM strongly affects results.

**16. Liu et al. 2024, LLAMBO (LLM-enhanced Bayesian optimisation)** [V-full, partial: first 100k of 118k characters]
- Links: [arXiv 2402.03921](https://arxiv.org/html/2402.03921)
- **System/task:** The LLM acts as warm-starter, surrogate and candidate sampler in BO for hyperparameter tuning.
- **Evaluation design:**
  - Bayesmark + HPOBench (task totals inconsistent across sections: 74–79).
  - **5–10 seeded searches of 25 trials, with all methods sharing the same initial points per run.**
  - Baselines: GP, TPE, SMAC3, random.
  - Metric: normalised regret.
  - **Contamination control:** private and synthetic datasets, plus a no-metadata ablation.
- **Headline finding:** LLAMBO is best, especially early in the search. The surrogate is more accurate than GP at small n but worse calibrated.
- **Limitations:**
  - Acknowledged: one LLM (GPT-3.5); cost.
  - Noticed: no CIs in the main text.
- **Why it matters:** It shows what a budget-matched, multi-seed, contamination-aware LLM-in-the-loop optimisation comparison looks like.

**17. Zhang et al. 2026, HALO: physics-aware LLM agent framework for nanophotonic design** [V-full]
- Links: [arXiv 2608.28877](https://arxiv.org/html/2608.28877)
- **System/task:** HALO-Bench has 52 tasks: 20 lab-derived, 21 paper-derived and 11 open-ended, across 7 mechanisms, solved with an RCWA solver. Three planner configurations are compared: fixed workflow, autonomous structured agent, and autonomous coding agent.
- **Evaluation design:**
  - First-step schema accuracy against human-annotated reference schemas.
  - Closed-loop success with ≤5 outer iterations and a 1 h cap per run.
  - **Successes per million tokens.**
  - Memory-retrieval ablation with a same-task control.
  - Failure taxonomy.
  - The same model serves as planner and evaluator, which the authors acknowledge.
- **Headline numbers:**
  - Best macro success 79.8% (coding agent, Claude Sonnet 4.6).
  - The fixed workflow had the most successes per M tokens in every model block.
  - Memory cut the mean first-success iteration from 2.44 to 1.44 on 16 delayed cases.
- **Limitations:**
  - Acknowledged: **one run per case**; periodic structures only.
  - Noticed: no classical-optimiser or human baseline; internal tool actions were not equalised across configurations.
- **Writing:** Experiments are organised as four questions (plausibility, closed-loop success + efficiency, memory, failures). This is a good RQ-driven structure.

**18. Lu, Malof & Padilla 2025, agentic framework for metamaterial modelling and inverse design** [V-full]
- Links: [arXiv 2506.06935v2](https://arxiv.org/html/2506.06935v2)
- **System/task:** An LLM agent builds a forward surrogate for an all-dielectric metamaterial (14 parameters) and runs Neural-Adjoint inverse design.
- **Evaluation design:**
  - Forward and inverse MSE on 100 target spectra.
  - Baselines: human-expert models from the literature.
  - 4 runs with best/median/worst shown; 50-round / 50k-sample budget.
- **Headline numbers:** Inverse MSE about 1.4–1.8 ×10⁻³ vs 0.3–0.94 ×10⁻³ for human baselines, so the agent is worse.
- **Limitations:** One benchmark; target-MSE runs reuse an existing dataset rather than new simulation.
- **Good practice:** Honest reporting that the agent trails the human expert baselines.

**19. Huang et al. 2026, "A Self-Evolving Agentic Framework for Metasurface Inverse Design"** [V-full]
- Links: [arXiv 2604.01480](https://arxiv.org/html/2604.01480)
- **System/task:** A coding agent with an evolving skill file solves parameterised metasurface tasks against a fixed differentiable RCWA solver (TorchRDIT) and an independent scorer that the agent cannot modify.
- **Evaluation design:**
  - *Split by template family:* same-type (50 train / 15 val / 50 test) and two swapped out-of-distribution (OOD) family splits.
  - *Selection:* skill revisions are selected on validation only; test is reported once.
  - *Metrics:*
    - **SG**: success, i.e. all criterion margins ≥0.
    - **SE**: executes.
    - **CPF**: criteria-pass fraction.
    - **BM**: mean worst normalised margin.
    - Attempts and $ per task.
- **Headline numbers:**
  - Same-type SG 38% → 74%, CPF 0.51 → 0.87.
  - New-type-A 92% → 90%; New-type-B 20% → 90%.
  - Median cost $3.24 → $0.42 per task.
- **Limitations:**
  - Acknowledged: one solver, one base model, no repeats; 2 pp per task; New-type-B's validation family shares a device class with its test families.
  - Noticed: the only baseline is the starter skill.
- **Why it matters:** **This is the closest metric design to FLBDS** (per-criterion margins, worst-margin summary, an independent scorer, family-level splits).

### C. CAD and geometry generation with verification

**20. Alrashedy et al. 2025, CADCodeVerify + CADPrompt (ICLR 2025)** [V-full]
- Links: [arXiv 2410.05340v2](https://arxiv.org/html/2410.05340v2); [ICLR poster](https://www.iclr.cc/virtual/2025/poster/30576)
- **System/task:** A VLM generates yes/no verification questions about renders of CADQuery output, answers them, and turns failures into feedback. Two refinement rounds.
- **Evaluation design:**
  - *Benchmark:* CADPrompt has 200 DeepCAD objects with expert code. It is stratified by mesh complexity, compile difficulty (Easy if ≥4 of 6 attempts compile) and expert-rated geometric complexity.
  - *Metrics:* point-cloud (Chamfer-style) distance, Hausdorff distance, IoGT and compile rate, after ICP alignment and unit-cube normalisation with 1,000 points. Non-compiling outputs are assigned the maximum distance √3.
  - *Baselines:* 3D-Premise, plus an **oracle upper bound** (FreeCAD geometric-solver feedback using the ground truth).
  - *Human-in-the-loop comparison:* 50 samples.
  - *Judge-answer accuracy:* about 91% / 87.5% on Yes/No answers, but only 64.6% / 68.2% when "Unclear" is counted as wrong.
- **Headline numbers:**
  - GPT-4 few-shot PC distance 0.127 vs 0.137 for 3D-Premise (−7.3%).
  - Compile rate 96.5% vs 96.0% unrefined.
  - Both gains are relative to 3D-Premise, not to "no refinement".
- **Stats:** Medians (IQR); no tests or seeds. API cost about $1,000.
- **Limitations:**
  - Acknowledged: geometric distances miss functional errors; prompt sensitivity not explored.
  - Noticed: "Best Refine" picks the better of two iterations per sample, which is a mild oracle selection.

**21. Khan et al. 2024, Text2CAD (NeurIPS 2024 spotlight)** [V-full]
- Links: [arXiv 2409.17106](https://arxiv.org/html/2409.17106)
- **System/task:** Text → parametric CAD sequence. About 170K DeepCAD models with about 660K LLM/VLM-generated prompts at 4 expertise levels.
- **Evaluation design:**
  - Primitive/extrusion F1 (Hungarian matching), median/mean Chamfer distance (CD) and invalidity ratio (L3 prompts only).
  - **GPT-4V pairwise preference** on 1,000 samples per level.
  - A user study with 5 CAD designers × 20 samples per level.
- **Headline numbers:**
  - Median CD 0.37 vs 32.82 for the DeepCAD baseline; IR 0.93% vs 10%.
  - GPT-4V preference at L3 was 63.24% vs 36.06%; the user study gave 58.86% vs 41.14%.
  - At L0/L1 both GPT-4V and the users are near 50/50.
- **Limitations:**
  - Noticed: **GPT-4V verdicts not validated against humans** (the user study is a different sample); no seeds, CIs or tests; training and test prompts come from the same LLM annotation pipeline.

**22. Rukhovich et al. 2024–25, CAD-Recode** [V-full, partial: first 100k of 146k characters]
- Links: [arXiv 2412.14042](https://arxiv.org/html/2412.14042)
- **System/task:** Point cloud → CadQuery Python, using Qwen2-1.5B with a point projector, trained on **1M procedurally generated** CAD sequences.
- **Evaluation design:**
  - Test sets: DeepCAD (8,046), Fusion360 (1,725), and real-scan CC3D (2,973).
  - Metrics: mean/median CD on 8,192 points, IoU and IR.
  - Eight prior baselines.
  - Ablations on data scale and LLM size.
  - **Test-time selection:** 10 candidates, choosing the one with minimum CD to the *input* (a legitimate, non-oracle selector).
  - CAD-QA on SGP-Bench (1,000 questions).
- **Headline numbers:**
  - DeepCAD median CD 0.16, IoU 92.0, IR 0.4, vs CAD-SIGNet 0.28 / 77.6 / 0.9.
  - CC3D IoU 74.2 vs 42.6.
  - Without test-time sampling, IR rises to 4.9–16.8%.
- **Limitations:**
  - Acknowledged: extrude-only operations.
  - Noticed: single runs; no explicit check that procedural training sequences do not overlap test shapes; a text claim of "30% higher IoU" is actually 31.6 points (about 74% relative).

**23. Du et al. 2024, BlenderLLM + CADBench** [V-full, partial: first 100k of 113k characters]
- Links: [arXiv 2412.14203](https://arxiv.org/html/2412.14203)
- **System/task:** A fine-tuned LLM for Blender-script CAD, with iterative self-improvement.
- **Evaluation design:**
  - CADBench has 700 items: 500 synthetic (same generator as the training data) and 200 "wild" forum questions.
  - Binary human-revised criteria are scored by a **GPT-4o judge from renders and script**.
  - **Judge validation:** two humans reviewed 200 outputs. Human–human κ = 0.883 vs LLM–human κ = 0.791.
  - Syntax-error rate.
  - 12 baseline models.
- **Headline numbers:**
  - Sim average 0.748 vs 0.687 for o1-Preview.
  - Wild 0.664 vs 0.583.
  - Syntax errors 3.4% vs 15.6%.
- **Limitations:**
  - Noticed: the ± values are SDs across the three rubric dimensions, not across runs.
  - Noticed: the judge is the same family as the data generator, so self-preference risk is unmeasured.
  - Noticed: unclear whether checkpoint selection used the benchmark.
- **Good practice:** It reports judge–human κ *next to* human–human κ.

**24. Luu & Buehler 2026, Bioinspired123D** [V-full, partial: first 100k of 114k characters]
- Links: [arXiv 2603.29592](https://arxiv.org/html/2603.29592)
- **System/task:** Bioinspired3D (Llama-3.2-3B fine-tuned on more than 4,000 Blender scripts covering helical, cellular and tubular motifs), with RAG and a VLM critic in a graph agent.
- **Evaluation design:**
  - A 320-prompt benchmark (easy/medium/hard), said to be unseen.
  - Headless Blender execution.
  - **Manual 0–1 geometry scores by the authors**, with no inter-rater reliability.
  - VLM critic variants compared, with no human-agreement check.
  - Selected prints in ABS/PLA/PETG; no mechanical tests.
- **Headline numbers:** 0.18 (base + RAG) → 0.60 (fine-tuned + RAG). The body text calls this more than threefold; the abstract says "near fourfold".
- **Limitations:**
  - Acknowledged: no objective metric; manual grading.
  - Noticed: single training seed; no repeats; abstract/body mismatch.
- **Relevance:** This is the most directly comparable bio-inspired system. Its evaluation is much weaker than FLBDS's (no physics, no controls, author-graded).

### D. Analogy retrieval and computational analogy

**25. Hope, Chan, Kittur & Shahaf 2017, "Accelerating Innovation Through Analogy Mining" (KDD)** [V-full]
- Links: [arXiv 1706.05585](https://arxiv.org/abs/1706.05585)
- **System/task:** Learn purpose and mechanism vectors from crowd annotations of about 8,500 Quirky product descriptions (4 workers each), then retrieve analogies.
- **Evaluation design:**
  1. *Retrieval:* crowd-found analogy pairs for about 200 seeds (3 workers each). Negatives are implicitly rejected top-5 results. Precision/recall at the top 1–25% of 2,500 test pairs, against TF-IDF, LSA, LDA and GloVe.
  2. *Ideation study:* 38 MTurk workers redesign products under ANALOGY vs TF-IDF vs RANDOM inspirations (within-subjects). Five graduate-student judges rated each idea as good (novel mechanism + same purpose + feasible); Fleiss κ = 0.51. Analysis by χ² and a **GLMM with random effects for participant and seed**, reported with 95% CIs.
- **Headline numbers:**
  - Mechanism-only P@1% 0.739 vs TF-IDF 0.63.
  - P(good), majority vote: 0.56 [0.36, 0.75] vs TF-IDF 0.16 and random 0.14 (p<.01).
- **Limitations:**
  - Acknowledged: noisy positives (workers tag surface matches); wide CIs; replication needed.
  - Noticed: implicit negatives bias recall.
- **Why it matters:** The canonical "retrieval metric + downstream ideation outcome with mixed model" design. **A random-inspiration baseline beat TF-IDF in that study.**

**26. Chan, Chang, Hope, Shahaf & Kittur 2018, SOLVENT (PACM HCI / CSCW)** [V-full]
- Links: [NSF PAR author copy](https://par.nsf.gov/servlets/purl/10109292); [dblp](https://dblp.uni-trier.de/rec/journals/pacmhci/ChanCHSK18.html)
- **System/task:** Mixed-initiative annotation of background/purpose/mechanism/findings in research abstracts, used for analogy retrieval.
- **Evaluation design:**
  - Study 1: 50 CSCW papers (1,225 pairs), with expert-defined analogy ground truth, Precision@K vs an all-words baseline.
  - Study 2: analogies judged for real-world value by a domain expert.
  - Study 3: crowd (Upwork, MTurk) annotation agreement with researcher annotations.
- **Headline numbers:**
  - Average precision gains of 26%, 31% and 30% over all-words.
  - Top precision .67 → .92.
  - Upwork annotations matched researchers 78% of the time.
- **Limitations:** Small corpus; one domain for ground truth; workers struggle with purpose/mechanism. These are the same aspects FLBDS asks its LLM to extract.

**27. Yuan et al. 2023, SCAR ("Beneath Surface Similarity…", Findings EMNLP)** [V-full]
- Links: [ACL Anthology](https://aclanthology.org/2023.findings-emnlp.160)
- **System/task:** Analogical structure abduction: map concepts between two scientific systems. 400 analogies, 13 fields, 1,614 mappings, in English and Chinese.
- **Evaluation design:**
  - Concept-mapping accuracy, and system accuracy (an analogy counts only if *all* its mappings are correct).
  - Human baseline: two graduate students.
  - Explanation quality checked by 2 annotators: 69.35% accurate, Fleiss κ = 0.93; the inaccurate ones were revised.
  - **10 instruction templates, with the best one selected for reporting.**
- **Headline numbers:** GPT-4 with 1-shot + background reaches 64.0 system accuracy (En) vs humans 83.37.
- **Limitations:**
  - Noticed: best-of-10 template selection on the evaluation set inflates scores; no repeats or CIs.
- **Relevance:** The all-mappings-correct system criterion is a model for scoring bio→engineering correspondence at the structure level, not the word level.

**28. Sourati, Ilievski, Sommerauer & Jiang, ARN: Analogical Reasoning on Narratives** [V-full, partial: first 100k of 118k characters]
- Links: [arXiv 2310.00996](https://arxiv.org/html/2310.00996)
- **System/task:** Pick the analogous narrative over a distractor. 1,096 triples, partitioned by near/far analogy × near/far distractor.
- **Evaluation design:**
  - Random baseline 50%.
  - Human baseline on 120 items (κ = 0.865).
  - Zero-shot at T=0; few-shot averaged over 3 runs.
- **Headline numbers:**
  - Humans average 96.0.
  - GPT-4 averages 68.1, but scores 29.1 on (far analogy, near distractor), **below chance**.
  - SBERT scores 1.0 on that partition.
- **Why it matters:** **Embedding similarity systematically prefers surface matches.** Any FLBDS retrieval or novelty metric based on embedding distance needs a far-analogy / near-distractor control.

**29. Jiayang et al. 2023, StoryAnalogy (EMNLP)** [V-abs]
- Links: [arXiv 2310.12874](https://arxiv.org/abs/2310.12874)
- **System/task:** 24K story pairs with human ratings of two Structure-Mapping-Theory similarity types.
- **Headline numbers:** ChatGPT about 30% on multiple-choice identification vs over 85% for humans. Fine-tuned FlanT5-xxl is comparable to zero-shot ChatGPT on generation.

### E. Creativity, novelty, diversity and judge reliability

**30. Si, Yang & Hashimoto 2024, "Can LLMs Generate Novel Research Ideas?"** [V-full, partial: first 100k of 284k characters]
- Links: [arXiv 2409.04109](https://arxiv.org/html/2409.04109)
- **System/task:** An LLM ideation agent vs 49 expert NLP researchers across 7 topics.
- **Evaluation design:**
  - Three conditions (Human, AI, AI + human rerank), 49 ideas each.
  - **An LLM normalises the style of all ideas**; a pilot found experts at 50% accuracy distinguishing the sources.
  - 79 reviewers, 298 reviews, 1–10 scales.
  - **Three units of analysis** (review, idea, reviewer), with Welch t-tests + Bonferroni and mixed models.
- **Headline numbers:**
  - Novelty: AI 5.64 vs human 4.84 (p<0.01, review level). Feasibility slightly lower, n.s.
  - Human–human reviewer consistency is only 56.1%.
  - **LLM judges reach 43–53% consistency with humans**, near chance.
  - Of 4,000 generated seeds per topic, only about 200 were non-duplicates at 0.8 similarity.
- **Limitations:**
  - Acknowledged: ideas were not executed; NLP only.
- **Writing:** A preregistered-style protocol section, then a main result figure with the three test variants. This is the gold standard that reviewers cite for human-vs-AI idea comparisons.

**31. Si, Hashimoto & Yang 2025, "The Ideation–Execution Gap"** [V-abs]
- Links: [arXiv 2506.20803](https://arxiv.org/abs/2506.20803)
- **System/task:** 43 researchers each spent more than 100 h executing randomly assigned AI or human ideas, followed by blind review.
- **Headline finding:** AI-idea scores dropped significantly more after execution on every metric (p<0.05), and rankings flipped on many metrics.
- **Lesson:** Judged novelty before validation does not predict outcome. This supports FLBDS's choice to gate on physics before any novelty claim.

**32. Edwards, Tehranchi, Miller & Ahmed 2025, "AI Judges in Design"** [V-full, partial: first 100k of 131k characters]
- Links: [arXiv 2504.00938](https://arxiv.org/html/2504.00938)
- **System/task:** VLM judges (GPT-4o; o1 for reasoning) rate about 875 milk-frother sketches on uniqueness, creativity, usefulness and drawing quality against 2 experts and 3 trained novices.
- **Evaluation design:**
  - Four judge configurations, from no context up to text+image+reasoning with 9 in-context examples.
  - **A 9-test agreement battery:** weighted κ, ICC, MAE, Bland–Altman, Friedman, Wilcoxon + Bonferroni, Spearman, **TOST equivalence (±1.0)** and Jaccard top-set overlap.
  - 3 runs.
- **Headline numbers:**
  - Uniqueness: expert–expert κ 0.54 vs best judge 0.49 and 0.52 against the two experts.
  - Usefulness: expert–expert κ 0.59 vs judges mostly 0.14–0.35. Judges fail here.
  - Creativity: expert–expert κ only 0.26.
- **Limitations:** One design problem; one VLM family; TOST margin chosen post hoc for this dataset.
- **Why it matters:** The best available template for *validating* a design judge, using equivalence testing rather than "correlation is significant".

**33. Zheng et al. 2023, "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena"** [V-full]
- Links: [arXiv 2306.05685](https://arxiv.org/html/2306.05685)
- **Position bias:** swap-consistency was GPT-4 65.0%, GPT-3.5 46.2% and Claude-v1 23.8% (each heavily biased toward the first position).
- **Mitigation:** judge both orders; count a win only if both orders agree, otherwise record a tie.
- **Agreement:** GPT-4 vs humans 66% (with ties) / 85% (without), vs human–human 63% / 81%, on 80 questions with about 3K expert votes.
- **Self-enhancement:** GPT-4 showed about +10% win rate for its own answers, Claude-v1 about +25%. The authors call the evidence inconclusive.

**34. Panickssery, Bowman & Feng 2024, "LLM Evaluators Recognize and Favor Their Own Generations"** [V-abs]
- Links: [arXiv 2404.13076](https://arxiv.org/abs/2404.13076)
- **Findings:**
  - Evaluators score their own outputs higher even when humans rate them as equal.
  - Self-recognition ability correlates linearly with self-preference after fine-tuning.
- **Lesson:** Supports FLBDS's rule that the judge must come from a different model family.

**35. Meincke, Nave & Terwiesch 2025, "ChatGPT decreases idea diversity in brainstorming" (Nature Human Behaviour, Matters Arising)** [V-abs]
- Links: [Nature](https://www.nature.com/articles/s41562-025-02173-x); [reply by Lee & Chung](https://www.nature.com/articles/s41562-025-02195-5)
- **Method:** Re-analysis of Lee & Chung's open data. Diversity is a percentage-of-unique-ideas measure at a 0.8 similarity threshold. Individual idea quality rises while pool diversity falls.
- **Not verified:** The "37 of 45 comparisons" figure comes from a secondary report (Wharton), not the primary page.
- **Reply:** Lee & Chung agree the ChatGPT pool was less diverse but keep their individual-creativity claim.

**36. Arts, Hou & Gomez 2021, patent-text novelty measures (Research Policy 50:104144)** [V-abs]
- Links: [Zenodo data](https://zenodo.org/records/3515985); [author data description](https://zenodo.org/records/3515985/files/0_Data_Description_Zenodo.pdf); DOI [10.1016/j.respol.2020.104144](https://doi.org/10.1016/j.respol.2020.104144)
- **Measures (verified from the data description):**
  - `new_word`, `new_bigram`, `new_trigram`: first-ever n-grams in a granted patent.
  - `new_word_comb`: first-ever keyword pairs, using a pre-1980 baseline dictionary.
  - `_reuse` variants weighted by future reuse.
  - `backward_cosine` / `forward_cosine`: average similarity to all patents filed in the prior / next 5 years.
  - Top-100 and top-1,000 most-similar-patent lists for prior-art lookup.
- **Not verified:** The validation results (whether text measures beat citation/classification measures) were not read in a primary source this session.
- **Relevance:** A ready-made, citable operationalisation for FLBDS decision D2 (novelty = distance from prior art).

---

## 4. Cross-paper patterns

### 4.1 What strong automatic evaluations do

1. **Executable ground truth with partial credit, not just pass/fail.**
   - EngDesign pairs pass/fail with a 0–100 rubric score and a log ([EngDesign](https://arxiv.org/html/2509.16204v2)).
   - Huang et al. report the all-margins-non-negative success rate alongside the criteria-pass fraction and the mean worst normalised margin ([2604.01480](https://arxiv.org/html/2604.01480)).
   - SciDesignBench grades at explicit tolerance tiers by difficulty ([2603.12724](https://arxiv.org/html/2603.12724)).
   - Binary pass rates alone hide near-misses and saturate quickly.

2. **Certified solvability and calibration per instance.**
   - SciDesignBench stores a solvability label and a random-search reward distribution for each task ([2603.12724](https://arxiv.org/html/2603.12724)).
   - Huang et al. use parameterised tasks with known feasible solutions ([2604.01480](https://arxiv.org/html/2604.01480)).
   - FEABench shows what goes wrong without hand verification: only 15 of 215 problems could be gold-verified, and one "pass" was a solver default value ([2504.06260](https://arxiv.org/html/2504.06260)).

3. **A trivial or structure-exploiting non-LLM baseline.**
   - TRIZBench's matrix lookup and TF-IDF beat direct LLM prompting on principle prediction ([TRIZBench](https://aclanthology.org/2026.findings-acl.1798.pdf)).
   - Hope et al.'s random-inspiration baseline beat TF-IDF in ideation ([1706.05585](https://arxiv.org/abs/1706.05585)).
   - SciDesignBench includes random search at a fixed oracle budget ([2603.12724](https://arxiv.org/html/2603.12724)).
   - Papers without such baselines (HALO, Bioinspired123D, Huang et al.) cannot say how much the LLM adds.

4. **Budget matching that holds up.**
   - LLAMBO shares initial points across methods and runs 5–10 seeds at 25 trials ([2402.03921](https://arxiv.org/html/2402.03921)).
   - HALO reports successes per million tokens ([2608.28877](https://arxiv.org/html/2608.28877)).
   - Huang et al. report $ per task ([2604.01480](https://arxiv.org/html/2604.01480)).
   - ADO-LLM claims matched budgets while listing 105 vs 405 simulations. This is the kind of inconsistency reviewers catch ([2406.18770](https://arxiv.org/html/2406.18770)).

5. **Repeated sampling with the right estimator and unit of inference.**
   - AnalogCoder uses the unbiased pass@k estimator over n=15–30 trials ([2405.14918](https://arxiv.org/html/2405.14918)).
   - EngDesign reports an all-trials-pass robustness ratio ([EngDesign](https://arxiv.org/html/2509.16204v2)).
   - Hope et al. fit a GLMM with participant and seed random effects ([1706.05585](https://arxiv.org/abs/1706.05585)).
   - Si et al. report the test at three units (review, idea, reviewer) with Bonferroni correction ([2409.04109](https://arxiv.org/html/2409.04109)).

6. **Contamination controls that are actually tested.**
   - TRIZ-GPT uses a post-cutoff case set; recall fell from 0.691 to 0.544 ([2408.05897](https://arxiv.org/html/2408.05897v1)).
   - LLAMBO uses private/synthetic datasets plus a no-metadata ablation ([2402.03921](https://arxiv.org/html/2402.03921)).
   - SciDesignBench separates seed ranges ([2603.12724](https://arxiv.org/html/2603.12724)).
   - Huang et al. split by template family and select on validation only ([2604.01480](https://arxiv.org/html/2604.01480)).

7. **Judge validation against humans, benchmarked to human–human agreement.**
   - BlenderLLM: κ 0.791 vs 0.883 ([2412.14203](https://arxiv.org/html/2412.14203)).
   - Edwards et al.: κ/ICC per criterion plus TOST equivalence ([2504.00938](https://arxiv.org/html/2504.00938)).
   - MT-Bench: agreement with and without ties, both orders, tie on inconsistency ([2306.05685](https://arxiv.org/html/2306.05685)).
   - Validity varies by criterion. Judges can match experts on uniqueness but fail on usefulness ([2504.00938](https://arxiv.org/html/2504.00938)). On research-idea quality, judge agreement was near chance ([2409.04109](https://arxiv.org/html/2409.04109)).

8. **Validating automatic metric thresholds.**
   - TRIZBench hand-checked 20 pairs above its embedding threshold τ=0.65 ([TRIZBench](https://aclanthology.org/2026.findings-acl.1798.pdf)).
   - CADCodeVerify measured its VLM's yes/no answer accuracy ([2410.05340](https://arxiv.org/html/2410.05340v2)).

9. **Upper bounds and human-in-the-loop references.** CADCodeVerify reports a ground-truth geometric-solver feedback oracle and human-written feedback alongside its method ([2410.05340](https://arxiv.org/html/2410.05340v2)). This frames how much headroom the automated verifier leaves.

10. **Stratification and failure taxonomies.**
    - Difficulty or complexity strata: CADPrompt, SciDesignBench L1–L4, EngDesign domains.
    - Coded failure categories: EngDesign, HALO, CADCodeVerify.
    - These are now standard sections ([EngDesign](https://arxiv.org/html/2509.16204v2); [HALO](https://arxiv.org/html/2608.28877); [CADCodeVerify](https://arxiv.org/html/2410.05340v2)).

11. **Set-level diversity, not only per-item quality.**
    - Ma et al. use four embedding-set metrics and match set size via human half-splits ([JCISE 2025](https://codesign.berkeley.edu/pdfs/papers/ma-llmdiverse-jcise.pdf)).
    - Si et al. use the duplicate rate at a 0.8 threshold ([2409.04109](https://arxiv.org/html/2409.04109)).
    - Meincke et al. use unique-idea percentage ([Nature](https://www.nature.com/articles/s41562-025-02173-x)).

### 4.2 Common weaknesses

- **Single runs and no uncertainty.** HALO, ADO-LLM, CAD-Recode, Text2CAD, BlenderLLM, Bioinspired123D, Huang et al. and AutoTRIZ's case comparison all report point estimates with no repeats, CIs or tests (links in §3). Even EngDesign shows only means in its main tables.

- **Judge equals generator, or the judge is never validated.**
  - HALO uses the same model as planner and evaluator.
  - BlenderLLM's GPT-4o judge shares a family with its data generator.
  - Text2CAD's GPT-4V preference is not validated against humans.
  - Bioinspired123D's VLM critic has no human-agreement check.
  - Links in §3. Self-preference is documented by [Panickssery et al.](https://arxiv.org/abs/2404.13076), and position bias by [Zheng et al.](https://arxiv.org/html/2306.05685).

- **Selection on the test set.**
  - SCAR reports the best of 10 instruction templates ([SCAR](https://aclanthology.org/2023.findings-emnlp.160)).
  - CADCodeVerify reports the best of two refinement iterations per sample ([2410.05340](https://arxiv.org/html/2410.05340v2)).
  - BlenderLLM is unclear on checkpoint selection ([2412.14203](https://arxiv.org/html/2412.14203)).

- **Relative-improvement framing against a weak baseline.** CADCodeVerify's −7.3% is relative to 3D-Premise, not to the unrefined output ([2410.05340](https://arxiv.org/html/2410.05340v2)).

- **Abstract/body inconsistencies.**
  - Bioinspired123D: "near fourfold" in the abstract vs more than threefold in the body ([2603.29592](https://arxiv.org/html/2603.29592)).
  - CAD-Recode: "30% higher IoU" ([2412.14042](https://arxiv.org/html/2412.14042)).
  - LLAMBO: inconsistent task totals ([2402.03921](https://arxiv.org/html/2402.03921)).

- **Unvalidated novelty proxies.**
  - WMD and TechNet distance with no usefulness check ([Zhu & Luo](https://arxiv.org/abs/2211.03468)).
  - Embedding cosine to a single reference ([TRIZ-GPT](https://arxiv.org/html/2408.05897v1)).
  - ARN shows embedding similarity picks near distractors over far analogies, with SBERT at 1.0 on that partition ([ARN](https://arxiv.org/html/2310.00996)).

- **Textbook and famous cases with no contamination probe.** AutoTRIZ and SCAR both rely on canonical material that is likely in pretraining data ([AutoTRIZ](https://arxiv.org/html/2403.13002v2); [SCAR](https://aclanthology.org/2023.findings-emnlp.160)).

- **"Runs" mistaken for "right".** FEABench executability is 0.88 but valid targets are ≤2/15 ([2504.06260](https://arxiv.org/html/2504.06260)). Makatura et al. show plausible outputs that need expert correction ([ar5iv](https://ar5iv.labs.arxiv.org/html/2307.14377)).

- **Judged novelty before execution is unreliable.** AI-idea scores fall after execution ([Si et al. 2025](https://arxiv.org/abs/2506.20803)).

### 4.3 How evaluation sections are written (recurring structure)

- **Research questions.** Evaluations are organised around 3–5 explicit RQs, each answered by one table or figure. Examples: HALO's four questions ([2608.28877](https://arxiv.org/html/2608.28877)) and Makatura et al.'s Q1–Q4 per stage ([ar5iv](https://ar5iv.labs.arxiv.org/html/2307.14377)).
- **Typical sequence:** a main leaderboard (models × conditions, with pass/score) → an ablation table → a difficulty or domain breakdown → a budget or iteration curve → a failure taxonomy → a qualitative case figure → limitations. EngDesign, SciDesignBench, AnalogCoder and CADCodeVerify all follow it (links in §3).
- **Human studies** follow a different pattern: a protocol section (blinding, style normalisation, rater counts) → reliability numbers → main contrasts with tests → robustness re-analyses ([Si et al. 2024](https://arxiv.org/html/2409.04109); [Hope et al.](https://arxiv.org/abs/1706.05585)).

---

## 5. Implications for FLBDS

FLBDS's current evaluation, from the brief and `NOTES.md`:
- automatic physics pass with per-constraint margins
- solver certificate per instance
- rediscovery against a gold set
- BIO vs NO-BIO and mismatched-organism controls
- a pairwise judge from a different model family, run in both orders
- paired sign-flip tests with bootstrap CIs over organisms
- ≥3 seeds
- prior-art blocking per case
- test set run once after freeze

### 5.1 Where FLBDS is already stronger than most of this field

- **Physics gate with margins and certificates.** Only Huang et al. ([2604.01480](https://arxiv.org/html/2604.01480)) and SciDesignBench ([2603.12724](https://arxiv.org/html/2603.12724)) match it. No bio-inspired or CAD system surveyed does: Bioinspired123D is author-graded ([2603.29592](https://arxiv.org/html/2603.29592)).
- **Controls that isolate the biology.** BIO vs NO-BIO and the mismatched organism are causal contrasts that none of the concept-generation papers run. Ma et al., Zhu & Luo and DesignGPT compare model variants or tools, not information sources (§3 A).
- **Statistics at the right unit.** Paired sign-flip tests and bootstrap CIs over organisms exceed nearly all the engineering papers here, which mostly report single runs or means. Only Si et al. and Hope et al. ([2409.04109](https://arxiv.org/html/2409.04109); [1706.05585](https://arxiv.org/abs/1706.05585)) are comparably rigorous.
- **Judge hygiene.** A different model family plus both orders matches the MT-Bench mitigation ([2306.05685](https://arxiv.org/html/2306.05685)) and avoids self-preference ([2404.13076](https://arxiv.org/abs/2404.13076)). HALO and BlenderLLM do not do this.
- **Leakage controls.** Per-case prior-art blocking and freeze-then-run-once go beyond EngDesign and most CAD benchmarks, which describe no contamination controls (§3).
- **Contamination reference set.** Famous vs less-famous organisms (decision D1) is the same idea as TRIZ-GPT's post-cutoff probe ([2408.05897](https://arxiv.org/html/2408.05897v1)), applied to memorisation.

### 5.2 Where FLBDS is weaker, or what reviewers will expect

1. **No human anchor for the judge.**
   - Every venue FLBDS targets (ICED, DCC, IDETC, JMD) publishes judge-validation studies with experts: Ma et al. ([IDETC](https://arxiv.org/abs/2306.01779)), Edwards et al. ([2504.00938](https://arxiv.org/html/2504.00938)), DesignGPT ([2311.11591](https://ar5iv.labs.arxiv.org/html/2311.11591)).
   - FLBDS's judge order-consistency (0.51 implementability, 0.59 overall, per `NOTES.md`) is in the range MT-Bench reported for weaker judges: GPT-4 65%, GPT-3.5 46% ([2306.05685](https://arxiv.org/html/2306.05685)).
   - Without some human agreement data, the judge results will be read as unvalidated.
   - *Minimum:* 2 external raters on about 40–60 blinded items, reporting weighted κ / ICC for judge–human next to human–human, plus TOST equivalence (Edwards et al.'s battery).
   - *If no raters are possible:* keep the judge strictly secondary, as D2 already says. Report swap-consistency and count inconsistent pairs as ties, which is the MT-Bench rule.

2. **Physics fidelity.**
   - Closed-form models are the same class as SciDesignBench's heat-exchanger correlations ([2603.12724](https://arxiv.org/html/2603.12724)).
   - Reviewers from EngDesign, FEABench or HALO backgrounds will expect at least a spot check that pass/fail survives a higher-fidelity tool (FEA, CFD, RCWA) on a subset. Report agreement as a confusion matrix.
   - Note 05 already lists candidate tools.

3. **A non-LLM, structure-exploiting baseline.**
   - TRIZBench shows such baselines can beat LLMs ([TRIZBench](https://aclanthology.org/2026.findings-acl.1798.pdf)).
   - Add three arms, all with the same differential-evolution (DE) optimiser and the same budget:
     - random card + DE
     - embedding-nearest card + DE
     - most-frequent-card + DE
   - This isolates what the LLM's *choice* adds, given that decision D3 hands the numbers to DE.

4. **Budget and cost reporting.**
   - Report tokens and wall-clock per certified design, i.e. successes per million tokens as in HALO ([2608.28877](https://arxiv.org/html/2608.28877)).
   - Report optimiser evaluations per arm, with shared initial populations and seeds across arms (LLAMBO style, [2402.03921](https://arxiv.org/html/2402.03921)).
   - V10-2 already budget-matches at 24 attempts. Extend that to every V11 comparison.

5. **Partial-credit and consistency metrics alongside the pass rate.**
   - Report the criteria-pass fraction and the mean worst normalised margin (Huang et al.).
   - Report the all-seeds-pass robustness ratio (EngDesign).
   - Report card-choice entropy across seeds (AutoTRIZ's 100-run entropy, [2403.13002](https://arxiv.org/html/2403.13002v2)).
   - These are cheap and directly comparable to existing papers.

6. **Scale and power.**
   - The 22-organism pilot and 6/23 choice-sensitive problems are small next to EngDesign (101 tasks), SciDesignBench (520) and TRIZBench (1,354 cases).
   - The planned ~100 instances and ~100 organisms (`NOTES.md` §7) are the right order. Note 03 gives the power calculations.

7. **Validate the prior-art novelty metric before relying on it (D2).**
   - Use established patent-text measures: backward cosine to prior 5-year patents, and new keyword combinations ([Arts et al. data description](https://zenodo.org/records/3515985/files/0_Data_Description_Zenodo.pdf)).
   - Hand-check a sample near the threshold (TRIZBench's 20-pair check).
   - Include a far-analogy / near-distractor control, because embedding distance favours surface matches ([ARN](https://arxiv.org/html/2310.00996)).

8. **Set-level diversity across seeds and organisms.** Report a unique-design percentage at a fixed similarity threshold and an embedding-hull or DPP measure, BIO vs NO-BIO. This directly tests the homogenisation concern ([Ma et al. 2025](https://codesign.berkeley.edu/pdfs/papers/ma-llmdiverse-jcise.pdf); [Si et al.](https://arxiv.org/html/2409.04109); [Meincke et al.](https://www.nature.com/articles/s41562-025-02173-x)).

9. **Rediscovery scoring at the structure level.** Score a transfer as rediscovered only if *all* key correspondences match (organism feature → mechanism → engineering function), following SCAR's system-accuracy rule ([SCAR](https://aclanthology.org/2023.findings-emnlp.160)). This prevents keyword-level credit.

10. **Report the oracle and the selection rule.**
    - State any best-of-N or iteration selection explicitly, and use a non-oracle selector (CAD-Recode style, [2412.14042](https://arxiv.org/html/2412.14042)).
    - Where possible, give an upper bound: e.g., DE given the gold card (CADCodeVerify's oracle-feedback row, [2410.05340](https://arxiv.org/html/2410.05340v2)).

11. **Write-up structure.**
    - Organise by RQs.
    - Include: a main table (conditions × pass / margin / robustness with CIs), an ablation table (perception, card store, optimiser, feedback), a stratified breakdown (famous vs less-famous; domain; choice-sensitive vs not), cost curves and a failure taxonomy.
    - Check that the abstract numbers match the body. Several papers here fail that test (§4.2).

### 5.3 Top practices to adopt, ranked

1. A non-LLM baseline at matched optimiser budget and seeds, plus cost-per-success reporting.
2. Partial-credit physics metrics: criteria-pass fraction, worst normalised margin, robustness ratio. Plus a higher-fidelity spot check on a subset.
3. A judge validated against a small human panel (κ / ICC next to human–human, TOST), with the tie-on-inconsistency rule. Otherwise demote the judge to descriptive status.
4. A contamination probe reported as a contrast: famous vs less-famous organisms and/or post-cutoff papers. Plus family-level splits, with selection on dev only.
5. Validated novelty and diversity metrics: prior-art distance with a hand-checked threshold and a near-distractor control, plus set-level diversity BIO vs NO-BIO.

### Gaps

- **Unverified this session:**
  - Validation results for the Arts et al. measures (paper paywalled).
  - The Meincke et al. full text.
  - The Zhang et al. ICED25 page (403).
  - StoryAnalogy's annotation agreement.
  - MechAgents' problem counts.
- **Long HTML pages read only in part:** for the papers marked "partial" in §3 (Makatura and others), appendix statistics were not read: EngDesign's appendix A, AnalogCoder's A.8 error bars, and CAD-Recode's supplement.
- **Searched for but not found:** a published benchmark that evaluates bio-inspired *transfer* with physics checks and causal BIO/NO-BIO controls. This appears to be an open niche for FLBDS.
- **Unresolved discrepancy:** SciDesignBench per-model 1-turn numbers differ between this extraction and note 02. Re-check against the paper's Table before citing.
