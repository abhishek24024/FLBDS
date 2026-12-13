# Third-party review: "Does Biology Help a Language Model Invent? A Physics-Checked Evaluation of Bio-Inspired Design"

Reviewer stance: an outside reviewer with no stake in the work, reading it as a strict conference reviewer and as a project grader. Documents reviewed: `docs/v12/paper/paper.html` and `paper.pdf` (6 A4 pages, checked by rendering the PDF), `docs/v12/paper/experiments.md`, `revision_notes.md`, `reading_list.md`. Evidence checked: `docs/v12/experiments.md`, `docs/v12/novel_concepts_reading.md`, `docs/v12/results/**`, `docs/v10/results_72b/analysis.md`, `docs/v11/MEETING_BRIEF.md`, `scripts/v12/*.py`, and the research notes. Line numbers refer to `paper.html` unless stated otherwise.

---

## 1. Summary of the work

The project builds a pipeline that names an organism from a photo (BioCLIP 2), has a language model pick an engineering requirement and one of 11 hand-written physics "design models", and uses differential evolution to set the design numbers. It then asks whether giving a language model (Qwen2.5-72B) biological inspiration helps it write free-text concepts that are both feasible and new. Five inspiration sources are compared on 23 requirements, giving 2,070 concepts. The concepts are scored by LLM judges, by a prior-art "graph" lookup over 18,980 papers, and by blinded reference ratings from an AI model (Claude), with no human raters. Pass marks were written down before scoring. No automatic measure passed its marks. The AI rater found no concept that was both feasible and new in a random 50 (one-sided 95% bound 5.8%), and none in two targeted screens of 57 and 39 flagged concepts. In the design path, the optimiser beats language-model number-setting, and showing a model an organism makes it adopt that organism's design almost every time.

---

## 2. Scores and overall verdict

| Criterion | Score (1–10) | Justification |
|---|---|---|
| Originality / novelty | 6 | The evaluation design is new for bio-inspired design (BID): a matched-distance "principle without biology" control, restated-solution negative controls, dated-invention positive controls and pre-registered pass marks. The system parts are standard, and the main finding was largely anticipated by LLM-ideation studies. |
| Significance | 5 | A useful cautionary result and a methods template. But RQ4 ("does biology raise the rate?") is left unanswered rather than answered "no", and it rests on one 2024 open generator and AI-only reference ratings. |
| Technical soundness / rigour | 5 | Exemplary pre-registration and candid failure logs. But E3/E4 cannot reach significance by design (6 base cards, minimum p = 0.031). The cards were built with the same optimiser they test. The stated unit of analysis is not the one used in the text. The reference rater is the study's own AI assistant. |
| Evaluation and statistics | 5 | Paired sign-flip tests, Holm, bootstrap, κ and the Clopper–Pearson bound are all correct where checked. Several headline numbers are pooled at run level against the declared card-level unit, a failed confirmatory test is omitted, and bootstrap intervals over 6 units are unreliable. |
| Clarity / writing (against the author's rules) | 6 | Plain and short, with a terms table, and the requirement and solution cards are named correctly. But "feasible" has several meanings, rater/reader and other terms drift, "wrong organism" and "engineered analogue" are undefined, Table 6 is overloaded, and Figure 1b is misleading. |
| Reproducibility | 6 | Code, prompts, seeds, concepts, judge outputs and every rating are in the repo. There is no licence, no pinned vLLM/open_clip versions or model revisions, the Claude version is not given, paths are hard-coded to a cluster, and some retrieval caches are untracked. |
| Related-work coverage | 4 | It misses the directly comparable LLM-ideation novelty/feasibility literature (Si et al.; Gupta & Pruthi; the ideation–execution gap; Ma et al.; Edwards et al.) and a BID paper with wet-lab validation (Luu et al. 2025). Two references are used for claims they do not make. |
| Honesty of claims | 6 | Unusually candid about failed measures, and the body says "neither is used for claims". But the title, abstract and Figure 1 overstate what was physics-checked and how general the negative result is. The AI nature and non-independence of the raters are under-disclosed, and one failed confirmatory test is left out. |

**Overall: 5.5 / 10.**

**Venue-style decision.** At a main-track venue (JMD, Design Studies, IDETC): **major revision / weak reject** as is. The work needs human expert ratings on at least the 50 random and 39 flagged concepts, honest scoping, and the fixes below. At a workshop for negative results or AI-for-design: **accept after the MUST-FIX items**.

**Estimated grade band (undergraduate/master's IP project report).** B+ to A− (about 75–82%). The engineering effort, pre-registered protocol and candid failure reporting are well above typical project level. The overclaims in the title and abstract, the two mis-citations and the under-disclosure of AI raters would cost marks with a careful grader.

**To move up one band (to A):**
1. Fix every MUST-FIX item. Most are wording; page 1 has about a third of a page of white space, and page 6 about a quarter, for the added disclosures.
2. Add even a small human check: two engineers, blind, rating the 50 random concepts plus the 39 flagged ones on the same rubric. Report human–human, human–Claude and judge–human κ.
3. Add the missing related work (S1).

---

## 3. Novelty and meaningfulness

**Is the research meaningful?** Yes, mainly as an evaluation study. It asks a question the BID-tool literature avoids: is the output both workable and new against published work? It builds controls that make "biology helps" falsifiable: the far principle with the biology removed, restated known solutions, and dated inventions judged only against earlier work. The design-path findings are modest but clear. The optimiser, not the model, sets the numbers, and models follow a shown organism blindly, which is design fixation reproduced in LLMs.

**Where the novelty lies.**

- **Method of evaluation (main contribution).**
  - The matched-distance "far principle without biology" arm. I found no BID study with this arm.
  - Negative controls (151 restated known solutions).
  - Positive controls (dated inventions judged against pre-date literature). This is conceptually close to Larraz & Corma's temporal restriction, but new for BID.
  - Judge validation against held-out ratings with pass marks fixed in advance.
  - A function × physical-effect lookup ("graph method") as a novelty test.
- **System.** Physics-model-in-the-loop design with an optimiser is standard in engineering design automation. It is new only as an addition to BID tools.
- **Finding.** "LLM concepts that look novel are known or physically wrong" is consistent with, and partly anticipated by, Si et al. (novel but less feasible), Gupta & Pruthi (novel-looking ideas are often near-copies), BioSpark (more novel, less feasible) and Ma et al. (LLM concepts less novel than crowd ones). The specific BID result, under a strict new-physical-effect definition with physics screening, is new.

**Would the negative finding be publishable?**

- **As it stands:** at a workshop. Examples are an "I Can't Believe It's Not Better" style negative-results workshop, an AI-for-science or AI-for-design workshop, or a short paper at DESIGN, ICED or DCC.
- **With human expert ratings and E3/E4 on ≥ 30 base cards:** a credible full paper at ASME IDETC (Design Theory and Methodology) or a JMD technical brief.
- **For Design Studies or AI EDAM:** it would need humans as the reference, a second generator (including a frontier model) and a prior-art search that covers patents.

**Comparison with the closest work.**

| Work | What it did | How it evaluated | What this work adds / lacks relative to it | Source (opened unless noted) |
|---|---|---|---|---|
| BioSpark (Kang et al., CHI 2025) | LLM-augmented transfer of biological mechanisms for designers | Within-subjects study with 12 participants; 2 judges (one the first author). Novelty 7.1 vs 3.9, feasibility 5.7 vs 6.8 against the baseline | **Adds:** automatic physics models, prior-art novelty, controls. **Lacks:** any human users or raters | https://arxiv.org/html/2503.09838 |
| Zhu, Zhang & Luo 2023, JMD 145(4):041409 | Fine-tuned GPT-3 BID concept generators and relevance evaluators | One project (flying car); team rating (9 usable responses per the repo notes); raters told to ignore numbers (repo notes; PDF not machine-readable to me) | **Adds:** a numeric physics check. **Lacks:** a human design team | https://arxiv.org/abs/2212.13196 ; https://api.crossref.org/works?query.bibliographic=Zhu+Zhang+Luo+Biologically+Inspired+Design+Concept+Generation (DOI 10.1115/1.4056598) |
| BioinspiredLLM (Luu & Buehler, Adv. Sci. 11(10):2306724) | LLM fine-tuned on biological-materials literature | Question answering | Different goal (knowledge QA, not concept evaluation) | Crossref record (DOI 10.1002/advs.202306724) |
| Bioinspired123D (Luu & Buehler, AI for Science 2(2):025004, 2026) | Text → Blender scripts for bio-inspired 3D geometry | Benchmark plus manual grading (320 prompts per the repo notes); some 3D prints | **Adds:** physics against requirements. **Lacks:** geometry output and fabrication | https://arxiv.org/abs/2603.29592 ; https://api.crossref.org/works/10.1088/3050-287x/ae61d1 |
| Luu et al. 2025, "Generative AI extracts structure–function relationships from plants" (not cited) | LLM agents generate bio-inspired material ideas and procedures | Human and LLM judging; **lab-tested** generated designs ("procedures, materials designs, and mechanical predictions were tested in the laboratory") | Contradicts the paper's "None checks whether an idea works". This work adds systematic controls; that one has physical validation | https://arxiv.org/abs/2508.06591 |
| Emuna et al. (BARcode), AAAI 2024 | Web-scale search engine for bio-inspiration | Usefulness for practitioners; "recover famous historical BID examples" | Not an LLM-memorisation study, so it does not support the paper's [14] citation | https://arxiv.org/abs/2312.12681 |
| Xiao, Hassan, Layton, Linsey, McAdams 2026, JMD 148(12):124501 | Directed-intuition ("think how nature solves it") prompting of LLM outputs | Not read: the publisher page returned 403; metadata only | Closest on the nature-sentence arm. The paper should state Xiao's result and compare | https://api.crossref.org/works/10.1115/1.4072315 |
| Larraz & Corma 2026, Nat. Commun. 17 | Qwen-2.5-7B restricted to pre-1936 literature tries to rediscover fluid catalytic cracking (1942); human analogical guidance ×10 | 250 trials; checks for anachronisms | Source of the dated-invention idea. It does **not** concern bio-inspired designs or memorisation, so it does not support the [16] citation as used | https://riunet.upv.es/entities/publication/ecd6352f-72dc-42d9-bab3-20c012f07778 |
| TRIZBench (Wang & Uzzi, Findings ACL 2026: "Inventive Problem Solving with LLMs: A Benchmark for TRIZ Reasoning") | Benchmark for TRIZ contradiction/principle prediction | Automatic | Supports "simple structure can beat prompting" (per the repo notes' Table 3 check). Its full title is missing from ref [17] | search listing only: https://aclanthology.org/2026.findings-acl.1798/ |
| Si, Yang, Hashimoto, ICLR 2025, "Can LLMs Generate Novel Research Ideas?" (not cited) | Over 100 NLP experts blind-rate LLM vs human research ideas | LLM ideas judged more novel (p < 0.05), slightly less feasible | The direct non-BID analogue of the paper's thesis. It must be cited | search listing only: https://arxiv.org/abs/2409.04109 |
| Si, Hashimoto, Yang 2025, "The Ideation–Execution Gap" (not cited) | 43 experts execute LLM and human ideas | After execution, LLM ideas lose their novelty and overall lead | Supports "feasibility must be checked before novelty is credited" | search listing only: https://arxiv.org/abs/2506.20803 |
| Gupta & Pruthi, ACL 2025, "All That Glitters is Not Novel" (not cited) | Experts search for prior work behind LLM-generated research ideas | 24% of 50 were paraphrased or significantly borrowed; plagiarism detectors failed | The closest precedent for the paper's "flagged-as-new concepts are known" finding | search listing only: https://arxiv.org/abs/2502.16487 |
| Ma, Grandi, McComb, Goucher-Lambert, IDETC 2023 (not cited) | LLM vs crowdsourced design concepts on 12 problems | Expert ratings: LLM concepts more feasible and useful, crowd concepts more novel | A design-community precedent on the novelty–feasibility trade-off | search listing only: https://codesign.berkeley.edu/papers/ma-llmconceptgen-IDETC |
| Edwards, Tehranchi, Miller, Ahmed, "AI Judges in Design" (JMD; arXiv 2504.00938) (not cited) | Validates VLM judges against expert raters with equivalence tests | Judge–expert vs expert–expert agreement | The right precedent for "report judge agreement next to rater–rater agreement", better than BlenderLLM [23] | search listing only: https://arxiv.org/abs/2504.00938 |
| BlenderLLM (Du et al., arXiv 2412.14203) | LLM for CAD scripts | Reports judge–human κ 0.791 next to human–human 0.883 | Correctly cited for that practice. Note the reference is **human** there, AI here | https://arxiv.org/html/2412.14203 |

---

## 4. Problems

Sorted by severity. Each item gives the location, the problem, the evidence and an exact fix. Every fix keeps the claim honest and should fit in the existing white space; the PDF has about a third of page 1 and a quarter of page 6 empty.

### MUST-FIX

**M1. "None checks whether an idea works" is contradicted by published work.**
- **Location:** abstract (line 37), "None checks whether an idea works, or whether it is new compared with published work."; §1 (line 41), "Nobody checks whether the ideas work."
- **Problem:** Luu et al. 2025 lab-tested LLM-generated bio-inspired material designs. The claim is a universal negative that the literature falsifies.
- **Evidence:** https://arxiv.org/abs/2508.06591, abstract: "LLM-generated procedures, materials designs, and mechanical predictions were tested in the laboratory". It is also listed in the authors' own notes: `research_notes/BID evaluation methods/01_ai_llm_bid_systems.md`, entry 11.
- **Fix:**
  - Abstract: "Few check whether an idea works, and none we found checks every requirement with physics equations or tests novelty against published work with controls."
  - §1: "**Feasibility is rarely checked.**"
  - §2: add "Luu et al. [new ref] lab-tested one LLM-generated material."

**M2. References [14] and [16] are cited for claims they do not make.**
- **Location:** §1 (line 41), "Language models have memorised famous bio-inspired designs [14, 16]"; §2 (line 45), "famous cases are easy because models remember them [14, 16]".
- **Problem:** Neither source says this.
  - [14] (BARcode) is a web search engine that "recover[s] famous historical BID examples" as a sanity check. It is not about LLM memory.
  - [16] (Larraz & Corma) is about rediscovering fluid catalytic cracking with pre-1936 literature. It is not about bio-inspired design.
  - The reading list itself assigns [14] to "background to solution-card retrieval" and [16] to "contrast with E3/E4".
- **Evidence:** https://arxiv.org/abs/2312.12681 ; https://riunet.upv.es/entities/publication/ecd6352f-72dc-42d9-bab3-20c012f07778 ; `reading_list.md` lines 35 and 37.
- **Fix:**
  - §1: "Famous bio-inspired designs are easy to recall: in our pilot, naming the organism put its known use in the top 5 every time (Section 5.1). A recreated design can therefore look like an invention."
  - §2: "famous cases are recovered easily, so they serve only as sanity checks [14], and rediscovery is informative only when the model is restricted to work published before the invention [16];".

**M3. Headline (1) leaves out the failed pre-registered optimiser test on the same benchmark.**
- **Location:** abstract (line 37), "it raised the share meeting every requirement from 24% to 68%"; §5.2 (line 127).
- **Problem:** The paper reports one-shot (24%) against optimiser-only (68%), but leaves out the confirmatory comparison that was pre-registered for this benchmark.
  - **Optimiser vs physics feedback was +11.1 points (95% CI −4.2 to +26.4), Holm p = 0.37, not significant.**
  - The gain came from one family (heat exchangers +86 points). It was negative for phase-change storage (−22) and radiative cooling (−19).
  - The 68% arm has 96 runs, against 144 for the others.
  - The run predates the S1 audit, which found the optimiser exploiting unphysical phase-change material properties.
  - On the choice-sensitive cards, every variant was *built* so that this same optimiser succeeds with one design model (`docs/v12/experiments.md` line 192). Comparisons of "who sets the numbers" there favour the optimiser by construction.
- **Evidence:** `docs/v10/results_72b/analysis.md` lines 13, 23 and 39–42; `docs/v12/experiments.md` lines 192 and 225–232.
- **Fix:**
  - Abstract: "(1) Language models set design numbers poorly: in one attempt 24% of designs met every requirement, with physics feedback 55%, and with an optimiser 68% (the optimiser-versus-feedback gain, +11 points, was not significant)."
  - §5.2: add "The pre-registered optimiser-versus-feedback test on this benchmark was +11 points (95% CI −4 to +26, Holm p = 0.37); the gain came from heat exchangers, and the optimiser did worse on storage and radiative cooling. The 82 variants below were selected using the same optimiser, so they favour it by construction."

**M4. The §5.2 numbers mix units of analysis, and the "no better than chance" claim conflicts with the paper's own intervals.**
- **Location:** §5.2 (line 138), "The optimiser beat physics feedback by 19–40 points in every model, while the language model's choice was no better than chance (−6 to +14 points …)".
- **Problem:** §4 (line 120) declares the base card as the unit, but these figures are pooled over variant runs. Base cards have unequal numbers of variants (P-STR-03 has 7).
  - **(d) vs (b) at base-card level:** +35.5, **+10.7 (CI −15.4 to +36.7, p = 0.53)** and +35.3. So "19–40 in every model" is wrong for Qwen3-VL-32B.
  - **(d) vs random at base-card level:** −8.7 (CI −15.4 to −2.0), +6.4 (CI 1.3 to 11.5) and **+15.7 (CI 3.3 to 30.3)**. The paper's own bootstrap intervals exclude zero in all three models, in opposite directions, so "no better than chance" is not what the data say. Bootstrap intervals over 6 units are also anti-conservative.
- **Evidence:** `docs/v12/results/analysis_fair.json`, `E3_E4.*.pairs`, "base" entries.
- **Fix:** "Over the 6 base cards, the optimiser beat physics feedback by +35, +11 and +35 points (7B, 32B, 72B). The language model's choice was worse than a random compatible model for the 7B (−9 points) and better for the 32B and 72B (+6, +16). With 6 base cards no sign-flip test can reach p < 0.031, so none survives Holm, and bootstrap intervals over 6 units are unreliable."

**M5. The main negative result is stated more broadly than the evidence supports.**
- **Location:** abstract (line 37), "(3) No concept was both feasible and new"; §5.4 heading (line 143), "No concept is both feasible and new"; line 155, "which bounds the true rate below 5.8%".
- **Problem:**
  - Only about 146 of 2,070 concepts were examined: 50 random, 57 and 39 targeted, with some overlap.
  - "New" means a new *physical effect* for the function. That bar excludes application-level novelty; most patents and the paper's own "incremental inventions" would fail it. The blind second reading listed 5 possible application-level gaps (`results/n39/review.md` lines 23–30), which the paper omits.
  - For the 50, the AI rater judged prior art from memory, with no search (`docs/v12/experiments.md` line 396).
  - The bound is therefore on what this rater would call feasible and new, not on the "true rate". The arithmetic itself is right: 1 − 0.05^(1/50) = 5.8%.
- **Fix:**
  - Abstract: "(3) We found no concept that was both feasible and new, where new means using a physical effect not previously used for the function: none of 50 randomly sampled concepts as rated by an AI rater (one-sided 95% upper bound 5.8% for that rating), and none of the 39 our best automatic measures flagged."
  - §5.4 heading: "5.4 We found no concept that is both feasible and new (RQ4)".
  - Line 155: "…which bounds the rate at which this rater would call a concept feasible and new below 5.8% (one-sided 95%, Clopper–Pearson)."
  - §5.6, add: "The second reading noted five possible application-level gaps (a known effect on a product where it may not yet be published), none a new effect."

**M6. The AI raters and their independence are under-disclosed.**
- **Location:** abstract (line 37), "validated … against blinded ratings" and "κ … 0.76 between two raters"; §4 "Reference ratings" (line 119); §5.6 (line 175), "a second reader".
- **Problem:**
  - (a) The abstract never says the raters are AI.
  - (b) §5.6's "second reader" is an AI agent (`novel_concepts_reading.md` line 106: "A separate reviewer agent").
  - (c) The Claude model and version are not given.
  - (d) The reference rater is the same AI assistant that wrote the protocol, set the pass marks, wrote the physics questions ("the five ways a mechanism fails in my ratings so far", `docs/v12/experiments.md` line 601) and analysed the results. It is blind to source but not to the hypotheses.
  - (e) κ 0.76 is between two instances of one model with one rubric. It is an upper bound on consistency, not a human reliability reference, so "as BlenderLLM reports judge–human next to human–human" is not like for like.
  - (f) For the 60-concept E5 sheet, the rater had already seen the titles of the 31 judge-passed concepts, one of which is on the sheet (`docs/v12/experiments.md` line 396).
- **Fix:**
  - Abstract: "…against blinded ratings by an AI model (no human raters) …" and "…κ = 0.54, against 0.76 between two instances of the AI rater."
  - §4, replace the second and last sentences of "Reference ratings" with: "An AI rater (Claude [version], from a different developer than every generator and judge) rated shuffled concepts blind to their source and judge scores. It is also the assistant that designed the protocol and the physics questions, so it is not independent of the study, and before rating the first sheet it had seen the titles of the 31 concepts both judges passed (one is on that sheet). A second Claude instance, in a fresh context with only the sheet and rubric, rated the same 100 held-out concepts (κ = 0.76). This is agreement between two copies of one model, an upper bound on consistency rather than human reliability."
  - §5.6: "a second reader (a separate AI agent), blind to the flags …".

**M7. The title, Figure 1b and Table 1 overstate what was physics-checked and validated.**
- **Location:**
  - Title: "A Physics-Checked Evaluation".
  - Figure 1b (line 97): the text "both checks validated (5.5)", and both checks drawn in the "calculation or check" colour.
  - Table 1 "This work" row (line 52): "every requirement" and "yes, with controls".
- **Problem:** The innovation result (E5) uses LLM judges, not physics equations, and none passed validation (Table 6). The figure says the opposite, and its colours present LLM judges as calculations. Physics equations check only the design path (11 known design models, 4 of them audited).
- **Fix:**
  - Subtitle: "An Evaluation of Bio-Inspired Design with Physics Models, Prior-Art Search and Blinded Ratings".
  - Figure 1b: draw "Physics check" and "Novelty check" with the language-model style. Retitle them "Physics judge (language model)" and "Novelty: judge or paper lookup". Replace "both checks validated (5.5)" with "both tested against pass marks; neither passed (5.5)".
  - Table 1, "This work": "Checks the physics" → "every requirement (design path); judged (concepts)"; "Novelty …" → "measured with controls; no measure passed"; "Evaluation" → "automatic, with controls, ≥ 3 seeds; blinded AI reference ratings".

**M8. §5.6 quotes counts that their source says not to quote, and one count is wrong.**
- **Location:** §5.6 (line 175), "The first found 23 of the 39 physically wrong … and 9 sound"; line 185, "seven shape-memory-alloy grips with nothing to grip".
- **Problem:**
  - The first reading's source says: "This is an opinion, not a measurement … The prior art named below is cited from memory and has not been checked … Do not quote these counts as results" (`novel_concepts_reading.md` line 5). The paper quotes them as results.
  - "Seven" is not supported.
    - The blind reading lists seven SMA concepts, but two are not grips: #9 is a wind-blade surface and #13 a radome coating (`results/n39/review.md` line 19).
    - SMA grip concepts number 4 (#11, #26, #30, #39), or 5 with the magnetic-shape-memory gripper #10.
    - The first reading says 4 to 5 (`novel_concepts_reading.md` lines 32 and 68–73).
- **Fix:**
  - "The first reading, by the rater who knew the flags and cited prior art from memory, found 23 of the 39 physically wrong or far too weak and 9 sound and inside their brief; the second, blind and web-searched, found 17 and 6."
  - "(four shape-memory-alloy grippers and one magnetic-shape-memory gripper, none holding a flat surface)".

**M9. The source comparisons rest on measures the paper itself declared invalid.**
- **Location:** §5.4 (line 144), "No source differed"; §6 (line 188), "a far organism did no better than its principle without biology"; §8 (line 196), "did not produce new and workable engineering concepts".
- **Problem:** The judge measure failed its own checks (κ 0.16; controls pass at the same rate), and the rater has 10 per source. The second half of RQ4 ("does biology raise that rate?") is therefore **unanswered**, not answered "no". The main protocol says exactly this: "So no 'new design' claim is made, and no source effect is claimed. The numbers below are description." (`docs/v12/experiments.md` line 364).
- **Fix:**
  - §5.4: "Because the judges failed their checks, these comparisons are descriptive: far organism against none was +1.2 points (95% CI −0.7 to 3.4; Holm p = 1.0), and with pass rates near 1.5% only differences of several points could have been detected."
  - §6: "…and we could not detect any effect of biology: an organism steered the model toward its known use, and no measure we could trust separated a far organism from its principle without biology."

**M10. The validation-set counts double-count 60 ratings.**
- **Location:** §4 (line 120), "175 development and 160 held-out ratings".
- **Problem:** The 160 held-out = 60 (E5-R3) + 100 (E5-P). The same 60 are part of the 175 development ratings of E5-P: 115 + 60 = 175 (`results/p/physics_check.json`: dev 175, heldout 100; `docs/v12/experiments.md` line 613). There are 275 unique ratings in all, not 335.
- **Fix:** "275 blinded ratings: 115 for development, 60 held out for the novelty measures (then reused for developing the physics check), and 100 fresh held out for the physics check."

**M11. A claimed control is never defined or reported.**
- **Location:** §1 (line 42), "with controls earlier studies lacked: a wrong organism, …".
- **Problem:** No reported experiment has a "wrong organism" arm. The planned matched/wrong-organism E4 was discarded for answer leakage (`docs/v12/experiments.md` line 204), and E5 has none. The term appears nowhere else in the paper.
- **Fix:**
  - Either: "…controls earlier studies lacked: an organism that points to the wrong design model (E4), the same principle with the biology removed, …".
  - In that case, also report in §5.3 that when the shown organism's design model could not meet the requirement, the 32B and 72B models still chose it 96–100% of the time.
  - Or delete "a wrong organism,".

### SHOULD-FIX

**S1. Missing related work.**
- **Location:** §2 (line 45).
- **Problem:** The closest non-BID evidence is absent: Si et al. 2024/ICLR 2025 (more novel, slightly less feasible); the ideation–execution gap (2025); Gupta & Pruthi (ACL 2025, novel-looking ideas borrowed); Ma et al. (IDETC 2023); Edwards et al. (AI judges in design, equivalence tests); Luu et al. 2025 (lab-tested BID); Jansson & Smith 1991 (design fixation, the phenomenon E4 reproduces).
- **Fix:**
  - Add to §2: "Outside BID, LLM research ideas were rated more novel but slightly less feasible than experts' [Si 2024], lost that lead once executed [Si 2025], and a quarter were found to borrow substantially from existing papers [Gupta 2025]; LLM design concepts were rated more feasible but less novel than crowd concepts [Ma 2023]; and AI design judges have been validated against experts with equivalence tests [Edwards]."
  - In §5.3, add "(design fixation [Jansson & Smith 1991])".
  - To save space, merge [12] into the Table 1 row only, and shorten the reference format.

**S2. Two citations are stronger than their sources.**
- **Location:** §1 (line 40), "ideas rated higher in novelty [5, 6, 9]"; §2 (line 45), "novelty gains rarely come with feasibility gains [8–10]".
- **Problem:**
  - Keshwani [5] found a borderline difference in *computed* SAPPhIRE novelty (Wilcoxon p = 0.051), not rated novelty, and no difference in highly novel concepts.
  - Fu [8] found far analogies *lowered* both novelty and quality.
- **Evidence:** `research_notes/BID evaluation methods/02_classical_tools_and_design_studies.md` lines 337–340 and 479–481.
- **Fix:**
  - "…produce ideas of higher novelty [6, 9] (borderline in [5])".
  - "novelty gains rarely come with feasibility gains [9, 10], and distant examples can lower both [8];".

**S3. The style failure of the known-solution control is not reported.**
- **Location:** §5.4 (line 144) and Table 6 (lines 160–170).
- **Problem:** The control is distinguishable from generated concepts by content (style AUC 0.668; 0.768 with requirements matched). This fails its pass mark and weakens "1.5% vs 1.3%". The experiments file reports it; the paper drops it.
- **Fix:** Add a Table 6 row: "Controls told apart from concepts by wording (AUC) | ≤ 0.65 | 0.668 (fails)". Add to §5.4: "The restated solutions remain distinguishable from generated concepts by content (AUC 0.67–0.77), so this control is weaker than intended."

**S4. The same-family judge is not disclosed.**
- **Location:** §5.4 (line 144).
- **Problem:** Qwen3-VL-32B judges the outputs of Qwen2.5-72B, a model from the same family. The protocol says so (`docs/v12/experiments.md` line 338); the paper does not.
- **Fix:** "(Qwen3-VL-32B is from the generator's model family)".

**S5. §5.3 compares unmatched arms and misreads results that follow from construction.**
- **Location:** §5.3 (line 141).
- **Problem:**
  - "41–52% with one organism" is set against "51–59% with engineered analogues", but the analogue arm shows **both** analogues. The matched comparison is both organisms (45–53%) against both analogues (51–59%).
  - About 50% for one organism is mechanical: sources were chosen blind to the answer, so obeying the organism succeeds half the time by construction.
  - "No source helped" hides two things. The nature sentence was +6 points in the 72B over base cards (CI 1.5 to 11.2, sign-flip p = 0.125). One organism *hurt* the 72B (−13 points, CI −24 to −3).
- **Evidence:** `analysis_fair.json`.
- **Fix:** "Feasible designs were 44–64% with no source, 42–70% with the nature sentence, 45–53% with both organisms and 51–59% with both engineered analogues. Because each organism points to one of the two design models, a model that follows it succeeds about half the time by construction; one organism lowered the 72B's rate by 13 points, and the nature sentence raised the two larger models' rates by about 6 points, neither significant over 6 base cards."

**S6. The limitations on E3/E4 are incomplete.**
- **Location:** §7 (line 193).
- **Problem:**
  - Half the E3/E4 base cards (P-STR-01 to P-STR-03) use the lattice and honeycomb design models. Both are among the 7 unaudited models.
  - The variants were selected with the optimiser under test.
- **Fix:** Add: "Three of the six E3–E4 base cards use unaudited design models, and all 82 variants were selected with the same optimiser that E3 evaluates."

**S7. The audit is described as more independent than it was.**
- **Location:** §5.2 (line 138), "An audit of four design models against detailed calculations".
- **Problem:**
  - For 3 of the 4 models, the "detailed calculation" is the project's own earlier numerical scorer (`docs/v12/experiments.md` lines 690–693). Only the reflector has an independent transfer-matrix check.
  - The pre-fix counts (241 of 498) are not in any results file. `s1_audit_summary.json` holds only post-fix numbers.
- **Fix:** "…against more detailed calculations (an exact optics calculation for the reflector; the project's earlier numerical scorer for the three thermal models) …". Also commit the pre-fix audit output.

**S8. The morpho example predates the reflector fix.**
- **Location:** §3 "Design path" (line 105).
- **Problem:**
  - The example comes from the v11 pilot (`docs/v11/MEETING_BRIEF.md` lines 51–55). That pilot ran before S1 replaced the quarter-wave reflector equations, which gave 241 false passes in 498.
  - "11 layer pairs of about 57 nm" leaves out that the two layers have indices 1.92 and 2.16, and so are not quarter-wave.
- **Fix:** Re-run the example with the transfer-matrix design model and report its numbers. Or write: "…the optimiser's design (11 pairs of 57 nm layers, n = 1.92 / 2.16) met every requirement under the pilot's approximate equations (peak 4 nm from 470 nm, reflectance 0.82)."

**S9. The paper describes a system change that the code does not contain.**
- **Location:** §5.2 (line 138), "The system therefore optimises every compatible design model".
- **Problem:** The protocol says "Recommended change (not yet made in the code)" (`docs/v12/experiments.md` line 221). A grep finds the "both optimised" arm only in `scripts/v12/analyse_v12_fair.py`. §3 also still has the language model choosing the design model.
- **Fix:** "The system should therefore optimise every compatible design model instead of asking the language model to choose." Or implement the change and update §3 and Figure 1a.

**S10. E1 has caveats the paper drops.**
- **Location:** §5.1 (line 124).
- **Problem:**
  - BioCLIP 2 is trained at scale on data that likely includes iNaturalist.
  - The correct name is always in the candidate list.
  - p = 0.018 is uncorrected and exploratory.
  - All three caveats are in the experiments file, not the paper.
- **Fix:** Add "(exploratory; the right name was always among the candidates, and the recognition model may have been trained on these iNaturalist photos)."

**S11. Terminology breaks the author's own rules.**
- **Location:** throughout.
- **Problem:**
  - (a) "Feasible" appears as: all requirements met (designs); "fully feasible" (2); "physically valid" (≥ 1, Table 6); "sound" (§5.6); "works"; "buildable".
  - (b) "Rater" is defined as producing blinded ratings, but §5.6 uses it for an unblinded reading and introduces "reader".
  - (c) "Engineered analogue" is never defined.
  - (d) The "nature sentence" is two different sentences: E4 "think about how nature solves this"; E5 "Before proposing concepts, consider how organisms in nature solve this kind of problem, and let that guide you." (`scripts/v12/e5_generate.py` line 129).
  - (e) "Solution card" is defined but never used in the methods, although the E5 organism sources *are* solution cards (organism, structure, mechanism).
- **Fix:**
  - Add to Table 2: "Physically valid: rated 1 or 2". Then use only "feasible (2)" and "physically valid", and drop "sound/works".
  - Use "rater" for every rating and say "unblinded" where it applies.
  - Define "Engineered analogue: the same physical effect described from an engineered product, at the same length as a solution card."
  - Give both nature sentences in Table 3.
  - In Table 3 E5, write "a known organism's solution card" and "a far organism's solution card".

**S12. Table 6 is overloaded and mislabels its denominators.**
- **Location:** Table 6 (lines 159–171).
- **Problem:**
  - Two tables are merged with colspans, and the J and G columns mix two experiments.
  - "6.7%" is over all 2,245 concepts and "90.9%" over 175 controls and dated inventions (`physics_check.json`), yet both sit under "Physics check, 100 held-out concepts".
  - The caption says "judge: gpt-oss-120b", but J uses two judges.
- **Fix:** Split it into Table 6a (novelty: 4 rows plus the AUC row) and Table 6b (physics: 4 rows). Give denominators: "1 of 5", "4 of 46 (8.7%)", "3 of 46 (6.5%)", "1 of 151 (0.7%)", "6.7% of 2,245", "159 of 175 (90.9%)". Caption 6b: "judge: gpt-oss-120b".

**S13. One count understates the disagreements behind κ = 0.54.**
- **Location:** §5.5 (line 172), "of the 65 valid ones it failed 8".
- **Problem:** κ = 0.54 counts 3 undecided valid concepts as failures as well. Recomputed: agreement 79/100, so 11 of the 65 were not passed.
- **Fix:** "of the 65 valid ones it failed 8 and left 3 undecided".

**S14. The abstract omits that no automatic measure passed.**
- **Location:** abstract (line 37).
- **Fix:** Add "No automatic novelty or physics measure passed its pre-set marks."

**S15. paper/experiments.md, E5 "Kept fixed", misdescribes the prior-art pool.**
- **Location:** `paper/experiments.md` line 153.
- **Problem:** It says "a prior-art pool collected before generation (14 papers per concept)". Only 10 papers per concept come from the pre-collected pool; 4 are retrieved from Crossref per concept after generation (`docs/v12/experiments.md` line 335).
- **Fix:** "a prior-art pool collected before generation (10 papers per concept) plus 4 papers per concept from Crossref".

**S16. paper/experiments.md, E5-R inference, contradicts its own table.**
- **Location:** `paper/experiments.md` line 216.
- **Problem:** "J keeps calling known designs new" contradicts the table above it, where J with both judges scores 8.7% (a pass).
- **Fix:** "J with gpt-oss alone calls 30% of known designs new; J with both judges passes that check but finds only 1 of 5 new-effect inventions."

**S17. Reproducibility gaps.**
- **Location:** repository.
- **Problem:**
  - No LICENSE file.
  - `pyproject.toml` pins neither vLLM nor open_clip, and `uv.lock` is untracked (git status).
  - No Hugging Face revisions for Qwen2.5-7B/72B, Qwen3-VL-32B, phi-4, gpt-oss-120b or BioCLIP 2.
  - The Claude version is not given.
  - Cluster paths are hard-coded (e.g. `scripts/v12/e1_bioclip.py` line 21).
  - Retrieval caches (`.scratch/e5_*crossref_cache.jsonl`, `.scratch/e5_with_prior_art.jsonl`) are untracked.
- **Fix:**
  - Add a licence, a `docs/v12/REPRODUCE.md` listing model revisions, the vLLM version, GPU type and the command per experiment, and the Claude model string.
  - Commit `uv.lock` and the retrieval outputs the scores depend on.

**S18. reading_list.md has several errors.**
- **Location:** `reading_list.md` lines 11, 36, 37, 35 and 52.
- **Problem:**
  - Line 11 says Sarkar & Chakrabarti teach that "new at the action level is weak". In the SAPPhIRE 0–7 scale, action is the *highest* level (7). That scale is Srinivasan & Chakrabarti [3] as operationalised by Keshwani [5].
  - Line 36 puts [15] at E5, but the paper cites it at E4.
  - Lines 35 and 37 give roles for [14] and [16] that differ from how the paper uses them (see M2).
  - Line 52 says the design model "sets the numbers in E3"; the optimiser does.
- **Fix:**
  - Line 11: "Degrees of novelty on SAPPhIRE: new at the action (function) level is highest; a new physical effect for the same function is level 3 [3, 5]."
  - Fix the other rows to match the paper.

**S19. docs/v12/experiments.md, S1, miscounts the unaudited models.**
- **Location:** `docs/v12/experiments.md` line 697.
- **Problem:** "the other six design models" lists seven, and 11 − 4 = 7.
- **Fix:** Change "six" to "seven".

**S20. The causal explanation in the Discussion is untested.**
- **Location:** §6 "Why no innovation" (line 188).
- **Problem:** "The generator writes mechanisms it has read about … the effects nobody has used for a job usually cannot do it" is presented as an explanation, but nothing tested it.
- **Fix:** Begin with "Our hypothesis is that…", and change "In our data" to "In the samples we rated".

**S21. The conclusion overgeneralises.**
- **Location:** §8 (line 196).
- **Problem:** "as given to a language model today" generalises from one 2024 open-weight model and one prompt. "The parts that worked had no language model: species recognition" is inaccurate, because BioCLIP 2 is a contrastive image–text model.
- **Fix:** "Biology, as given in one prompt to one open-weight 72B model, …" and "The parts that worked used no generative language model: …".

**S22. revision_notes.md claims checks that were not done.**
- **Location:** `revision_notes.md` lines 15 and 43.
- **Problem:**
  - "Every number is given with its denominator" is false. For example, 24%/55%/68% (144/144/96 runs), all of Tables 4 and 5, and 8.7%/6.5% have no denominators.
  - "Linsey's scale is cited through Vandevenne" is outdated now that [22] is cited.
- **Fix:** Correct both lines after S12.

**S23. The 57-concept screen was unblinded and partly uses inconsistent labels.**
- **Location:** §5.4 (line 155).
- **Problem:** `e5_ratings_claude_qwen_candidates.csv` shows concept IDs that include the source (e.g. `P-ADH-03/NONE/0/3`). The rater knew they were flagged and judged prior art from memory.
- **Fix:** "Of the 57 concepts … (rated unblinded, prior art from the rater's memory), …".

### NIT

- **N1. References are incomplete.**
  - [10]: add "Kang, Lin, Chen, Hong, Martelaro, Kittur … doi:10.1145/3706598.3714053".
  - [11]: add "145(4):041409, doi:10.1115/1.4056598".
  - [13]: give the full title "Bioinspired123D: generative 3D modeling system for bioinspired structures".
  - [15]: add "148(12):124501".
  - [16]: add "17, doi:10.1038/s41467-026-70873-7".
  - [17]: "Wang, Uzzi. Inventive problem solving with LLMs: a benchmark for TRIZ reasoning (TRIZBench). Findings of ACL 2026".
  - [5]: issue "28(10–12)".
- **N2.** Table 3, E1, omits the fourth identifier (recognition model, then the language model decides), which §5.1 reports.
- **N3.** Name the bound "one-sided 95% Clopper–Pearson" and the test "exact paired sign-flip".
- **N4.** For readers with no context, gloss on first use: "held-out (not used to build the measure)", "κ (agreement beyond chance; 1 is perfect)", "Holm (correction for several tests)".
- **N5.** Table 2 "Feasible" uses "design path" before Figure 1 defines it. Move Figure 1 above Table 2, or say "in the design path (Figure 1a)".
- **N6.** The abstract says "Automatic physics judges agreed … κ = 0.54". That is gpt-oss alone (Qwen 0.44). Use the singular, "The best automatic physics judge".
- **N7.** `paper/experiments.md`: E2 and C1 lack "Compared by" and "Input → output" rows. E4 lists "language model" under fixed, but 3 models are compared; write "for each of 3 language models".
- **N8.** Table 5's header "same as known work" should use the Table 2 vocabulary: "identical to prior art (novelty 0)".
- **N9.** Page 1 is about a third empty because Table 1 is pushed to page 2 by `break-inside: avoid`. Use that space for the M5–M7 additions.

---

## 5. What I verified and found correct, and what I could not check

**Verified correct, by recomputation or by tracing to files:**

- **E1:** 96.7 / 84.0 / 91.1 / 77.8 / 83.1 / 61.3 / 61.8 / 50.9%, and −6.6 points (CI 1.9–12.2, p = 0.0176) (`analysis_fair.json`). **E2 pilot:** 64/100/98, 52/79/80, 71/100/97 (`docs/v12/experiments.md`).
- **E3 (Table 4):** every cell matches `analysis_fair.json`, including the fixed rule at 45/82 = 54.9%.
- **E4:** all ranges (44–64, 42–70, 41–52, 51–59). Adoption of the shown organism's design model: 96.0–100% for the 32B and 72B; 77.4–79.6% for the 7B.
- **Thermal benchmark:** 24.3 / 54.9 / 67.7%, and Holm p = 3×10⁻⁵ for feedback vs one attempt (`docs/v10/results_72b/analysis.md`).
- **E5:**
  - Per-source rates (0.97 / 1.69 / 1.21 / 2.17 / 1.45%); 1.5% overall; controls 1.32% (2 of 151).
  - κ 0.162; far vs none +1.2 (−0.7 to 3.4); Holm p = 1.0 for all three (`e5_analysis.json`).
  - Rater counts 6/5/4/7/1/10 and 0 feasible and new; all 5 novel concepts physically wrong (`e5_claude_vs_judges.json`).
  - The 57-concept screen: 42 / 10 / 5 (counted in the CSV).
- **Clopper–Pearson:** 1 − 0.05^(1/50) = 0.0582, so 5.8% is correct.
- **E5-R3:** 1 of 5 / 2 of 5 (3 undecided); 0 / 0; 8.7% / 6.5%; 0% / 0.7%; 18,980 papers (`docs/v12/experiments.md` E5-R3).
- **E5-P:**
  - κ 0.541 (CI 0.36–0.70), old check 0.383, rater–rater 0.756 (0.63–0.88), flip rate 6.73%, and 90.9% = 159/175 (= 138/151 + 21/24) (`physics_check.json`).
  - I re-derived κ 0.54 from "passed 10 of 35, agreement 79" with 3 undecided counted as fails.
- **C1:**
  - Works-or-not agreement 27/39, κ recomputed as 0.398. Counts 23/9 and 17/6. 34 with cited prior art, 5 unsure.
  - The Table 7 physics scores match `n39/review.csv` and `novel_concepts_reading.md` through `n39/key.json`.
- **S1:** 4,400 designs (1,200 + 800 + 1,200 + 1,200); post-fix 1 false pass (`s1_audit_summary.json`).
- **References that exist as stated:** [2], [5], [7], [9], [11], [12], [13], [15], [16], [18], [19] and [23] (Crossref, arXiv or the publisher), plus [1], [4], [6], [8], [20], [21] and [22] as standard references. [10] BioSpark: 12 participants, 2 judges, novelty 7.1 vs 3.9, feasibility 5.7 vs 6.8, opened. [23] BlenderLLM: κ 0.791 vs 0.883, opened.
- **Compliance with the author's rules:**
  - The PDF is exactly 6 A4 pages including references.
  - "Requirement card" and "solution card" are used as named.
  - The known transfer (morpho) is explicitly not presented as innovation (§4, line 118).
  - The experiments file is separate and mostly in the required "function" format.

**Could not check:**

- **The SHA-256 commitments of the ratings and their timing relative to the comparisons.** I had no shell to hash files or read git history.
- **Full texts that were inaccessible.** Xiao et al. 2026 (publisher 403; only the Crossref metadata was read). Zhu et al. 2023 (the PDF was not machine-readable; the "9 raters" and "ignore numbers" points rest on the repo notes). TRIZBench, where I saw only the search listing; "simple methods beat prompting" rests on the repo notes' Table 3 check. Bioinspired123D's "320 prompts graded by hand" (the arXiv abstract does not state it; it rests on the repo notes).
- **Re-running any GPU stage, or the design-model physics itself.**
- **The second AI reviewer's 34 prior-art citations.** I did not verify them individually; the first reading also says it did not re-check them.
- **The contents of `.scratch/`, which I did not open as instructed.** I note only from git status that it holds untracked retrieval files.
