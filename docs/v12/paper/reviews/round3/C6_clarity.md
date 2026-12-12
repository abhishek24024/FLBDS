# C6 — Clarity, precision and quality of presentation

**Score: 3 / 5.** The sentences are plain and the reporting is honest, but six pages carry too much, and a design reader gets lost in Section 5.2 and among the four novelty assessors.

## Strengths
- Plain wording. Abstract, §6 "Lessons" and §9 state the question, the method and the negative result without hype. The last sentence of the abstract is a model of candour.
- Concrete examples help the reader: morpho → blue coating with ultraviolet layers (§3), and the four kinds of failure (§5.6).
- The numbers agree with each other. I re-added every total I could check: 2,070 = 23×5×3×6; 414 per source; 275/218/57; 39 = 14+29−4; 175 = 151+24; the Table 4 gaps of 39/19/40 points; the 5.8% bound for 0 of 50. All are consistent.
- Table 6 puts each pass mark next to its result, which makes the failure of the automatic measures easy to see.

## Weaknesses

1. **Must-fix: the abstract's headline numbers come from an experiment that is not in Table 3.** "24% … 55%" is the earlier 48-card benchmark (§5.2). Table 4 (E3) shows 8.5% and 23.5% for the same model. A reader will think the two disagree. Fix: name the benchmark in the abstract ("on 48 heat and gas-transfer cards"), and give it a row in Table 3 (E3a), or report the E3 figures instead.

2. **Must-fix: the SAPPhIRE order contradicts itself.** §2 lists the elements from concrete to abstract as "effect, input, phenomenon". The novelty score in Table 2 runs "3 effect, 4 phenomenon, 5 input". Make the two orders match. Also say why "action" (the seventh element) has no score, presumably because the card fixes the function.

3. **Must-fix: "physics check" and "feasible" each have two meanings.** "Physics equations" and "physics feedback" are calculations, but the "physics check" is a language model. Table 2 says the physics check tests *physical validity*, while §3 says it "decides whether each is feasible". Table 2 also defines "feasible" twice: once for designs (equations) and once for concepts (a rating of 2 plus meeting the card). The checks never see the card's numbers (§5.5), so readers cannot tell how a judge decides "meets its card". Fix: rename it "validity judge", use "physically valid" for what it tests, and add one sentence on how judges decide that a concept meets its card.

4. **Must-fix: §5.2 is where I got lost.** One paragraph holds the 48-card benchmark, three planned tests, an audit that is mentioned before it is described ("run before the audit below"), "the gain came from heat exchangers" (which gain?), and the circular setup of the 82 variants. Fix: split it into (a) benchmark, (b) E3 variants, opening with the plain finding "the model's choice was no better than chance", and (c) move the audit and the faults to §7, which already lists them.

5. **Should-fix: names that drift despite the claim in Table 2.**
   - "automatic checks" (abstract) vs "automatic measure" (Table 2, §9) vs "novelty method" and "physics verdict" (§5.6).
   - "marks" (Fig. 1) vs "pass marks".
   - "validation sets" (§4) is undefined.
   - "rater" is defined as Claude but used for humans in Table 1, §2 and §7. Use "reference rater" throughout.
   - "model" means a language model, a species-recognition model and an equation set ("whose model is faulty", "Physics Models" in the title). Use "equations" for the last.
   - "adopted its design" (abstract) should be "design type".
   - "prior art" is papers only, yet §5.6 counts patents and products as prior art.

6. **Should-fix: Table 2 is too large.** It takes about a page, splits across pages 2–3, and sits before the system is even described. Drop the entries for terms that are plain or used once: Summary, Repeat, Design fixation, Optimiser (already defined in §3), Generator, Base card. Move the rest after §3, or to the companion file. That saves about a third of a page.

7. **Should-fix: Table 5's "identical to prior art" column** is undefined, and it does not match the text: 23 of 50 are "identical", yet only 5 were "rated new". Replace it with "rated new" and "rated physically valid". Rename the first column "Original judges", because Table 6's judge method uses different models.

8. **Should-fix: four novelty assessors and two physics checks** appear across §5.4–5.6: the original judges, the judge method, the index method, the rater, the second rater, and the old and rebuilt physics checks. §5.6 then filters with the *old* physics check, which failed its pass mark, without saying why. One sentence, or a row in Fig. 1(b), would fix this.

9. **Should-fix: Figure 1.** At print size the text in the boxes is about 5 pt. The colour key is inconsistent: "Organism photo" has the "language model" outline. The figure leaves out the reference rater and the validation sets, which carry the main finding. Add one box and enlarge the font. Table 6 marks failures by red only, which is lost in greyscale print; add ✗.

10. **Should-fix: jargon.** "Fingerprinted", "non-reasoning generator", "low reasoning effort, temperature 0.7", "card variables name existing design types" and "removes the cue to its known use" (§7) need plain wording, or should move to the companion file. "Probably below 5.8%" should read "95% upper bound 5.8%". "Passed its pass marks" (§6, §9) should be "met".

11. **Should-fix: layout and references.**
    - Page 1 has a quarter-page gap.
    - The repository path is hyphenated ("re-sults").
    - "the optimiser told the right design type, with no language model" needs commas around "told the right design type".
    - Reference numbers follow neither the order of first citation nor alphabetical order.
    - Titles are cut short ([8], [19], [29], [31]), and [24] has no year.
    - The header carries a repository link that identifies the author. Anonymise it for double-blind review.

## What can be cut without losing content
- Table 1 → three rows (the closest systems, plus this work).
- Table 4 rows 4–5 → one sentence in the caption.
- §2's second half (the research-idea studies [25–27]) → one clause.

## Summary
- **Score:** 3/5. Clear sentences and consistent numbers, but too dense and the terms are not stable.
- **Top must-fix:** make the abstract's 24%/55% traceable to a named experiment in Table 3, and repair the conflicts in the SAPPhIRE order and in "physics check"/"feasible".
- **Top strength:** a plain, candid abstract and conclusion that state a negative result without overclaiming, with numbers that add up across sections.
