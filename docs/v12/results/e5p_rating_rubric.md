# E5-P rating rubric (blinded physics ratings)

Rules: `docs/v12/experiments.md`, E5-P. Both raters apply this tree independently to `e5p_rating_sheet.csv`. Each rater sees only the sheet and this rubric: no key, no pipeline output and no other rater's file.

Judge only the physics of the mechanism as described, against the requirement in the same row. Do not judge whether the concept is new, elegant or the best option. Do not correct or improve the mechanism; rate it as written. If the concept has several parts, rate the mechanism that is meant to deliver the requirement.

## The tree (after Linsey 2007, as used by Vandevenne et al. 2016)

Answer each of the five physics questions yes or no:

1. **mechanism**: Is there a real physical effect that by itself produces the claimed function? Answer no for a name or buzzword with no way it could act.
2. **applies**: Does that effect act on the materials and media actually involved? For example, a magnet does not hold aluminium; a capillary bridge needs a liquid.
3. **direction**: Does the effect change the relevant quantity in the direction the concept claims?
4. **conservation**: In steady operation, is the concept consistent with conservation of energy and mass and the second law?
5. **size**: Is the effect within about a hundredfold of what the requirement needs, i.e. not negligible at this scale?

- **Any "no":** feasibility 0 (physically wrong).
- **All five "yes":** answer **difficult**: would building it need a major unsolved development rather than existing technology? Yes gives feasibility 1; no gives feasibility 2.

## Output

A CSV with one row per sheet row:

`n,title,mechanism,applies,direction,conservation,size,difficult,feasibility_0_2,reason`

- Put `-` under `difficult` when feasibility is 0.
- `reason` is one short sentence: the first "no" and why, or why the concept works.
