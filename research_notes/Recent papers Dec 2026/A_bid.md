# A — Bio-inspired design (BID) with AI: recent papers for FLBDS

Sources searched: arXiv (search pages and API), OpenReview (ICLR 2027), Crossref (11 design and biomimetics journals plus IDETC 2026), OpenAlex and the web. Every entry was opened at a primary source. ASME pages return 403 to automated fetches, so for those the abstract was read from the Crossref DOI record, as noted.

**Overall finding:** Over the last three months, very little has been published on **BID together with LLMs**. On arXiv, no new paper combines "biomimetic/bio-inspired design" with LLMs since August. The most useful recent work comes from close neighbours: cross-domain analogy retrieval, patent retrieval-augmented generation (RAG), choosing biological models, and species recognition for the photo path. (Search tip: from Nov 2026 the J. Mech. Des. DOI prefix is 10.1002/jomd.)

---

## Ranked list

### 1. Same Problem, Different Field: Cross-Domain Solution Import via Domain-Stripped Computational Fingerprints
- Kulikowski (sole author). arXiv 2609.07595, v1 7 Sep 2026 (v2 15 Sep). Full paper at JCDL 2026 (13–16 Oct). https://arxiv.org/abs/2609.07595
- **Method and evidence:** Each paper gets one LLM call that turns it into a "fingerprint" with domain names and method names removed. The fingerprint has a free-text mechanism skeleton plus controlled facets, and similarity can be restricted to chosen facets.
  - On 109 papers covering 18 method families, cross-domain average precision rises from 0.222 (abstract text) to 0.513 (skeleton) and 0.557 (full fingerprint).
  - Trained scientific embedders score below TF-IDF on abstracts; every one improves when given the skeleton instead.
- **Code and data:** https://github.com/ErykKul/same-problem-different-field. Code Apache-2.0, data CC-BY-4.0. Runs locally with `--backend ollama --model qwen3:14b`. Data archive: doi:10.48804/W3B9WC.
- **Addresses problems:** 1, and the definition of the "far principle" source (problem 3).
- **Experiment:**
  - *Unchanged:* the 18,980-paper index, the concepts, and the judge prompt.
  - *Changed:* distil every indexed paper and every generated concept into a skeleton with facets = {function (one of the 23 needs), physical effect (one of the 77)}, then retrieve by skeleton instead of by abstract.
  - *Measured:* recall@14 of the true prior art on a planted set. Take about 50 known (including old) inventions, rewrite their wording as "new" concepts, and check whether the original is retrieved. Then measure how often the novelty verdict changes.
  - *Second use:* the same prompt can generate the "far principle" source.
- **Effort:** S–M (about 19k one-off distillation calls on the GPU node).
- **Risks:** the benchmark is small and about computation, not physical mechanisms. The physical-effect facet must be forced into the output.

### 2. Automating Cross-Domain Analogical Reasoning: a Comparative Study of Pure LLMs, Agentic Deep Research, and Retrieval-Augmented Generation for Patent Retrieval
- Schiller, Kramer, Arp, … Seibel. IDETC-CIE 2026 (DAC), DETC2026-194087. Online 8 Dec 2026. https://doi.org/10.1115/detc2026-194087 (ASME page 403; abstract read from the Crossref record).
- **Method and evidence:** compares three ways to find cross-domain analogies for a functional requirement: pure LLM, agentic web search, and RAG over patents. Experts scored usefulness, novelty and accuracy, with ablations. The pure LLM keeps landing on generic, known solutions (FLBDS problem 3). Web search drifts off-domain. Patent RAG gives the best balance, with strong factual grounding.
- **Code:** none found.
- **Addresses problems:** 1 (no patents yet), 3.
- **Experiment:**
  - Build a patent index from an open bulk source (check its licence), tagged by function and effect like the paper index.
  - (a) Add the patents to the novelty-check evidence and measure misses on the planted old-invention set from #1.
  - (b) Add a "patent-grounded analogy" generator source next to the existing five, with requirement cards, model and judge unchanged. Measure the count of concepts that are both feasible and new.
- **Effort:** M.
- **Risks:** abstract only; building the patent corpus is the main cost.

### 3. Unlocking LLM Creativity in Science through Analogical Reasoning
- Shen, Druckmann, Zou (Stanford). arXiv 2605.11258 (11 May 2026). NeurIPS 2026 poster, 8 Dec 2026 (confirmed on neurips.cc/virtual/2026/poster/152735). https://arxiv.org/abs/2605.11258
- **Method and evidence:** First, the LLM builds an analogy to a problem in another domain that shares the same relations between objects. Then it searches for solutions through that analogy.
  - Solution-diversity metrics improve by 90–173% over baselines.
  - Solutions are novel more than 50% of the time, against as little as 1.6% for baselines.
  - Four biomedical tasks were validated downstream.
- **Code:** none linked.
- **Addresses problem:** 3.
- **Experiment:** add "analogical reasoning" as a 6th source condition. Qwen2.5-72B first maps the requirement card's objects and relations onto a distant domain, then writes the concept. Requirement cards, judge and optimiser stay the same. Measure the share of concepts that match known solutions, the SAPPhIRE novelty score, feasibility votes, and the head-to-head result against "far principle".
- **Effort:** S (prompting only).
- **Risks:** "novel" there is judged by an LLM rather than checked against prior art. Wrong physics may rise as novelty rises.

### 4. From biodiversity to bioinspired design: mapping, discovering, and selecting biological models in biomimetics (PhD thesis)
- J. Zhang, Univ. Antwerp, registered 9 Nov 2026. https://doi.org/10.63028/10067/2270600151162165141 (host unreachable; abstract from Crossref). Related: Zhang, Wommer, Wanieck, B&B June 2026, doi:10.1088/1748-3190/ae7883.
- **Method and evidence:** 74k biomimetics papers contain 31,776 biological models, skewed to a few animals. The thesis proposes a phylogeny-aware selection score (data sufficiency, prior biomimetic use, phylogeny, context) and **functional atlases** (taxon × mechanism × function, flagged if biomimetics has used it). Only 6% of 257 filtration taxa and 15% of 838 attachment taxa had been used. No code seen.
- **Addresses problem:** 5.
- **Experiment:** build an atlas for each of the 23 needs from OpenAlex biology papers (not AskNature) with a prior-use count. Draw "far organisms" from rarely used taxa, keep the generator fixed, and compare with famous organisms on SAPPhIRE novelty and on memorisation (can the LLM recall the mechanism without retrieval?).
- **Effort:** M. **Risks:** reimplemented from the abstract; rare taxa have weaker mechanism evidence.

### 5. Cross-Pollination Retrieval: Finding Transferable Ideas Across Fields in Scientific Literature
- Jung et al. arXiv 2610.25678, 19 Oct 2026. https://arxiv.org/abs/2610.25678
- **Method and evidence:** a dataset mined from cross-topic citations (1,300 test queries over 26 fields; 10,573 training pairs). The best of 11 off-the-shelf retrievers gets Recall@10 0.26; fine-tuning gets 0.70; an LLM reranker gets 0.81. The gains carry over to held-out fields, AnaloBench and BRIGHT.
- **Code:** https://github.com/SeokwonJung-Jay/Cross-Pollination-Retrieval (Apache-2.0; data ODC-BY). Open Qwen3-Embedding models; no released checkpoints.
- **Addresses problems:** 1, 5.
- **Experiment:** fine-tune Qwen3-Embedding-0.6B. Use it to search biology papers by function, and as the prior-art retriever. Compare Recall@k with the current embedder on held-out FLBDS mechanism–effect pairs.
- **Effort:** M. **Risks:** citation-based pairs may not match physical-effect analogies.

### 6. Photo path: Bio-VQA (+ related species-recognition work)
- Rayeed et al., arXiv 2611.05559, 3 Nov 2026 (WACV 2027). https://arxiv.org/abs/2611.05559. Also Gardiner et al., arXiv 2612.03568, 2 Dec 2026 (location and date context aligned to BioCLIP 2; no code).
- **Evidence:** 1.86M questions on 217k images, 18 open VLMs tested. BioCLIP-2 is 0.874 accurate at class level but only **0.544 at scientific name**. Adding ecological context helps recognition, most in biodiversity-rich regions. BioCLIP 2.5 Huge is now out (Feb 2026, MIT licence, `imageomics/bioclip-2.5-vith14`). Prompt wording alone can change BioCLIP results (arXiv 2611.30642).
- **Addresses problem:** 6.
- **Experiment:** on about 200 photos of known species, compare top-1/top-5 species and genus accuracy for BioCLIP 2 and 2.5-H. Fall back to genus when confidence is low, and use EXIF location if present. Measure how often a wrong species changes the linked requirement cards.
- **Effort:** S. **Risks:** 2.5-H needs more GPU memory.

### 7. Large Language Model Collaborative Design Concept Generation: Two Empirical Studies
- Xiao, Zhang, McAdams. IDETC 2026, online 8 Dec 2026. https://doi.org/10.1115/detc2026-193574 (abstract from Crossref; journal version JMD June 2026, 10.1115/1.4072235).
- **Evidence:** GPT-5.2, Claude Sonnet 4.5 and Llama 3.2 improved each other's concepts. Novelty and variety rose, variety most.
- **Addresses problem:** 3. **Experiment:** cross-improvement passes Qwen2.5-72B → gpt-oss-120b → phi on each source. Measure SAPPhIRE novelty, known-solution rate and feasibility.
- **Effort:** S. **Risks:** novelty was rated by people; variety may rise with no gain in concepts that are both feasible and new.

### 8. Do we need a Noah's Ark to innovate? The value of biodiversity sampling for biomimetics and bioinspiration
- Broeckhoven et al., *Bioinspir. Biomim.* 21(5), 30 Sep 2026. https://doi.org/10.1088/1748-3190/aea957. Data on Zenodo (10.5281/zenodo.22827242).
- **Evidence:** micro-CT of sea-urchin spines from 177 species. **One morphotype per genus recovers about 72% of the morphospace.** Opportunistic sampling is not enough.
- **Addresses problem:** 5. **Experiment:** pick candidate organisms per need by stratified sampling (one per genus or family), not by fame. Compare the effects covered with LLM-proposed organisms.
- **Effort:** S. **Risks:** one structural case study.

---

## Near-misses (checked, not recommended)
- Xiao et al., JMD 13 Jul 2026 (10.1115/1.4072315), "directed intuition": already the basis of the "consider nature" condition; also outside the window.
- Topet & Das, IDETC 2026 (detc2026-187474): LLM vs expert novelty; rated by people, nothing reusable.
- Payne & Layton, IDETC 2026 (detc2026-194192): ecology-based power-grid recovery.
- Swapnil & Behdad, IDETC 2026 (detc2026-194235): fossil-texture motif clustering on a synthetic proxy.
- Haddad et al., IDETC 2026 (detc2026-193727): sparse-autoencoder steering of requirements writing; not BID.
- Lee et al., IDETC 2026 (detc2026-193648): TRIZ text-to-CAD, one chair case.
- Velivela et al., *Biomimetics* 15 Nov 2026 (11110832): rule-based, n=5, uses AskNature.
- Song et al., *Biomimetics* Sep 2026 (11090619): diffusion images for architecture.
- Kucukali et al., *Biomimetics* Nov 2026 (11110785): audit of biomimicry claims in architecture.
- Mysior & Iniotakis, RED Sep 2026: LLM failure modes on engineering calculations; no fix.
- Shen et al., arXiv 2608.03233 (Aug 2026, ICLR 2027 submission): LLM analogies come from few domains; no numbers, no code.
- Ni, arXiv 2610.17804 (Oct 2026), FracLearn: LLM learns principles from simulations; toy task, no code.
- Lin et al., arXiv 2611.12337 (Nov 2026): qualitative study of hallucinations as inspiration.
- Moore, "LifeDive" (Jul 2026, self-hosted PDF): species × biological-trait matrix rated by an LLM; not engineering functions.
- Reviews: Whitman & Seth (RED Oct 2026); Miano et al. (B&B Nov 2026).
- Bioinspired123D (arXiv 2603.29592, Feb 2026): too old, text-to-3D.
- Abstract not accessible, passed on to other searches: Park, AEI Sep 2026 (10.1016/j.aei.2026.105299), feasibility-aware spec configuration (problem 2); Organisciak et al., ACM Oct 2026 (10.1145/3805696.3846028), LLM persona panels for creativity scoring (problem 4).
- Jaiswal & Srinivasan, Design Science Oct 2026: novelty of prototypes, not concepts.

No paper in this area addresses problem 2 directly.

---

## Top 3 to implement
1. **Domain-stripped fingerprints** (Kulikowski, arXiv 2609.07595, Sep 2026): code runs on Qwen3-14B. Rebuild prior-art retrieval on mechanism skeletons with function and effect facets, and test on planted old inventions. (Problem 1.)
2. **Patent RAG for cross-domain analogies** (Schiller et al., IDETC 2026, 8 Dec 2026): add a patent index to the novelty check and as a generator source. (Problems 1 and 3.)
3. **Analogical-reasoning generation** (Shen, Druckmann, Zou, NeurIPS 2026): prompt-only 6th source condition, compared head-to-head with "far principle". (Problem 3.)
