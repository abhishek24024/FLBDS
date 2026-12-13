# How AI / LLM bio-inspired design (BID) systems evaluate themselves (2020 – Nov 2026)

Compiled 2026-11-22. This note surveys **evaluation methodology**: which experiments these papers run, who rates, what is measured, and which statistics are used. It extends two earlier notes:
- [01_llm_bio_inspired_design.md](../FLBDS%20architecture%20simplification/01_llm_bio_inspired_design.md)
- [01_image_based_bid_and_design_images.md](../Bio%20integration%20and%20image%20innovation/01_image_based_bid_and_design_images.md)

It also uses the unread candidate list in `docs/audit/related_work_candidates.md`.

---

## 1. Scope and method

### Sources
- Primary texts were downloaded directly:
  - arXiv PDFs, extracted to text locally;
  - PMC full-text XML through NCBI E-utilities `efetch`;
  - the NASA NTRS PDF for BIDARA.
- Metadata and abstracts came from Crossref, OpenAlex (`abstract_inverted_index`) and the arXiv API.
- Citation trails:
  - BioSpark: Semantic Scholar `citations` endpoint. It returned 10 citing papers before the API rate-limited.
  - Zhu et al. 2023: OpenAlex `filter=cites:W4313590997`, which returned 113 citing works. Every BID/LLM item among them was screened by title.
- Web searches (standard mode):
  - "large language model biomimetic design evaluation user study novelty feasibility"
  - "biologically inspired design LLM benchmark dataset evaluation 2025"
  - "multi-agent large language model biomimetic design framework evaluation"
  - "PeTaL biomimicry function classification"
  - "Emuna Hope Shahaf bio-inspiration mining"
  - "generative AI text-to-image bio-inspired design ideation experiment"
  - "LLM biologically inspired design compared human designers IDETC"
  - exact-title searches for Xiao et al., AskNatureGPT and Cui et al.
- Europe PMC queries combining LLM/GPT/generative-AI terms with biomimicry and BID terms, 2022–2026.

### Blocked sources (not bypassed)
These sources were not read:
- ASME Digital Collection: 403.
- Taylor & Francis: paywall.
- ScienceDirect: paywall.
- Cambridge Core PDFs: Cloudflare challenge.
- DRS Digital Library PDF: Cloudflare challenge.
- AAAI-SS OJS: anti-bot wall.

AskNature itself was not accessed.

### Corrections to the earlier notes (found this session)
1. **BioSpark was not rated by one expert.** The first author and a domain expert each rated independently, blind to condition (ICC reported), and a third expert checked feasibility. Because the first author is one of the two judges, this is partly **author-rated**. — [BioSpark](https://arxiv.org/abs/2503.09838)
2. **BioSpark's diversification metric is mean pairwise cosine *distance*** (higher = more diverse): 0.24 with precedent feedback vs 0.17 without. The direction is resolved. — [BioSpark App. B.4.2](https://arxiv.org/abs/2503.09838)
3. **Two entries in the earlier note are one paper.** "MDPI Biomimetics 10(9):626 RAG over AskNature" and "PMC12467817 stage-specific RAG" are the same article (Chen & Wang 2025). — [doi:10.3390/biomimetics10090626](https://doi.org/10.3390/biomimetics10090626); [PMC12467817](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/)
4. **Cephalo is not purely qualitative.** It includes a quantitative surrogate task: predicting MD stress and energy statistics of cracked graphene (R² 0.92–0.98). It has no design-quality evaluation. — [Cephalo](https://arxiv.org/abs/2405.19076)
5. **Bioinspired123D details:**
   - Benchmark: 320 prompts.
   - Grading: **manual**, on a 0–1 scale.
   - Scores: base 0 → base+RAG 0.18 → fine-tuned 0.54 → fine-tuned+RAG 0.60.
   - Published in *AI for Science* 2026.
   — [arXiv 2603.29592](https://arxiv.org/abs/2603.29592); [doi:10.1088/3050-287x/ae61d1](https://doi.org/10.1088/3050-287x/ae61d1)
6. **BIDARA numbers are available** from the NTRS slide deck. The feasibility gain from RAG is small relative to the SDs (e.g. 3.45±1.77 → 3.70±1.58) and no test is reported. — [NTRS 20240003594](https://ntrs.nasa.gov/citations/20240003594)

### Counts
27 papers are covered: 22 BID / biomimicry systems or corpora, plus 5 closely related cross-domain-analogy or design-agent systems used as methodological comparators. One additional reporting-framework paper (Harvey 2026) is cited in §5.

| Tag | Meaning | Count |
|---|---|---|
| **[V-full]** | Full text (or full evaluation sections) read this session | 17 |
| **[V-abs]** | Abstract or metadata only (for BIDARA, the full NTRS slide deck as well) | 10 |
| **[K]** | Memory only | 0 |

---

## 2. Summary table

Abbreviations:
- **US** user study
- **ER** expert or human rating
- **AB** ablation or system variants
- **BM** benchmark with a fixed problem set
- **AM** automatic metric
- **LJ** LLM-as-judge
- **CS** case study / demonstration
- **RD** rediscovery of known solutions or a held-out-literature test
- **PV** physical or downstream validation

| # | Paper | Year | Venue | Eval types | n (people / problems) | Baselines | Key metrics | Stats | Tag |
|---|---|---|---|---|---|---|---|---|---|
| 1 | BioSpark (Kang et al.) | 2025 | CHI | Formative workshop, AM, US (within), ER | 12 participants; 2 problems; 2 judges + 1 check | AskNature (5 URLs) + ChatGPT | Novelty, value, feasibility (geo-mean); #ideas; #species; cosine-distance diversity; taxonomy accuracy | LMM (robust SE), paired t, Wilcoxon, ICC(2,k) | V-full |
| 2 | Zhu, Zhang & Luo GPT-3 BID | 2023 | JMD | AM (WMD), classifier acc., CS, ER | 10 engineers (9 usable); 1 project; 3 seed robots × 50 | AskNature robotics corpus (WMD ref.); 2 AskNature innovations | WMD diversity; evaluator accuracy; % passing evaluators; 1–5 feasibility/novelty | None (authors say n is too small) | V-full |
| 3 | AskNatureGPT (Chen L. et al.) + DRS'24 version | 2025 | JED | AB, AM, ER, CS | N/R in abstract | Ablated variants (N/R) | "high quality" (N/R) | N/R | V-abs |
| 4 | Xiao, Hassan, Layton, Linsey, McAdams | 2026 | JMD | 2×2×2 factorial; human vs LLM | N/R in abstract; 2 problem types | Humans; no-instruction LLM | Novelty, variety, quality | Factorial analysis (details N/R) | V-abs |
| 5 | BIDARA (Toukmaji & Tee) | 2024 | AAAI-SS | AB (4 settings), blind ER, interviews | Test-set size and #raters N/R | Zero-shot prompting; agent without RAG | Feasibility, novelty 0–5 | Mean±SD only | V-abs (+slides) |
| 6 | BARcode (Emuna et al.) | 2024 | AAAI | BM (retrieval), crowd labels, RD, expert CS | 24 queries + 18 paraphrases; 1,673 sentences; 29 AMT workers; 3 experts | Elasticsearch; Cheong & Shu rule-based | P@7/15, NDCG@k, RBO, precision of filter | Mann–Whitney + Bonferroni; Fleiss κ; Spearman | V-full |
| 7 | BioinspiredLLM (Luu & Buehler) | 2024 | Adv. Sci. | BM (MCQ exam), CS | 100 author-written MCQs | Base Llama-2-13B-chat, Orca-2-13B, Llama-BioLLM | Exam accuracy | None | V-full |
| 8 | Cephalo (Buehler) | 2024 | Adv. Funct. Mater. | CS, AM (surrogate regression) | Test set of MD samples (size not read) | None for design | R², accuracy/P/R/F1 | None | V-full |
| 9 | SciAgents (Ghafarollahi & Buehler) | 2024 | Adv. Mater. | CS, LJ (self-scoring) | 5 example ideas in a table | None | Novelty, feasibility 1–10 (LLM + Semantic Scholar) | None | V-full |
| 10 | Bioinspired123D (Luu & Buehler) | 2026 | AI for Science | BM, AB, model comparison, VLM-judge comparison, PV (3D print demo) | 320 prompts | Base 3B ± RAG; GPT-4o-mini, GPT-5-mini + RAG | Blender execution validity; manual 0–1 correctness | None seen | V-full |
| 11 | Luu et al., plant structure–function → materials | 2025 | arXiv | AB, blind ER, LJ, RD (held-out paper), PV (wet lab) | >1,000 ideas; #experts N/S | Base Llama-3.1-8B; protocol on/off | Novelty, specificity, tractability; measured shear strength | None | V-full |
| 12 | Chen & Wang, stage-specific RAG | 2025 | Biomimetics | Quasi-experiment, ER, AM | 30 student raters + 4 designers; 1 task, 6 stages | LLM-only; RAG-Small vs RAG-Large | 7-pt text quality; 6-item concept quality; s/word; IDF of organisms | One-way ANOVA + Tukey; ICC; Cronbach α | V-full |
| 13 | Cui, Zheng, Ren, Yan, cross-domain KG-RAG | 2026 | AEI | CS | 1 case (wastewater) | "Conventional engineering design" | Creativity, functional feasibility (N/R) | N/R | V-abs |
| 14 | Alevizos et al., multi-agent biomimetic furniture | 2026 | EAAI | "Novel biomimetic metrics" | N/R | N/R | Entity recognition, functional fidelity, lifecycle completeness | N/R | V-abs |
| 15 | Song, Chen & Zhang, closed-loop architecture | 2026 | Biomimetics | CS, AB (4 conditions), blind ER, MCDM ranking | 282 survey; 5 AHP experts; 20 evaluators; 3 organisms | Two famous landmarks; ablated pipeline | 7-pt anchored criteria; TOPSIS Ci | ICC per criterion | V-full |
| 16 | AskNatureNet (Chen L. et al.) | 2024 | AEI | Ideation CS | N/R | "Traditional methods" | N/R | N/R | V-abs |
| 17 | KG-based BID (Chen L. et al.) | 2024 | JED | 2 CS, retrieval comparison | 2 cases | "Other benchmarks" | N/R | N/R | V-abs |
| 18 | Chen C. et al., scientific-law BID framework | 2026 | JED | 2 design CS | 2 cases | None stated | Feasibility demo | None | V-abs |
| 19 | Majumder, Bhattacharya, Chakrabarti, SAPPhIRE RAG | 2025 | ICoRD (arXiv) | LJ (TruLens), repeats | 3 artefacts × 10 runs | None | Answer relevance, groundedness, context relevance | Means over runs | V-full |
| 20 | Zhang, Baeckens, Van Damme, Wanieck, GPT-4o mining | 2025 | Sci. Rep. | Manual validation sample | 100 + 100 sampled entries; 74,359 papers | None | Extraction / taxonomy accuracy (≥95% gate) | None | V-full |
| 21 | Bioalignment (Northen & Wang) | 2026 | arXiv | BM, fine-tune A/B, capability regression | 50 prompts; 10 models | Base models; general benchmarks | Kelly-derived Δp_up | Holm–Bonferroni, bootstrap (1,000) | V-full |
| 22 | Mas'udah & Livotov, GenAI + nature-inspired SDA | 2024 | Proc. Design Soc. | N/R | N/R | N/R | N/R | N/R | V-abs |
| 23 | Fluid Transformers (Ding et al.) | 2023 | C&C | Single-rater screening, crowd US (no control), coding | 480 analogies; 110 Prolific participants; 6 problems | Prompt variants only | Helpfulness 1–5; reformulation codes; harm rate | Wilcoxon; Cohen κ (coding) | V-full |
| 24 | Larraz & Corma, analogical guidance | 2026 | Nat. Commun. | RD (historical counterfactual), AB / steering | 250 trials; 1 invention | Unguided baseline; steering ablations | Success rate; concept usage; anachronism count | N/R in abstract | V-abs |
| 25 | Shen, Druckmann & Zou, analogical reasoning (AR) | 2026 | arXiv (NeurIPS'26 poster) | BM, AM, LJ validated vs humans, PV (downstream implementation) | 50 problems; 4 annotators; 3 LLMs | Cross-domain and no-domain prompting | Vendi score, LLM novelty, analogy quality | Cohen κ, agreement rates, Spearman | V-full |
| 26 | iDesignGPT (Liu et al.) | 2026 | Nat. Commun. | BM, AM, Delphi ER, 2 US | 6 challenges; 6 experts; n=11 and n=37 users | GPT-4o zero-shot, GPT-4o CoT, DeepSeek-r1, human-only | Coverage, diversity, novelty, originality, modularity; CSI; NASA-TLX | p and Cohen's d | V-full |
| 27 | Bio-robot multi-agent (Chen Y. et al.) | 2026 | arXiv | BM, LJ (cross-family), blind human eval, paired AB | 100 + 50 + 50 queries; 7 systems | RAG-only, single agent, GPT-5.5 ± RAG | 0–10 on 5 criteria; false-gap count | Descriptive only; Spearman ρ (k=5) | V-full |

N/R = not reported in what was read. N/S = not stated in the sections read.

---

## 3. Per-paper blocks

### A. Core LLM/VLM BID systems

#### 1. BioSpark: Beyond Analogical Inspiration to LLM-augmented Transfer **[V-full]**
- **Citation:** Kang, Lin, Chen, Hong, Martelaro, Kittur. CHI 2025. [doi:10.1145/3706598.3714053](https://doi.org/10.1145/3706598.3714053); [arXiv 2503.09838](https://arxiv.org/abs/2503.09838). Earlier workshop version: [arXiv 2312.11388](https://arxiv.org/abs/2312.11388).
- **System and task:** GPT-4 expands AskNature seed mechanisms along an LLM-built tree of life. An interface adds "Spark" transfer cards, trade-off cards and Q&A for designers. — [arXiv](https://arxiv.org/abs/2503.09838)
- **Evaluation design:**
  - (i) Formative: a day-long workshop with 6 professional designers, then a design-probe pilot.
  - (ii) Technical evaluations:
    - taxonomy accuracy against 90 gold Wikipedia "biota" taxonomies;
    - an embedding-diversity test of precedent-based diversification.
  - (iii) Within-subjects user study with think-aloud, surveys and interviews.
  - Ablations of features were explicitly left to future work.
  - Sources: [arXiv §3–§5](https://arxiv.org/abs/2503.09838)
- **Participants and raters:**
  - Participants: 12, recruited via Upwork and an arts college. They were mostly UX designers and psychology PhDs, not engineers.
  - Procedure: two 20-minute tasks, counterbalanced with Latin squares, run remotely.
  - Judges: the **first author** and a senior PhD student with wheelchair-mobility expertise. They calibrated the rubric on 5 ideas per problem, then rated independently, blind to condition.
  - A co-author product-design expert re-rated feasibility on 10 examples (Pearson r=0.85, p=.002).
  - Source: [arXiv §5.1, §6.1](https://arxiv.org/abs/2503.09838)
- **Problems:** 2 (wheelchair stair-climbing; sedan bike rack), each with two explicit constraints. — [arXiv §5.1](https://arxiv.org/abs/2503.09838)
- **Baseline:** 5 AskNature functional-category URLs + ChatGPT + a spreadsheet. — [arXiv §5.1.2](https://arxiv.org/abs/2503.09838)
- **Metrics:**
  - Rubric dimensions:
    - novelty: how unique vs common the idea is in the world;
    - value: how well it addresses the main challenge and constraints;
    - feasibility: how easily it could be built with current resources;
    - the three are combined by geometric mean.
  - Count measures: number of ideas; number of unique inspiring species (extracted by GPT-4).
  - Perception: TAM and serendipity Likert items; per-feature usefulness.
  - Spark diversity: mean pairwise cosine distance of text-embedding-3-large embeddings, re-checked with SBERT.
  - Sources: [arXiv §6, App. B.4.2](https://arxiv.org/abs/2503.09838)
- **Statistics:**
  - ICC(2,k): novelty 0.94, feasibility 0.74, value 0.90.
  - Linear mixed model with participant as random effect. Heteroscedasticity was detected (Breusch–Pagan and White tests), so a robust covariance estimator was used.
  - Paired t-tests and Wilcoxon tests.
  - The diversity test is an independent-samples t-test over 3,800 pairs (20 sparks × 10 seeds × 2 problems).
  - Source: [arXiv §6.1–6.2](https://arxiv.org/abs/2503.09838)
- **Headline results:**
  - Overall quality: 4.48 baseline vs 6.52 BioSpark (condition coefficient 2.04, t=16.22, p<.0001, R²=.58).
  - Novelty 7.1 vs 3.9; value 7.0 vs 3.8; **feasibility 5.7 vs 6.8 (lower with BioSpark)**.
  - Ideas: 10.3 (SD 8.46) vs 5.5 (SD 2.91), p=.04.
  - Species: 8.2 vs 4.6, p=.007.
  - "Improve my task performance": 6.5 vs 5.3 (Wilcoxon p=.02).
  - Spark diversity: 0.24 vs 0.17, p≪.0001.
  - Taxonomy accuracy: 94.4–100% per rank.
  - Sources: [arXiv §4.6, §6, Table 1](https://arxiv.org/abs/2503.09838)
- **Limitations the authors acknowledge:**
  - heterogeneous, non-professional participant pool;
  - the operationalisation of the metrics;
  - LLM-based species extraction may bias the diversity measures;
  - artificial time limits;
  - covers ideation only, not prototyping;
  - fixation needs more study.
  - Source: [arXiv §7 Limitations](https://arxiv.org/abs/2503.09838)
- **Limitations I notice:**
  - One of two judges is the first author.
  - Ideas are analysed at idea level: the LMM handles participant clustering but not problem effects.
  - The baseline is deliberately thin (5 URLs).
  - No check that the generated mechanisms are biologically true. Only taxonomy accuracy was tested.
  - The feasibility drop gets no inferential test of its own.
  - The paired t-tests report fractional (Welch-type) degrees of freedom.
- **Write-up:**
  - Structure: formative study → design goals → system → technical validation in an appendix → user study (method, participants, baseline) → results by research question (quality and quantity, diversity, feature use) → discussion (fixation vs contextualisation) → limitations.
  - Figures and tables: means±SD, a regression table, idea-count plots, and top-1/bottom-1 ideas per condition with an analogical-transfer flag (Table 2).
  - Claims are framed as "combined value of design decisions", not per-component causality.

#### 2. Biologically Inspired Design Concept Generation Using Generative Pre-Trained Transformers **[V-full]**
- **Citation:** Zhu, Zhang, Luo. *J. Mech. Des.* 145(4), 2023. [doi:10.1115/1.4056598](https://doi.org/10.1115/1.4056598); [arXiv 2212.13196](https://arxiv.org/abs/2212.13196). Earlier version: [arXiv 2204.09714](https://arxiv.org/abs/2204.09714).
- **System and task:** Fine-tuned GPT-3 generators (3 problem framings) and 3 fine-tuned relevance "evaluators", trained on 221 AskNature BID samples. Applied to a lightweight flying car. — [arXiv §3.2](https://arxiv.org/abs/2212.13196)
- **Evaluation design:**
  - (i) Automatic diversity: Word Mover's Distance (WMD, Gensim Word2Vec) between each generated concept and its seed AskNature innovation. Higher WMD is read as more diverse. The reference is the WMD between each seed and the other 35 AskNature robotics innovations.
  - (ii) Evaluator validation accuracy on a 4:1 split of 442 samples (221 positives; 221 random negatives).
  - (iii) Case study: percentage of 50 concepts per generator that pass the evaluators.
  - (iv) Team rating by practitioners.
  - Source: [arXiv §4–5](https://arxiv.org/abs/2212.13196)
- **Participants and raters:** the project team of 10 engineers; 9 usable responses. No blinding is described. Two existing AskNature innovations were included as a comparison group. — [arXiv §5.3](https://arxiv.org/abs/2212.13196)
- **Data:** 3 robotics seeds × 3 generator types × 50 = 450 concepts for WMD. — [arXiv §4.1](https://arxiv.org/abs/2212.13196)
- **Metrics:**
  - 1–5 anchored rubrics for feasibility ("workability") and for novelty relative to the target domain.
  - **Raters were told to ignore the numbers in the generated text** because of known arithmetic errors.
  - Source: [arXiv Table 7, §5.3](https://arxiv.org/abs/2212.13196)
- **Results:**
  - Evaluator accuracy: 75.3% (benefits), 79.8% (challenge), 94.4% (biomimicry relevance).
  - Overall pass rate: 80% / 50% / 62% by generator type.
  - Over 50% of retrieved analogies are birds.
  - Team ratings are shown only as distribution figures (no numbers in the text).
  - Source: [arXiv §4.2, §5.2, Table 5](https://arxiv.org/abs/2212.13196)
- **Limitations the authors acknowledge:**
  - common-sense rather than technical knowledge;
  - "infeasible numbers from the engineering perspective";
  - retrieval bias toward historically common AskNature sources;
  - 10 engineers on one project are "insufficient to provide statistical significance".
  - Source: [arXiv §6.2](https://arxiv.org/abs/2212.13196)
- **Limitations I notice:**
  - WMD against one seed text rewards being different, not being good.
  - The evaluator negatives are random, so it is an easy task.
  - No plain GPT-3 or human baseline.
  - Telling raters to ignore numbers removes exactly the dimension a physics check would test.
- **Write-up:** method → "assessing generators and evaluators" (automatic) → case study → team evaluation, using distribution plots and rubric tables.

#### 3. AskNatureGPT: an LLM-driven concept generation method based on bio-inspired design knowledge **[V-abs]**
- **Citation:** Chen L., Cai, Cheang, Long, Sun, Childs, Zuo. *J. Eng. Design* 2025. [doi:10.1080/09544828.2025.2481536](https://doi.org/10.1080/09544828.2025.2481536). Conference precursor: DRS 2024, [DRS paper 281](https://dl.designresearchsociety.org/drs-conference-papers/drs2024/researchpapers/281).
- **System and task:** solution-driven BID. One fine-tuned LLM concept generator plus two fine-tuned evaluators search for problems that suit a given biological system and write concepts. — [OpenAlex abstract via DOI](https://doi.org/10.1080/09544828.2025.2481536)
- **Evaluation design:** ablation study, "machine-based quantitative assessments", subjective human evaluations and a case study. The DRS version lists the same three, without the case study. — [JED abstract](https://doi.org/10.1080/09544828.2025.2481536); [DRS abstract](https://dl.designresearchsociety.org/drs-conference-papers/drs2024/researchpapers/281)
- **Participants, metrics, stats, numbers:** not available.
  - The earlier note's "10 industrial-design graduate students, 3-task case study" came from a search summary and remains **unverified**.
  - Full text is behind the T&F paywall; the DRS PDF is behind a Cloudflare challenge.
- **Limitations I notice:** "evaluators" fine-tuned from the same LLM as the generator raise a judge = generator risk. Whether human ratings were blinded is unknown.
- **Write-up:** abstract claims concepts of "high quality" without numbers.

#### 4. AI-Assisted Bio-Inspired Design: Evaluating the Effectiveness of Directed Intuition in LLM Outputs **[V-abs]**
- **Citation:** Xiao, Hassan, Layton, Linsey, McAdams. *J. Mech. Des.* 2026. [doi:10.1115/1.4072315](https://doi.org/10.1115/1.4072315). The ASME page returned 403.
- **System and task:** no system. The paper tests whether the simplest BID prompt, the directed-intuition instruction to consider how nature would solve the problem, improves LLM solutions, and compares them with human solutions. — [abstract](https://doi.org/10.1115/1.4072315)
- **Evaluation design:** a 2 × 2 × 2 factorial:
  - participant type: human vs LLM;
  - instruction: directed intuition vs none;
  - problem type.
  — [abstract](https://doi.org/10.1115/1.4072315)
- **Metrics:** novelty, variety, quality. This vocabulary suggests Shah et al.-style ideation metrics, but that is not confirmed from the full text. — [abstract](https://doi.org/10.1115/1.4072315)
- **Results (abstract):**
  - The nature instruction raises the novelty and variety of LLM output.
  - The LLM still produces fewer novel ideas than humans.
  - No significant human–LLM difference in variety or quality.
  — [abstract](https://doi.org/10.1115/1.4072315)
- **Unknown:** n, which LLM, number of runs, raters, IRR, tests.
- **Why it matters:** it is the only paper found that puts **humans and an LLM under the same instruction manipulation**. It is the cleanest "plain prompt" baseline design in the field. Its finding that a one-line instruction moves novelty and variety means any FLBDS pipeline must beat the "consider nature" prompt, not a bare prompt.

#### 5. BIDARA: Retrieval-Augmented Generation and LLM Agents for Biomimicry Design Solutions **[V-abs + slides]**
- **Citation:** Toukmaji & Tee (NASA Glenn interns). AAAI Spring Symposium 2024. [doi:10.1609/aaaiss.v3i1.31210](https://doi.org/10.1609/aaaiss.v3i1.31210). Slides: [NTRS 20240003594](https://ntrs.nasa.gov/citations/20240003594). The paper page is behind an anti-bot wall, so only the full slide deck was read.
- **System and task:** an LLM following the Biomimicry Design Toolbox steps, run as prompting or as a ReAct agent, with or without Semantic Scholar RAG (top-2 title and abstract). — [NTRS slides](https://ntrs.nasa.gov/citations/20240003594)
- **Evaluation design:**
  - 4-setting comparison: zero-shot; few-shot + RAG; agent; agent + RAG.
  - "Human annotators (expert biomimicry practitioners)" labelled a test set; described as blind in the conclusion slide.
  - Follow-up expert interviews.
  — [NTRS slides](https://ntrs.nasa.gov/citations/20240003594)
- **Metrics:** feasibility and novelty, each 0–5. — [slides](https://ntrs.nasa.gov/citations/20240003594)
- **Results:**

  | Setting | Feasibility | Novelty |
  |---|---|---|
  | Zero-shot | 3.45±1.77 | 1.90±1.55 |
  | Few-shot + RAG | 3.70±1.58 | 1.75±1.41 |
  | Agent | 2.45±2.06 | 1.85±1.53 |
  | Agent + RAG | 3.50±1.50 | 2.00±1.34 |

  — [slides](https://ntrs.nasa.gov/citations/20240003594)
- **Limitations I notice:**
  - Test-set size, rater count and IRR are not given, and there are no tests.
  - The prompting comparison confounds few-shot with RAG.
  - The 0.25 feasibility difference is about 0.15 SD, so the abstract's claim that RAG "increases the feasibility" is weakly supported.
- **Write-up:** settings × metrics table of mean±SD, plus qualitative interview takeaways.

#### 6. Imitation of Life: A Search Engine for Biologically Inspired Design (BARcode) **[V-full]**
- **Citation:** Emuna, Borenstein, Qian, Kang, Chan, Kittur, Shahaf. AAAI 2024, pp. 503–511. [doi:10.1609/aaai.v38i1.27805](https://doi.org/10.1609/aaai.v38i1.27805); [arXiv 2312.12681](https://arxiv.org/abs/2312.12681).
- **System and task:** mines Wikipedia sentences describing an organism's challenge and strategy using NLI and data programming (Snorkel), and retrieves them for verb–object queries. — [arXiv §3](https://arxiv.org/abs/2312.12681)
- **Evaluation design:**
  - (a) A "reality check" on 5 famous AskNature innovations.
  - (b) Retrieval experiment with crowd relevance labels.
  - (c) Robustness to paraphrase.
  - (d) Filter-module precision against a prior rule-based method.
  - (e) Live ideation case studies with 3 bio-engineering experts.
  - The authors rejected ChatGPT as a system because it hallucinated unverifiable facts and repeated organisms.
  - Source: [arXiv §4–5](https://arxiv.org/abs/2312.12681)
- **Raters:**
  - 29 qualified AMT workers ($0.11 per task), 3 per sentence, majority vote. Fleiss κ 0.42 (challenge) and 0.55 (strategy).
  - 4 research-team members blind to condition for the filter test (average pairwise Spearman ρ=.60).
  - 3 experts rated results 0–2.
  - Source: [arXiv §4.1, §4.3, §5](https://arxiv.org/abs/2312.12681)
- **Data:**
  - 24 queries derived from AskNature strategy titles, plus 18 paraphrased queries.
  - Top-15 results per system and setting, 1,673 unique sentences.
  - 160 sentences for the filter test.
  — [arXiv §4](https://arxiv.org/abs/2312.12681)
- **Baselines:** Elasticsearch (BM25 default); Cheong & Shu rule-based. — [arXiv §4.1, §4.3](https://arxiv.org/abs/2312.12681)
- **Metrics:** P@7, P@15, NDCG@k (binary), rank-biased overlap (RBO) and shared items for robustness, precision at top/bottom 10. — [arXiv](https://arxiv.org/abs/2312.12681)
- **Statistics:** Mann–Whitney U with Bonferroni correction. All BARcode vs baseline tests were significant (e.g. p=2e-10 for strategy at k=15). — [arXiv §4.1](https://arxiv.org/abs/2312.12681)
- **Results:**
  - Strategy precision: 72% (P@7) and 69% (P@15), vs 36% and 29% for Elasticsearch.
  - Filter precision vs Cheong & Shu: strict 0.56 vs 0.22; liberal 0.80 vs 0.25.
  - RBO: 0.13 on the full data, 0.31 filtered.
  - Famous cases: beetle, gecko, shark skin and termite mound found at ranks 8–14; the kingfisher train nose was not found.
  - Experts: 21% of relevant results were already known to them; 33% were rated highly interesting.
  - Source: [arXiv §4–5, Tables 3–5](https://arxiv.org/abs/2312.12681)
- **Limitations:**
  - Authors: famous examples are easier because Wikipedia covers them, so they treat that test only as a reality check. — [arXiv §4.1](https://arxiv.org/abs/2312.12681)
  - Mine: relevance ≠ usefulness for design; the queries come from AskNature itself; the crowd workers are non-experts with moderate κ.
- **Write-up:** research questions RQ1–RQ3 → per-RQ experiment → IR metrics table and P@k plots → expert case study table. A standard IR evaluation template.

#### 7. BioinspiredLLM **[V-full]**
- **Citation:** Luu & Buehler. *Adv. Sci.* 11(10):2306724, 2024. [doi:10.1002/advs.202306724](https://doi.org/10.1002/advs.202306724); [arXiv 2309.08788](https://arxiv.org/abs/2309.08788).
- **System and task:** Orca-2-13B fine-tuned on Q&A distilled from about 1,034 papers on structural biological materials, optionally with RAG. — [arXiv Methods](https://arxiv.org/abs/2309.08788)
- **Evaluation design:**
  - Knowledge-recall exam: 100 author-written multiple-choice questions (40 general, 40 specific, 10 non-biological, 10 numerical), built from claims in the literature.
  - Temperature 0.1, no system prompt.
  - Qualitative demos: hypothesis generation, a table of materials, prompt-writing for Stable Diffusion.
  - Source: [arXiv §2.2, Methods](https://arxiv.org/abs/2309.08788)
- **Baselines:** Llama-2-13B-chat, Orca-2-13B, Llama-BioLLM. — [arXiv §2.2](https://arxiv.org/abs/2309.08788)
- **Results:** BioinspiredLLM is best in all categories. 82% rises to about 90% with "Think step by step". RAG gives the top score and helps on numerical questions. — [arXiv §2.2](https://arxiv.org/abs/2309.08788)
- **Limitations I notice:**
  - The exam was built by the authors from literature that overlaps the training corpus domain (likely contamination).
  - Single run, no CIs.
  - No evaluation of design output.
  - The authors say the exam exists because of the "absence of established benchmarks". — [arXiv Methods](https://arxiv.org/abs/2309.08788)

#### 8. Cephalo **[V-full; evaluation sections]**
- **Citation:** Buehler. *Adv. Funct. Mater.* 2024. [doi:10.1002/adfm.202409531](https://doi.org/10.1002/adfm.202409531); [arXiv 2405.19076](https://arxiv.org/abs/2405.19076).
- **System and task:** VLMs fine-tuned on image–text pairs from papers and Wikipedia, for bio-inspired materials analysis and design. — [arXiv](https://arxiv.org/abs/2405.19076)
- **Evaluation design:**
  - Case-study conversations (fracture analysis, protein images, bio-inspired design from image cues).
  - One quantitative task: fine-tuned to output von Mises stress and atomic-energy statistics for cracked graphene. Ground truth comes from MD simulations.
  - Source: [arXiv §§ on stress prediction](https://arxiv.org/abs/2405.19076)
- **Results:** R² of 0.97/0.96/0.95 for the energy statistics and 0.98/0.95/0.92 for stress. Crack-initiation classification: accuracy, precision, recall and F1 all 0.98. — [arXiv Fig. 12–13](https://arxiv.org/abs/2405.19076)
- **Limitations I notice:** design outputs are judged only by narrative. The quantitative task is in-distribution surrogate regression, not design validity. No general-VLM baseline on the same task was seen.

#### 9. SciAgents **[V-full; evaluation scan]**
- **Citation:** Ghafarollahi & Buehler. *Adv. Mater.* 2024. [doi:10.1002/adma.202413523](https://doi.org/10.1002/adma.202413523); [arXiv 2409.05556](https://arxiv.org/abs/2409.05556).
- **System and task:** a multi-agent GPT-4 system. Random paths through an ontological knowledge graph of bio-inspired materials are turned into research hypotheses. — [arXiv §2](https://arxiv.org/abs/2409.05556)
- **Evaluation design:** case studies. A critic agent plus a tool assigns novelty and feasibility scores out of 10, with novelty checked through the Semantic Scholar API (e.g. novelty 9/10, feasibility 8/10). — [arXiv Table 4 and SI](https://arxiv.org/abs/2409.05556)
- **Limitations I notice:**
  - The judge is the same model family as the generator, and its scores are uncalibrated.
  - No human expert rating, no baseline, no experiments.
  - The authors themselves note the hypotheses would need experimental validation. — [arXiv §4](https://arxiv.org/abs/2409.05556)

#### 10. Bioinspired123D **[V-full]**
- **Citation:** Luu & Buehler. *AI for Science* 2(2):025004, 2026. [doi:10.1088/3050-287x/ae61d1](https://doi.org/10.1088/3050-287x/ae61d1); [arXiv 2603.29592](https://arxiv.org/abs/2603.29592).
- **System and task:**
  - A 3B model fine-tuned (LoRA) on more than 4,000 Blender-script examples of helical, cellular and tubular motifs.
  - It sits inside a graph agent with Repair and Refinement agents and a VLM Evaluation Agent.
  - Source: [arXiv §2](https://arxiv.org/abs/2603.29592)
- **Evaluation design:**
  - Benchmark of 320 prompts ("Write a Blender script to make a …") at easy, medium and hard difficulty.
  - Two stages: (1) headless Blender execution validity; (2) **rendered outputs manually inspected and graded 0–1**, comparatively and without fixed ground truth.
  - Unified ablation over RAG k, dataset composition and temperature.
  - Comparisons with GPT-4o-mini and GPT-5-mini (+RAG).
  - Comparison of VLM evaluators (GPT-4o-mini vs Qwen3-VL-2B) in "any-step" vs "final-render" modes.
  - 3D printing of selected outputs.
  - Source: [arXiv §2.3–2.5, §4.6](https://arxiv.org/abs/2603.29592)
- **Results:**
  - Base 0; base+RAG 18%; fine-tuned 54%; fine-tuned+RAG 60%.
  - Ablation: k=1 0.566, k=2 0.600, k=3 0.547; no-reasoning 0.528; no-BlendNet 0.520; t=0.5 without RAG 0.505.
  - The agentic system gains most on hard prompts.
  - Sources: [arXiv §2.3, Table 4](https://arxiv.org/abs/2603.29592)
- **Limitations:**
  - Mine: the grader (presumably the authors; who it was is not stated in the parts read) knows the conditions; single temperature-0.1 runs; no variance reported. The abstract's "near fourfold" vs the text's "more than three fold" depends on which baseline is used.
  - Authors: a known failure mode of the VLM evaluator is rejecting valid designs and triggering harmful refinement. — [arXiv §2.5](https://arxiv.org/abs/2603.29592)
- **Write-up:** dataset → fine-tuning → benchmark bar charts by difficulty → ablation table → agent architecture → evaluator comparison table → fabrication photos. This is the closest template to an automated BID benchmark.

#### 11. Generative AI Extracts Structure–Function Relationships from Plants for New Materials **[V-full; main text]**
- **Citation:** Luu, Deng, Ibrahim, Cho, Dao, Suresh, Buehler. [arXiv 2508.06591](https://arxiv.org/abs/2508.06591), 2025.
- **System and task:** BioinspiredLLM + RAG + agents + "Idea Mining" (divergent generation, then convergent ranking by Llama-3.1-8B) + "Procedure Design", for humidity-responsive plant systems. — [arXiv §2](https://arxiv.org/abs/2508.06591)
- **Evaluation design:**
  - With vs without Idea Mining (distribution of application categories).
  - BioinspiredLLM vs base Llama-3.1-8B on more than 1,000 ideas, judged by human experts and by a third-party LLM with a rubric plus Semantic Scholar novelty.
  - Blind human review of procedures.
  - A **held-out-paper test**: the RAG store contains a 2020 pollen-paper study but omits its 2021 follow-up, and the model is asked to predict the follow-up's finding.
  - **Wet-lab validation**: fabrication of a pollen-based adhesive with measured shear strength.
  - Source: [arXiv §2.1–2.3](https://arxiv.org/abs/2508.06591)
- **Gaps:** the number of human experts and IRR are not stated in the sections read. LLM-judge scores are reported as box plots without tests. — [arXiv §2.1](https://arxiv.org/abs/2508.06591)
- **Why it matters:** together with Bioinspired123D, it is one of only two BID papers here with physical realisation. It is the only one with a measured property of a fabricated material.

#### 12. An Innovative RAG Framework for Stage-Specific Knowledge Translation in Biomimicry Design **[V-full]**
- **Citation:** Chen H.-K. & Wang H.-H. *Biomimetics* 10(9):626, 2025. [doi:10.3390/biomimetics10090626](https://doi.org/10.3390/biomimetics10090626); [PMC12467817](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/).
- **System and task:** local Llama 3.1-8B with FAISS and all-MiniLM-L12-v2 retrieval over 2,106 AskNature documents (326 Innovations + 1,780 Strategies, scraped Feb 2024). Prompts follow the six Biomimicry Design Spiral stages for an automotive design. — [PMC §3.2–3.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/)
- **Evaluation design:**
  - Quasi-experiment with three conditions: LLM-only; RAG-Small (326 docs); RAG-Large (2,106 docs).
  - Participants "acted solely as judges".
  - Automatic: seconds per word, top-20 keyword heatmaps, IDF of the organisms mentioned.
  - The best text was then turned into Vizcom concept images, which were rated.
  - Source: [PMC §3.3–3.4](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/)
- **Raters:**
  - 30 postgraduate design students without biomimicry background. They rated the texts as one holistic 7-point rating.
  - 4 design professionals rated the concept images on 6 items.
  - The method section also describes two expert text raters on a five-point scale, which is **internally inconsistent** with the 30-rater ICC analysis.
  - Source: [PMC §3.1, §3.3–3.4, §4.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/)
- **Statistics:**
  - ICC(2,1)=0.213 and ICC(2,k)=0.890 for texts.
  - One-way ANOVA per stage, e.g. Stage 3 F(2,87)=17.901, p<.001, with Tukey HSD.
  - Images: ICC(2,k)=0.759; Cronbach α=0.67.
  - Source: [PMC §4.2–4.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/)
- **Results:**
  - RAG-Large is best in later stages (Discover M=5.957; Abstract M=5.778).
  - **RAG-Small often scored below LLM-only** (e.g. Define 4.244 vs 5.266).
  - Seconds per word: 0.132 / 0.121 / 0.128.
  - Source: [PMC §4.1–4.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/)
- **Limitations the authors acknowledge:** small sample and a single automotive task; exploratory. — [PMC §5.5](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/)
- **Limitations I notice:**
  - F(2,87) implies 30 raters × 3 versions. This suggests **one generated text per condition per stage**, so the ANOVA treats raters as replicates of a single sample (pseudo-replication; no generation variance).
  - Only the best version was turned into images, so there is no image comparison across conditions.
  - The boxfish/Mercedes outcome is a famous case, so it may be recall rather than retrieval.
- **Write-up:** participants and apparatus tables, then descriptives per stage, ANOVA and Tukey tables, and an ICC table. A classic HCI/ergonomics format.

#### 13. An LLM-based cross-domain knowledge RAG method for bio-inspired solution design **[V-abs]**
- **Citation:** Cui, Zheng, Ren, Yan. *Adv. Eng. Informatics* 69:104017, 2026. [doi:10.1016/j.aei.2025.104017](https://doi.org/10.1016/j.aei.2025.104017); abstract at [BIT Pure](https://pure.bit.edu.cn/en/publications/an-llm-based-cross-domain-knowledge-retrieval-augmented-generatio/).
- **System:** a unified engineering–biology knowledge graph with sampling-based cross-domain retrieval, plus three LLM phases: decomposition, RAG scheme generation, and human-feedback refinement. — [BIT Pure](https://pure.bit.edu.cn/en/publications/an-llm-based-cross-domain-knowledge-retrieval-augmented-generatio/)
- **Evaluation:** one wastewater-treatment case. The abstract reports better "creativity metrics and functional feasibility" than "conventional engineering design". No numbers, metric definitions or rater details were available. — [BIT Pure](https://pure.bit.edu.cn/en/publications/an-llm-based-cross-domain-knowledge-retrieval-augmented-generatio/)
- **Limitations I notice:** n=1 case, a human-in-the-loop confound, and an undefined comparator.

#### 14. A large language model-based multi-agent framework for sustainable industrial design **[V-abs]**
- **Citation:** Alevizos, Gerolimos, Georgantzelis, Papakostas. *Eng. Appl. AI* 2026. [doi:10.1016/j.engappai.2026.114818](https://doi.org/10.1016/j.engappai.2026.114818).
- **System:** multi-agent framework with a model fine-tuned on biomimetic data, for furniture. — [abstract](https://doi.org/10.1016/j.engappai.2026.114818)
- **Evaluation:** "novel biomimetic metrics". Entity recognition scored high; the authors report deficits in functional fidelity and lifecycle completeness. No numbers available. — [abstract](https://doi.org/10.1016/j.engappai.2026.114818)
- **Note:** it is one of the few abstracts that **reports a negative fidelity result**. "Functional fidelity" is the dimension FLBDS's mechanism-to-design check targets.

#### 15. Closed-Loop Human–AI Decision Support for Bio-Inspired Architectural Concept Generation **[V-full]**
- **Citation:** Song Q., Chen S., Zhang H. *Biomimetics* 11(9):619, 2026. [doi:10.3390/biomimetics11090619](https://doi.org/10.3390/biomimetics11090619); [PMC13604670](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/).
- **System:** a pipeline: Kansei/KANO survey (282 responses) → AHP weights (5 experts) → weighted prompts for a diffusion model → TOPSIS ranking. Organisms: eagle, manta ray, cheetah. — [PMC abstract, §3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/)
- **Evaluation design:**
  - The research team picked 1 of 15 images per prototype using a checklist.
  - 20 evaluators (15 architects, 5 professors; at least 5 years' experience; unaffiliated) rated 3 proposals in random order, blind to which was AI-generated, on 7-point anchored scales for the 5 AHP criteria.
  - The comparators are two **famous landmarks** (Heydar Aliyev Centre; Beijing "Bird's Nest").
  - A 4-condition ablation on the eagle case.
  - Source: [PMC §3.3.3, §3.4.1, §4.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/)
- **Statistics:** ICC per criterion 0.74–0.86. TOPSIS Ci: 0.964 (AI) vs 0.885 vs 0. — [PMC §3.4.1, §4.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/)
- **Limitations:**
  - Authors: landmarks are not alternative AI workflows, so the gain cannot be attributed to the framework; no structural or environmental analysis was performed; proof-of-concept. — [PMC §4.3](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/)
  - Mine: architects will recognise the Bird's Nest, so blinding is nominal; image cherry-picking by the authors; the same AHP weights both drive generation and score it (circular); ablation numbers were not extractable from the XML.

#### 16. AskNatureNet **[V-abs]**
- **Citation:** Chen L., Cai, Jiang, Luo, Sun, Childs, Zuo. *Adv. Eng. Informatics* 2024. [doi:10.1016/j.aei.2024.102593](https://doi.org/10.1016/j.aei.2024.102593).
- **System:** an LLM extracts triples from a BID knowledge base into a semantic network for problem- and solution-driven retrieval and mapping. — [abstract](https://doi.org/10.1016/j.aei.2024.102593)
- **Evaluation:** an "ideation case study" claiming efficient support for divergent thinking. No n or metrics in the abstract. — [abstract](https://doi.org/10.1016/j.aei.2024.102593)

#### 17. A knowledge graph-based BID approach for knowledge retrieval and reasoning **[V-abs]**
- **Citation:** Chen L., Cai, Jiang, Sun, Childs, Zuo. *J. Eng. Design* 2024. [doi:10.1080/09544828.2024.2311065](https://doi.org/10.1080/09544828.2024.2311065).
- **Evaluation:** two case studies. The first claims better retrieval than "other benchmarks"; the second shows link prediction producing ideas. — [abstract](https://doi.org/10.1080/09544828.2024.2311065)

#### 18. Human–AI collaborative generative BID framework using scientific laws implicit in biological information **[V-abs]**
- **Citation:** Chen C., Xu, Xie, Guo, Tao. *J. Eng. Design* 2026. [doi:10.1080/09544828.2026.2617801](https://doi.org/10.1080/09544828.2026.2617801).
- **System:** ontology-constrained extraction of physical quantities → inferred scientific laws → a law chain → law–engineering matrix → concept. This is conceptually the **nearest to FLBDS's "mechanism → physics"** step. — [abstract](https://doi.org/10.1080/09544828.2026.2617801)
- **Evaluation:** feasibility "demonstrated through two conceptual design cases" (jumping robot leg; pipeline-inspection robot). No quantitative evaluation is mentioned. — [abstract](https://doi.org/10.1080/09544828.2026.2617801)

#### 19. Development and Evaluation of a RAG Tool for Creating SAPPhIRE Models of Artificial Systems **[V-full]**
- **Citation:** Majumder, Bhattacharya, Chakrabarti. Accepted at ICoRD 2025. [arXiv 2406.19493](https://arxiv.org/abs/2406.19493).
- **System:** a GPT-4o hypothetical document (HyDE-style) → Wikipedia retrieval → GPT-3.5 correction into SAPPhIRE constructs. — [arXiv §3](https://arxiv.org/abs/2406.19493)
- **Evaluation design:**
  - 3 artefacts (orifice plate, thermoelectric cooler, solenoid valve), each run 10 times at temperature 0.
  - TruLens "RAG triad" (answer relevance, groundedness, context relevance) judged by GPT-3.5-turbo, used "as a proxy" for factual accuracy.
  - The authors state there is no ground-truth dataset.
  - Source: [arXiv §4](https://arxiv.org/abs/2406.19493)
- **Results:** groundedness is high except for Parts and oRgans. A qualitative error is shown: Bernoulli's principle was removed but its related input was kept. — [arXiv §5](https://arxiv.org/abs/2406.19493)
- **Limitations I notice:** the judge comes from the generator's model family; no human check; tiny case set. Its use of repeated runs to measure reliability is unusual in this field, and good.

#### 20. Overlooked sources of inspiration in biomimetic research **[V-full]**
- **Citation:** Zhang J., Baeckens, Van Damme, Wanieck. *Sci. Rep.* 15:25590, 2025. [doi:10.1038/s41598-025-11703-6](https://doi.org/10.1038/s41598-025-11703-6); [PMC12263887](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/).
- **Task:** GPT-4o-2024-08-06 extracts the biological models from 74,359 Web of Science biomimetics abstracts (31,776 models), then assigns taxonomy. — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/)
- **Evaluation:**
  - The first author manually checked 100 stratified-random entries for extraction and 100 for taxonomy, against a ≥95% accuracy gate.
  - Automated cross-rank consistency flags were checked against GBIF.
  - Source: [PMC Data validation](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/)
- **Findings:** fewer than 23% of models are resolved to species (1,604 species); reliance on a narrow set of animal taxa. — [PMC abstract](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/)
- **Limitations:** authors: abstracts only, and only partial validation. Mine: a single validator with no IRR.
- **Use for FLBDS:** a ready reference for an automatic **taxonomic-diversity** metric and for the known bias toward a few animal taxa.

#### 21. Bioalignment: Measuring and Improving LLM Disposition Toward Biological Systems **[V-full]**
- **Citation:** Northen & Wang. [arXiv 2603.09154](https://arxiv.org/abs/2603.09154), 2026.
- **Benchmark:** 50 prompts across 4 domains. Models estimate Kelly-criterion parameters for biological vs synthetic sources; the metric is Δp_up.
- **Models and treatment:** 10 models (5 frontier, 5 open-weight). QLoRA on about 22M tokens from 6,636 PMC articles.
- **Statistics:** Holm–Bonferroni-corrected p<0.001 and p<0.01; 1,000-iteration bootstrap; capability regression on MMLU, HellaSwag, ARC and WinoGrande.
- **Limitations the authors acknowledge:** Claude Opus 4.5 helped write the prompts and Claude ranks top, a self-preference risk; default sampling only.
- Source for all of the above: [arXiv](https://arxiv.org/abs/2603.09154)
- **Note:** most open models were found to favour synthetic solutions. This is a prior-bias confound for any LLM judge of "bio-inspiredness".

#### 22. Nature's lessons, AI's power: sustainable process design with generative AI **[V-abs]**
- **Citation:** Mas'udah & Livotov. *Proc. Design Society* 2024. [doi:10.1017/pds.2024.215](https://doi.org/10.1017/pds.2024.215).
- **Content:** generative AI "trained" to apply nature-inspired Solution-Driven Approach patterns to process engineering. The abstract gives no evaluation information, and the Cambridge PDF was blocked. — [abstract](https://doi.org/10.1017/pds.2024.215)
- A 2024 IFIP follow-up comparing prompting techniques exists, but no abstract was available. — [doi:10.1007/978-3-031-75919-2_4](https://doi.org/10.1007/978-3-031-75919-2_4)

### B. Cross-domain analogy and design-agent comparators

#### 23. Fluid Transformers and Creative Analogies **[V-full; Study 1 in detail]**
- **Citation:** Ding, Srinivasan, MacNeil, Chan. C&C 2023. [doi:10.1145/3591196.3593516](https://doi.org/10.1145/3591196.3593516); [arXiv 2302.12832](https://arxiv.org/abs/2302.12832).
- **Evaluation design:**
  - Prompt exploration: 480 GPT-3 analogies, each rated by **one** PhD researcher blind to condition. The best prompt gave 70% unique and potentially useful analogies.
  - Study 1: 123 Prolific participants recruited, 110 retained, giving 220 analogy–reformulation pairs over 6 problems.
  - Study 2: harmfulness screening.
  - Source: [arXiv §3–4](https://arxiv.org/abs/2302.12832)
- **Metrics and statistics:**
  - Median helpfulness 4/5.
  - 84% of responses added information to the problem formulation.
  - Coding reliability: Cohen κ = 1.0 (adding) and 0.847 (rejecting) on 50 pairs.
  - Order effect: Wilcoxon p=.002.
  - Upper bound of about 25% of outputs potentially harmful.
  - Source: [arXiv §4.2, abstract](https://arxiv.org/abs/2302.12832)
- **Limitations I notice:** no control condition (no analogy, human-written analogies, or near-domain analogies). Helpfulness is self-reported.

#### 24. Human analogical guidance amplifies LLM performance through cross-domain knowledge activation **[V-abs]**
- **Citation:** Larraz & Corma. *Nat. Commun.* 2026. [doi:10.1038/s41467-026-70873-7](https://doi.org/10.1038/s41467-026-70873-7).
- **Design:** a historical counterfactual. Qwen-2.5-7B is restricted through RAG to pre-1936 literature and must rediscover fluid catalytic cracking (1942). There are 250 trials manipulating analogical guidance and activation steering. — [abstract](https://doi.org/10.1038/s41467-026-70873-7)
- **Results:**
  - Guidance gives about a 10-fold improvement.
  - Stokes' law is used in 0% of baseline responses vs 90% of scaffolded ones.
  - Steering layer 18 suppresses synthesis (0/80).
  - Anachronism check: 0/250.
  — [abstract](https://doi.org/10.1038/s41467-026-70873-7)
- **Why it matters:** this is the strongest **contamination-controlled rediscovery** design found. Temporal-cutoff retrieval plus an anachronism audit is directly reusable for FLBDS's known-case set.

#### 25. Unlocking LLM Creativity in Science through Analogical Reasoning **[V-full; evaluation sections]**
- **Citation:** Shen, Druckmann, Zou. [arXiv 2605.11258](https://arxiv.org/abs/2605.11258), 2026. Listed as a [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/152735).
- **Design:**
  - 50 biomedical research problems.
  - Analogical reasoning (AR) vs a cross-domain prompting baseline and a no-domain baseline, with LLM calls roughly matched.
  - Diversity: Vendi score.
  - Novelty: literature-grounded LLM-judged score.
  - Analogy quality: LLM-judged depth, domain distance and novelty.
  - Analyses repeated across 3 LLMs.
  - Source: [arXiv §4, App. B–C](https://arxiv.org/abs/2605.11258)
- **Judge validation:**
  - 4 biomedical AI researchers made pairwise novelty choices on 50 pairs. AR was chosen as more novel 78% of the time (κ=0.445).
  - Human–LLM agreement up to 88.6% for domain distance and 75.7% for novelty.
  - Source: [arXiv §5, App. C](https://arxiv.org/abs/2605.11258)
- **Downstream validation:** AR solutions implemented on 4 biomedical tasks, e.g. Spearman ρ=0.729 against published methods. — [arXiv abstract](https://arxiv.org/abs/2605.11258)
- **Why it matters:** it is the best-practice template for a **fully automatic, judge-validated, downstream-checked** analogy evaluation.

#### 26. iDesignGPT **[V-full]**
- **Citation:** Liu S., Shen, Zhang Y., Hou, Wang, Luo, Zhang Z. *Nat. Commun.* 17:1997, 2026. [doi:10.1038/s41467-026-68672-1](https://doi.org/10.1038/s41467-026-68672-1); [PMC12936183](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936183/).
- **Design:**
  - 6 public design challenges (e.g. GoAERO).
  - Baselines: GPT-4o zero-shot, GPT-4o CoT, DeepSeek-r1.
  - 5 objective metrics (novelty, originality, rationality, technical maturity, modularity).
  - 6 experts in a two-round Delphi.
  - 6 independent trials checked the reproducibility of concept selection.
  - User studies: n=11 (profiles), and n=37 first-year students randomised to 5 workflows including **human-only**.
  - Source: [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936183/)
- **Results (effect sizes reported, which is rare):** Exploration higher than human-only (p=.026, d≈1.03); Mental Demand lower (p=.007, d≈1.29); Effort lower (p=.002, d≈1.61). — [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936183/)
- **Note:** not BID, but its **strong plain-LLM baseline ladder** is what reviewers in design journals now see from the same community (Luo is a co-author of Zhu et al. 2023).

#### 27. An Evidence-Grounded Multi-Agent System for High-Level Bio-Robot Design **[V-full]**
- **Citation:** Chen Y., Li, Chen J., Yin. [arXiv 2608.19699](https://arxiv.org/abs/2608.19699), 2026.
- **Design:**
  - Two author-written 50-query sets and 7 systems: a baseline ladder from RAG-only through single agent to multi-agent, plus GPT-5.5 ± RAG.
  - Generator: Qwen3.5-27B. **Judge: Claude Opus 4.8, a different family.**
  - 0–10 scores on 5 criteria, plus a deterministic source check.
  - One generation per system–query pair, seed not fixed.
  - **No CIs or significance**; differences are read descriptively.
  - A blind human evaluation on a separate set of 50 gave rank agreement ρ=0.90 (k=5), which the authors call descriptive only.
  - Paired ablation: false gaps 15 → 3.
  - Source: [arXiv §4–5](https://arxiv.org/abs/2608.19699)
- **Note:** a bio-hybrid system (synthetic biology), not bio-inspired design. It is included for its unusually candid reporting of judge design and missing statistics.

### Reporting-framework reference (not counted)
- Harvey, "How bio-inspired is your design? A transparent reporting framework", *Commun. Eng.* 5:70, 2026. It proposes reporting three things for a bio-inspired design: the specific source of inspiration, the level of mimicry, and the strength of biological evidence. — [doi:10.1038/s44172-026-00641-4](https://doi.org/10.1038/s44172-026-00641-4); [PMC13076758](https://pmc.ncbi.nlm.nih.gov/articles/PMC13076758/)

---

## 4. Cross-paper patterns (27 papers)

Counts below are from the table in §2. Where the paper was read only at abstract level, a type is counted only if the abstract names it.

### 4.1 Most common experiment types
1. **Case study or demonstration as the main or only evidence: 9 papers** (#8, 9, 13, 16, 17, 18, 22, and partly #2 and #15). Design-journal papers (JED, AEI) usually stop here. The comparator is either none or "conventional design". Examples: [Cui et al.](https://pure.bit.edu.cn/en/publications/an-llm-based-cross-domain-knowledge-retrieval-augmented-generatio/), [Chen C. et al.](https://doi.org/10.1080/09544828.2026.2617801), [AskNatureNet](https://doi.org/10.1016/j.aei.2024.102593).
2. **Human expert or practitioner ratings of outputs: 12 papers** (#1, 2, 3, 4, 5, 11, 12, 15, 23-pilot, 25, 26, 27). Typical setup: 1–6 raters, 0–5 / 1–5 / 1–7 / 0–10 scales, and novelty plus feasibility or value. Examples: [BioSpark](https://arxiv.org/abs/2503.09838), [BIDARA](https://ntrs.nasa.gov/citations/20240003594), [Zhu et al.](https://arxiv.org/abs/2212.13196).
3. **System variants or ablations: about 13 papers** (#3, 5, 7, 10, 11, 12, 15, 21, 24, 25, 26, 27, plus the diversification test in #1). Ablations are mostly 2–4 settings on one problem set, with a single run each. Examples: [Bioinspired123D Table 4](https://arxiv.org/abs/2603.29592), [Chen & Wang](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/).
4. **Controlled studies with people using the tool: 3** (#1 within-subjects n=12; #26 between-subjects n=37; #23 uncontrolled n=110). Plus #4, which treats humans as a comparison arm. Examples: [BioSpark](https://arxiv.org/abs/2503.09838), [iDesignGPT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936183/).
5. **Fixed-problem benchmarks: 7** (#6, 7, 10, 21, 25, 26, 27). Every one is **author-constructed**, and no two share a benchmark.
6. **LLM/VLM-as-judge: 6** (#9, 10, 11, 19, 25, 27). Only #25 validates the judge against humans with κ or agreement statistics. #27 gives a descriptive rank correlation. In #9 and #19 the judge comes from the generator's own model family.
7. **Rediscovery or held-out tests: 3** (#6: 5 famous cases; #11: omitted follow-up paper; #24: temporal cutoff with anachronism audit).
8. **Physical or downstream validation: 4** (#8 MD surrogate; #10 Blender execution and 3D-print demo; #11 wet-lab adhesive; #25 downstream implementation). **None checks the physics of the proposed BID concept against its stated engineering requirement.**

### 4.2 Metrics vocabulary
- **Ideation-quality triad:** novelty, value/usefulness/quality, feasibility.
  - Aggregated in some papers, e.g. BioSpark's geometric mean. — [BioSpark](https://arxiv.org/abs/2503.09838)
  - Shah-style novelty and variety appear in [Xiao et al.](https://doi.org/10.1115/1.4072315).
  - Anchored 1–5 rubrics appear in [Zhu et al.](https://arxiv.org/abs/2212.13196).
- **Quantity and breadth:** idea counts; number of unique species; organism IDF; taxonomic resolution. — [BioSpark](https://arxiv.org/abs/2503.09838); [Chen & Wang](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/); [Zhang et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/)
- **Embedding diversity:** pairwise cosine distance ([BioSpark](https://arxiv.org/abs/2503.09838)), WMD ([Zhu](https://arxiv.org/abs/2212.13196)), Vendi score ([Shen](https://arxiv.org/abs/2605.11258)).
- **Retrieval:** P@k, NDCG@k, RBO ([BARcode](https://arxiv.org/abs/2312.12681)); groundedness and context relevance ([Majumder](https://arxiv.org/abs/2406.19493)).
- **Knowledge and fidelity:** MCQ accuracy ([BioinspiredLLM](https://arxiv.org/abs/2309.08788)); taxonomy accuracy vs a gold source ([BioSpark](https://arxiv.org/abs/2503.09838)); extraction accuracy on a sample ([Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/)); "functional fidelity" ([Alevizos](https://doi.org/10.1016/j.engappai.2026.114818)).
- **Executability:** script runs, compile/valid rate ([Bioinspired123D](https://arxiv.org/abs/2603.29592)).
- **Not used in any BID paper:**
  - BLEU, ROUGE or BERTScore.
  - CAT (Consensual Assessment Technique) with a formal panel.
  - A **hallucination rate for biological claims**. BARcode only motivates its design with a ChatGPT hallucination example, and Majumder's groundedness is the closest proxy. — [BARcode](https://arxiv.org/abs/2312.12681); [Majumder](https://arxiv.org/abs/2406.19493)

### 4.3 Statistics
- **Inferential tests reported in 8 papers** (#1, 4, 6, 12, 21, 23, 25, 26). The rest report means, figures or nothing.
- **Effect sizes:** reported only in #26 (Cohen's d); #1 gives a regression coefficient. — [iDesignGPT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936183/); [BioSpark](https://arxiv.org/abs/2503.09838)
- **Inter-rater reliability in 6 papers:**
  - ICC in #1, #12, #15;
  - Fleiss κ in #6;
  - Cohen κ in #23 and #25.
  - Several report the average-measure ICC(2,k) to rescue a low single-rater ICC (0.213 → 0.890 in [Chen & Wang](https://pmc.ncbi.nlm.nih.gov/articles/PMC12467817/)).
- **Multiple runs or seeds are almost never used.**
  - Exceptions: 10 repeats ([Majumder](https://arxiv.org/abs/2406.19493)), 250 trials ([Larraz](https://doi.org/10.1038/s41467-026-70873-7)), 3 LLMs ([Shen](https://arxiv.org/abs/2605.11258)), 6 selection trials ([iDesignGPT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936183/)), bootstrap ([Bioalignment](https://arxiv.org/abs/2603.09154)).
  - The bio-robot paper explicitly keeps one generation per query with no fixed seed. — [arXiv 2608.19699](https://arxiv.org/abs/2608.19699)

### 4.4 Rarely or never done
1. **Physics or engineering verification of the concept.** Zhu et al. had raters *ignore* numbers. BioSpark measured lower feasibility but never checked it physically. Song et al. note that no structural analysis was done. — [Zhu](https://arxiv.org/abs/2212.13196); [BioSpark](https://arxiv.org/abs/2503.09838); [Song](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/)
2. **Fully automatic evaluation with controls and judge validation.** Only Shen et al. (non-BID) do it properly. — [Shen](https://arxiv.org/abs/2605.11258)
3. **A shared or public BID benchmark.** Every benchmark is author-built: 100 MCQs, 320 Blender prompts, 24 queries, 50 prompts. — [BioinspiredLLM](https://arxiv.org/abs/2309.08788); [Bioinspired123D](https://arxiv.org/abs/2603.29592); [BARcode](https://arxiv.org/abs/2312.12681); [Bioalignment](https://arxiv.org/abs/2603.09154)
4. **Multiple seeds, CIs over generations, or per-problem variance.** See §4.3.
5. **Checking that the biology is true** in generated mechanisms. Only taxonomy accuracy (BioSpark) and sample validation (Zhang) come close. — [BioSpark](https://arxiv.org/abs/2503.09838); [Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/)
6. **Contamination control for famous cases.** Only Larraz uses a temporal cutoff with an anachronism audit, and Luu 2025 uses a held-out paper. BARcode explicitly calls famous cases easy. — [Larraz](https://doi.org/10.1038/s41467-026-70873-7); [Luu 2025](https://arxiv.org/abs/2508.06591); [BARcode](https://arxiv.org/abs/2312.12681)
7. **A "consider nature" or plain-prompt baseline.** Only Xiao et al. test it, and it already lifts novelty and variety. — [Xiao](https://doi.org/10.1115/1.4072315)
8. **Image-input ablations.** No BID paper isolates the image's contribution. This repeats the gap in the earlier image note.

### 4.5 Recurring weaknesses
- **Author involvement in rating or selection:**
  - BioSpark: the first author is a judge.
  - Song: the authors pick the image.
  - Bioinspired123D: manual grading by an unstated grader.
  - Zhang: the first author validates.
  - Sources: [BioSpark](https://arxiv.org/abs/2503.09838), [Song](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/), [Bioinspired123D](https://arxiv.org/abs/2603.29592), [Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/)
- **Tiny n and single tasks:** 1 project and 9 raters (Zhu); 1 automotive task (Chen & Wang); 1 wastewater case (Cui); 2 problems (BioSpark).
- **Weak or famous comparators:** 5 URLs (BioSpark); world-famous landmarks (Song); "conventional design" (Cui).
- **Pseudo-replication:** many raters rating one output per condition (Chen & Wang).
- **Judge equals generator family, or prompt author equals winner:** SciAgents; Majumder; Bioalignment's acknowledged Claude bias. — [SciAgents](https://arxiv.org/abs/2409.05556); [Majumder](https://arxiv.org/abs/2406.19493); [Bioalignment](https://arxiv.org/abs/2603.09154)
- **Feasibility trade-off reported but not explained:** BioSpark 5.7 vs 6.8; BIDARA novelty stays around 2/5. — [BioSpark](https://arxiv.org/abs/2503.09838); [BIDARA](https://ntrs.nasa.gov/citations/20240003594)
- **Claims inflated beyond the evidence:**
  - BIDARA's "increases feasibility" rests on about 0.15 SD.
  - Bioinspired123D's "near fourfold" depends on which baseline is used.
  - Several "outperforms" claims carry no test. — [iDesignGPT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936183/); [bio-robot](https://arxiv.org/abs/2608.19699)

### 4.6 How the papers write up evaluation
- **HCI venues (CHI, C&C):** formative study → design goals → system → technical checks in an appendix → user study (participants, baseline, procedure) → results per RQ with tables of means±SD and think-aloud quotes → limitations. — [BioSpark](https://arxiv.org/abs/2503.09838); [Fluid Transformers](https://arxiv.org/abs/2302.12832)
- **AI venues (AAAI, NeurIPS):** RQs → benchmark construction → baselines → IR or automatic metric tables → significance → robustness → small expert case study. — [BARcode](https://arxiv.org/abs/2312.12681); [Shen](https://arxiv.org/abs/2605.11258)
- **Design and engineering journals (JMD, JED, AEI, Biomimetics):** method → case study → rubric-based team or expert rating, usually without tests. — [Zhu](https://arxiv.org/abs/2212.13196); [Song](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/)
- **Materials venues (Buehler lab):** many qualitative conversation boxes plus one quantitative figure, with fabrication photos as the climax. — [Cephalo](https://arxiv.org/abs/2405.19076); [Bioinspired123D](https://arxiv.org/abs/2603.29592)
- **Useful presentation devices:**
  - Top-1/bottom-1 example tables with an analogical-transfer flag ([BioSpark Table 2](https://arxiv.org/abs/2503.09838)).
  - Per-difficulty breakdown bars and a unified ablation table ([Bioinspired123D](https://arxiv.org/abs/2603.29592)).
  - Per-criterion ICC tables ([Song](https://pmc.ncbi.nlm.nih.gov/articles/PMC13604670/)).

---

## 5. Implications for FLBDS

The FLBDS pipeline: organism photo → mechanism → engineering problem → physics-checked design → blueprint, evaluated automatically.

### 5.1 What reviewers in this area will expect
1. **A plain-LLM baseline ladder on the same model.** The field is moving to it (iDesignGPT, bio-robot, Shen, Bioinspired123D). FLBDS's ladder should be:
   - (a) bare prompt;
   - (b) a **"consider how nature solves this" prompt**, the directed-intuition baseline of Xiao et al.;
   - (c) text-only pipeline with the image removed;
   - (d) full pipeline minus the physics loop;
   - (e) full pipeline.
   - Sources: [iDesignGPT](https://pmc.ncbi.nlm.nih.gov/articles/PMC12936183/); [Xiao](https://doi.org/10.1115/1.4072315); [Shen](https://arxiv.org/abs/2605.11258)
2. **The standard metric names, with explicit operational definitions:**
   - Novelty, variety (or diversity), feasibility, and quality or value.
   - Map "physics pass" to *feasibility* and state that it replaces a rater's judgement.
   - Map "mechanism fidelity" to biological / functional fidelity (the dimension where Alevizos et al. found deficits).
   - Sources: [BioSpark](https://arxiv.org/abs/2503.09838); [Alevizos](https://doi.org/10.1016/j.engappai.2026.114818)
3. **Diversity by embedding:** Vendi score or mean pairwise cosine distance, plus counts of unique organisms and taxa. Taxonomic breadth matters because of the documented bias toward a few animal taxa. — [Shen](https://arxiv.org/abs/2605.11258); [Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/)
4. **Retrieval metrics if FLBDS retrieves mechanisms:** P@k and NDCG@k against a labelled set, plus paraphrase robustness via RBO. — [BARcode](https://arxiv.org/abs/2312.12681)
5. **Reliability statistics for any judge:**
   - Human judges: ICC(2,k) or κ.
   - LLM judges: agreement with a human-labelled subset, reported like Shen et al. (κ, % agreement).
   - Use a judge from a different model family than the generator (as the bio-robot paper does), and acknowledge self-preference (Bioalignment).
   - Sources: [Shen](https://arxiv.org/abs/2605.11258); [bio-robot](https://arxiv.org/abs/2608.19699); [Bioalignment](https://arxiv.org/abs/2603.09154)

### 5.2 What would make FLBDS's evaluation stand out
1. **Verifier-backed feasibility with a verifier audit.** No BID paper checks concept physics.
   - Report the physics-pass rate per arm.
   - **Also report the verifier's own error rates** on seeded known-bad and known-good designs (false pass / false fail), so the "feasibility judge" is itself validated.
2. **Contamination-aware rediscovery.**
   - Two strata of known bio-inspired cases: famous ones (lotus, gecko, kingfisher) and obscure or post-cutoff ones.
   - Use a held-out-literature design (Luu 2025) or a temporal-cutoff RAG with an anachronism audit (Larraz).
   - Report the famous–obscure gap explicitly; BARcode shows famous cases are easier.
   - Sources: [Luu 2025](https://arxiv.org/abs/2508.06591); [Larraz](https://doi.org/10.1038/s41467-026-70873-7); [BARcode](https://arxiv.org/abs/2312.12681)
3. **Multiple seeds and the right unit of analysis.**
   - At least 3 seeds per problem × arm.
   - Mixed-effects model with problem (and seed) as random effects.
   - Report effect sizes and CIs.
   - Pre-register the primary metric.
   - This directly avoids the pseudo-replication in Chen & Wang and the one-generation designs in the bio-robot paper. — [BioSpark LMM](https://arxiv.org/abs/2503.09838)
4. **An image-contribution ablation:** same pipeline with photo vs organism-name-only vs a caption. No BID paper does this (see the earlier image note).
5. **Biological-claim accuracy rate:**
   - Sample mechanism claims and check them against source spans (verbatim-span grounding).
   - Report precision with a human-checked subset.
   - Sample-validation practice: [Zhang](https://pmc.ncbi.nlm.nih.gov/articles/PMC12263887/); taxonomy accuracy vs a gold source: [BioSpark](https://arxiv.org/abs/2503.09838).
6. **A released benchmark:** problems, organism images (licensed), gold mechanisms, judge prompts and outputs. Every comparable benchmark is private or author-specific (§4.4-3), so a public one is a contribution.
7. **Structured provenance per design**, following Harvey's three reporting elements: source organism, level of mimicry, strength of biological evidence. These can be emitted as fields and scored automatically. — [Harvey 2026](https://doi.org/10.1038/s44172-026-00641-4)

### 5.3 Write-up template suggested by the literature
1. **Benchmark construction.** Problems, organisms, gold mechanisms, contamination strata.
2. **Arms and baselines.** The ladder in §5.1-1.
3. **Metrics with operational definitions.** One table.
4. **Main results.** Per arm × metric with CIs, plus a per-problem or per-difficulty breakdown (Bioinspired123D style).
5. **Ablation table.**
6. **Judge and verifier validation.** Agreement with a human-labelled subset; seeded-error audit.
7. **Failure analysis.** Top and bottom examples with flags for "analogical transfer present / physics pass / biology grounded" (BioSpark Table 2 style).
8. **Limitations.** Name the threats this review found: author involvement, famous cases, judge family, single seed. Then show which ones FLBDS controls.
   — [Bioinspired123D](https://arxiv.org/abs/2603.29592); [BioSpark](https://arxiv.org/abs/2503.09838)

### 5.4 Open gaps (not resolved this session)
- Full-text evaluation details for:
  - Xiao et al. (n, LLM, raters, tests);
  - AskNatureGPT (ablation numbers, human-study n);
  - BIDARA (test-set size, raters);
  - Cui et al.;
  - Alevizos et al.
- No peer-reviewed PeTaL function-classification paper was found. Only the [petal-labeller repository](https://github.com/nasa/petal-labeller) and a [project blog post](https://nasa-petal.github.io/blog/posts/engineering-elegance-from-nature) describe a corpus of more than 1,400 labelled articles. Its evaluation numbers are unverified.
- No Emuna/Hope/Shahaf BID follow-up after BARcode was found.
