# Open directions: what the research still needs to be complete

The report (`paper/paper.pdf`) answers some of its questions and leaves others open. For the research to count as complete and strong, three gaps have to close:

- **Measurement:** no automatic novelty or physics measure passed its marks, and the reference ratings come from AI.
- **Innovation:** no feasible and new concept was found, and whether biology changes that rate is unanswered.
- **The design path:** it rests on 6 base cards and 4 audited design models.

This file lists the paths that would close those gaps, and further paths that would raise the work's value, in the order that makes later steps trustworthy. Each item gives:

- why it matters, in terms of the gap it closes and the review item it answers (`paper/third_party_review.md`);
- the experiment, written as **measured = f(changed | kept fixed)**, as in the experiments file;
- the size;
- what would count as success.

Effort is a rough guess: S is about 1 week, M is 2–3 weeks, L is a month or more.

## A. Make the measurement trustworthy first

Nothing about innovation can be claimed until the measures pass. Every later result depends on this section.

### A1. Human reference ratings (S, then M)

- **Why:** the paper's weakest point. Every reference rating is from one AI model, which also designed the protocol (review M6).
- **Step 1 (S):** run the ready packet in `human_review/`. That is 2–3 raters, about 1.5 hours each, on 24 physics items and 8 novelty items.
- **Step 2 (M):** if step 1 shows humans agree with each other, scale it up:
  - 3 raters on the 100 held-out physics concepts and the 39 flagged concepts;
  - split into sessions of 1–1.5 hours;
  - each item rated by 2 people.
- **Function:** agreement (κ) = f(rater pair: human–human, human–AI, human–judge | items, rubric).
- **Success:** human–human κ is reported with an interval. The AI rater and the judges are then judged against humans, not against a copy of themselves.

### A2. Prior art that includes patents (M)

- **Why:**
  - Novelty is currently measured against papers only (review M5).
  - The graph method failed only because three inventions from 1973–1997 had no indexed earlier paper.
  - Most engineering prior art is in patents and products.
- **What:** add patent search, for example through Lens.org, PatentsView or Google Patents, and tag each patent with function and physical effect, as was done for the 18,980 papers.
- **Function:** dated inventions decided correctly = f(prior-art source: papers / papers + patents | graph method, held-out inventions).
- **Success:**
  - The 3 undecided held-out inventions become decidable.
  - At least 3 of 5 new-effect inventions are called new, and at most 1 of 10 incremental ones.
  - This is the pass mark the graph method has already set.
- **Risk:** patent coverage and licences. Check what can be stored in a public repo before downloading anything.

### A3. A larger, harder set of dated inventions (S–M)

- **Why:** 5 new-effect and 10 incremental held-out inventions detect only large differences.
- **What:** collect 30 or more dated inventions in the 7 domains, each labelled new-effect or incremental with a citation. Bio-inspired ones such as Velcro, riblets and lotus-effect paint are good examples. Keep half held out.
- **Success:** pass marks, written in advance, are met on the held-out half, with exact binomial intervals.

### A4. A physics check that passes (M)

- **Why:**
  - The decision tree with voting reached κ 0.54 against 0.76 between rater instances.
  - It flipped 6.7% of verdicts between vote halves (review, Table 6).
- **Options, each tested on fresh held-out ratings** (ideally human ones, from A1):
  - **Order-of-magnitude calculators for the "size" question.** For the common effects (capillary, electrostatic, magnetic, radiative, buoyancy), a few lines of physics can estimate the force or flux against the requirement. Most wrong concepts in the close reading failed on size or on applicability.
  - **An "applies" lookup:** which effects act on which materials. This is a small table, for example "magnetic needs a ferromagnetic part".
  - **A stronger or reasoning judge, and a panel that must agree.**
- **Function:** κ against human ratings, and stability = f(check method | held-out concepts, rubric).
- **Success:** κ of at least 0.6, a flip rate of at most 3%, and at least 90% of known solutions called valid. These are the existing pass marks.

### A5. Application-level novelty as a second tier (S)

- **Why:**
  - "New" currently means a new physical effect. That bar excludes most patents and the five application-level gaps the second rater noted (review M5).
  - A second, weaker tier would show where useful but incremental ideas are.
- **What:** define "new application", meaning a known effect on a product or requirement where no prior art uses it. Score it separately and never merge it with "new".
- **Success:** both tiers are reported for every source, with the same controls.

## B. Give the generator a real chance to innovate

Only start this section once A2 and A4 pass.

### B1. A generator that searches prior art first and must change the effect (M)

- **Why:** the paper's own recommendation. The generator writes mechanisms it has read about, and the ones that work are already in use.
- **What:**
  1. Before writing, the generator receives the list of effects that prior art already uses for this function, from the graph method.
  2. It must propose concepts that use a different effect.
  3. The physics check filters the result.
- **Function:** feasible and new = f(generator design: plain / told the used effects / plus physics feedback | requirement cards, sources, measures from A).
- **Success:** a feasible and new rate clearly above the control rate, confirmed by human raters on a blinded sample. A negative result is also informative if the measures pass.

### B2. Unused function–effect pairs from the graph (M)

- **Why:** knowledge graphs have been used as a source of ideas (SciAgents; Chen et al. 2024), but never checked for novelty against prior art. FLBDS already has the function × effect table needed to check that.
- **What:**
  1. List the (function, effect) pairs that have no prior art.
  2. Rank them by a quick physics plausibility estimate (from A4).
  3. Ask the generator to make the top pairs work.
- **Risk:** an unused pair is often unused because it cannot work. Every "new effect" in E5 was physically wrong. The physics filter is therefore essential.

### B3. Stronger and different generators (S–M)

- **Why:** one open-weight 72B model and one prompt limit the conclusion (review S21).
- **What:** rerun E5 (or a smaller version of it) with:
  - a reasoning model;
  - a frontier API model, within budget;
  - a model from another family.
- **Function:** feasible and new = f(generator | requirement cards, sources, measures).
- **Success:** shows whether the negative result is about this model or about the approach.

### B4. Answer the biology question properly (M)

- **Why:** RQ4's second half (does biology raise the rate?) is unanswered, not answered "no" (review M9).
- **What:** once the measures pass, rerun the five sources, adding less famous organisms. Famous ones are memorised, so their known use is recalled rather than reasoned. Give each organism a solution card with a verbatim quote and a DOI.
- **Function:** feasible and new = f(source | generator from B1, requirement cards, validated measures).
- **Power:** estimate the number of concepts needed from the rates observed in B1 before running. With rates near 1–2%, several thousand concepts per source may be needed.
- **Success:** far organism against far principle without biology, with a confidence interval narrow enough to rule effects in or out.

### B5. Find organisms by function with an engineering-to-biology thesaurus (S–M)

- **Source:** Nagel, Stone & McAdams (2010), *An engineering-to-biology thesaurus for engineering design*, ASME IDETC, 117–128 (doi 10.1115/DETC2010-28233). It maps each engineering function term (for example "separate", "store", "transfer") to the words biologists use for the same function.
- **What we use now:** nothing from it directly. Biology and engineering are linked through a shared physical effect (the fixed list of 77), which is a different level from the thesaurus's function words. The organisms in E4–E5 were hand-picked from documented bio-inspired designs, so they are famous, and the name alone recalls the known use (E2).
- **Why:** this famous-organism cue is a confound in E5: removing the biology from a far organism also removes the cue to its known use (review R1). Organisms found from the requirement's function, through the thesaurus, need not be famous, and "far" could be defined by function distance rather than by documented use.
- **Experiment:** feasible and new, source used = f(how organisms are found: hand-picked famous / found through the thesaurus | requirement cards, generator, validated measures).
- **Success:** a pool of less famous organisms whose known use the language model cannot recall from the name (E2 recall well below 100%), usable in B4.

### B6. Check whether a concept really used the organism (S)

- **Source:** Holyoak & Thagard (1989), *Analogical mapping by constraint satisfaction*, Cognitive Science 13(3):295–355 (doi 10.1207/s15516709cog1303_1). Their ACME model treats an analogy as good when the mapping (1) keeps the source's structure (consistent one-to-one correspondences), (2) pairs elements of similar meaning, and (3) serves the goal.
- **What we use now:** only the spirit of it. Matching by a shared physical effect rather than by appearance follows the same idea that structure, not surface, carries an analogy. We do not score mappings.
- **Why:** E4 showed the models adopt an organism's design almost always, and the paper cannot tell real transfer of the mechanism from copying the organism's look or name. The reviewers asked how often concepts actually used the source.
- **Experiment:** for each concept, ask the model (or raters) to list its organism-to-design correspondences, then score them on the three constraints. Function: mapping score, share of concepts that really transfer = f(source | concepts from E5 or B4, rubric).
- **Success:** human raters agree on the mapping scores (κ ≥ 0.6), and the score separates concepts that use the organism's mechanism from those that only name it.

## C. Strengthen the design path

### C1. Audit the remaining 7 design models (M)

- **Why:**
  - Only 4 of 11 are audited.
  - Auditing found serious faults in 2 of them: 31 of 33 false passes, and 241 of 498.
  - 3 of the 6 E3–E4 base cards use unaudited models (review S6).
- **What:** for each, compare against a more detailed calculation, an established tool or published data. Use 200 random and 200 near-optimal designs per card, as in S1.
- **Success:** at most 1% false passes per model, or the model is fixed or dropped.

### C2. E3 and E4 at a size that can show differences (M)

- **Why:** with 6 base cards no test can go below p = 0.031 (review M4).
- **What:**
  - Build choice-sensitive families from at least 30 base cards, with 3 or more compatible design models where possible.
  - No single design model should work in more than about 40% of variants, so that always picking one fails.
  - Select the variants with a check that is independent of the optimiser under test (review M3), and pre-register the comparisons.
- **Function:** feasible = f(who sets the numbers, who chooses, source | ≥ 30 base cards, audited design models).
- **Also:**
  - put "optimise every compatible design model" into the code (review S9);
  - rerun the blue-morpho example with the corrected reflector (review S8).

### C3. More design models (M–L)

- **Why:** the design path can only rebuild 11 known design families.
- **What:** add design models for effects already in the effect list, starting with those that have earlier templates in `flbds/physics/`: evaporative cooling, wicking, porous flow, fins and diffusion. Each gets textbook test cases and an audit before use.
- **Success:** 15–20 audited design models. Every requirement card then has at least 3 compatible ones.

### C4. Recognition at full scale (S–M)

- **Why:** E1 used mostly famous organisms, the right name was always in the list, and BioCLIP 2 may have seen the photos (review S10).
- **What:** the planned full E1:
  - 100 organisms, half less famous;
  - photos taken outside iNaturalist where possible;
  - an "organism not in the list" condition;
  - the mechanism explanation scored against solution cards;
  - photo vs name vs both, to test whether the photo adds anything beyond the name.

## D. Further paths that would raise the work's value

### D1. From concept to tested object (L)

- **Why:** the reviewer's closest missing comparison is Luu et al. 2025, who lab-tested generated designs.
- **What:** take the best designs from the design path and either:
  - check them with simulation (finite elements for a sandwich panel, an optics transfer-matrix code for the reflector, CFD for riblets); or
  - build one simple prototype and test it. A fog-harvesting mesh in a humidifier stream is cheap; a superhydrophobic texture needs only a contact-angle test.
- **Success:** measured performance against the design model's prediction, with error bars.

### D2. A small designer study (M)

- **Why:** bio-inspired design tools are usually evaluated with people (BioSpark: 12 participants).
- **What:** 6–8 engineering students, within-subjects, each solving 2 requirement cards with and without the system's suggestions. Rate the outcomes blind (A1 raters).
- **Note:** keep it small. Treat it as qualitative evidence plus effect sizes, not significance tests.

### D3. Release a benchmark (M)

- **Why:** no bio-inspired design benchmark checks feasibility with physics and novelty with controls (Table 1 of the paper).
- **What:** package the following as a public benchmark with a scoring script and a licence:
  - requirement cards with numbers;
  - audited design models;
  - choice-sensitive variants;
  - dated inventions;
  - restated known solutions;
  - the blinded rating sheets.
- **Success:** others can score their own generator on the same cards. This is a contribution on its own, even if the generator results stay negative.

## E. Housekeeping that reviewers expect

- **Licence:** add a licence file. This is your decision; a common choice is MIT for code and CC BY for data.
- **Versions:** pin model revisions and the vLLM and open_clip versions for every new run. See `REPRODUCE.md`.
- **Reference rater:** record the exact rater model and version for any new AI ratings.
- **Pass marks:** keep writing them down before scoring. Reviewers rated this the project's strongest habit.

## When the research can be called complete

The study answers its own questions when all of these hold:

1. **Measures validated against people.** Human raters agree with each other, and the novelty and physics measures pass their pre-written marks against human ratings and dated inventions (A1–A4).
2. **Innovation measured fairly.** The feasible-and-new rate is measured with those measures, for a generator built to innovate (B1) and at least one other model (B3). Both effect-level and application-level novelty are reported (A5).
3. **The biology question answered.** Far organism against the same principle without biology, with a sample large enough to rule an effect in or out (B4).
4. **The design-path findings confirmed at size.** All design models audited, and E3–E4 on at least 30 base cards (C1, C2).
5. **Reproducible by others.** A licence, pinned versions, and the cards, design models and controls released (E, D3).

A negative answer on points 2 and 3 is still a complete result, once points 1, 4 and 5 hold.

## Suggested order

Each stage unlocks the next. The stages are ordered by dependency, not by calendar.

| Stage | Work | Question it settles |
|---|---|---|
| 1 | A1 step 1 (human spot check); A5; licence and version pinning | Are AI ratings close enough to human ones to keep using them during development? |
| 2 | A2 patents; A3 dated inventions; A4 physics check | Does a novelty measure and a physics check pass on held-out data? If not, the measurement work itself is the main result. |
| 2, in parallel | C1 audit; C2 larger E3–E4 | Is the design-path result (optimiser over language model; organisms as instructions) confirmed at a size that can show it? |
| 3 | B1 generator; B3 other generators | Are there any feasible and new concepts, confirmed by people? |
| 4 | B4 biology question, if B1 gives a measurable rate; otherwise D3 benchmark | Does biology help, now that it can be measured? |
| 5 | Write-up; a D item | A workshop paper (negative results or AI for design), or a conference paper (ASME IDETC) if B1/B4 are positive |

**The three paths that matter most:**

1. A1, because it answers the reviewer's main objection.
2. A2 with A4, because they give measures that pass.
3. B1, because it is the first generator designed to innovate rather than recall.
