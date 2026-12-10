# C. Ideation: making the generator produce concepts that are both new and valid (FLBDS problems 3 and 5)

Searched on 10 Dec 2026: the arXiv API and arXiv search (cs.CL/AI/LG/IR/HC), the OpenReview API (ICLR 2027 and ACL ARR Oct 2026), and Crossref for Design Science, JMD, JED, AI EDAM, RED, JCISE, Design Studies, AEI, Proc. Design Society and IJDCI. I opened every entry below on its arXiv abstract page, OpenReview record or Crossref DOI record. Dates are first posting (arXiv v1) or the OpenReview creation date. Nothing new and relevant has appeared in the design journals since September. The useful work is all in ML preprints.

## Ranked papers

### 1. Cross-Pollination Retrieval: Finding Transferable Ideas Across Fields in Scientific Literature
- Jung et al. 19 Oct 2026, arXiv (cs.IR). https://arxiv.org/abs/2610.25678
- **What it does:** The authors mined cross-topic citations to build CPR-Dataset: 10,573 training pairs and 1,300 test queries across 26 fields. The best of 11 off-the-shelf retrievers reaches only Recall@10 = 0.26. Contrastive fine-tuning on CPR-train raises it to 0.70, and an LLM reranker reaches 0.81. The gains carry over to held-out fields and to analogy retrieval: nDCG@10 improves by up to 33% on AnaloBench.
- **Code and data:** https://github.com/SeokwonJung-Jay/Cross-Pollination-Retrieval (Apache-2.0); dataset at https://huggingface.co/CPR-Dataset
- **Problems addressed:** 5 (less famous organisms, found by function), and indirectly 3.
- **Experiment:** Keep the requirement cards, the Qwen2.5-72B generator and the "known organism" prompt. Change how the organism is chosen. Today the LLM names a famous organism. Instead, embed each card's function text with a CPR-fine-tuned retriever, run it over biology abstracts from OpenAlex (not AskNature), and rerank the top 50 with an open-weight LLM. Measure:
  - organism fame (OpenAlex works count or Wikipedia pageviews, median);
  - how often the shared physical effect matches one of the 77 listed effects;
  - the SAPPhIRE novelty and feasibility rates of the resulting concepts.

  The baseline is the current organism choice.
- **Effort:** M.
- **Risks:** CPR is built from CS-heavy citation data, so a biology-to-engineering transfer is untested. Less famous organisms may come with thinner mechanism descriptions.

### 2. Training Reasoning Models to Generate Diverse Scientific Ideas
- Wadhwa et al. 15 Oct 2026, arXiv (cs.CL), under review. https://arxiv.org/abs/2610.22324
- **What it does:** The model writes K structured idea cards in a single generation. The set is scored jointly: each idea's quality is weighted by its distance from the ideas written before it (set-level RL). The trained 8B model beats two frontier models on "creative utility" (quality combined with diversity). A small 4-expert pilot rated its idea sets as promising as Claude Opus 4.8's, and proof-of-concept runs succeed equally often, so the added diversity does not cost executability.
- **Code and data:** https://github.com/ManyaWadhwa/diverge_ideation (no licence shown).
- **Problem addressed:** 3.
- **Experiment:**
  - Step A (S effort, no training): an inference-time version. In one call, Qwen2.5-72B writes K = 8 concept cards for a requirement card. Score the set as Σ feasibility × distance, where distance is counted in SAPPhIRE terms: a concept earns zero if its physical effect appears earlier in the set or in the prior-art index for that function. Compare against 8 independent samples at the same temperature. Measure the number of distinct effects, the feasible-and-new count, and the judge-rated quality.
  - Step B (L effort): GRPO on Qwen3-8B with that set reward.
- **Risks:** The reward is only as good as the feasibility judge, which fails today (problem 2). Distance measured in effect labels could be gamed by mislabelling the effect.

### 3. Do AI Scientists Know What's New? (ClaimNov)
- Liu et al. 27 Oct 2026, arXiv (cs.CL). https://arxiv.org/abs/2610.36511
- **What it does:** A framework for auditing novelty checks against temporal ground truth, using 1,060 proposals. Checks that reject many non-novel ideas also raise many false alarms. ClaimNov checks novelty claim by claim: it catches 97% of disguised published papers at a 1.5% false-alarm rate, and it cuts the LLM judge's false alarms from 11.8% to 1.5%.
- **Code and data:** https://github.com/emmatliu/claimnov (no licence shown).
- **Problems addressed:** The generate → check → revise loop (3), and also 1.
- **Experiment:**
  - Split each concept into claims: (function, physical effect), (effect, embodiment), (organ → mechanism).
  - Check each claim against the 18,980-paper index plus the retrieved papers.
  - Feed back only the claims flagged as prior art, so the generator revises "swap the effect" rather than regenerating everything.
  - Keep the generator and sources the same. Compare one-shot generation with three revise rounds guided by ClaimNov.
  - Measure the feasible-and-new count, and the false-alarm rate on a held-out set of inventions planted in the prior art.
- **Effort:** M.
- **Risks:** Built for ML papers, so the prompts need porting. It is still bounded by retrieval coverage, with no patents yet.

### 4. One Model, Many Modes: Evolving System Prompt Ensembles for Creative Generation (SEPO)
- Anonymous. ICLR 2027 submission, 19 Sep 2026. https://openreview.net/forum?id=u1FnZ6SYcq
- **What it does:** Training-free. It evolves system prompts, then uses greedy max–min selection to keep prompts whose outputs differ in behaviour, subject to a quality floor. At inference it samples one prompt per response. Across three open-weight models and four tasks, all three scores (quality, diversity, novelty) are within 30% of the best value in 91.7% of scenarios, against 58.3% for the strongest baseline.
- **Code:** none visible.
- **Problem addressed:** 3.
- **Experiment:** Evolve about 10 system prompts for Qwen2.5-72B on 5 training requirement cards. The quality floor is the gpt-oss feasibility vote. The distance used for max–min selection is between SAPPhIRE effects. Test on the other 18 cards against the current single prompt. Measure the effect distribution entropy and the feasible-and-new count.
- **Effort:** S.
- **Risks:** Under review. The selection inherits the feasibility judge's instability.

### 5. Creative Priming: Decoupling Process from Product to Escape the Creative Paradox
- Anonymous. ICLR 2027 submission, 16 Sep 2026. https://openreview.net/forum?id=JsT2AB4EEX
- **What it does:** A small priming model (Qwen3-8B, trained with GRPO) writes a prompt-specific "primer" that a separate response model then uses. The reward goes to primers whose responses are novel, high-quality and distinct. On NoveltyBench this gives 39–300% more responses that are simultaneously novel, good and distinct. The primers transfer to frontier models: 4.5–10× more distinct responses.
- **Code:** supplementary zip on OpenReview.
- **Problem addressed:** 3.
- **Experiment:** Train a primer whose reward is feasibility × effect-level novelty, then put it in front of Qwen2.5-72B unchanged. Compare against the "consider nature" and "far principle" sources. The primer is a drop-in sixth source.
- **Effort:** L.
- **Risks:** Training cost. The reward depends on our broken judges.

### 6. What Does LLM-Judged Novelty Reward? Controlled Experiments on Context, Workflow, and Measurement Validity
- Anonymous. ICLR 2027 submission, 18 Sep 2026. https://openreview.net/forum?id=tg4fGQ4GNF
- **What it does:** Two findings support a prior-art-aware loop:
  - Retrieving prior work and telling the generator about overlap before each revision produced ideas the judge preferred.
  - An instruction to "require a component beyond combining known methods" raised judge preference.

  There are also warnings: reversing the display order flips the judge's preference in nearly one fifth of pairs, and asking the generator to plan verification it never carries out still swayed the judge.
- **Code:** supplementary zip.
- **Problems addressed:** 3, and the evaluation design for 1.
- **Experiment:** An S-effort ablation of the revise loop: no feedback, versus generic critique, versus an overlap list from the index. Judge every pair in both orders and report the order-flip rate next to the novelty gains.
- **Effort:** S.
- **Risks:** Judge-only evidence.

### 7. Large Language Models Extend Known Research But Do Not Create New Research Directions
- Liu et al. 12 Oct 2026 (v2 3 Dec), arXiv (cs.AI). https://arxiv.org/abs/2610.17439
- **What it does:** Introduces the orthogonal novelty score (ONS): how far an idea's embedding points outside the subspace spanned by its nearest literature. The study covers 26.9M papers and 530k hypotheses from 8 LLMs. LLM hypotheses lie farther from the nearest paper than human work does, but score 9–16% lower on ONS. This holds across personas, feedback loops and contexts.
- **Code:** none listed.
- **Problems addressed:** Measuring 3, and a cheap pre-filter for 1.
- **Experiment:** Compute ONS for every concept against the k nearest neighbours in the 18,980-paper index, using the same embedder. Check whether ONS separates the "far principle" and "far organism" sources from "none". This tells us whether biology adds direction or only distance. No new generation is needed.
- **Effort:** S.
- **Risks:** An embedding-level novelty score is not the same as SAPPhIRE effect novelty. Use it as a correlate only.

### 8–10. Shorter entries
- **Tracing the Influence of Retrieved Literature on Scientific Ideation in LLMs**, Wang et al., 28 Oct 2026, https://arxiv.org/abs/2610.39060
  - Finding: every retrieval strategy cuts within-set idea diversity by 5.6–17.9%. Sets whose ideas draw on more varied sources are more diverse (r = 0.70).
  - Use: rotate which organism or paper context the generator sees for each sample, then measure effect diversity and the novelty rate.
  - Problems 3 and 5. Effort S.
- **Ground, Iterate, Trace (CAR)**, Yu et al., 18 Nov 2026, https://arxiv.org/abs/2611.24887
  - Finding: explicit operators (bisociation, analogy and others) do not beat free-form iteration once multiple comparisons are corrected for.
  - Use: run free-form iterate-and-revise as the control before building structure-mapping or TRIZ operators.
  - Problem 3. Effort S.
- **PROMISE**, ACL ARR Oct 2026 submission, created 12 Oct 2026, https://openreview.net/forum?id=4Vbvkei4IY
  - Method: GRPO on the product of a plausibility reward and a novelty reward computed from a knowledge graph of prior work.
  - Use: our function–effect index can serve as that knowledge graph. The product reward stops the model trading validity for novelty.
  - Problem 3. Effort L. No code.

## Top 3 to implement
1. **Cross-Pollination Retrieval** (2610.25678): find less famous organisms by function with an open, Apache-2.0 retriever (problem 5).
2. **Set-level diverse ideation** (2610.22324): first an inference-time set prompt with an effect-level distance penalty (S effort); RL training later (problem 3).
3. **ClaimNov claim-level novelty** (2610.36511): drives a revise loop that only rewrites the claim that matches prior art (problems 3 and 1).

## Near-misses (checked and rejected)
- Diversity of Analogy Making in LLMs (2608.03233): finds LLM analogies come from a narrow set of domains. Relevant to problem 5, but posted 4 Aug, before the window.
- Breaking Homogeneity persona sets (2609.30492): overlaps SEPO.
- Exploratory Decoding (2612.03587, AAAI 2027): needs soft prompts on a 72B model.
- Night Science RL (2609.35706): heavy GRPO, ML ideation only.
- FlowPIE (OpenReview L4yt1ihvmb): complex, no code.
- StructSim (2609.34046): a diversity metric, not a generator.
- Scanvas (2609.34062): HCI synergy operators.
- FIG-MAC (2611.33563): no code.
- TRIZ^a (2610.04555): cybersecurity only.
- Lee et al., LLM-TRIZ (J. Eng. Des., 7 Oct 2026, doi:10.1080/09544828.2026.2741211): service domain.
- Old Ideas, Novel Problems (2610.02022): about the novelty judge (problem 1).
- AGC-Bench (OpenReview GKKkpJ5jlg) and q@Tail (OpenReview XOuR1btNyb): generic creativity benchmarks.
- X-Embedding (2610.29521): patent prior-art retrieval (problem 1).
- Mysior and Iniotakis (Res. Eng. Des., 4 Sep 2026): LLM failures on engineering design tasks (problem 2).
- Mu and Wang (IJDCI, 5 Nov 2026): a protocol study, no method to reuse.
- MindFlow, IdeaScientist, InsightPro, Learning to Ideate for Scientific Impact: ML-ideation-specific.
- Measuring Combinatorial Creativity (ICLR 2027 submission): the arXiv version is from 2025.
