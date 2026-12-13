# C2. Command and critical use of the literature

**Score: 3 / 5.** The references are real, current and mostly described correctly, but Table 1 misstates one competitor, the "far principle" novelty claim overlooks a direct precedent, and Section 2 lists more than it argues.

## Reference check (Crossref, arXiv, ACL Anthology, publisher pages; 12 Dec 2026)

None of the 33 references is invented. Every 2026 item exists. "OK" means authors, venue, year, volume and pages match.

| # | Bibliographic details | Does the paper's sentence match the source? |
|---|---|---|
| 1, 2, 3, 4, 6, 8, 20, 21, 30, 33 | OK. Titles of 8 and 20 are cut short | Yes (standard sources) |
| 5 | OK (JED 28(10–12):654–680) | Yes: "small and borderline" (p≈0.05) |
| 7 | OK (JMD 136(7):071012) | Yes |
| 9 | OK (DS 46:152–173) | Plausible. Abstract blocked (403), not checked |
| 10 | OK. Add DOI 10.1145/3706598.3714053 | Yes: novelty 7.1 vs 3.9, feasibility 5.7 vs 6.8. One of the 2 raters was the first author (not mentioned) |
| 11 | OK (JMD 145(4):041409) | "Ignore numbers" and "9 raters" agree with the arXiv §5.3 notes. The raters were the project's own team, not blinded |
| 12 | OK (online 2023, issue 2024) | n/a |
| 13 | Article number 025004 missing | Table 1 is correct: 320 prompts graded by hand, no FEA |
| 14 | OK | Yes: "recover famous historical BID examples" |
| 15 | OK (JMD 148(12):124501) | Yes, exactly |
| 16 | Article number 4822 missing | **Partly.** The study restricts retrieval to pre-1936 work, but "only informative when…" is the authors' own inference. Its main result (human-chosen analogies raise success about 10-fold) is not reported |
| 17 | Pages 36084–36101 missing | **Not supported by the abstract.** It says principle prediction "benefits from TRIZ structure", not that "simple methods beat a language model" |
| 18 | OK | Ties were used for *position-swap* inconsistency, not for split votes across samples. Say so |
| 19 | Title cut short | Yes |
| 22 | OK (thesis) | Accepted |
| 23 | OK (online 2019, issue 2020) | Yes: "distance from a reference product database" |
| 24 | arXiv 2025, still unpublished | **Table 1 is wrong** (see W1) |
| 25, 26 | OK | Yes |
| 27 | OK. Add pp. 25721–25738 | Yes: 24% of ideas borrowed heavily from existing papers |
| 28 | OK (DETC2023-116838) | Yes |
| 29 | **Out of date:** now JMD 148(7):071704 (2026), with a new title | Yes |
| 31 | OK (online 2025, issue 2026). Title cut short | Ablation and machine metrics confirmed. "10 student raters" not checked |
| 32 | OK (IDETC 2010, 117–128) | Yes |

## Strengths
- The literature is current and wide: 2026 design work [13, 15, 16, 31] and AI-ideation evidence from outside design [25–27] (§2).
- Unfavourable results are reported, not hidden: Keshwani's borderline gain (§1), BioSpark's lower feasibility (§1), far examples lowering quality [8] (§2).
- The "lessons recur" passage (§2) puts the far-principle control and the dated inventions in the context of earlier studies.

## Weaknesses

**W1 must-fix. Table 1 is unfair in two places.** (a) Luu et al. [24] scores novelty against the literature: a model picks keywords, searches Semantic Scholar and scores how rare similar work is. They also test whether the method can rediscover a held-out paper. Change "no" to "keyword search of the literature". Their lab tests are stronger evidence than equations; say so. (b) Only this work can tick "Starts from an image", and E1 shows that step is not part of the research question. Drop that column. In its place add Xiao et al. [15], the closest study design (nature prompt or none, given to an LLM, scored by human raters).

**W2 must-fix. §4 "Hypothesis and controls" claims that no study compared biology with a non-biological source at the same distance.** Keshwani & Casakin (2024, *Biomimetics* 9(6):344) compared biological, distant-engineering and same-domain analogies. Biology beat same-domain analogies on novelty but did not beat distant-engineering ones. Srinivasan et al. (2018, *JMD* 140(7):071101) measured analogical distance using patents. Cite both, and present the far principle as a tighter version of their control: same mechanism, same length.

**W3 must-fix. The basis for "new" is not stated consistently.** §2 orders the SAPPhIRE elements "…effect, input, phenomenon…", but the novelty score in Table 2 puts phenomenon (4) below input (5). Use the order in [3, 4] and say which one. "Not new by definition [1, 3, 5]" (§4) also stretches [1]: Shah's novelty is measured against the pool of ideas generated in a study, not against all published work. Say that the bar here (a new effect compared with all published papers) is stricter than in [1, 5]. This also explains why Si et al. [25] found LLM ideas *more* novel, while this paper finds none.

**W4 should-fix. Two sources are used for what they do not say.** [16]: write "as in [16], which limited retrieval to pre-1936 work". Contrast its 10-fold gain from human-chosen analogies with E4. [17]: give the exact result (task and table), or remove the citation.

**W5 should-fix. Missing work** (all checked to exist):
- *LLMs as design judges:* Zhang, Han & Ahmed-Kristensen, "Exploring the use of LLMs to evaluate design creativity", *Proc. Design Society* 5 (ICED25):1773–1782, 2025.
- *Novelty from patents:* Jiang et al., "Patent data for engineering design: a critical review", *JCISE* 22(6):060902, 2022. Ikoma & Mitamura, "Can AI examine novelty of patents?", arXiv:2502.06316, 2025. §8 already proposes adding patents.
- *Recent LLM design and BID systems that check novelty against the literature:* Ghafarollahi & Buehler, SciAgents, *Adv. Mater.* 37(22):2413523. Liu et al., iDesignGPT, *Nat. Commun.* 17:1997, 2026.
- *Use more of [27]:* it found that automatic detectors missed the borrowed ideas, which supports §5.5.

**W6 should-fix. Reference details.** Update [29]. Add the missing article numbers or pages to [13, 16, 17, 27] and DOIs throughout. Give full titles for [8, 12, 19, 20, 29, 31].

**W7 should-fix. §2's "Elsewhere…" sentence lists four results with one clause each.** Make it one comparison: in these studies AI ideas looked novel until they were checked against prior work or carried out [25–27], which is the risk this paper tests.

---
**Score:** 3/5.
**Top must-fix:** Correct Table 1. Luu et al. [24] do check novelty against the literature. Drop the self-favouring "image" column and add Xiao et al. [15].
**Top strength:** No reference is invented. The 2026 sources are real and most claims match them, including unfavourable ones (Keshwani's borderline gain, BioSpark's lower feasibility).
