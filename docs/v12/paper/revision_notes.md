# Revision notes for paper.html (6 December 2026)

The first draft was revised against two checklists:

- how bio-inspired design (BID) papers are written up, from `research_notes/BID evaluation methods/00_synthesis.md` §4;
- the writing rules given for this project.

## Checked against how BID papers are written

| Convention in BID and design journals | In the paper |
|---|---|
| Introduction and gap; background on how ideas are evaluated | §1 and §2, with Table 1 comparing the closest AI systems |
| Research questions and hypotheses stated before the method | Table 3 (RQ1–RQ5). The hypothesis was added in revision: a far organism should beat no source, the nature sentence and the same principle without biology. |
| Conditions and controls, including no-example, engineered-example and "think about nature" arms | E4 and E5 sources. The matched-distance control (far principle) is named as the arm earlier studies lacked. |
| Metric definitions: Shah's measures, SAPPhIRE novelty, Linsey's feasibility tree | Table 2 and §4. Linsey's scale is cited to her thesis [22]; Vandevenne et al. [9] report its reliability. |
| Inter-rater reliability | Rater–rater κ of 0.76 reported as the reference. Judge κ is given next to it, as BlenderLLM does. |
| Results one subsection per question | §5.1–§5.5, plus §5.6 for the close reading |
| A main table of conditions × measures | Tables 4 and 5 |
| A single ablation table | Table 4 (who sets the numbers, who chooses) |
| An example table with flags (BioSpark style) | Table 7 |
| A failure taxonomy | End of §5.6 (four kinds) |
| Limitations and threats to validity | §7 |
| Pre-registration (rare in BID) | Pass marks written before scoring, stated in §4 |

**Cuts made to reach 6 pages:**

- the funnel figure, whose counts are now in the text of §5.6;
- the pilot's judged practicality and novelty comparison;
- a repeated point in the discussion.

## Checked against the writing rules

- **Terms.**
  - "Requirement card" and "solution card" are used as named.
  - Every defined term (Table 2) keeps one meaning throughout.
  - In revision, "novel" for our own outcome became "new" (defined in Table 2). "Novelty" is kept only for the measure used in the literature.
  - "Blueprint" was removed because it was not defined; "engineering analogue" became "engineered analogue" everywhere.
  - SAPPhIRE's seven elements are now listed where "concept" is defined.
- **No mechanism details.** The paper names design models and checks without their equations or prompts; those are in the experiments file and the repository.
- **Key diagrams only.**
  - Figure 1 shows the two paths.
  - The funnel figure was cut because Table 7 and the text carry it.
- **Readable without this project's history.** Earlier names (Mode A/B, physics card, NOBIO) do not appear. Rates are given with their run counts or denominators where space allows (Tables 4–6 give them in captions or cells).
- **Length:** 6 pages including references.

## Corrections made while writing

- **The "fewer than 1% with more than 95% confidence" estimate** in `../experiments.md` (E5-R2 and E5-R3) and `../novel_concepts_reading.md` was a judgement made in conversation, not a computed bound.
  - The paper reports the computed bound instead: 0 of 50 random generated concepts gives a one-sided 95% upper bound of 5.8%.
  - It also reports the targeted screens (0 of 57, 0 of 39) as evidence, without a bound, because they are not random samples.
- **Citations.** Uncited references [15] and [18] are now cited: [15] for the nature instruction and [18] for counting split votes as undecided. References [22] (Linsey's thesis) and [23] (BlenderLLM) were added.

## Third-party review (8 December 2026)

An independent reviewer agent, with no access to this conversation, reviewed the paper and every supporting file (`third_party_review.md`). It scored the work 5.5/10 overall, and B+ to A− as a project report. Every MUST-FIX item was checked against the data before it was changed.

**Fixed in the paper (all 11 MUST-FIX):**
- **M1.** "None checks whether an idea works" became "few check". Luu et al. 2025 (lab tests) is cited and added to Table 1.
- **M2.** [14] and [16] are no longer cited for LLM memorisation. That claim now rests on our own E2 pilot.
- **M3.** The planned optimiser-versus-feedback test (+11 points, Holm p = 0.37) is reported, with run counts and the note that the variants favour the optimiser.
- **M4.** §5.2 uses base-card numbers (+35/+11/+35; −9/+6/+16), the paper's declared unit.
- **M5.** The main result is scoped:
  - "new" means a new physical effect;
  - the 5.8% bound applies to the AI rater's judgement;
  - the five application-level gaps are reported.
- **M6.** The AI rater is disclosed in the abstract and §4: its version was not recorded, it is not independent of the study, it had prior exposure to judge-passed titles, and κ 0.76 is between two copies of one model.
- **M7.**
  - The title no longer says "Physics-Checked".
  - Figure 1b draws the concept checks as language-model judges and says neither passed.
  - Table 1's row for this work is qualified.
- **M8.**
  - The first reading is labelled unblinded and from memory.
  - "Seven shape-memory-alloy grips" became four, plus one magnetic-shape-memory gripper.
- **M9.** The source comparisons are labelled descriptive, and RQ4's biology question is stated as open.
- **M10.** The validation sets are 275 unique ratings, not 335.
- **M11.** The undefined "wrong organism" control was removed.

**SHOULD-FIX items done:**
- the missing related work (5 papers plus Jansson & Smith);
- the Keshwani and Fu citations softened;
- the style failure (AUC) shown;
- same-family judge disclosed;
- §5.3 compares matched arms;
- E3/E4 limitations added;
- the audit's reference described;
- the morpho example dated;
- "the system optimises every model" corrected;
- E1 caveats added;
- terms: physically valid, engineered analogue, rater, one nature sentence;
- Table 6 denominators;
- "failed 8 and left 3 undecided";
- discussion hedged and conclusion scoped;
- reference details completed;
- E1's fourth identifier added to Table 3.

**Also fixed:**
- `paper/experiments.md`: E3 base-card numbers and the planned test; the E4 nature sentence; the prior-art counts; the J inference; the E5 and C1 scoping.
- `reading_list.md`: the SAPPhIRE levels; the roles of [14]–[16] and [20]; the new references.
- `../experiments.md`: "six" became "seven" unaudited design models.

**Still open:**
- **Human ratings.** A small packet for 2–3 human raters is ready in `../human_review/`.
- **A licence file.** This is the author's decision.
- **Model revisions and vLLM version.** They were not recorded; see `../REPRODUCE.md`.
- **The per-concept prior-art file.** It is not committed because it holds third-party abstracts.
- **The morpho example.** It has not been rerun with the corrected reflector equations.

## Corrections after the six-agent review (9 December 2026)

Six read-only agents reviewed measurement, generation, the design path, statistics, code and positioning. These corrections were made to the paper; the theme and conclusions are unchanged.

- **Intervals over 6 base cards:** the methods now say t-intervals are used for the 6 base cards (percentile bootstrap was too narrow). The 32B optimiser-versus-feedback interval is now −29 to +50 (was −15 to +37 in `experiments.md`).
- **v10 feedback result:** the 48 cards are 12 from each of 4 families, so Holm p = 3×10⁻⁵ is stated as valid for these four families only.
- **Optimiser losses on storage and radiative cooling:** the paper now says all 49 optimiser failures passed its own checks but broke limits only the final calculation applied (storage density; panel leakage); later design models add them, but v10 was not rerun.
- **Physics-model faults disclosed:** the radiative-cooling scorer ignores net cooling; heat-exchanger area and U are not tied to geometry; the axial-conduction correction jumps at equal flow rates. The heat-exchanger gain is called provisional; Limitations updated.
- **Pass-mark verdicts:** physics κ 0.54 (CI 0.36–0.70) and style AUC 0.67 (CI 0.62–0.72) are marked inconclusive (amber) rather than failed; the physics check still fails its stability mark, so "no measure passed all its marks" stands.
- **Related work:** AskNatureGPT (Chen et al., J. Eng. Des. 2026) added to Section 2 and Table 1 as [31].
- **Length:** body font 9.7 → 9.5 pt and references 7.4 → 7.2 pt, and three passages shortened, to stay at 6 pages.

Not changed (need new runs): rerunning v10 with matched screens, fixing the three physics faults, and the photo-centred directions listed in the suggestions document.

## Self-contained terms (9 December 2026)

- Table 2 is now a full glossary (32 terms in six groups), so the paper can be read without the repository. Added: bio-inspired design, base card and variant, compatible design model, language model and open-weight, optimiser, physics feedback, generator, rater instance, nature sentence, known and far organism, far principle, known use, innovation, automatic measure (physics check, novelty check), pass mark, development and held-out sets, restated known solution, dated invention, repeat, design fixation. Statistical terms (points, sign-flip test, Holm, planned/exploratory, CI, Clopper–Pearson, κ, AUC) are defined in Section 4.
- One name per idea throughout: "repeat" replaces "seed"; "variant" replaces "choice-sensitive card"; "known use" replaces "known transfer"; "restated known solution" replaces "known solution (control)"; "physics check" replaces "physics judge"; "feasible" replaces "works/workable"; "requirement card" replaces "brief"; "design model" replaces "design family"; "rater instance" replaces "second Claude instance/AI agent"; "rebuilt" replaces "new" when describing checks, so "new" keeps only its defined meaning.
- Keywords line added under the abstract. Still 6 pages (margins 12/15 mm, body 9.3 pt).

## Fixes after the five independent reviews (10 December 2026)

Reviews and checked summary: `reviews/`. Every item below was rechecked against the code or results before changing the paper.

1. **48-card benchmark:** 66% (144 runs) is the arm the planned test used, and the 49 failures belong to it; optimiser-only 68% (96 runs, 31 failures) is reported separately. The third planned test (biology: +2.8 points, Holm p = 0.56) is now reported. The model (Qwen2.5-72B) is named, and the run is noted as predating the audit.
2. **Table 6:** κ 0.54 and AUC 0.67 are back to fails, as recorded on 4 December (commit 2ef22d4). The "inconclusive" band added on 9 December was post hoc and applied only to failing rows. The "undecided ≤ 5%" row (2.8%, pass) is added.
3. **Table 4 and §5.2:** the "optimiser" rows of E3–E4 are not optimiser runs. Row 3 scores the language model's choice against the optimiser result used to build the variant; rows 4–6 follow from the construction. The caption and text say so, and the 35/11/35 gap is called largely built in.
4. **Pipeline disclosure (§5.5, Table 2 "Rewrite"):** the rebuilt checks judge a ~30-word rewrite without numbers; the judges see only the card's title and statement; the rater read the original text. The settings are reported: gpt-oss-120b at low reasoning effort, temperature 0.7, with the whole five-question answer sampled 10 times.
5. **Definitions:** "feasible" for a concept means rated 2 and meeting its card, and "physically valid" means 1 or 2. "New" uses this project's 0–6 novelty score (parts 1 … change of state 6), with new meaning 3 or above; this is no longer called a SAPPhIRE level. Figure 1b now says "physical validity".
6. **E4:** following the organism is described as anchoring and partly instruction-following, not as the design fixation shown in people.
7. **Conclusion and audit:** the conclusion no longer says the parts that worked used no language model, and E4 is credited to three models. The audit sentence states that only the reflector and storage models were checked independently. The heat-exchanger gain is called uninformative, and the net-cooling fault is placed in the benchmark's final scoring.
8. **Units and Holm:** the unit of analysis is stated per experiment, with Holm applied over each experiment's three planned tests.
9. **Pilot reflector:** the exact calculation gives peak 8.8 nm off (limit 10) and R = 0.66 (minimum 0.5), so the design passes with little margin.
10. **Small fixes:**
    - The original judges' wording AUC is 0.91, not 0.67–0.77, and the rater picked 8 of 10 controls by wording.
    - The κ 0.16 pointer to Table 5 is removed.
    - The Table 6 denominators are explained.
    - The 39 flagged concepts are said to be gated by the earlier physics verdict (κ 0.26).
    - The ratings are now "275 (218 blind)".
    - The rater marked two titles as seen before.
    - Crossref is named as the prior-art source.
    - "IP" is expanded.
11. **Related work:** Siddharth, Madhusudanan & Chakrabarti (JCISE 2020; verified via Crossref) replaces ref 23 (BlenderLLM did not support its sentence); ref 18 now supports judge–human against human–human agreement. Xiao et al.'s finding that the nature prompt raised novelty and variety is discussed. The gap is restated as "AI-generated bio-inspired concepts with controls".
12. **Limitations:** the paper now names the strict-novelty floor, the prompt and card anchoring, and the famous-organism cue.

For space, Table 7 was folded into the text. Body text is now 9.1 pt, and the paper is still 6 pages.

## Simplification and experiments file (10 December 2026, later)

- **New companion file:** `experiments.pdf` (source `experiments.html`, 5 pages). For each experiment it says why it was run (with citations), what was kept the same, what was changed, what was measured, the result and what it shows. It was reviewed by three independent agents (clarity, accuracy, experimental design); their reports are in `reviews/round2/`, and every must-fix item was applied.
- **Citation corrections from that review:**
  - Keshwani et al. 2017 found only a slight, borderline novelty gain over brainstorming.
  - Glier et al. 2014 found that the nature instruction gave designers no advantage.
  - Zheng et al. 2023 is cited only for counting inconsistent verdicts as ties.
  - Siddharth et al. 2020 compared designs against a database of existing designs.
  - The index method's papers come from Crossref and OpenAlex.
  - The 48 benchmark cards cover heat and gas transfer.
- **Simpler wording in the paper:**
  - The abstract is rewritten in plain sentences.
  - Research-question codes and "innovation" are dropped; the paper says "feasible and new".
  - "Design model" is now "design type", to avoid a clash with "language model".
  - J/G are now the judge method and the index method.
  - The 30-word "rewrite" is now a "summary", so it is not confused with restated known solutions.
  - SAPPhIRE's standard element names are used and introduced at first use.
  - The statistics paragraph is cut to plain definitions.
  - Text numbers now match the pooled tables.
  - The morpho layer details and the "optimise every design type" row are removed.
  - E5-R and E5-P are renamed E6 and E7.
- **Open directions:** the paper now adds two:
  - finding organisms by function through an engineering-to-biology thesaurus (Nagel, Stone & McAdams 2010);
  - scoring whether a concept really used the organism, with the three constraints of analogical mapping (Holyoak & Thagard 1989).

  Both are in `../OPEN_DIRECTIONS.md` as B5 and B6.

## Round 3 (12 Dec 2026): fixes from the six journal-criteria reviews (reviews/round3/)

Text-level must-fix items applied; paper still 6 pages, experiments file 6 pages; Word versions regenerated.

- Cited Keshwani & Casakin 2024 (Biomimetics 9(6):344) in §2 and §4: biology vs distant-engineering analogies, no novelty difference. "Controls earlier studies lacked" → "not yet used in AI bio-inspired design"; the far principle is now framed as keeping the mechanism and removing only the biology.
- Table 1: image column replaced by "Control without biology"; Luu et al. now credited with a model judge after a keyword search; Xiao et al. added; moved to the top of §2.
- SAPPhIRE order in §2 now matches the novelty score and the code (effect, phenomenon, input), citing [3, 4].
- Abstract and §9: 24%/55% labelled as the earlier benchmark; the optimiser comparison called inconclusive; "beat eight attempts" → "exceeded (not tested)".
- §5.4: "below 5.8%" stated as a one-sided bound; rates of 1–3% cannot be excluded. Abstract adds "under a strict definition of new".
- Rater: its rubric asks the judge's five physics questions, and neither rater nor judges saw the cards' numbers (§4, §5.5, §7).
- Cards: §6 and §7 now say several cards name the known solution's principle, a second explanation of the null result; lesson (4) replaced with "write cards without naming a working principle".
- Table 4: fixed-rule and random rows folded into the caption; row 3 compared only with them.
- [16] and [18] described as the sources say; [29] updated to J. Mech. Des. 148(7):071704, 2026.

Not done (needs new work or a decision): human raters on the held-out sets; retitling around the evaluation (C1); rerunning the benchmark; split of §5.2; reference titles and DOIs throughout.

## Round 4 (12 Dec 2026): fixes from the three reviews (reviews/round4/)

All numbers below were rechecked against docs/v12/results and docs/v10/results_72b before use. Paper 6 pages; experiments file 6 pages; Word versions regenerated.

- Subtitle: "Physics Models … Blinded Ratings" → "Physics Equations … Blinded AI Ratings". Main title question kept (author's decision pending).
- Abstract: earlier-benchmark percentages removed; "none of 110 concepts rated blind"; adds that many cards named the known solution's principle.
- Pooled blinded ratings: 0 of 110 generated concepts feasible and new (50 random + 60 held out); bound 2.7% (was 5.8% on 50). All ten rated new were physically wrong. Table 5 rater columns now pooled (22 per source).
- Exploratory (unplanned, AI-rated): far organism 16/22 identical to prior art vs far principle 5/22, Fisher p = 0.002. Reported in §5.4; §6 now says no planned test detected an effect of biology.
- Cards: 13 of 23 name the known solution's principle, and every card's variable names point to a design type. Now the second explanation in §6; lessons 3–4 marked as untested recommendations.
- E3 split into (a) the earlier benchmark and (b) the variants, in Table 3 and §5.2; feedback gain without radiative panels and heat exchangers: 37.5% → 62.5%.
- Rater instances disagreed: 35 vs 47 of 100 called physically wrong (§7). Conclusion says ratings came from an AI model.
- "Design type" used instead of "model" for the 11 types; "physics verdict" → "physics check"; feasible = "meets its card at least in part" (matches code, fit ≥ 1).
- §5.6 counts explained (rest valid but missing their card, or unclear; the 5 without prior art are all physically wrong).
- §1: novelty is judged against known or found solutions [5, 34], not "from memory".
- Cited Lenau, Keshwani, Chakrabarti, Ahmed-Kristensen, Biocards and level of abstraction, ICED 2015 [35].
- Glossary: "design fixation" defined inline instead; "repeat" notes that E5 redraws the organism.

Not done: human raters; retitling; rerunning the earlier benchmark; Figure 1 and reference font size; trimming the glossary further.

## Round 4b (12 Dec 2026): own re-read

- §6: biology's null now attributed correctly: planned tests in E3a and E4 found no benefit; in E5 no source comparison could be trusted.
- §9: E4 "did not improve" → "did not significantly improve" (6 base cards; no difference could reach significance).
- §2: the two human-designer studies [34, 35] moved from the AI-systems sentence to the controlled-experiments sentence.
- §6: "13 of 23" stated as "about half (13 of 23)"; the count is a judgement (12–14 depending on wording).
- §5.4 "two blinded samples"; report date 12 December 2026 in both files.

## Round 5 (13 Dec 2026): fixes from the two reviews (reviews/round5/)

- Corrected my round-4 misreading of the unplanned E5 comparison (rechecked on the pooled blind ratings). Far principle is the outlier: 5/22 identical to prior art (others 11–16) but 8/22 physically wrong (others 2–5); far organism 16/22 is like none (14/22). Its plain rewording (e.g. no "Cassie state", which is in the lotus card) is a second difference. §5.4 rewritten; the E5 claim removed from §6.
- E3b (checked in analysis_fair.json, per-base results): all models near chance on the structural base cards; the larger models' edge over random comes from the heat cards, where one design type fits 35 of 37 variants.
- Cited Cheong, Hallihan, Shu 2014 (AI EDAM 28(1):27–47) and Mak, Shu 2008 (Res. Eng. Des. 19(1):21–28), both checked on Crossref, next to the anchoring result in §5.3.
- Table 1 column renamed "Same mechanism, biology removed" (fair to Xiao et al.).
- Abstract: physics-feedback gain "partly on design types with known faults".
- "13 of 23" now "by our reading"; radiative panels "the largest part" of the gain (48%).
- References: [29] adds Ahmed; [13] 025004; [24] 2025.
- To stay at 6 pages: shortened §8 item (2), a §5.2 sentence, §5.6 gaps sentence, §7 small-sets sentence; dropped two repeated source descriptions.

## Round 6 (13 Dec 2026): fixes from the code-level methodology audit (reviews/round6/)

Each item below was checked in the code or data by the main session unless marked (reviewer).
- "New" redefined to match the code (`r_common.py:336-351`): the most abstract differing element is the physical effect or above (score ≥ 3), so a new concept may share an effect but differ in phenomenon or input. Limitations wording to match.
- Far principle: written by hand in plain words; drops technical terms; the jewel-beetle version (B19) describes a different optical mechanism (twisted stack vs multilayer reflector). Stated in Table 2, §4, §7 and the experiments file.
- Restated known solutions keep their own source paper in their prior art (`e5_controls.py:4`); Table 6 caption and experiments file now say those rows mainly test paraphrase matching.
- Rater rubric: five physics questions only for the 100 physics ratings; the 110 novelty ratings used the overall 0–6 / 0–2 rubric.
- 76 effects, not 77 (`r_common.EFFECTS`).
- 275 ratings = 277 rows with 2 concepts rated twice; 115 development = 60 + 57 − 2.
- Pass marks: git confirms "before scoring" only for the held-out tests in Table 6 (bb9db1b before 7e78038; 0724648 before 2ef22d4).
- "241 of 498" marked as from the audit log (the saved file is the post-fix audit).
- Storage conductivity still free; tying it to the matrix fraction changed no storage label (reviewer rerun, M1).
- E3b: "35 of 37" now "within each base card".
- [8] removed from "compared biology with an engineered example" (Fu et al. used patents).
- Subtitle "Physics Equations" → "Physics Checks"; §6 nulls "detected no benefit … small or on a faulty benchmark".
- Space: §8 shortened; "Summary" folded into §5.5; two sentences trimmed; reference line spacing 1.02 → 1.0 (font unchanged).
