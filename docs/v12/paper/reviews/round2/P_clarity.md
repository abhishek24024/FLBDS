# Clarity review: paper.html and experiments.html

Reviewer stance: a design researcher who works on bio-inspired design, SAPPhIRE and novelty assessment, and who is not an AI specialist.

## 1. Overall

**Paper. Clarity 2/5, conciseness 2/5.** The question is good and the negative result is honest. The prose, however, is written for someone who already knows the project. Almost every sentence carries two or three qualifiers, numbers or cross-references. The abstract is one ~330-word paragraph with nested parentheses ("…κ = 0.54, below its mark of 0.6, where 0 is chance and 1 is perfect, against 0.76 between two instances…"). Sections 5.2 and 5.4 read like lab notes. A design reader will follow the story (organism → design; concepts → feasible and new? → no; the measures are not yet trustworthy), but only with effort. Table 2 is useful, but there are too many terms to need one: about 35 entries, several of them invented.

**Experiments file. Clarity 3.5/5, conciseness 3.5/5.** It is plainer and better organised: each experiment has the same Why / Kept the same / Changed / Measured / Shows layout, which works well. Its weak points are the glossary paragraph at the top (dense, and a repeat of the paper) and a few labels that contradict the paper (Section 4 below).

## 2. Jargon list

| Term (location) | Problem | Fix |
|---|---|---|
| "Independent project (IP) report" (paper header) | The acronym is never used again, and in a paper about prior art a reader takes "IP" to mean intellectual property | Delete "(IP)" |
| "Physics Models" (paper subtitle) | The body calls these "design models" or "physics equations": a third name for one idea | "…with Physics Equations, Prior Art…" |
| SAPPhIRE (Intro ¶2) | Used before it is defined in §2 | Define it at first use, or move the sentence |
| SAPPhIRE elements (Table 2: "parts, their properties, physical effect, phenomenon, input, change of state, and function") | Renames the standard constructs (organ → "properties", action → "function", state change → "change of state"). SAPPhIRE readers will stumble | Use the standard names, with a plain gloss: "organ (properties needed for the effect)", "action (function)" |
| "design model" (throughout) | Clashes with "language model" and "species-recognition model". The abstract's "the larger models adopted its design model" uses *model* in two senses in one clause | "design type" or "design template", e.g. "the larger language models chose the organism's design type 96–100% of the time" |
| "card" (requirement card, solution card, base card) | Invented metaphor; nothing is a card | "requirement", "organism description"; "base requirement" and "variant" |
| "known organism" | "Known" already serves in "known use", "known solution" and "42 known" | "near organism", matching Fu et al.'s near/far |
| "far principle" | Coined term. Defensible, since it is the key control, but "far" now does double duty | "biology-free description" (or keep the term and define it once, in the Intro) |
| "innovation" (Table 2, Table 5, Abstract) | Redefined as "feasible and new". In design creativity, innovation implies adoption or market use. Elsewhere the documents say "invention" (Exp. E5: "most likely to be inventions") | Drop the term; say "feasible and new" everywhere |
| "new" / "novel" / "novelty score 3" / "identical to prior art" (Table 5) | Four expressions. "Identical" is never defined (score 0?) | Define "identical = score 0" in the caption, or delete that column (the text never uses it) |
| "feasible" | Two meanings: design path = meets every computed requirement; concept = rated 2 and meets its card. On top of this come "physically valid" (1 or 2), "buildable today" (2), and in the experiments file "physically sound" | Use "passes" for the design path and keep "feasible" for concepts only; replace "sound" with "valid" |
| "Rewrite" vs "restated known solution" vs "restatement" (Exp. E7) | "Restate" names two different things: the 30-word template, and a known solution written up as a concept | Call the 30-word version a "summary" |
| "restated known solutions" / "existing solutions rewritten" / "rewritten solutions" / "known solutions" | Four names for one control | Use one name: "known solutions written as concepts" |
| "rater instance" (paper) vs "second run of it" / "rater runs" / "second rater run" (exp.) | Two names | "second rater run" in both files |
| J, G; "graph method" (§5.5, Table 6) | Single-letter labels. "Graph" is never explained, and Fig. 1 calls G a "lookup" | "judge method" and "index method" (or "lookup"); drop the letters |
| RQ1–RQ5 and E1–E7 | Two numbering systems that do not align (RQ2 = E3, RQ5 = E6+E7) | Keep E-numbers only, and state each question in the section heading |
| "design numbers" vs "design variables" vs "numbers" | Two names | "design variables" once, defined; then "variables" |
| "Physics feedback (3 attempts × 7 rounds)" (Table 4) | Not explained; "attempt" and "round" are undefined | "up to 7 rounds of feedback, 3 independent tries" or delete the parenthesis |
| "7B, 72B: billions of parameters" | "Parameters" is undefined for this audience | "7B, 72B: model size (billions of internal numbers); larger is usually stronger" |
| Qwen3-**VL**-32B | "VL" is unexplained | "(VL: reads images)" |
| "low reasoning effort, temperature 0.7" (§5.5) | Undefined | Move to the repository or a footnote |
| "non-reasoning generator" (§7) | Undefined | "a model without a step-by-step reasoning mode", or cut |
| MT-Bench (§5.5) | An unnecessary aside | Cite [18] without the name |
| "checksum" (§4) | Defined, but unnecessary in the main text | "recorded and fixed its ratings before any comparison" |
| sign-flip test, Holm, Clopper–Pearson, bootstrap, t-distribution, AUC (§4) | A full statistics primer inside the method | One sentence in the text (95% CI; p corrected for several tests; κ). Move the rest to a footnote. The experiments file's plain version is better |
| AUC as a pass mark "≤ 0.65" (Table 6) | Counter-intuitive: lower is better here | Label it "How easily known solutions can be spotted by wording (0.5 = not at all; mark ≤ 0.65)" |
| "decidable" (§5.5) | Jargon | "both new-effect inventions it could judge" |
| "card variables name existing design models" (§7) | Cryptic | "the requirements' variable names hinted at existing designs" |
| "generative language model" (§9) | A new adjective introduced in the last section | Delete "generative" |
| "anchoring" / "instruction-following" / "design fixation" (§5.3) | Three labels for one observation | Say what happened ("chose the shown organism's design type almost always") and cite fixation once |
| iNaturalist (Exp. E1) | Undefined in the experiments file | "(a public wildlife-photo site)" |

## 3. Unneeded complexity

- **Abstract.** Split it into four short sentences: aim, system, three findings, open question. Cut "one-sided 95% upper bound 5.8% for that rating", "Cohen's κ" and the parenthesised scale. Example: "The best automatic physics check agreed with the AI rater less well than two runs of the rater agreed with each other (κ 0.54 vs 0.76)."
- **"Every term is defined in Table 2"** sits in the abstract, while Table 2 sits in §3, after the Intro and §2 have already used the terms. Move Table 2 to the start of §3 and shorten it to about 15 entries (cut Repeat, Development/held-out set, Design fixation, Rewrite and Base card from the table; define each in the one sentence where it is used).
- **§3 blue-morpho pilot.** "11 layer pairs (about 57 nm, refractive indices 1.92 and 2.16)… 8.8 nm from 470 nm (limit 10) with reflectance 0.66 (minimum 0.5)" becomes "The optimiser's multilayer met every requirement, by a small margin."
- **§5.2.** One paragraph mixes the benchmark, three planned tests, the failure modes and the faults found later. Split it: (a) results, (b) the audit as its own short subsection. Drop "(49 of 144; 31 of 96)" and the details of the heat-exchanger correction; "the heat-exchanger model has known faults (Exp. file)" is enough.
- **Table 4, row 6** ("Optimise every compatible design model, keep the best: 100%") is true by construction. Delete it. Rows 4–5 can go into the caption as "chance = 50%; first-listed rule = 54.9%".
- **§5.4.** The sentence starting "These judges read the original text, from which restated known solutions are easy to tell apart (AUC 0.91; the rater picked 8 of its 10 controls by wording), weakening this control" becomes "The judges could spot the known solutions from their wording, so this control was weak."
- **§4 Reference ratings.** "recording a checksum of its ratings (a fingerprint that exposes any later change)" becomes "fixed its ratings before any comparison".
- **§4 Validation sets.** The breakdown "275 reference ratings (218 blind): 115 for development (including the 57 unblinded ones…), 60…, 100…" belongs in a small table or in the experiments file.
- **§5.6.** "14 from G, 29 from J, 4 in both" and the two raters' 23/9 vs 17/6 counts can be a 3-row table (the experiments file already has one). Cite it instead.
- **Experiments file, top glossary.** It is the paper's Table 2 compressed into a single paragraph. Use a bullet list of about 8 terms, or simply refer to the paper.
- **Experiments file, "Same in every experiment" row.** It is not true for every experiment (see 4b). Replace it with a per-experiment line.

## 4. Inconsistencies between the two files

a. **The text numbers do not match the pooled tables (both files).** "9 points worse than random for the 7B, and 6 and 16 points better": Table 4 gives 43.6 − 50.0 = −6.4, 57.6 − 50 = +7.6 and 63.7 − 50 = +13.7. "Row 3 exceeded physics feedback by 35, 11 and 35": the table gives 39, 19 and 40. "Nature sentence raised… by 6–11 points": the table gives +6.4 and +6.4. "One organism lowered the 72B's rate by 13": the table gives 12.0. Presumably the text figures are base-card averages and the tables are pooled, but neither file says so. A reader will see errors. State "averaged over the 6 base cards" next to each such number, or give the same basis in both places.

b. **Language model in the design path.** The experiments file says Qwen3-VL-32B is used "in every experiment", yet E3 Part A used Qwen2.5-72B, and E3B and E4 used three language models.

c. **E1.** The paper says overruling "lowered genus accuracy by 6.6 points", but the table shows 96.7 → 91.1 = 5.6. Say whether the 6.6 is a per-species average. The paper also lists three identifiers, while the experiments file says "four options".

d. **Design models checked.** The paper says "only 2 of the 11 design models were checked against independent calculations", which leaves 9 unchecked. The experiments file says "Seven of the 11 design models have not been checked". Use one count.

e. **The old physics verdict.** §5.6 gives "held-out κ 0.26 against the rater"; Table 6 and Exp. E7 give 0.38. If these are different judges, say so.

f. **Table 6 row label.** The paper has "Concepts the rater judged known **and physically valid**, called new"; the experiments file has "Concepts the rater judged known, called new".

g. **Table 4 row 3.** The paper has "scored by the variant's optimiser result"; the experiments file has "numbers from the optimiser*". The experiments label implies the optimiser was run, which it was not.

h. **Close reading.** The paper says "an actuator mistaken for attachment"; the experiments file says "an actuator mistaken for a gripper". The concepts *were* grippers, so the experiments wording is self-contradictory.

i. **"Generator."** Exp. E3A says "a final calculation the generator never saw", but the paper reserves "generator" for the E5 concept writer.

j. **Results only in the experiments file.** Qwen as the physics judge ("accepted 16 of the 35"), "three rounds" of building the measures, Helms et al. 2009, and Vandevenne's two-person agreement appear only there. That is acceptable for a companion, but the paper should mention "two physics judges were tried".

k. **Names.** "Random compatible design model" / "Random design model"; "Fixed rule (first compatible…)" / "Always the first design model"; "physically valid" / "physically sound"; "innovations" / "inventions".

## 5. The 10 most important changes, ranked

1. **Reconcile the text numbers with the tables** (4a, 4c, 4d, 4e). State "pooled" or "averaged over base cards" every time. At present a careful reader sees arithmetic errors in §5.2 and §5.3.
2. **Cut the vocabulary.** Drop "innovation" (say "feasible and new"), J/G (say "judge method" and "index method"), the RQ numbers (keep E1–E7), "card" (say "requirement" and "organism description"), and "(IP)". Keep only the terms the argument needs.
3. **One name per idea across both files:** known solutions written as concepts; second rater run; physically valid; design variables; and "design type" instead of "design model", to end the clash with "language model".
4. **Rewrite the abstract** as about 150 words of plain sentences, with no κ scale, bound or nested parentheses.
5. **Use standard SAPPhIRE construct names** (action, state change, phenomenon, effect, input, organ, parts) with plain glosses, and define SAPPhIRE at first use (Intro). Design-creativity readers will notice the renaming at once.
6. **Separate the two meanings of "feasible"** (computed pass vs. rated 2 and meets the requirement), and stop using "physically sound" as a synonym.
7. **Move the statistics primer and model settings** (sign-flip, Holm, Clopper–Pearson, bootstrap, temperature, reasoning effort, checksum) to a footnote or the experiments file. Keep one plain sentence in the paper, like the experiments file's "Numbers" paragraph.
8. **Shorten §5.2:** split the audit into its own subsection; cut the morpho layer details (§3), Table 4 row 6, the failure counts and the heat-exchanger correction details.
9. **Fix the experiments file's "Same in every experiment" row**, the "numbers from the optimiser*" label and "actuator mistaken for a gripper".
10. **Move Table 2 ahead of first use and halve it**; define rarely used terms (repeat, development set, design fixation, summary) inline in the one place they occur, and drop the unexplained "identical to prior art" column from Table 5.
