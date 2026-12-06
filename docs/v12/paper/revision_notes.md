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
| Metric definitions: Shah's measures, SAPPhIRE novelty, Linsey's feasibility tree | Table 2 and §4. Linsey's scale is cited through Vandevenne et al., who report its reliability. |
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
- **Readable without this project's history.** Earlier names (Mode A/B, physics card, NOBIO) do not appear. Every number is given with its denominator.
- **Length:** 6 pages including references.

## Corrections made while writing

- **The "fewer than 1% with more than 95% confidence" estimate** in `../experiments.md` (E5-R2 and E5-R3) and `../novel_concepts_reading.md` was a judgement made in conversation, not a computed bound.
  - The paper reports the computed bound instead: 0 of 50 random generated concepts gives a one-sided 95% upper bound of 5.8%.
  - It also reports the targeted screens (0 of 57, 0 of 39) as evidence, without a bound, because they are not random samples.
- **Citations.** Uncited references [15] and [18] are now cited: [15] for the nature instruction and [18] for counting split votes as undecided. References [22] (Linsey's thesis) and [23] (BlenderLLM) were added.
