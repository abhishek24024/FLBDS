# B. Automatic novelty and creativity assessment: recent papers for FLBDS (problems 1 and 4)

Sources searched 10 Dec 2026: arXiv, OpenReview (ICLR 2027 submissions), Crossref (Design Science, JMD, AI EDAM, RED, JED, Design Studies, JCISE) and the web. Every entry was opened at its arXiv abstract page, OpenReview note or Crossref DOI record. Repos and licences were checked through the GitHub and Hugging Face APIs.

## Ranked list

### 1. Old Ideas, Novel Problems: The Instability of LLM-Based Novelty Evaluation
Sternlicht et al., arXiv 2610.02022, v1 1 Oct 2026 (v3 26 Oct). https://arxiv.org/abs/2610.02022
- **Method and evidence:** Built from OpenReview papers that reviewers unanimously called novel or not novel. Across six judges, small prompt changes flip more than half the verdicts and move accuracy by over 50 points. Retrieval and extra reasoning help little, and purpose-built judges lose to the cheapest prompted baseline.
- **Code and data:** github.com/allenai/novelty-eval (Apache-2.0). HF dataset allenai/novelty-judge-bench (ODC-BY).
- **Problem:** 1, and 4 (it gives a reference-free stress test of the judge).
- **Use:** Keep the concepts and evidence fixed. Vary the framing, display order, hint and retrieval in our E5 judge. Measure the flip rate and the accuracy on their benchmark, and on our own 40 known-old and 40 known-new pairs.
- **Effort:** S. **Risk:** their data are ML research ideas, not engineering concepts, so domain transfer is not guaranteed.

### 2. AltRA-Test: An Alternative Annotator Test for LLM Judges Without Shared Annotators
Omar et al., arXiv 2611.26073, v1 19 Nov 2026 (v2 25 Nov). Also ICLR 2027 submission RUeuVDvSod. https://arxiv.org/abs/2611.26073
- **Method and evidence:** Alt-Test for sparse annotation, where raters label different items. A bootstrap swaps one human label for the LLM's and tests whether agreement in the mixed panel is non-inferior to the all-human panel. It is proved consistent at level α. On 18 LLMs and 20 datasets, about 100 items often suffice, and LLMs pass in about half the setups.
- **Code:** no repo found. The procedure is short enough to reimplement in about 100 lines.
- **Problem:** 4, and 2 (the same test applies to the feasibility judge).
- **Use:** 2–3 humans rate about 100 concepts, at least 2 raters per concept, for SAPPhIRE novelty (yes/no) and feasibility. Test whether the AI reference rater and the E5 judge can each replace one human, and report pass or fail instead of κ against the AI. Allocate items with Li et al. (arXiv 2609.31857, 25 Sep 2026, NeurIPS 2026), which requires overlap ρ ≥ 0.25 and stratified sampling.
- **Effort:** S. **Risk:** with only 2–3 raters, power is low for borderline judges, and Li et al. say these remain hard.

### 3. PAGE: Patent Assessment with LLM-Extracted Technical Feature Graphs
Anonymous, ICLR 2027 submission #42666, submitted 18 Sep 2026, public 3 Oct 2026. https://openreview.net/forum?id=9PIBnHzU1x
- **Method and evidence:** An LLM converts claims and prior-art texts into directed technical-feature graphs. Edges are typed as composition, interaction, taxonomy or property. A small GNN with frozen text embeddings feeds a Siamese head for novelty, a dual encoder for retrieval, and an MLP for classification. The paper frames novelty as "every technical feature must be covered by the prior art". It reports gains on PatentMatch and CLEF-IP. The abstract gives no numbers.
- **Code:** none visible (anonymous submission). Licence CC BY 4.0.
- **Problem:** 1.
- **Use:** The feature-coverage rule is exactly a SAPPhIRE check. Skip the GNN. Use Qwen to extract a small SAPPhIRE graph (function, physical effect, organ, input) for each concept and each retrieved document, then compute coverage by rule: novel if no document covers the pair (function, effect). Compare this with the E5 whole-text judge on the gold set from item 1, measuring accuracy and flip rate.
- **Effort:** M. **Risk:** results are unreviewed and there is no code. Extraction errors carry through to the verdict.

### 4. EGRD: Assessing Research Novelty through Evidence-Grounded Residual Decomposition
Anonymous, ICLR 2027 submission #27433, public 3 Oct 2026. https://openreview.net/forum?id=az80j8XH3L
- **Method:** The idea is split into units and matched against prior work published before it, giving a unit-by-prior support matrix. Residuals mark uncovered units and new combinations of known units. It comes with the IdeaDelta dataset.
- **Code:** none visible.
- **Problem:** 1.
- **Use:** Score each concept unit (function, effect, structure) against the retrieved papers with NLI support. Report unit-new and combination-new separately.
- **Effort:** M. **Risk:** the supervised parts need labels we do not have.

### 5. ClaimCrawl / PatEx-Gym / PatentAgentBench: the patent prior-art track
- **ClaimCrawl:** ICLR 2027 submission #55484, public 3 Oct 2026. https://openreview.net/forum?id=s8HWNwp6Mf. A dense retriever supervised by examiner claim-level citations, plus an LM reranker. It builds PAR4PC-Retrieve on a frozen corpus of more than 7M US patents. Recall@20 rises 14.4 points from reranking, 8.6 points above a tuned Qwen3-Reranker-8B. No code yet.
- **PatEx-Gym:** Wang et al., arXiv 2610.33503, 24 Oct 2026. https://arxiv.org/abs/2610.33503. Agentic prior-art search over 1M patents and 52K papers, plus a 4B agent trained on synthesized search trajectories. Repo github.com/AIforIP/PatEx-Gym has 100 tasks and a harness, with no licence file. The Patent-1M corpus is not yet released.
- **PatentAgentBench:** Hu et al., arXiv 2610.35031, 26 Oct 2026. https://arxiv.org/abs/2610.35031. MIT licence. HF PatSnap/novelty-search-bench has 80 tasks whose gold answers are examiner-cited X-type prior art.
- **Problem:** 1 (no patents in our index yet).
- **Use:** Keep the E5 judge fixed and compare two corpora: papers only vs papers plus patents. Measure known-prior-art recall on 50 concepts and the change in the "new" rate. Use the PatentAgentBench novelty tasks as an external retrieval check.
- **Effort:** M–L, mostly because of the patent data pipeline.
- **Risk:** the PatentAgentBench search backend may assume a commercial API. Chikkamath et al. (arXiv 2611.35201, 25 Nov 2026) warn that patent benchmarks with model-induced ground truth inflate scores, so evaluate CLEF-IP style with examiner citations.

### 6. evalstats: calibrated small-sample inference over LLM judges (PPI)
Arawjo et al., arXiv 2609.35815, 20 Sep 2026. https://arxiv.org/abs/2609.35815
- **Method and evidence:** Nine prediction-powered inference (PPI) tests, including rank tests, with bootstrap-adaptive power tuning that keeps PPI++ stable when the human calibration set is small. Gives recommendations for N < 100 and shows a judge at "substantial agreement" producing a spurious finding.
- **Code:** github.com/ianarawjo/evalstats (MIT for the package).
- **Problem:** 4.
- **Use:** Compare novelty and feasibility rates across our 5 concept sources (none, nature sentence, known organism, far organism, far principle). Use judge labels on all concepts plus the human labels from item 2 as the calibration set. Report PPI CIs next to judge-only CIs.
- **Effort:** S. **Risk:** Bakshi et al. (arXiv 2612.02846, 1 Dec 2026) show that the judge–human correlation caps PPI gains (about 1.5× the human votes in their case), so expect wide intervals.

### 7. Shorter entries
- **RINI: Seeing the Prior Is Not Enough** (Du et al., arXiv 2609.33284, 27 Sep 2026, https://arxiv.org/abs/2609.33284). Showing the generator the prior paper does not stop false novelty claims. RINI audits each contribution claim against evidence and revises it locally. Repair succeeds 72.2% of the time vs 39.1% for retrieve-and-revise (5 annotators, 1,080 pairs). No code.
  - Problems 3 and 1.
  - Use: make each concept state "uses effect E for function F", audit that against the index, then revise or flag it. Measure how many "new" claims survive. M.
- **Think-Probe-Respond** (Schopf et al., arXiv 2608.25660, 26 Aug 2026, EMNLP 2026 Findings; just before the window). Novelty judges collapse to "medium novel". A hidden-state probe that conditions the answer improves results by 22.3%. Haldar et al. (arXiv 2611.38282, 27 Nov 2026) show sparse-autoencoder probes on Qwen beat the judge's own stated scores.
  - Problems 1 and 2.
  - Use: train a logistic probe on gpt-oss/Qwen hidden states using the gold or human labels. Compare κ and seed stability against the 10 verbal votes. M. Risk: overfitting with few labels.
- **AGORA** (arXiv 2611.05556, 3 Nov 2026) and **JudgeFolio** (arXiv 2612.10937, 7 Dec 2026, github.com/Chao1208/judgefolio, MIT). AGORA does label-free IRT aggregation of ordinal judges. JudgeFolio weights judges for small label budgets.
  - Problem 2.
  - Use: replace majority-of-10 voting and compare κ. S.
- **Jaiswal & Srinivasan, "Development and validation of a method to assess novelty and value of prototypes in product design"** (Design Science, online 13 Oct 2026, DOI 10.1017/dsj.2026.10077, CC BY 4.0; checked through the Crossref record because the Cambridge page blocks automated access). The novelty, value and creativity metrics come from task requirements. Normalized RMSE against experienced designers is 7–16%.
  - Problem 4.
  - Use: adopt it as the rating sheet for the 2–3 human raters. S.

## Near-misses checked (do not repeat)
- Edwards et al., "AI Judges in Design", JMD 148(7) 071704: July 2026, outside the window.
- ICLR 2027 submission tg4fGQ4GNF, "What Does LLM-Judged Novelty Reward?": order reversal flips about 1 in 5 pairs. Lesson only: score both orders.
- NovCompass (ICLR 2027 submission wPHKdqHuzl): 39% of misses are retrieval failures. ML papers, no code.
- NoveltyScope (2610.22703, 50 samples), NovGauge (2609.11234), IdeaReward (2611.36487): ML-paper novelty, wrong domain.
- X-Embedding (2610.29521), Kawano et al. (2611.22270, JPO Boolean search), Zenovkin et al. (2610.01553): patent retrieval, no code or not transferable.
- SciTBERT (2610.12207): year-cutoff encoders, CC BY-NC data. Possible later option.
- Design Creativity Bench (2610.11539), Lines Are Ideas (2611.14907), Kombine (pO7UlTVbOI), q@Tail (2610.12998): not about physical-effect novelty.
- VoirDire (2611.00491), SQM (2611.00447), scoring topology (2611.26077), HRS (2610.37868), CSJE (2611.40719), 2611.39969, rubric clarification (2610.13303), WPD (lHU8bfDB8c): secondary judge methodology.
- 2611.39336, 2610.35698, 2609.07987: PPI work, too general.
- Mysior & Iniotakis, Res. Eng. Des., 4 Sep 2026: LLM engineering-calculation failures (problem 2).
- J. Eng. Des. 10.1080/09544828.2026.2728293: abstract not accessible.
- 2609.14057: withdrawn by its authors.
- 2609.24885, 2610.39060, 2611.24887, 2612.09546, 2611.09194: off-target.

## Top 3 to implement
1. **Old Ideas, Novel Problems** (2610.02022, 1 Oct 2026): use its released benchmark and perturbation protocol to measure how unstable our E5 judge is before tuning anything.
2. **AltRA-Test** (2611.26073, 19 Nov 2026), with the sparse-overlap design from 2609.31857: a statistically valid test of whether the AI reference rater can replace a human, using about 100 items and 2–3 humans.
3. **PAGE** (ICLR 2027 sub 9PIBnHzU1x, public 3 Oct 2026): use its rule that every feature must be covered, applied as a SAPPhIRE (function, effect) coverage check over retrieved papers and patents, instead of whole-text LLM verdicts.
