# 00 — How bio-inspired design research evaluates itself, and what FLBDS should do

Synthesis of three survey notes written on 22–23 Nov 2026:

| Note | Covers | Papers | Verification |
|---|---|---|---|
| [01_ai_llm_bid_systems.md](01_ai_llm_bid_systems.md) | AI / LLM / VLM bio-inspired design systems, 2020–2026 (BioSpark, Zhu–Luo, BioinspiredLLM, Cephalo, Bioinspired123D, BIDARA, AskNatureGPT, BARcode, RAG systems …) | 27 | 17 full text, 10 abstract only |
| [02_classical_tools_and_design_studies.md](02_classical_tools_and_design_studies.md) | Pre-LLM BID tools (IDEA-INSPIRE, SAPPhIRE, DANE, BioTRIZ, Shu lab, AskNature) and controlled human design studies, plus the standard metric definitions | 39 | 20 full text, 16 abstract, 3 from memory (flagged) |
| [03_adjacent_ai_design_evaluation.md](03_adjacent_ai_design_evaluation.md) | Adjacent fields: LLM engineering / CAD design, simulator-in-the-loop design agents, analogy retrieval, novelty and LLM-judge validity | 36 | 29 full text, 7 abstract |

About 100 papers in total. A few appear in more than one note. Each claim in the notes carries a tag and a link.

**Spot checks.** I re-checked two high-impact claims against the primary text myself:

- **BioSpark** (arXiv 2503.09838). Confirmed: the within-subjects study had n = 12. Ideas were rated by the first author plus a domain expert. Feasibility was 5.7 for BioSpark against 6.8 for the baseline.
- **TRIZBench** (Findings of ACL 2026, Table 3). Confirmed:

  | Method | Case Hit@3 |
  |---|---|
  | Matrix lookup | 0.67 |
  | TF-IDF | 0.69 |
  | Direct LLM prompting | 0.39–0.52 |

  The benchmark has 1,354 cases.

**Earlier notes corrected by this survey** (details in 01 §1, "Corrections to the earlier notes"):

- BioSpark's quality ratings came from two judges, not one, with a third expert re-checking feasibility on 10 ideas.
- The MDPI Biomimetics 10(9):626 RAG paper and PMC12467817 are the same paper.
- Cephalo does report one quantitative result: a surrogate R² of 0.92–0.98.
- BIDARA's feasibility gain is 3.45 → 3.70, with SDs of about 1.6 and no statistical test.

## 1. The five kinds of evaluation the field uses

| Kind | How common | Typical form | Who uses it |
|---|---|---|---|
| **Worked example or case study** | The most common evidence for *tools*: 9 of 27 AI papers, and most classical tools | One or a few problems carried through the tool, compared with nothing or with "conventional design" | JED, AEI, Biomimetics; IDEA-INSPIRE, BioTRIZ, DANE |
| **Human rating of outputs** | 12 of 27 AI papers | 1–6 raters (often including an author), 1–5 / 1–7 / 0–10 scales for novelty, value or usefulness, and feasibility; rarely blinded | BioSpark, Zhu–Luo, BIDARA, RAG papers |
| **Controlled human design experiment** | The gold standard of the classical literature; rare for AI systems (3 of 27) | Between-subjects; no-stimulus control vs biological stimulus (sometimes also an engineered example, near vs far, or a "think how nature would do it" prompt); 30–120 students; 1–3 simple everyday problems; 20–45 min | Wilson 2010, Linsey 2010, Fu 2013, Keshwani 2017, Vandevenne 2016, Glier 2014; BioSpark (n = 12 within-subjects) |
| **Author-built benchmark** | 7 of 27 AI papers; standard in adjacent fields | Fixed problem set + automatic or judge scoring. No two BID papers share a benchmark | BioinspiredLLM (MCQs), Bioinspired123D (320 prompts), BARcode (24 queries); EngDesign, SciDesignBench, TRIZBench |
| **LLM-as-judge** | 6 of 27 AI papers | Rubric scores or pairwise preference. Judges are almost never validated against humans in BID, and sometimes come from the generator's own model family | SciAgents, Majumder, Bioinspired123D; validated only in Shen et al. (non-BID) |

## 2. The metric vocabulary reviewers expect

**Shah, Vargas-Hernandez & Smith (2003)** metrics are the common language of design-ideation research. Formulas are in 02 §4.

- **Quantity:** the number of ideas, after removing duplicates.
- **Quality:** how well an idea meets the requirements. This is usually the least reliable human score: Fu 2013 averaged only r = 0.52 between raters.
- **Novelty:** how rare an idea is within a reference pool, S = 10(T − C)/T. In practice this means rare within the experiment, not new in the world.
- **Variety:** spread across a genealogy tree, weighted 10 / 6 / 3 / 1 for physical principle / working principle / embodiment / detail.

**India/Denmark (IISc–DTU) alternative.** SAPPhIRE-level novelty scores the highest construct that differs from existing solutions (0–7), or uses Sarkar–Chakrabarti's degrees of novelty.

**AI-era additions:**

- Feasibility as its own scale.
- Embedding diversity: pairwise cosine distance, Vendi score, word mover's distance (WMD).
- Retrieval metrics: P@k, NDCG@k, rank-biased overlap (RBO).
- Executability or compile rate, MCQ accuracy, taxonomy accuracy, groundedness.

**BID-specific concerns:**

- *Is it really analogical transfer?* Copying the organism's surface features is common. The coding schemes for this are Mak & Shu and Cheong & Shu.
- *Fixation* on the example given: Jansson & Smith, Linsey.
- *Analogical distance*, near vs far: Fu 2013, Chan 2015.

**Not used in any BID paper:**

- BLEU, ROUGE or BERTScore.
- A formal Consensual Assessment Technique (CAT) panel.
- A hallucination rate for biological claims.
- A physics check of the design against its requirement.

## 3. Statistics and reliability conventions

- **Classical studies.**
  - Non-parametric tests: Kruskal–Wallis, Mann–Whitney, Fisher's exact.
  - The better studies use ANCOVA with a baseline-task covariate.
  - Effect sizes are rare (only Fu 2013 reports Cohen's d).
  - No pre-registration, power analysis or correction across metrics.
- **AI BID papers.** Only 8 of 27 run any inferential test. Multiple seeds are almost never used. A common pseudo-replication: many raters score a single output per condition (Chen & Wang).
- **Reliability.** One coder (often an author) codes everything, and a second coder codes 7–30% of it. Cited thresholds: ≥ 70% agreement, an agreeability index of 0.7–0.9, or κ ≈ 0.74 ("acceptable"). AI papers report ICC (sometimes the average-measure ICC, used to rescue a low single-rater value), Fleiss κ or Cohen κ.
- **Adjacent fields set the higher bar.**
  - Budget-matched baselines and shared seeds (LLAMBO).
  - Judge–human κ reported next to human–human κ (BlenderLLM: κ 0.791 against 0.883 between humans).
  - Equivalence tests (TOST) for judge validity (Edwards et al.).
  - Both-order judging with ties on disagreement (MT-Bench).
  - Contamination probes using post-cutoff cases (TRIZ-GPT: recall 0.691 → 0.544).

## 4. How the papers are written up

- **Design journals and conferences (JMD, Design Studies, JED, ICED, DCC):**
  1. Introduction and gap.
  2. Background (analogy, fixation, BID tools).
  3. RQs and hypotheses.
  4. Method: participants table, the problem statement as a figure, conditions and procedure.
  5. Metric equations and the coding scheme.
  6. Inter-rater reliability.
  7. Results, one subsection per metric or hypothesis.
  8. Discussion, limitations, future work.

  Reliability procedures and solution lists go in appendices (IISc/DTU style).
- **HCI (CHI):** formative study → design goals → system → technical checks → user study → results per RQ with think-aloud quotes → limitations.
- **AI venues (AAAI, NeurIPS, ACL):** RQs → benchmark construction → baselines → metric tables with significance → robustness or ablations → small qualitative case study.
- **Materials (Buehler lab):** qualitative conversation boxes, one quantitative figure, and fabrication photos as the climax.

**Presentation devices worth copying:**

- A main table of conditions × metrics with CIs.
- A single ablation table.
- Breakdowns by difficulty or stratum.
- A top/bottom example table with flags for "analogical transfer present / physics pass / biology grounded" (BioSpark Table 2 style).
- A failure taxonomy.
- Cost curves.

## 5. What the field almost never does (FLBDS's openings)

1. **Check the physics of the proposed concept against its requirement.** No BID paper does. Zhu et al. told raters to ignore numbers. BioSpark measured *lower* feasibility and never checked it. Novelty gains without feasibility gains recur across the classical literature too (Vandevenne, Sharma, Glier, Fu).
2. **Automatic evaluation with causal controls.** No BID paper runs BIO vs NO-BIO vs mismatched-organism contrasts on the same problems. No classical study has a matched-distance non-biological analogue arm either, so "biology helps" is confounded with "a distant analogy helps".
3. **A shared, public BID benchmark.** All benchmarks are private or author-built.
4. **Multiple seeds, CIs and problem-level variance.** Effects are known to vary by problem (Vandevenne's variety gain did not replicate across problems), yet the problem is almost never the unit of analysis.
5. **Contamination control for famous organisms.** Only Larraz & Corma (temporal cutoff plus an anachronism audit) and Luu 2025 (held-out paper) attempt it. BARcode notes that famous cases are easy.
6. **Isolating the image's contribution.** No BID paper compares photo vs name vs caption.
7. **Validated automatic judges.** Only Shen et al. (non-BID) validates its judge with κ and agreement rates. Chan 2015 is the classical precedent: automatic distance correlated with human judges at r = 0.51, above the best human–human pair (0.48).

## 6. Where FLBDS stands

**Already ahead of the field** (03 §5.1):

- A physics gate with per-constraint margins and a solver certificate per instance.
- BIO / NO-BIO / mismatched-organism controls.
- Paired sign-flip tests and bootstrap CIs over organisms.
- ≥ 3 seeds.
- A judge from a different model family, run in both orders.
- Per-case prior-art blocking.
- A test set run once.
- The famous vs less-famous split (D1).

The closest bio-inspired system, Bioinspired123D, is graded by its own authors and has no physics checks or controls.

**Weaker, or what reviewers will ask for:**

1. **No human anchor for the judge.** Order-consistency of 0.51 (implementability) and 0.59 (overall) is in the range MT-Bench reported for weaker judges (GPT-4 65%, GPT-3.5 46%).
2. **No non-LLM choice baseline.** TRIZBench shows simple structure-exploiting baselines can beat LLMs. Since D3 hands the numbers to the optimiser, we must show what the LLM's *choice* adds.
3. **Only closed-form physics, and the checker itself is unaudited.**
4. **Small scale.** The pilot has 22 organisms, and only 6 of 23 problems are choice-sensitive. Compare EngDesign (101 tasks), SciDesignBench (520) and TRIZBench (1,354).
5. **No cost or token reporting.** Only pass/fail physics: no partial credit.
6. **Novelty against prior art (D2) is planned but not yet validated.**

## 7. Recommended evaluation plan for the paper

Ranked by value to the paper. Each item maps to a research question (RQ). "New" means not yet in the plan.

| # | Add | Why (source) | RQ | Cost |
|---|---|---|---|---|
| 1 | **Baseline ladder on the same model and budget:**<br>(a) bare prompt;<br>(b) "consider how nature solves this" prompt;<br>(c) text-only, with no image;<br>(d) pipeline without physics feedback;<br>(e) full pipeline.<br>Plus **non-LLM card choice**: random card + DE, embedding-nearest card + DE, most-frequent card + DE. | The field is moving to ladders (iDesignGPT, Shen, Bioinspired123D). Directed intuition already lifts novelty and variety (Xiao 2026), but Glier 2014 found the prompt gave no benefit with human designers. Non-LLM baselines beat LLM prompting in TRIZBench. | RQ3, RQ4, RQ5 | Low: CPU and existing runs |
| 2 | **Partial-credit physics metrics:**<br>- fraction of constraints passed;<br>- mean worst normalised margin;<br>- all-seeds-pass robustness ratio. | Huang et al., EngDesign. Cheap, and directly comparable to those papers. | RQ5 | Very low |
| 3 | **Audit the physics checker.** Report false-pass and false-fail rates on seeded known-bad and known-good designs, plus a higher-fidelity spot check on a subset (FEA / CFD / RCWA), shown as a confusion matrix. | No BID paper validates its feasibility judge. EngDesign, FEABench and HALO reviewers will expect it. This is open issue "audit the 7 new cards". | All | Medium |
| 4 | **Judge anchor:** 2 external raters on 40–60 blinded items. Report judge–human weighted κ / ICC next to human–human, plus TOST. If no raters can be found, keep the judge descriptive and count order-inconsistent pairs as ties. | Edwards et al., BlenderLLM, MT-Bench. Every target venue publishes this. Conflicts with the "no human raters" rule, so this is a decision for you. | RQ3, RQ6 | Low–medium |
| 5 | **Use Shah's names and formulas.** Call physics pass "quality (requirement satisfaction)". Compute quantity, novelty and variety automatically from card and effect tags, with the reference pool fixed before runs (the NO-BIO pool, as Vandevenne used the control group). | Speaks the community's language. Our quality measure is more reliable than human Pugh ratings (r ≈ 0.52). | RQ3 | Low |
| 6 | **Matched-distance non-biological analogue arm.** The same principle from an engineered source at a similar analogical distance. | No classical study had one, so this separates "biology" from "distance". This extends the existing RQ4 "principle stated without biology" arm. | RQ3, RQ4 | Low |
| 7 | **Report the contamination probe as a result:** famous vs less-famous organisms, and post-cutoff papers if possible. | TRIZ-GPT, Larraz. Already planned (D1); frame it as a measured contrast. | RQ1, RQ2 | Already planned |
| 8 | **Structure-level rediscovery scoring.** Credit a rediscovery only if all correspondences match: organism feature → mechanism → engineering function. | SCAR's system-accuracy rule. Prevents keyword-level credit. | RQ2 | Low |
| 9 | **Validate novelty before relying on it.** Prior-art distance with a hand-checked threshold (about 20 pairs) and a near-distractor control. Add set-level diversity for BIO vs NO-BIO: % unique ideas at a fixed similarity threshold, Vendi score. | Embedding distance favours surface matches (ARN). Ma et al. and Si et al. report homogenisation. | RQ3 | Medium |
| 10 | **Accuracy of biology claims.** Sample mechanism claims, check them against verbatim source spans, and report precision. | No BID paper reports a biological hallucination rate. We already keep verbatim quotes. | RQ2, RQ6 | Low |
| 11 | **Cost reporting:** tokens, wall-clock and optimiser evaluations per certified design, i.e. successes per million tokens. | HALO, LLAMBO. | RQ5 | Very low |
| 12 | **Analysis model.** A mixed-effects model with organism and problem as random effects, as a secondary analysis next to the paired sign-flip tests. Report effect sizes. Pre-register the primary metric and confirmatory comparisons. | Addresses problem-dependence. Pre-registration is rare in this field, so it stands out. | All | Low |
| 13 | **Release the benchmark:** problems, licensed images, gold mechanisms, judge prompts and outputs. | No public BID benchmark exists. | Contribution | Medium |

**Write-up order the literature suggests:**

1. Benchmark construction, including contamination strata.
2. Arms and baselines (the ladder).
3. A metric table with operational definitions mapped to Shah's terms.
4. A main results table with CIs.
5. Stratified breakdowns: famous vs obscure, domain, choice-sensitive vs not.
6. An ablation table.
7. Validation of the judge and the physics checker.
8. Failure taxonomy with flagged examples.
9. Cost.
10. Limitations, naming each known threat and how FLBDS controls it.

## 8. Decisions this raises for you

- **Human anchor (item 4).** The standing rule is no human raters. Is a one-off calibration of 40–60 items by 2 external raters acceptable, for example lab-mates or your supervisor's students? If not, the judge stays descriptive only.
- **Higher-fidelity spot check (item 3).** Which domain should get the FEA / CFD / RCWA check first? Optics (RCWA for the Bragg card) and structures (FEA for the honeycomb panel) are the cheapest to set up.

## 9. Gaps that remain

- Full-text evaluation details were not available (paywalls or bot checks) for:
  - Xiao et al. 2026 (Directed Intuition), AskNatureGPT, BIDARA, Cui et al., Alevizos et al.;
  - Wilson 2010 (n and statistics);
  - Meincke et al.;
  - the validation results for the Arts et al. patent-novelty measures.
- Three classical sources (Helms 2009, Jansson & Smith 1991, Amabile's CAT) are described from memory or companion papers. Check them before citing.
- The SciDesignBench per-model numbers in note 03 disagree with the earlier note [`02_verifier_feedback_loops.md`](../FLBDS%20architecture%20simplification/02_verifier_feedback_loops.md). Check the paper's table before citing.
- No peer-reviewed PeTaL function-classification paper was found.
