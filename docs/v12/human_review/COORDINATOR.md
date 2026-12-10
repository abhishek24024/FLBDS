# Small human check: guide for the coordinator

The paper's weakest point is that every reference rating comes from an AI model (the third-party review, `docs/v12/paper/third_party_review.md`, item M6). This packet is a small human spot check: 2 people (3 if possible), about 1.5 hours each.

## What it measures

| Part | Items | Question | Compared with |
|---|---|---|---|
| A, physics | 24 concepts, drawn with seed 2026 from the 100 held-out E5-P concepts | Can it work? 0, 1 or 2 by the five-question tree | the other human, the AI rater, the second AI rater, the physics judge (gpt-oss-120b) |
| B, novelty | 8 concepts, drawn with seed 2026 from the 39 flagged concepts that the blind second AI rater rated physically valid | Is the effect already used for this function? Short prior-art search | the second AI rater, which called all 8 not new |

What it can show:
- whether humans agree with each other about as well as the two AI rater instances (κ 0.76);
- whether the AI rater agrees with humans;
- whether humans also find the flagged "new" concepts to be known.

With 24 and 8 items the confidence intervals are wide, so report it as a spot check, not a reliability study.

## Who to ask

- People with an engineering or physics background (final-year undergraduate or above), for example classmates in mechanical, materials or chemical engineering.
- Not involved in this project. Do not tell them the hypothesis or the expected answer.
- 2 people is enough; a third helps if one rating looks odd.

## What to send each rater

Send only these five files from `docs/v12/human_review/`:

- `RATER_INSTRUCTIONS.md`
- `sheet_A_physics.csv`
- `sheet_B_novelty.md`
- `answers_A_template.csv`
- `answers_B_template.csv`

Do **not** send the repository link, the paper, `key_COORDINATOR_ONLY.json` or any results file until their answers are back. The repository is public and holds the AI ratings.

Ask each rater whether they agree to their anonymised ratings being published in the repository. Do not put their names in the repository.

## When answers come back

1. Save each rater's files as `docs/v12/human_review/answers/h1_A.csv`, `h1_B.csv`, `h2_A.csv`, `h2_B.csv` and so on, unchanged.
2. Record checksums **before** any comparison, and commit them:

   ```bash
   cd docs/v12/human_review/answers && shasum -a 256 *.csv > SHA256SUMS
   ```

3. Run the comparison:

   ```bash
   python scripts/v12/human_compare.py docs/v12/results/human_compare.json
   ```

4. Report in the paper's §4 ("Reference ratings") and §7 (Limitations):
   - human–human κ;
   - human–AI-rater κ;
   - human–judge κ;
   - the Part B verdict counts.

   Report them whatever they show.

## Rebuilding the packet

`python scripts/v12/human_build_packet.py` rebuilds the sheets and the key from the committed results with the same seed. The key is not committed (`.gitignore`); rebuild it the same way when you need it.
