# Round 6, reviewer M2: method audit of the concept path (E5 to E7)

Scope: paper Sections 4, 5.4 to 5.6, Tables 5 and 6, and Sections 6 and 7, checked against `scripts/v12/` and `docs/v12/results/`. Everything was read-only. I reran `e5_analyse.py`, `r_compare.py` and `r_physics_check.py` on CPU. The first and third reproduce the committed JSON byte for byte. `r_compare.py` reproduces every committed value; it needs only the concept and control ids, not the missing per-concept prior-art file. The 21 unit tests for this path pass.

## Table of checks

| # | Paper says | Code or data shows | Verdict |
|---|---|---|---|
| 1 | Generator gets card plus one source (Fig. 1b, Table 3) | Prompt has the title, the statement **and every numeric target** (`e5_generate.py:171-174`). The judges and the rater never see the numbers (`r_gpu.py:91`, `r3_blind_sample.py:55-61`) | Matches; the asymmetry is not stated |
| 2 | Known organism = already used for this need; far = used for a different need | Known = organism whose card is in `plausible_cards` (`e5_generate.py:132-133`). Far = not plausible **and** a different domain (`:136-143`). Far organism and far principle share one draw per card and repeat (`:147,154`), so they are paired | Matches |
| 3 | A repeat also redraws the organism (Table 2) | Yes (`:147`). But 9 cards have only one known organism, so their redraw always gives the same one | Matches (minor) |
| 4 | Far principle = same mechanism, biology removed, same length (Table 2, §4) | Length matches: 32 against 33 words on average over 69 sessions. But the hand-written `PLAIN` texts (`:31-128`) do more than remove biology. Jargon is replaced ("Cassie state" becomes "resting on trapped air"). The application hint "(self-cleaning)" is dropped (B01). B19's mechanism changes, from a multilayer reflector to a twisted, circularly polarising stack. Seven more add detail not in the card: B02 adds peeling release, B06 adds air gaps, B12 adds one-way channels, B13 changes the ventilation mechanism, B20 adds branching ribs, B23 adds a graded thread, B24 adds nanopores. Together these 8 cards are 26 of the 69 far-principle sessions. The header also differs: "(a biological mechanism)" against "(a mechanism)" (`:158,162`) | **Partial mismatch** |
| 5 | "About half (13 of 23)" cards name the known principle (§6) | My count from `problems.py`: 10 clear (THM-05, FLD-01, ADH-01, ADH-02, WET-01, OPT-01, OPT-02, OPT-03, MT-01, MT-02) and up to 6 arguable (THM-01, THM-03, THM-04, ADH-03, FLD-02, MT-03), so 10 to 16. The list of 13 is not recorded anywhere | Plausible; cannot verify |
| 6 | 151 restated known solutions; a working check must not call them new | Pool papers are rewritten by the generator model itself (`e5_controls.py:38-48`). **Each control's own source paper stays in its prior art** (docstring, line 4). The judge method shows it for 77.5% of controls (`experiments.md:350`; 69.5% in the earlier 6-paper file `.scratch/e5_controls_with_prior_art.jsonl`). The index always contains it, because it holds the whole pool (`r_gpu.py:47-50`). `e5_retrieve.py:114` can exclude it, but this was never used | **Mismatch by omission**: the check is close to trivial |
| 7 | Dated inventions, new-effect against incremental | Written by hand, with dates and labels chosen by the author (`r_dated.py:36-262`). The effect is named in words close to the list entry, which makes "all 15 tags correct" expected. All are famous, so the judges may remember them. Index lookups are restricted to papers before the year (`r_compare.py:119-120`) | Matches; memory and label risk |
| 8 | 14 prior-art papers, 10 before generation plus 4 searched | `e5_retrieve.py` gives 6 + 4. `e5_hybrid.py` replaces the 6 with 10 from the pool, which was collected on 25 Nov before generation. Judge outputs list 14 papers for 2,229 of 2,245 rows | Matches |
| 9 | 18,980-paper index; list of 77 effects | 18,980 papers, 3,177 serving (rerun). The list has **76** effects (`r_common.py:13-97`) | 76 against 77 |
| 10 | Index rule; judge rule (two judges must agree) | `r_common.py:354-368`; `r_compare.py:133-137`. In the rebuilt pipelines, feasibility for both methods comes from gpt-oss's old one-question check (`:110-114`) | Matches |
| 11 | "New: differs at least in its physical effect … new is 3 or above" (Table 2) | Score = smallest, over same-function papers, of the highest element that differs (`r_common.py:336-351`). A concept with the **same** effect but a different input or state change scores 5 or 6. Among concepts scored new, at least one same-function paper shares the effect for 482 of 893 (phi-4), 141 of 318 (Qwen, E5), 172 of 600 (gpt-oss, round 3) and 85 of 284 (Qwen, round 3) | **Mismatch** for the judge method |
| 12 | Physics check: 5 questions, 10 samples at 0.7, low reasoning, majority vote, split = undecided, half-split test | `r_common.py:188-286`; `r_gpu.py:68,83-84,121-145` | Matches |
| 13 | Judges see the ~30-word summary plus title and statement, no numbers | `r_gpu.py:91,124`; `rewrite_prompt` forbids numbers | Matches. But the "size" question asks about "what the requirement needs" with the numbers hidden |
| 14 | κ 0.38 / 0.54 (CI 0.36 to 0.70); 0.76; 6.7%; 2.8%; 159 of 175; 10 of 35; 8 + 3 of 65; 35 against 47 | All reproduced exactly. The confusion matrix is 54 / 8 / 3 undecided (valid by the rater) and 10 / 24 / 1 undecided (wrong). 138 controls plus 21 dated = 159 | Matches |
| 15 | Rater blind to source; sheets shuffled | Shuffled, ids hidden (`e5_blind_sample.py:38`, `r3_blind_sample.py:53-54`). But the concept text often names its biology: in the held-out novelty sheet, 6 of 12 far-organism rows (for example "Biomimetic Fibrous Mesh … gecko") against 2 of 12 for no source | Partial |
| 16 | The rater's rubric asks the same five physics questions (§4) | True only for the 100 physics ratings (`e5p_rating_rubric.md`). The 110 novelty ratings used the old overall rubric: novelty 0 to 6, feasibility 0 to 2, fit (`e5_ratings_claude.csv` header) | **Mismatch** (wording) |
| 17 | Pass marks written before scoring | Round 3: rules `bb9db1b` (28 Nov) came before results `7e78038` (4 Dec). E5-P: rules `0724648` (21:39), then ratings (21:44, 21:46), then results `2ef22d4` (22:12). **But** the E5, E5-R and E5-R2 marks first entered git in the same commit as, or on the same day as, their results (`97a3e9d`, `4d210b0`). The round-3 ratings were committed only on 4 Dec, with no checksum in the log, although they were used in the 28 Nov dry run | Verified for held-out rounds only |
| 18 | Ratings fingerprinted | SHA-256 prefixes `62367e08`, `cef6abf6` and `ac6b488a` match the files | Matches |
| 19 | Table 5 | Judges: 1.0 / 1.7 / 1.2 / 2.2 / 1.4 / 1.3% (rerun). Rater, identical to prior art: 14 / 11 / 11 / 16 / 5 / 10; feasible and new: 0 everywhere | Matches |
| 20 | 0 of 110; below 2.7%; 10 new, all physically wrong; judges gave 6 | 1 − 0.05^(1/110) = 2.69%. 10 rated new, all with feasibility 0. phi-4 and Qwen gave 6 to several | Matches |
| 21 | Far principle 5 of 22 identical, 8 of 22 wrong; Fisher p = 0.002 | Two-sided Fisher p = 0.0022; wrong 8 against 2 to 5 | Matches; post hoc |
| 22 | 57 candidates: 42 / 10 / 5 | The set is exactly Qwen's "novelty ≥ 3 and feasibility 2"; verdicts 42 / 10 / 5 | Matches |
| 23 | Table 6 novelty rows; style AUC 0.67 (CI 0.62 to 0.72) | All rows reproduced. No committed script computes the CI; my bootstrap gives 0.62 to 0.71 | Matches; CI script missing |
| 24 | §5.6: 39 = 14 + 29 − 4; κ 0.40; 23 / 9 and 17 / 6; 34 of 39 | All reproduced; they disagree on 12 of 39. The 5 "unsure" all have physics 0. The second rater saw the numbers (`n39/concepts.md`) | Matches |
| 25 | Far organism against none, +1.2 points (CI −0.7 to 3.4), p = 1.0 | Card-level sign-flip (23 cards, 100,000 flips), percentile bootstrap and Holm are all correct (`analyse_v12.py`). Raw p = 0.38. The protocol requires a power calculation (`experiments.md:69`); none exists for E5 | Matches |

## Weaknesses

**Must-fix.**

1. **The judge method's "new" is not what Table 2 defines.** A score of 3 or more can mean the same effect with a different input or state change (row 11). This affects Table 5's judge column and the judge column of Table 6. Fix: add one clause to Table 2, "in the judge method a score ≥ 3 can also come from a difference only in phenomenon, input or state change". Or rescore with the effect required to differ; this is a CPU job on the committed judge outputs.
2. **Restated known solutions carried their own source paper** (row 6). The 0 of 151 and 1 of 151 therefore mostly test whether a judge matches a paraphrase to its source abstract. Fix: one sentence in §5.4 or under Table 6 giving 77.5% and 100%. Tone down "controls not yet used" in §1.
3. **The far principle is not "only the biology removed"** (row 4). §4 says it "keeps the mechanism and removes only the biology". Fix: say "rewritten in plain words by hand; in 8 of 24 cards the rewrite adds or changes detail (one changes the optical mechanism)". Name this as a third confound next to the wording point in §5.4.
4. **Human check: the current packet misses the headline.** Part A (24 physics items) tests judge and rater reliability. Part B (8 flagged concepts) tests "not new". Neither tests "0 of 110". Minimum fix with 2 people at about 2 hours each:
   - keep Part A;
   - replace Part B with the **10 concepts the AI rater called new but physically wrong**, plus **6 of the 30 it called physically valid with novelty 1 to 2**, all from the 110.

   If a human finds any of the 10 workable, the headline changes. Report human–human κ and human–rater κ in §4 and §7, whatever they show.

**Should-fix.**

5. In §4, limit "its rubric asks the same five physics questions" to the 100 physics ratings (row 16).
6. State that the generator saw the numeric targets and the checks did not, and that the "size" question was answered without them (rows 1 and 13).
7. "Blind to source" is partial: the concept text names organisms (row 15). Add four words.
8. List the 13 cards in the companion file (row 5).
9. The Fisher test picks the largest contrast among about 10 possible ones (5 sources × 2 outcomes), is uncorrected, and ignores clustering by card. Keep the "unplanned" label and add "uncorrected", or give counts only.
10. Say that git confirms pass marks set in advance only for round 3 and E5-P. Record the round-3 ratings' checksum (row 17).
11. Fix 77 against 76 effects. Commit the AUC-CI code. Say that no power calculation was done for E5.

## Is E5 a fair controlled experiment?

In structure, yes. One model, one prompt, one temperature and one set of cards, with only the source block varied, and the far organism paired with its own far principle. That is a clean design. In practice it cannot answer the question, for four reasons:

- the outcome sits at the floor (0 to 2%), and no power calculation was done;
- both measures failed their pass marks;
- the principle contrast changes the wording, and sometimes the mechanism, as well as the biology;
- the organism's name also cues recall of its known use.

The paper already treats E5 as descriptive. It should also stop presenting the far principle as a clean ablation.

## Scores

Method rigour **4 / 5**: every number reproduces, held-out rounds were set in advance, and post-hoc results are labelled. Validity **2 / 5**: AI-only reference ratings, a novelty rule that does not match its definition, trivial negative controls, and an impure ablation.

## Summary

- Scores: rigour 4 / 5, validity 2 / 5. Every concept-path number in Tables 5 and 6 and §5.4 to §5.6 reproduces exactly from code and data.
- Top must-fix: the judge method counts a concept as "new" with the same effect (up to about half of its "new" calls), and the known-solution controls had their own source papers in the prior art. Both need one sentence each, and the human spot check should target the 10 "new but wrong" concepts that decide "0 of 110".
- Top strength: unusually honest, reproducible bookkeeping. Pass marks set in advance (verified in git for the held-out rounds), fingerprinted blind ratings, and negative results reported as failures.
