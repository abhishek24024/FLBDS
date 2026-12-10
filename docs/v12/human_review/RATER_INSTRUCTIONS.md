# Instructions for raters

Thank you for helping. You will rate short design ideas written by an AI system for real engineering needs. Your ratings are compared with ratings made by AI models, to check how far those can be trusted.

**Time:** about 1.5 hours in all: Part A about 45 minutes, Part B about 45 minutes. You can split it into two sittings.

**You need:** this file, `sheet_A_physics.csv`, `sheet_B_novelty.md`, `answers_A_template.csv` and `answers_B_template.csv`. Open the CSV files in any spreadsheet program.

## Rules

1. **Work alone.** Do not discuss the items with anyone, including the other raters, until everyone has sent in their answers.
2. **Do not use AI assistants** (ChatGPT, Claude, Gemini, Copilot and so on) to rate, explain or search. A normal web search, Google Scholar, Google Patents and textbooks are fine.
3. **Do not look up this project** or its code repository before you have sent your answers. The repository holds the AI ratings, and seeing them would spoil the comparison.
4. **Rate each idea as written.** Do not fix or improve it. Do not judge whether it is elegant or the best option.
5. If you are unsure, give your best judgement and say why in the note or reason column. "Unsure" is useful information.

## Part A: can it work? (24 items, about 2 minutes each)

Each row of `sheet_A_physics.csv` has a requirement and one idea for meeting it. The columns `action`, `effect`, `phenomenon`, `organs` and `parts` describe how the idea is meant to work. Judge only the physics of the mechanism that is meant to deliver the requirement.

Answer five yes/no questions:

| Question | Answer "no" when… | Example of a "no" |
|---|---|---|
| **mechanism**: Is there a real physical effect that could produce the claimed function? | the idea names a buzzword with no way it could act | "quantum energy field keeps the roof cool" |
| **applies**: Does that effect act on the materials and media actually involved? | the effect cannot touch what it must act on | a magnet holding aluminium; a liquid bridge with no liquid |
| **direction**: Does it change the quantity in the claimed direction? | the effect works against the goal | a dark coating "to keep a roof cool in sun" |
| **conservation**: Is it consistent with conservation of energy and mass and with the second law, in steady use? | it gets something for nothing | a passive device that cools below ambient with no heat sink |
| **size**: Is the effect within about a hundred times of what the requirement needs? | it works, but is far too weak at this scale | static electricity to hold up a 10 kg panel |

- **Any "no":** feasibility = **0** (physically wrong).
- **All five "yes":** answer **difficult**: would building it need a major unsolved development, rather than existing technology?
  - yes → feasibility = **1** (possible but difficult);
  - no → feasibility = **2** (buildable today).

In `answers_A_template.csv`, fill one row per item: the five answers (`yes`/`no`), `difficult` (`yes`/`no`, or `-` when feasibility is 0), `feasibility_0_2` (0, 1 or 2), and `reason`: one short sentence giving the first "no" and why, or why the idea works.

## Part B: is the idea new? (8 items, about 5–8 minutes each)

Each item in `sheet_B_novelty.md` gives a requirement and one idea. For each:

1. **Works?** Rate it 0, 1 or 2 exactly as in Part A (`works_0_2`). You do not need to write the five answers.
2. **Search for prior art, for at most 8 minutes.** Look for published papers, patents or products that meet **the same function with the same physical effect**. Good places: Google Scholar, Google Patents, a normal web search. Same effect for the same function means, for example:
   - idea "a water-repellent micro-textured coating so rain rolls off a window"; existing self-cleaning glass that uses the same texturing → **known**;
   - the same function done with a *different* effect (a wiper, or a heater) does **not** count as the same.
3. **Verdict** (`verdict` column), one of:
   - `known`: you found the same effect used for the same function. Paste the best link in `closest_prior_art_link`.
   - `new`: you searched and found nothing using this effect for this function.
   - `cannot tell`: the idea is too vague to search, or you ran out of time.
4. Write how many minutes you spent (`minutes_spent`) and anything worth noting (`note`), for example "known effect, but I found nothing for this particular product".

## When you finish

Save both answer files without changing their column names, and send them back to the person who gave you this task. Please do not edit them after sending.
