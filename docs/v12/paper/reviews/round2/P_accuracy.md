# Accuracy check: docs/v12/paper/experiments.html

Sources used: docs/v12/experiments.md (protocol and log), docs/v12/paper/experiments.md, docs/v12/results/ (analysis_fair.json, e5_analysis.json, n39/review.csv), docs/v12/novel_concepts_reading.md, docs/v10/results_72b/analysis.md, docs/v10/findings_log.md, flbds/v10/families.py, scripts/v12/{r_common.py, r_gpu.py, r_gpu_job.sh, p_gpu_job.sh, run_e3_e4_blind.py, e5_prior_art.py}, paper.html, Crossref and research_notes/BID evaluation methods/. I did not open reviews/ or third_party_review.md.

## 1. Numbers

**Matched (source in brackets).**
- Terms: 77 effects, 11 design models [experiments.md E5-R3, S1].
- E1: 150 photos, 52 species, 181 names; 84.0/96.7, 77.8/91.1, 61.3/83.1, 50.9/61.8; −6.6 genus (CI 1.9–12.2, p = 0.018) [analysis_fair.json E1].
- E2: 22 organisms, 5 suggestions; 64/100/98; 71/100/97 [experiments.md E2 pilot].
- E3 Part A: 48 cards (12 × 4); 144/144/144/96 runs; 24.3/54.9/66.0/67.7; +31 (Holm p = 3×10⁻⁵); +11 (CI −4 to +26, p = 0.37); matched organism +2.8 (p = 0.56); every optimiser failure was a screen-pass/eval-fail (49/144, 31/96) [v10 analysis.md, findings_log.md].
- E3 Part B: 6 base cards, 82 variants; every cell of the table; base-card (d)−(f) = −8.7, +6.4, +15.7, giving "9 worse, 6 and 16 better" [analysis_fair.json].
- E4: every cell; organism followed 96.0–100% (32B/72B) and 77.4–79.6% (7B) [analysis_fair.json, chose_model_of_the_shown_organism].
- E5: 23 cards, 7 domains (ADH, FLD, MT, OPT, STR, THM, WET); 2,070 = 414 × 5; 151 controls; 14 papers; 1.0/1.7/1.2/2.2/1.4/1.3%; κ = 0.16; 0 of 10 per row; 5.8% bound; 57 → 42/10/5 [e5_analysis.json, experiments.md].
- E6: 18,980 papers; 1/5 and 2/5; 0 and 0 of 10; 4/46 (8.7%) and 3/46 (6.5%); 0/151 and 1/151 (0.7%); AUC 0.668; 1973–1997 [experiments.md E5-R3].
- E7: 100 held-out; 10 votes; κ 0.38/0.54; 0.76; 6.7%; 2.8%; 90.9% (159/175); 10 of 35, 8 of 65; Qwen 16 of 35; gpt-oss "Reasoning: low" [experiments.md E5-P, r_gpu.py line 68].
- Close reading: 39 = 14 + 29 − 4; 23/9 (first reading); 17/6 (second reading: physics 0 = 17; valid and brief "yes" = 6); 34 cited; κ 0.40 (agree 27/39) [novel_concepts_reading.md, n39/review.csv].
- Audit: 4,400 designs (1,200 + 800 + 1,200 + 1,200 = 11 cards × 400); 31/33; 241/498; after the fixes 0 and 1; 7 of 11 not audited; three later faults unfixed [experiments.md S1, paper/experiments.md].

All of these also agree with paper.html.

**Mismatched or imprecise.**
- E6 text says G "failed because three old inventions … stayed undecided". In fact G failed three held-out rows: new-effect, the shared physics check (κ 0.26) and wording AUC (0.668) [experiments.md E5-R3: "G fails three rows (new-effect, physics, style)"]. The HTML's own table marks G's AUC red.
- E3 Part A says "48 heat-transfer requirement cards". F_MEM is "plastron membrane gas diffusion" (passive oxygen supply) [flbds/v10/families.py line 7], so 12 of the 48 are mass transfer. paper.html §5.2 has the same wording.
- E6 says G's 18,980 papers are "from Crossref". 2,202 are the OpenAlex pool (IDs W…) and 16,778 come from Crossref [r3/r_graph_papers…jsonl; e5_prior_art.py]. paper.html §5.5 says the same.
- E6 says the rewrite is "about 30 words". `how_it_works` is 25–30 words, but the template also has title, function, effect and parts fields (up to about 55 words in all) [r_common.py rewrite_prompt]. This is minor and matches paper.html.
- Header says the language-model condition was repeated "3 times (4 in E3–E4)". E3 Part A used 3 seeds (and OPTONLY 2) [findings_log.md].

**Could not verify.** That the heat-exchanger and radiative audits "reused the same equations". S1 only names the "earlier numerical scorer"; the HTML agrees with paper.html. Also the 16/17-point split of the 7B "77–80%" (found 77.4/79.6, which matches).

## 2. Descriptions of what was kept, changed and measured

- **"Same in every experiment" overstates.** E3 Part A uses Qwen2.5-72B, not Qwen3-VL-32B, in the design path. E3 Part B and E4 vary three language models. Judges differ by experiment, and the E2 judge (Qwen2.5-72B, keyword level) is not listed. "Shared settings (unless stated)" would be accurate.
- **E3 Part A, "The optimiser's further +11 points".** OPT is "1 LLM sample → DE optimiser … seeded by it" [findings_log.md]: a one-shot design, not the feedback design. The +11 is OPT against feedback, not a gain added on top of feedback. Note that the protocol table in docs/v12/experiments.md ("Physics feedback, then optimiser") is itself wrong on this point; the HTML row label is right.
- **E3 Part B "Shows".** The "−9, +6, +16" figures are base-card means, but the table above shows pooled rates, from which a reader gets −6, +8, +14. Say "over the 6 base cards". "No difference can be significant" is true only after Holm (the minimum p is 0.031 before correction).
- **E3 Part B "Kept the same" lists "3 language models".** These are a factor (the columns), not a constant. The same applies in E4.
- **E6 table row "Concepts the rater judged known".** The set is concepts judged known *and physically valid* [experiments.md; paper.html Table 6].
- **Close reading, "actuator mistaken for a gripper".** The SMA devices *are* grippers. The error is mistaking actuation for attachment [novel_concepts_reading.md; paper.html §5.6].
- **Accurate as described.** E3 Part B and E4 really used 4 seeds, 328 runs per cell and an answer-blind source, and the prompt does ask for a source→design mapping (run_e3_e4_blind.py lines 80–84). The rows marked * are not runs. E5 used 3 seeds and 6 concepts. E7 used a second Claude instance. In the close reading the second rater was blind and used the web. These all match the logs.

## 3. Citations

| Citation (HTML) | Verdict |
|---|---|
| Glier et al. 2014: "simply telling them to consider nature also helps" | **Wrong.** The abstract says the directed approach "offers designers no advantage" in quantity, quality, novelty or variety (Crossref 10.1115/1.4026825). |
| Keshwani et al. 2017: "ideas from biology were more novel than brainstormed ones" | **Overstated.** Mean novelty was higher at p = 0.0512 and the high-novelty share did not differ (research notes B8). paper.html calls it "borderline". |
| Zheng et al. 2023: judge 10 times "since language-model judges vary between runs" | **Misattributed.** MT-Bench studies position, verbosity and self-preference biases, and counts order-inconsistent verdicts as ties. It does not measure run-to-run sampling variation. paper.html cites it for the tie rule. |
| Siddharth et al. 2020: novelty assessed "against patents" | **Could not verify.** The abstract says "distance from a reference product database" (20 solutions). Safer: "against a database of existing products". |
| Larraz & Corma 2026: dated inventions judged against earlier work "as … do" | Broadly supported: a temporal-cutoff literature set plus an anachronism audit (Nat. Commun. 17:4822). Note that they restrict the model's input, not a judge's prior art. |
| Vandevenne et al. 2016: novelty without feasibility; two judges, Linsey's tree, high agreement | Supported: novelty rose, feasibility did not change, free-marginal κ 0.86. |
| Emuna et al. 2024 (BARcode): sanity check | Supported loosely: they note famous cases are easy. "Only" is the authors' inference. |
| Wilson 2010; Jansson & Smith 1991; Fu 2013; Chan 2015; Helms 2009; Shah 2003; Sarkar & Chakrabarti 2011; Storn & Price 1997; Gupta & Pruthi 2025; Gu 2025; Xiao 2026; Linsey 2007 | Claims, years, venues and pages correct (Xiao: JMD 148(12), confirmed on Crossref; Siddharth: JCISE 20(1), online 2019). |

## Must correct

1. **E4 "Why".** Current: "and simply telling them to consider nature also helps (Glier et al. 2014), including for language models (Xiao et al. 2026)". Correct: "simply telling people to consider nature gave no advantage (Glier et al. 2014), though it raised the novelty and variety of a language model's ideas (Xiao et al. 2026)". Source: Glier 2014 abstract (doi 10.1115/1.4026825); Xiao 2026 abstract.
2. **E6 "Shows".** Current: "G was right on every invention it could decide; it failed because three old inventions (1973–1997) had no earlier paper in the index". Correct: "… it failed the new-effect mark because three old inventions (1973–1997) had no earlier paper in the index, and it also failed the wording mark (AUC 0.67) and the shared physics check (κ 0.26)". Source: docs/v12/experiments.md, E5-R3 results.
3. **E5 "Why".** Current: "ideas from biology were more novel than brainstormed ones (Keshwani et al. 2017)". Correct: "ideas from biology were borderline more novel than brainstormed ones (p ≈ 0.05; Keshwani et al. 2017)". Source: research_notes B8; paper.html §1 ("borderline in [5]").
4. **E7 "Why".** Current: "since language-model judges vary between runs (Zheng et al. 2023)". Correct: "counting a split vote as undecided, as MT-Bench counts inconsistent verdicts as ties (Zheng et al. 2023)", or keep the variability point and cite our own 7% flip rate (E5-R3). Source: paper.html §5.5; Zheng et al. 2023.
5. **E3 Part A "Kept the same".** Current: "48 heat-transfer requirement cards". Correct: "48 requirement cards (heat and gas transfer)". Source: flbds/v10/families.py ("F_MEM TPL_10 plastron membrane gas diffusion"). paper.html §5.2 has the same error.
6. **E3 Part B "Shows".** Current: "Their choice of design model was 9 points worse than random … 6 and 16 points better". Correct: "Over the 6 base cards, their choice … (pooled over variants: −6, +8, +14)". Source: analysis_fair.json, D_SYSTEM/NONE − F_RANDOM, base vs variant.
7. **E6 "Changed".** Current: "18,980 papers (from Crossref, a public index of papers)". Correct: "18,980 papers (2,202 from OpenAlex, the rest from Crossref)". Source: r3/r_graph_papers_gpt-oss-120b.jsonl; e5_prior_art.py.
8. **"Same in every experiment" box.** Current: "Language model in the design path: Qwen3-VL-32B … Each language-model condition repeated 3 times (4 in E3–E4)". Correct: retitle the box "Shared settings (unless stated)"; note that E3 Part A used Qwen2.5-72B and E3 Part B and E4 used three models; "4 repeats in E3 Part B and E4". Source: v10 findings_log.md; analysis_fair.json.
9. **E6 "Changed".** Current: "Novelty has been assessed automatically against patents before (Siddharth et al. 2020)". Correct: "against a database of existing products". Source: Siddharth et al. 2020 abstract (doi 10.1115/1.4044318). Also fix paper.html §1 ("against patents").
