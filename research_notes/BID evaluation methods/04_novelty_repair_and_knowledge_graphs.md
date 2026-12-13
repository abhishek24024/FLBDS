# 04 — How others handled FLBDS's novelty problems, and where knowledge graphs fit

Written 27 Nov 2026, after E5 (docs/v12/experiments.md) showed that our automatic novelty measure fails. Sources are notes 01–03 (marked with their section) and the papers linked below. Items marked [abstract] were checked only from an abstract or a search summary.

## 1. The problems E5 found, and what earlier work did about each

| Problem in E5 | Classical BID studies | AI/LLM BID systems | Non-BID idea generation |
|---|---|---|---|
| Novelty against what? | Avoided it: novelty is rarity within the study's own concepts (Shah's a-posteriori score), the control group's concepts (Vandevenne 2016), or a hand-searched product list (Keshwani 2017, which says the list is not exhaustive). Note 02 §4.1, §5.3. | A critic model plus a Semantic Scholar search (SciAgents), uncalibrated. Note 01 #9. | Retrieval against the literature: Semantic Scholar filter (AI Scientist); retrieve, compare and revise until novel (SciMON); facet-based retrieval and re-ranking (Idea Novelty Checker). |
| Unreliable raters | Human coders; a second coder on 7–30%; ≥ 70% agreement; disagreements settled by discussion (Keshwani: 60% → 90% only after discussion). Note 02 §5.3. | Mostly author grading or a same-family judge. Note 01 §4.5. | Si et al. 2024: LLM judges agreed with experts 43–53% of the time, while experts agreed with each other 56%. Note 03 #30. |
| Wrong physics passing as novel | Feasibility rated by experts; Vandevenne cut quality to a 3-level feasibility tree to reach κ = 0.86. Novelty rising without feasibility recurs. No one checked physics. Note 02 §4.1, §5.6. | Not checked (BioSpark measured lower feasibility and left it). Note 00 §5. | Si et al. 2025: once executed, AI ideas lost more than human ideas on every measure. Note 03 #31. |
| Controls recognisable by wording | Not an issue: human studies compare groups of people. | — | Si et al. 2024 rewrote every idea into one style with an LLM; experts then guessed the source at 50%. Note 03 #30. |
| Recreations taken as new | Rarely checked. | — | Gupta & Pruthi 2025: experts told to presume plagiarism found 24% of 50 LLM research documents copied or closely borrowed, including showcased examples; plagiarism detectors missed them. |
| No test that real novelty is recognised | — | — | Wang et al. (RND): use publication dates to build test sets (later papers are new relative to earlier ones) instead of expert labels [abstract]. |

**Summary.** BID papers did not solve these problems. They avoided them by defining novelty as rarity within one experiment and by using human coders. The fixes that exist come from AI-for-science idea generation: style normalisation, literature retrieval with re-ranking, adversarial searching for the source, and date-based tests.

## 2. Knowledge graphs

Not out of the picture. They appear in three roles.

1. **As the source of ideas.**
   - SciAgents walks random paths through a materials knowledge graph (note 01 #9).
   - Chen et al. 2024 predict missing links in a BID knowledge graph (note 01 #17).
   - AskNatureNet uses an LLM-extracted semantic network (note 01 #16).
   - Cui et al. 2026 run cross-domain retrieval over an engineering–biology graph (note 01 #13).
   - ResearchAgent uses an entity co-occurrence store.

   All are evaluated by case studies or same-family judges. None shows that its ideas are new against prior art.
2. **As prior-art knowledge.** Siddharth et al. 2022 built an engineering knowledge graph of entity–relation–entity facts from patent claims.
3. **As a novelty measure.**
   - TechNet term relevancy (Zhu & Luo 2023). It is confounded by text length (note 03 #4).
   - First-ever word combinations in patents (Arts et al. 2021; note 03 #36).

**What this means for FLBDS.** The novelty level that matters (≥ 3, a different physical effect) asks one question: has this physical effect already been used for this function? A graph of (function, physical effect, source) facts answers it by lookup, which is more reliable than a judge reading 14 abstracts.

The same graph also points the generator at unused function–effect pairs. Those then go to the physics check, because an unused pair is often unused because it does not work: every "new effect" in E5 was physically wrong.

**Risks.**
- The facts must be extracted from papers (and patents, if a source is found) with a language model, so extraction errors must be checked on a sample.
- A pair missing from the graph is evidence of novelty only as good as the graph's coverage.

## Sources (new in this note)

- Wang, Downey, Ji, Hope. SciMON. ACL 2024. https://aclanthology.org/2024.acl-long.18
- Gupta, Pruthi. All That Glitters is Not Novel. ACL 2025. https://aclanthology.org/2025.acl-long.1249 ; https://arxiv.org/abs/2502.16487
- Lu et al. The AI Scientist (Semantic Scholar novelty check). https://sakana.ai/ai-scientist/ [abstract]
- Shahid et al. Literature-Grounded Novelty Assessment of Scientific Ideas. SDP 2025. https://aclanthology.org/2025.sdp-1.9 [abstract; agreement figures not checked in the full text]
- Wang, Cui, Jiang, Yan. Enabling AI Scientists to Recognize Innovation (RND). https://arxiv.org/abs/2503.01508 [abstract]
- Baek et al. ResearchAgent. NAACL 2025. https://aclanthology.org/2025.naacl-long.342
- Siddharth, Blessing, Wood, Luo. Engineering Knowledge Graph from Patent Database. JCISE 22(2), 2022. https://arxiv.org/abs/2106.06739
