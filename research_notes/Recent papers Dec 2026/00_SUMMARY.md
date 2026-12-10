# Recent papers we could use (search of 10 December 2026)

Four agents searched in parallel, one per area. The full reports, with near-misses already checked, are:
- `A_bid.md`: AI for bio-inspired design;
- `B_novelty.md`: automatic novelty assessment;
- `C_ideation.md`: novel idea generation and analogy;
- `D_feasibility.md`: physics feasibility checking.

The shared brief is `BRIEF.md`. FLBDS's six open problems, which the tables refer to by number:
1. The novelty check fails.
2. The physics check fails.
3. The generator gives known or physically wrong ideas.
4. There are no human raters.
5. The organisms are famous.
6. The photo → new-concept path has not been run.

Every paper below was rechecked against its primary record, and the title, first author and date matched:
- the arXiv API for arXiv papers;
- Crossref for the IDETC paper;
- the GitHub API for code repositories.

Two items could not be opened because the sites block automated access, so they are listed separately and not relied on.

## Published in the last month (10 Nov – 10 Dec 2026)

| Paper | Date | Problem | What we would do |
|---|---|---|---|
| Omar et al., *AltRA-Test: an alternative annotator test for LLM judges without shared annotators*, arXiv [2611.26073](https://arxiv.org/abs/2611.26073) | 19 Nov 2026 | 4 | Test whether the AI rater or a judge can stand in for a person, using ~100 concepts and our 2–3 recruited raters. No code; the test is short enough to reimplement. |
| Fortuna & Bertalanic, *Shared item-level error limits the aggregation of small language models in Fermi estimation*, arXiv [2611.16315](https://arxiv.org/abs/2611.16315) | 12 Nov 2026 | 2 | Explains why our 10-vote physics check stayed unstable: most error is shared within an item, so more votes barely help. Stop adding votes and add a calculation instead (next table). |
| Kurban et al., *Physics as the label for measuring and correcting materials reasoning in multimodal models* (MatPCR), arXiv [2609.12181](https://arxiv.org/abs/2609.12181) | v1 10 Sep, v2 22 Nov 2026 | 2, 6 | Make each concept state its key quantities with units, check them in code against our equations, and feed violations back for one revision. Licence is CC BY-NC-ND, so reimplement the idea, not the material. |
| Shen, Druckmann & Zou, *Unlocking LLM creativity in science through analogical reasoning*, arXiv [2605.11258](https://arxiv.org/abs/2605.11258) | posted May; NeurIPS 2026 poster Dec | 3 | A prompt-only sixth source: map the requirement onto a distant domain, then solve. Compare it with the far principle. Their novelty was judged by an LLM, not against prior art. |
| Schiller et al., *Automating cross-domain analogical reasoning: pure LLMs, agentic deep research and RAG for patent retrieval*, ASME IDETC 2026, [doi:10.1115/detc2026-194087](https://doi.org/10.1115/detc2026-194087) | proceedings online Dec 2026 | 1, 3 | Add a patent index, both as novelty evidence and as a patent-grounded analogy source. Their pure-LLM baseline keeps producing known solutions, like ours. Abstract only (ASME blocks fetching). |

The idea-generation report also lists *Ground, Iterate, Trace* (18 Nov 2026; not rechecked here). It found explicit analogy and bisociation steps no better than free-form revision. Any analogy-based generator we build should therefore be tested against plain revision as the control.

## Earlier this autumn, with released code (strongest candidates)

| Paper | Date | Problem | Code | What we would do |
|---|---|---|---|---|
| Sternlicht et al., *Old ideas, novel problems: the instability of LLM-based novelty evaluation*, arXiv [2610.02022](https://arxiv.org/abs/2610.02022) | 1 Oct 2026 | 1 | [allenai/novelty-eval](https://github.com/allenai/novelty-eval), Apache-2.0 | Run their prompt-variation protocol on our judges to measure how often novelty verdicts flip, before changing anything. |
| Yang & Wang, *Calculation and rejection diverge in language models tested at known mechanical limits*, arXiv [2610.38096](https://arxiv.org/abs/2610.38096) | 28 Oct 2026 | 2 | [Certified-feasibility-margins](https://github.com/nbbllxx0/Certified-feasibility-margins), MIT | Generate test items 10–30% beyond the hard limits of our 11 design types, then compare a plain "is this feasible?" question with our five-question check, on rejection rate and false alarms. |
| Liu et al., *Do AI scientists know what's new?* (ClaimNov), arXiv [2610.36511](https://arxiv.org/abs/2610.36511) | 27 Oct 2026 | 1, 3 | [emmatliu/claimnov](https://github.com/emmatliu/claimnov) | Check novelty claim by claim (function–effect, effect–embodiment), then revise only the claim that matches prior art. |
| Jung et al., *Cross-pollination retrieval: finding transferable ideas across fields in scientific literature*, arXiv [2610.25678](https://arxiv.org/abs/2610.25678) | 19 Oct 2026 | 5 | Apache-2.0 code and Hugging Face dataset (per report) | Query biology abstracts with each requirement card's function to find less famous organisms by function, instead of the famous 24. |
| Wadhwa et al., *Training reasoning models to generate diverse scientific ideas*, arXiv [2610.22324](https://arxiv.org/abs/2610.22324) | 15 Oct 2026 | 3 | [diverge_ideation](https://github.com/ManyaWadhwa/diverge_ideation) | Score each concept by quality times distance from earlier ones, with distance = a different physical effect; start as a prompt, then fine-tune later. |
| Li et al., *LLM judge validation under sparse overlap*, arXiv [2609.31857](https://arxiv.org/abs/2609.31857) | 25 Sep 2026 | 4 | — | How to spread a few human ratings across items so AltRA-Test (above) has power. |
| Kulikowski, *Same problem, different field: cross-domain solution import via domain-stripped computational fingerprints*, arXiv [2609.07595](https://arxiv.org/abs/2609.07595) | 7 Sep 2026 | 1 | Apache-2.0 (per report) | Strip field words from papers and concepts before matching, so reworded old inventions are still found. |

## Could not verify (not relied on)

- *PAGE: patent assessment with LLM-extracted technical feature graphs*, an ICLR 2027 submission on OpenReview (forum 9PIBnHzU1x). OpenReview refused automated access. Its rule is that an idea is new only if no prior document covers all its features; we already use this idea at the (function, effect) level.
- *Estimating LLM judge error rates and outcome prevalence with limited or no gold labels*, NeurIPS 2026 workshop page 161252. No exact date was visible, and OpenReview was blocked.

## Suggested order

1. **Measure before fixing (S, about 1 week each).**
   - Run Sternlicht et al.'s instability test on our novelty judges.
   - Build Yang & Wang-style margin items from our design-type equations to test the physics check.
2. **Human ratings that count (S).** Plan the 2–3 raters with Li et al.'s sparse-overlap design and analyse them with AltRA-Test.
3. **Then change the system (M).**
   - Add a calculation step for physics (MatPCR idea; Fortuna & Bertalanic say more votes will not help).
   - Add claim-level novelty with revision (ClaimNov).
   - Find organisms by function (cross-pollination retrieval or the Nagel et al. thesaurus).
   - Add an analogy prompt as a sixth source (Shen et al.), tested against plain revision.

Nothing new in the last month targets bio-inspired design itself. The A report found no new arXiv paper on LLM-based bio-inspired design since August, so the useful work comes from neighbouring areas.
