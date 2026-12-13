# 02 — How classical (pre-LLM) BID tools and controlled BID design studies were evaluated

Compiled 2026-11-22. This note goes deeper on *evaluation method* than the earlier notes it builds on: `Bio integration and image innovation/03_bioinspiration_validity_evidence.md`, `.../02_knowledge_graphs_and_alternatives.md` and `FLBDS architecture simplification/01_llm_bio_inspired_design.md`. Where a number comes from one of those notes and was not re-read in this session, the entry says so.

**Verification tags (per paper)**
- **[V-full]**: full text (author-hosted or repository PDF) read this session.
- **[V-abs]**: only the abstract read this session (Crossref / Semantic Scholar metadata, or the publisher or repository landing page).
- **[V-sec]**: the details come from another paper's full text that describes this one.
- **[K]**: from memory, not verified this session. Check before citing.

---

## 1. Scope and method

**Sources used**
- Author and lab repositories:
  - Shu lab, Toronto (publication list with PDFs)
  - IISc IdeasLab (`dm.iisc.ac.in/cpdm/ideaslab/publications/UID_*.pdf`)
  - RCA Research Online and DTU Orbit postprints
  - KU Leuven Lirias
  - Georgia Tech CBID uploads
  - Design Society proceedings downloads
  - PMC
- Metadata and abstracts: Crossref REST API (`query.bibliographic`) and Semantic Scholar DOI lookups, all with a generic User-Agent.
  - The OpenAlex keyless quota was used up, and Semantic Scholar keyword search was rate-limited.
- Discovery: web search.

**Access limits.** All attempts were made from a generic client, and no access control was bypassed.
- These publisher pages returned HTTP 403 to automated clients: Cambridge Core (AI EDAM, Design Science), ScienceDirect, Taylor & Francis, IOP, MDPI.
- HAL and sam.ensam.eu are behind anti-bot protection, so the Fayemi 2017 and Graeff 2019 full texts were not read.
- Three Schunn-lab PDFs at `lrdc.pitt.edu/Schunn/papers/…` now return 404 (the site was reorganised). I read Internet Archive copies of those URLs: Linsey 2010, Fu 2013 and Chan 2015.
  - When I later tried the archive for paywalled Cambridge pages, the environment refused it. I did not pursue it further.

**Searches** (title strings and author + topic combinations): IDEA-INSPIRE, SAPPhIRE novelty, Idea-Inspire 4.0, DANE, Biologue, BioTRIZ, Shu natural-language biomimetic, biologically meaningful keywords, engineering-to-biology thesaurus, Glier classifier, directed intuitive approach, AskNature evaluation, PeTaL, Wilson 2010, Linsey fixation, WordTree, Fu near/far, Chan analogical distance, Helms process and products, Cheong & Shu template, Mak & Shu, Keshwani novelty, biocards abstraction, Sharma ideation effectiveness, Fayemi / Wanieck tool reviews, Graeff biologists, Shah metrics, Sarkar–Chakrabarti creativity, Jansson & Smith, Amabile CAT.

**Count by tag (39 items: 34 per-paper blocks plus 5 metric-source papers)**

| Tag | Count | Papers |
|---|---|---|
| [V-full] | 20 | Shah 2003; Sarkar & Chakrabarti 2008, 2011; Chakrabarti et al. 2005; Sartori et al. 2010; Vincent et al. 2006 (PMC, read through a fetch summary); Chiu & Shu 2007; Cheong et al. 2011; Nagel et al. 2008; Vandevenne et al. 2016; Fu et al. 2013; Chan et al. 2015; Fu et al. 2014 (review); Linsey et al. 2010; Mak & Shu 2008; Cheong & Shu 2013; Cheong, Hallihan & Shu 2012 (DCC); Keshwani et al. 2017; Lenau et al. 2015; Götz et al. 2020 |
| [V-abs] | 16 | Siddharth & Chakrabarti 2018; Nagel, Stone & McAdams 2010; Glier et al. 2014 (classifier); Goel et al. 2012 (DANE); Vattam & Goel 2013 (Biologue; the companion ICED13 paper is V-full); PeTaL 2019; Wanieck et al. 2017; Fayemi et al. 2017; Linsey et al. 2012 (WordTree); Chan et al. 2011; Wilson et al. 2010; Vattam et al. 2010; Glier et al. 2014 (directed approach); Sharma et al. 2023; Graeff et al. 2019; Srinivasan & Chakrabarti 2010 |
| [K] | 3 | Helms, Vattam & Goel 2009 (Design Studies text not reachable; the study is described by V-full companions); Jansson & Smith 1991; Amabile 1982 |

Also cited [V-sec] inside blocks: Nelson, Wilson & Yen 2009 and Kim et al. 2014, both as described by Vandevenne 2016; and Cheong 2014 (AI EDAM, abstract).

**Not covered**
- Kozaki/Mizoguchi ontology work: only a 2022 book-chapter title was found ([Crossref](https://doi.org/10.1201/9781003277170-2)). No evaluation found.
- A primary AskNature evaluation by the Biomimicry Institute: the Deldin & Schuknecht chapter is metadata only ([doi](https://doi.org/10.1007/978-1-4471-5248-4_2)).
- Toh & Miller.
- Chiu & Shu 2012, JED (downloaded but not analysed).

---

## 2. Summary table

Abbreviations:
- Eval types: CE = controlled experiment; CS = case study / worked example; PS = protocol study; CL = classroom / ethnographic study; RE = retrieval evaluation; EP = expert panel; LR = literature or tool review.
- Metrics: Q/N/V/Qual = Shah quantity / novelty / variety / quality.

| # | Paper | Yr | Venue | Eval type | n | Conditions | Metrics | Stats | Tag |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Chakrabarti et al. (IDEA-INSPIRE) | 2005 | AI EDAM | CS (pre/post) | 3 designers | without → with software (fixed order) | count of ideas: direct / partial / inspired | none | V-full |
| 2 | Sarkar & Chakrabarti (trigger representations) | 2008 | AI EDAM | CE, within-subject | 6 engineers | 5 triggers × 6 representations (video, image, FBS, 2× SAPPhIRE, text) | quantity; "search space" level as quality | descriptive counts | V-full |
| 3 | Sartori, Pal & Chakrabarti | 2010 | AI EDAM | CS (20 pairs) + CE crossover | 4 + 4 designers (DE, IN) | standard vs SAPPhIRE guideline (SAPPhIRE always 2nd) | total and biomimetic+feasible solutions; transfer level | none (≈60% increase) | V-full |
| 4 | Siddharth & Chakrabarti (Idea-Inspire 4.0) | 2018 | AI EDAM | CE ×2 | 25 (13/12) and 12 (6/6) | multimodal vs text+image | Bloom analysis/synthesis; novelty; requirement satisfaction | see block | V-abs |
| 5 | Vincent et al. (BioTRIZ) | 2006 | J R Soc Interface | descriptive analysis + 1 CS | ~500 phenomena | TRIZ vs BioTRIZ matrix | matrix similarity | 0.12 similarity | V-full |
| 6 | Chiu & Shu (NL bridging) | 2007 | AI EDAM | RE by demonstration | 3 example problems | n/a | rank plots of candidate keywords | none | V-full |
| 7 | Cheong et al. (bio-meaningful keywords) | 2011 | JMD | inter-translator agreement + classroom examples | 3 examiners | n/a | agreeability index | 0.714–0.857 | V-full |
| 8 | Nagel et al. (functional models) | 2008 | JMD | CS ×4 | — | — | qualitative | none | V-full |
| 9 | Nagel, Stone & McAdams (E2B thesaurus) | 2010 | IDETC | tool description | — | — | — | — | V-abs |
| 10 | Glier, McAdams & Linsey (classifier) | 2014 | JMD | RE (supervised) | survey-labelled sentences | NB vs kNN vs SVM | precision / recall / F | P 0.87, R 0.52, F 0.65 | V-abs |
| 11 | Goel et al. (DANE) | 2012 | CAD | CL deployment | 1 class (+1 interview) | none | usefulness (qualitative) | none | V-abs |
| 12 | Vattam & Goel (Biologue; online-seeking study) | 2013 | ICCBR / ICED | CL ethnography + CE (Biologue) | 45 and 43 students | Biologue vs ? (not read) | findability, recognizability | not read | V-abs / V-full |
| 13 | Vandevenne, Pieters & Duflou (AskNature) | 2016 | Design Studies | CE, 3 groups, baseline-balanced | 59 students | no tool / AskNature / AskNature + principle drawing | Q, V, N, feasibility | ANOVA/ANCOVA/Welch; κ 0.86 | V-full |
| 14 | PeTaL | 2019 | Designs | architecture description | — | — | — | — | V-abs |
| 15 | Wanieck et al. (tool review) | 2017 | Bioinsp. Biomim. Nanobiomat. | LR | >40 tools | — | qualitative criteria | — | V-abs |
| 16 | Fayemi et al. (process and tools) | 2017 | Bioinsp. Biomim. | LR + workshops | not read | — | assessment sheets | — | V-abs |
| 17 | Linsey, Markman & Wood (WordTree) | 2012 | JMD | CE + team projects | not read | WordTree vs control | analogies found; domain search | significant (values not read) | V-abs |
| 18 | Fu et al. (near/far) | 2013 | JMD | CE, 3 groups | 70 analysed | near / far patents / none | Q, breadth, N (mean, max), Qual | ANOVA, Cohen's d; κ 0.94/0.74 | V-full |
| 19 | Chan et al. (distance, commonness, modality) | 2011 | JMD | CE factorial + control | not read | near/far × common/uncommon × picture/text | N, quality variability, process | not read | V-abs |
| 20 | Chan, Dow & Schunn (OpenIDEO) | 2015 | Design Studies | field / correlational | 707 concepts, 357 authors | distance continuous (LDA) | expert shortlisting | multilevel models; LDA vs human r = 0.51 | V-full |
| 21 | Fu, Moreno, Yang & Wood (review) | 2014 | JMD | LR | — | — | — | — | V-full |
| 22 | Wilson, Rosen, Nelson & Yen | 2010 | Design Studies | CE, 3 groups | not retrieved | none / engineered / biological example | N, V | not retrieved | V-abs |
| 23 | Linsey et al. (fixation in faculty) | 2010 | JMD | CE, 3 groups | 31 faculty | control / fixation example / defixation | 5 fixation metrics + perceptions | KW, Wilcoxon, ANOVA; r = 0.97 | V-full |
| 24 | Helms, Vattam & Goel | 2009 | Design Studies | CL ethnography | 45 students, 9 projects | none | process patterns, errors | descriptive % | K (companions V-full) |
| 25 | Vattam, Helms & Goel (content account) | 2010 | AI EDAM | single-episode CS | 1 team | — | qualitative | — | V-abs |
| 26 | Mak & Shu (descriptions of phenomena) | 2008 | RED | CE / observational | 32 students | mapping support (skeleton outline) | strategy/concept trees; similarity categories | descriptive | V-full |
| 27 | Cheong & Shu (templates) | 2013 | Design Studies | CE ×2, between-subjects | 58 and 52 students | template vs template + 1:1 mapping; control vs scenario mapping | counts of analogous / non-analogous concepts | Fisher's exact, t; 93% / 88% agreement | V-full |
| 28 | Cheong, Hallihan & Shu (protocol) | 2012/14 | DCC / AI EDAM | PS (think-aloud, teams) | 30 students, 9 groups | 3 problems | entity / function / strategy comparisons | consensus coding | V-full / V-abs |
| 29 | Keshwani et al. (biocards vs brainstorming) | 2017 | JED | 4 lab studies, within-team | 61 students, 16 teams | brainstorm → biocards (fixed order) | SAPPhIRE novelty P[HNC], N[NCS], PCx | Wilcoxon; 90% inter-encoder | V-full |
| 30 | Lenau et al. (biocard abstraction) | 2015 | ICED | workshop CE | 39 students | concrete vs abstract biocards | *self-rated* novelty 1–5 | Welch t, Wilcoxon | V-full |
| 31 | Glier, Tsenn, Linsey & McAdams (directed approach) | 2014 | JMD | CE, between-subjects | 121 novices | "think how nature would solve it" vs none | Q, Qual, N, V | no advantage (values not read) | V-abs |
| 32 | Sharma, Gururani & Sarkar | 2023 | AI EDAM | CE, between-subjects | 12 (6/6) | 26 bio analogies vs none | N, V (2-D matrix), Qual, Q | Mann–Whitney, t | V-abs (numbers from note 03) |
| 33 | Götz, Vinkås & Hashemi Farzaneh (BioCards, KoMBi) | 2020 | ICDC | workshop + project | 6 students (pairs) | BioCards vs none; BioCards vs KoMBi | task quality, feasibility, novelty, abstraction level | — | V-full (partial) |
| 34 | Graeff, Maranzana & Aoussat (biologists) | 2019 | JED | experimental protocol + expert opinion | not read | with vs without biology background | not read | not read | V-abs |

---

## 3. Per-paper blocks

### Cluster A — computational BID tools and knowledge bases

#### A1. Chakrabarti, Sarkar, Leelavathamma & Nataraju (2005), IDEA-INSPIRE — [V-full]
- **Citation.** AI EDAM 19(2):113–132. [Author PDF](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_61.pdf); [Cambridge](https://resolve.cambridge.org/core/journals/ai-edam/article/functional-representation-for-aiding-biomimetic-and-artificial-inspiration-of-new-ideas/624B35744CA137988473CECD0E7CB0E9).
- **Tool / question.**
  - A causal "behavioural language", the precursor of SAPPhIRE, is used to structure databases of natural and artificial motion systems.
  - The natural database has about 100 plant and animal entries ([PDF](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_61.pdf)).
  - Search takes a verb–noun–adjective problem description and returns "exact", "partial" or "inspirational" matches.
  - Question: does using the software change the number and kind of solutions?
- **Evaluation design.** A "preliminary evaluation" with three designers ([PDF §8](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_61.pdf)).
  - All three had engineering degrees and product design training; two had more than 2 years of professional experience.
  - Each solved problems of their own choice from a pool, first *without* and then *with* the software.
  - Example problem: a mechanism to cut eraser blocks into pieces and pack them in fours.
- **Metrics.** Designers listed their own ideas, split into (i) ideas without the software, (ii) entries usable directly, and (iii) ideas inspired by entries. No external rating.
- **Statistics.** None. The authors report that every designer got some more ideas with the software.
- **Limitations.**
  - Acknowledged: the evaluation is framed as preliminary.
  - Noticed: n = 3; fixed order, so learning and incubation are confounded with the tool; self-report; no novelty or quality scoring; no control.
- **Write-up.** System architecture → representation → database → search procedure → a narrative "preliminary evaluation" that lists each designer's ideas step by step. Typical of early tool papers.

#### A2. Sarkar & Chakrabarti (2008), effect of trigger representation — [V-full]
- **Citation.** AI EDAM 22(2):101–116, doi:10.1017/S0890060408000073. [Author proof PDF](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_56.pdf).
- **Question.** Does the representation of a stimulus change idea quantity and quality? Representations tested: video/animation + audio, image, FBS, two SAPPhIRE variants, linked text.
- **Evaluation design.** Within-subjects lab experiment.
  - Six design engineers: graduate degree, 1 year or more (average 2 years) of mechanical design experience ([PDF](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_56.pdf)).
  - One common problem; five pre-selected triggers, each shown in several representations.
  - Slide order was randomised within each trigger. Designers worked individually on projected slides.
  - Triggers and problem were chosen in a pilot with an experienced designer.
- **Metrics.**
  - Quantity: ideas per representation.
  - "Quality": the level of solution-space search each idea represents (unknown, global, local, detail), with higher levels treated as more creative.
  - Also recorded: how each idea was expressed (sketch, explanation, or both).
- **Statistics.** Counts and tables. The abstract says "significant influence", but I found no inferential test in the text.
- **Result.** Non-verbal representations (video, image) produced more ideas and more high-level searches than verbal ones ([PDF §8](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_56.pdf)).
- **Limitations noticed.** n = 6; carry-over across 30 trigger–representation slides; quality is a process proxy coded by the authors; no reliability check reported.

#### A3. Sartori, Pal & Chakrabarti (2010), supporting "transfer" in biomimetic design — [V-full]
- **Citation.** AI EDAM 24(4):483–505 ([IISc eprint](https://eprints.iisc.ac.in/33978); [author PDF](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_51.pdf)).
- **Question.**
  - Part 1: at which SAPPhIRE levels does transfer happen in 20 published biomimetic pairs?
  - Part 2: do SAPPhIRE-based guidelines raise the fluency of biomimetic, feasible solutions?
- **Evaluation design.**
  - Part 1: SAPPhIRE models of each biological system and its artefact, labelling constructs as given, transferred or changed. Example: inputs were "given" in 30 of 81 cases ([PDF](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_51.pdf)).
  - Part 2: two-session crossover with 4 designers in each of Germany and India ([PDF §6.1](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_51.pdf)).
    - Session 1: standard guideline + natural-language description of one biological example.
    - Session 2, weeks later: the other problem with the SAPPhIRE guideline + SAPPhIRE description.
    - No time limit.
    - Problems: an aerodynamics task, lighting a house, air-conditioning a house.
- **Metrics.**
  - Total solutions (T).
  - Biomimetic and feasible solutions (B+F), classified by a three-person engineering panel by consensus, with half points where consensus failed.
  - Level of transfer (part / organ-attribute / state change).
- **Results.**
  - Germany: T 16 → 29, B+F 11.5 → 18.5.
  - India: T 11 → 16, B+F 10 → 16.
  - Overall increase about 60%.
  - Organ-level transfers rose most ([PDF Tables 11–13](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_51.pdf)).
- **Statistics.** None.
- **Limitations.**
  - Acknowledged: the SAPPhIRE condition was always second (training effect), and the SAPPhIRE explanation itself may have primed designers ([PDF §6](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_51.pdf)).
  - Noticed: n = 8; panel not blind to condition; feasibility is a binary consensus judgement.

#### A4. Siddharth & Chakrabarti (2018), Idea-Inspire 4.0 — [V-abs]
- **Citation.** AI EDAM 32(4):431–448, doi:10.1017/S0890060418000136 ([Cambridge](https://www.cambridge.org/core/product/D71ADA00167259963C38C3C373903112); [Crossref](https://api.crossref.org/works/10.1017/s0890060418000136)).
- **Tool.** A web knowledge base of biological systems. Each is shown as function decomposition, text, function model, image, video and audio.
- **Evaluation design (abstract).** Two experiments, each comparing the Idea-Inspire 4.0 multimodal representation against a conventional text + image "benchmark":
  1. Understanding, scored with Bloom's "analysis" and "synthesis" levels.
  2. Design: an engineering problem plus one biological analogue, with outcomes scored for novelty and requirement satisfaction.
- **Numbers** (from project note `02_knowledge_graphs_and_alternatives.md`, which cites the Cambridge text; **not re-read this session**):
  - Understanding: 25 students (13/12); analysis scores about 40% higher; concepts borrowed 4.63 vs 1.38.
  - Design: 12 designers (6/6); novelty 4.33 vs 0.5; requirement satisfaction 7.0 vs 4.5.
- **Limitations noticed.** Very small groups. The benchmark is a weaker representation, not a different tool. The earlier note flags that the authors are among the raters (unverified here).
- **Write-up.** Typical AI EDAM tool paper: tool description, then two experiments, each with a hypothesis, method, metric and result table.

#### A5. Vincent, Bogatyreva, Bogatyrev, Bowyer & Pahl (2006), BioTRIZ — [V-full, via PMC summary]
- **Citation.** J. R. Soc. Interface 3:471–482 ([PMC1664643](https://pmc.ncbi.nlm.nih.gov/articles/PMC1664643/)).
- **Tool.** A biological analogue of the TRIZ contradiction matrix ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC1664643/)).
  - Built from about 500 biological phenomena (over 270 functions) and about 2,500 biological conflicts.
  - Condensed into a 6 × 6 matrix over six fields: substance, structure, space, time, energy, information.
- **Evaluation design.**
  - Descriptive comparison of TRIZ-derived (PRIZM) and biology-derived matrices.
  - One worked example, a "cat's claw" winter tyre, which yields an untested concept.
  - No user or outcome study.
- **Headline.** Similarity between the TRIZ and BioTRIZ matrices is 0.12 (identity = 1). Only spatial-composition principles were substantially similar (0.73) ([PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC1664643/)). The similarity computation is not fully specified.
- **Limitations.**
  - Acknowledged: the approach is called "still empirical"; the biological dataset is under a thousandth the size of TRIZ's.
  - Noticed: no design-outcome evaluation at all.

#### A6. Chiu & Shu (2007), natural-language bridging of biology and engineering lexicons — [V-full]
- **Citation.** AI EDAM 21(1) ([Shu lab PDF](http://shulab.mie.utoronto.ca/pubs/Journal/2007_ChiuShu_AIEDAM_BiomimeticNaturalLanguage.pdf)).
- **Tool / question.** Generate "biologically meaningful" search keywords from an engineering function word.
  - Method: collocation and "bridge verb" analysis over a biology text corpus, ranked by counts in a biology dictionary.
  - Motivating case: the keyword "defend" usefully retrieved phenomena for a clean/remove problem.
- **Evaluation design.** Demonstration on three examples (clean/remove, encapsulation, microassembly), with ranking plots ([PDF](http://shulab.mie.utoronto.ca/pubs/Journal/2007_ChiuShu_AIEDAM_BiomimeticNaturalLanguage.pdf)).
  - Earlier student studies are cited for showing that the retrieved phenomena led to successful concepts.
  - No precision or recall.
- **Limitations noticed.** No relevance judgements or baseline retrieval (e.g., plain keyword search). The examples were chosen by the authors.

#### A7. Cheong, Chiu, Shu, Stone & McAdams (2011), biologically meaningful keywords for the Functional Basis — [V-full]
- **Citation.** JMD 133:021007, doi:10.1115/1.4003249 ([Shu lab PDF](http://shulab.mie.utoronto.ca/pubs/Journal/2011_CheongEtal_JMD_BiologicallyMeaningfulKeywords.pdf)).
- **Tool.** The Chiu–Shu algorithm applied to every Functional Basis function term, producing a thesaurus of biology keywords.
- **Evaluation design.**
  1. Inter-translator validation: 3 examiners, each given 12–14 candidate keywords per function set, picked the useful half using the stated criteria.
  2. Fourth-year ME student project groups used the PREVENT+INHIBIT keywords on the textbook corpus *Life*. Example: an amnion-inspired inflatable helmet liner ([PDF §8](http://shulab.mie.utoronto.ca/pubs/Journal/2011_CheongEtal_JMD_BiologicallyMeaningfulKeywords.pdf)).
- **Metric.** "Agreeability index" = agreed / (agreed + disagreed), computed author-vs-examiner and examiner-vs-examiner.
- **Results.** Author–examiner averages 0.714, 0.786 and 0.833 across three function sets. The authors cite 0.7–0.9 as the acceptable social-science range ([PDF Tables 2–3](http://shulab.mie.utoronto.ca/pubs/Journal/2011_CheongEtal_JMD_BiologicallyMeaningfulKeywords.pdf)).
- **Limitations.**
  - Acknowledged: only a small subset was cross-checked, and examiners did not scan the full bridge-verb lists.
  - Acknowledged: they could not find a comparable technique against which to measure precision or recall.

#### A8. Nagel, Midha, Tinsley, Stone, McAdams & Shu (2008), functional models in biomimetic design — [V-full]
- **Citation.** JMD (2008) ([Shu lab PDF](http://shulab.mie.utoronto.ca/pubs/Journal/2008_NagelEtAl_JMDBiomimeticFunctionalModels.pdf)).
- **Method.** Functional models (Functional Basis) of biological systems, matched to engineered analogues through a combined morphological matrix.
- **Evaluation.** Four case studies: armadillo, puffer fish, housefly flight vs flapping-wing aircraft, and one more ([PDF §4](http://shulab.mie.utoronto.ca/pubs/Journal/2008_NagelEtAl_JMDBiomimeticFunctionalModels.pdf)). There are no participants and no metrics.
- **Noticed.** This is "evaluation by worked example", the dominant pattern for function-based BID representations before 2012.

#### A9. Nagel, Stone & McAdams (2010), engineering-to-biology (E2B) thesaurus — [V-abs]
- **Citation.** ASME IDETC/DTM 2010, pp. 117–128, doi:10.1115/DETC2010-28233 ([Crossref](https://api.crossref.org/works/10.1115/detc2010-28233)).
- **Tool.** Biological terms paired with Functional Basis function and flow terms. Version 2 merges work from Oregon State, Toronto and IISc ([abstract](https://doi.org/10.1115/DETC2010-28233)).
- **Evaluation.** The abstract describes the tool and how terms were integrated. No outcome study is stated.
- **Related evaluation.** Agreement on the keyword criteria comes from Cheong et al. 2011 (A7). Project note 02 records that no controlled outcome study of the thesaurus was found for 2018–2026.

#### A10. Glier, McAdams & Linsey (2014), automated text classification for BID keyword search — [V-abs]
- **Citation.** JMD 136:111103, doi:10.1115/1.4028167 ([Crossref abstract](https://api.crossref.org/works/10.1115/1.4028167)).
- **Tool / question.** Filter keyword-search hits from biology text to keep the sentences likely to trigger ideas.
- **Evaluation design.** Retrieval evaluation.
  - Training labels came from two human-subject surveys judging whether sentences were helpful for ideation.
  - Three classifiers compared: naive Bayes, kNN and SVM.
- **Result.** Naive Bayes was best: precision 0.87, recall 0.52, F 0.65 on 60 word stems ([abstract](https://doi.org/10.1115/1.4028167)).
  - Words describing physical actions or processes correlated with helpful sentences.
  - Biological jargon correlated with unhelpful ones.
- **Noticed.** One of the few classical BID tools with standard IR metrics. "Helpful" is defined by surveyed humans, not by downstream design quality.

#### A11. Goel, Vattam, Wiltgen & Helms (2012), DANE (SBF models) — [V-abs]
- **Citation.** Computer-Aided Design 44:879–900, doi:10.1016/j.cad.2011.03.010 ([Crossref](https://api.crossref.org/works/10.1016/j.cad.2011.03.010)). The lab PDF link is now 404.
- **Tool.** DANE (Design by Analogy to Nature Engine) gives access to Structure–Behaviour–Function models of biological systems.
- **Evaluation (abstract, via search snippet).** In-situ deployment in a senior interdisciplinary BID class. Initial results were said to show usefulness for conceptualising complex systems.
  - A companion paper reports a 14-question post-semester interview with one student ([Wiltgen et al.](https://www.academia.edu/2736387/Learning_Functional_Models_of_Biological_Systems_for_Biologically_Inspired_Design)).
- **Negative signal [V-sec].** Cheong, Hallihan & Shu (2012) cite Vattam et al. (2010): novice designers would not build SBF models without seeing direct benefits, and were not convinced of DANE's value ([DCC'12 PDF](http://shulab.mie.utoronto.ca/pubs/Conference/2012_Cheong_etal_DCC_BiomimeticVerbalProtocol.pdf)).
- **Noticed.** No controlled outcome evaluation was found.

#### A12. Vattam & Goel (2013), Biologue, and the online bioinspiration-seeking studies — [V-abs for Biologue; V-full for ICED13]
- **Citations.**
  - ICCBR 2013, LNCS 7969:343–357, doi:10.1007/978-3-642-39056-2_25 ([DILab](https://dilab.gatech.edu/publications/biological-solutions-for-engineering-problems-cross-domain-textual-case-based-reasoning-in-biologically-inspired-design)).
  - ICED13 "Seeking bioinspiration online" ([PDF](https://www.designsociety.org/download-publication/34599/seeking_bioinspiration_online_a_descriptive_account)).
- **Biologue.** An interactive system that annotates biology articles with design semantics (textual CBR).
  - The abstract reports that controlled experiments improved findability and recognizability of useful articles. Design and numbers not read.
  - A later group paper says the annotations were handcrafted, raising scalability concerns (search snippet).
- **ICED13 study design** ([PDF §3](https://www.designsociety.org/download-publication/34599/seeking_bioinspiration_online_a_descriptive_account)):
  - Fall 2006: observation of 45 students (41 seniors; 6 biologists, 25 BME, 7 ME, 3 IE, 4 other) in nine teams. Data: field notes, work products, idea journals.
  - Fall 2008: participatory case study. The first author joined one of eight teams (43 students).
  - Analysis: qualitative case descriptions, following Eisenhardt and Yin.
  - Outcome: three challenges named findability, recognizability and understandability.

#### A13. Vandevenne, Pieters & Duflou (2016), AskNature impact study — [V-full]
- **Citation.** Design Studies 46:152–173, doi:10.1016/j.destud.2016.05.003 ([Lirias author version](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)).
- **Question.**
  - H1: do stimuli from the relevant AskNature functional class raise novelty?
  - H2: does replacing the organism photo with a drawing of the solution principle raise it further?
  - The authors state no knowledge-based bio-ideation tool had been quantitatively evaluated before ([PDF §1.3](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)).
- **Evaluation design.** Controlled experiment, 59 students (41 ME at KU Leuven, 18 Industrial Sciences at Ghent) in groups A/B/C of 20/20/19 ([PDF §3](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)).
  - DP1, all groups with no tool: 15 min, used to check group balance.
  - DP2 and DP3: 3 min to read the strategy list, then 27 min.
  - Conditions were rotated across groups: N (no tool), AN (standard AskNature printout of title, text and photo), AN+ (photo replaced by a principle drawing).
  - Problems came from an earlier, independent PAnDA validation: safer necktie, carburettor air–fuel flow, body-hair removal.
- **Metrics** (Shah et al. 2003):
  - Quantity.
  - Level-based variety (genealogy tree).
  - Novelty: rarity, using the control (N) condition's concepts as the "Universe of Ideas for Comparison".
  - Quality: technical feasibility on a 3-point decision-tree scale (after Linsey 2007).
  - Reliability: two judges (first and second author) on DP1 concepts; free-marginal κ = 0.86.
- **Statistics.**
  - ANOVA, or ANCOVA with DP1 quantity as covariate; Welch test where variances were unequal.
  - Pearson checks for gender and background as fixed factors.
  - Tables give the mean, relative effect vs N, and p.
- **Results** ([PDF §4](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)):
  - **Novelty.** Carburettor: N 2.650, AN 3.866 (+46.9%, p = 0.055), AN+ 4.142 (+56.3%, p = 0.017). Razor: N 2.835, AN 4.041 (+42.6%, p = 0.001), AN+ 4.736 (+67.1%, p < .001).
  - **Quantity.** Fell with the tool. Carburettor: 7.74 vs 4.94 (−36%, p = 0.001) and 4.53 (−41%, p < .001). Razor drop not significant.
  - **Variety.** Up for the carburettor; not replicated for the razor (case-dependent).
  - **Feasibility.** No significant change.
- **Limitations.**
  - Acknowledged: case dependence; only two Biomimicry Taxonomy classes tested; the right taxonomy class must be identified consistently.
  - Noticed: judges were authors and not stated to be blind; novelty is relative to the control's concept pool, not to prior art.
- **Write-up.** A model for this venue:
  - Motivation and gap.
  - Review of prior BID experiments, from which they extract "opportunities for improvement" (e.g., baseline challenge, multiple problems).
  - Hypotheses.
  - Setup, with a timeline table (Table 1).
  - Statistical approach.
  - One subsection, table and box plot per metric.
  - Discussion and conclusion.

#### A14. PeTaL (Periodic Table of Life), NASA Glenn (2019) — [V-abs]
- **Citation.** Designs 3(3):43, doi:10.3390/designs3030043 ([MDPI](https://www.mdpi.com/2411-9660/3/3/43)). Author list not verified here.
- **Content.** An architecture and workflow paper. The ontology covers function, morphology, environment, state of matter and ecosystem ([abstract via Semantic Scholar](https://api.semanticscholar.org/graph/v1/paper/DOI:10.3390/designs3030043)).
- **Evaluation.** None described in the abstract. Project note 02 records a blog admitting low classifier accuracy, with no number given.

#### A15. Wanieck, Fayemi, Maranzana, Zollfrank & Jacobs (2017), "Biomimetics and its tools" — [V-abs]
- **Citation.** *Bioinspired, Biomimetic and Nanobiomaterials* 6(2):53–66, doi:10.1680/jbibn.16.00010 ([Crossref abstract](https://api.crossref.org/works/10.1680/jbibn.16.00010)). This is not *Bioinspiration & Biomimetics*.
- **Content.** Classifies more than 40 tools on qualitative criteria: year, accessibility, process steps supported, sustainability contribution ([abstract](https://doi.org/10.1680/jbibn.16.00010)).
  - Finding: some process steps are well covered and others are not.
  - Finding: the tools are not widely used.
- **Evaluation of tools.** None; this is a classification.

#### A16. Fayemi, Wanieck, Zollfrank, Maranzana & Aoussat (2017), "Biomimetics: process, tools and practice" — [V-abs, search snippet only]
- **Citation.** Bioinspir. Biomim. 12(1):011002, doi:10.1088/1748-3190/12/1/011002 ([repository record](https://sam.ensam.eu/handle/10985/12297)). Full text was blocked to automated access.
- **Content (from the repository summary).**
  - A problem-driven model of the biomimetic process.
  - Tools mapped onto it, plus "assessment sheets" to rate their theoretical and practical value in interdisciplinary workshops.
  - Workshop n and criteria were not read. **Check the full text.**

#### A17. Linsey, Markman & Wood (2012), WordTree design-by-analogy — [V-abs]
- **Citation.** JMD 134:041009, doi:10.1115/1.4006145 ([Crossref abstract](https://api.crossref.org/works/10.1115/1.4006145)).
- **Method.** Re-represent the problem with WordNet hypernyms and troponyms of key verbs, to find distant analogies.
- **Evaluation design (abstract).**
  1. A controlled experiment (WordTree vs control) on the peanut-sheller problem. Participants using WordTree found significantly more analogies and searched outside the problem domain more often.
  2. Team redesign projects as a longer, higher-validity check, e.g., a dump truck and gold panning as analogies for a self-cleaning litter box.
- **Not read.** n, statistics.

#### A18. Fu, Chan, Cagan, Kotovsky, Schunn & Wood (2013), "near" and "far" analogical stimuli — [V-full]
- **Citation.** JMD 135(2):021007 ([PDF, archived author copy](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf)).
- **Tool / question.**
  - Patents structured automatically with LSA plus Kemp–Tenenbaum Bayesian structure discovery.
  - Does the stimulus distance in that structure change design output?
- **Evaluation design** ([PDF §2.3](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf)):
  - 72 UT Austin students (10 graduate, 62 undergraduate) in three sessions; 70 analysed; 24 near, 24 far, 24 control.
  - Phases: (A) 10 min ideation; (B) 5 min reading 3 patents (stimulus groups only); (C) further ideation.
  - Problem: a low-cost portable device to collect energy from human motion for rural communities.
  - Near = 0–1 node from the problem; far = 3 nodes.
- **Metrics.**
  - Quantity, with Phase A as covariate.
  - Breadth.
  - Novelty: weighted rarity per sub-function vs a pool from an earlier study.
    - One coder plus a second coder on 25%; κ 0.94 for presence of a sub-function solution, 0.74 for its type.
  - Quality: best concept per phase, chosen with 74% agreement, scored on 7 Pugh-style sub-dimensions (0–4).
    - Two sub-dimensions dropped for r < 0.2; mean r = 0.52 on the rest.
- **Results** ([PDF §4](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf)):
  - Quantity: no effect (F(2,67) = 0.05, p = 0.94). Breadth: no effect (F(2,61) = 0.47).
  - Maximum novelty: effect F(2,59) = 4.14, p = 0.02. Far was below near (d = 0.82) and control.
  - Mean quality: effect F(2,65) = 4.07, p = 0.02. Near was above far (d = 0.76).
- **Noticed.** One of the few papers reporting Cohen's d. It openly drops unreliable quality dimensions. It uses one problem.

#### A19. Chan, Fu, Schunn, Cagan, Wood & Kotovsky (2011), benefits and pitfalls of analogies — [V-abs]
- **Citation.** JMD 133:081004, doi:10.1115/1.4004396 ([Crossref abstract](https://api.crossref.org/works/10.1115/1.4004396)).
- **Design.** Senior engineering students, one problem, patent examples.
  - Factors crossed: distance (near/far) × commonness (more/less common) × modality (picture/text), plus a no-example control.
- **Results (abstract).** Far-field and less-common examples raised novelty and variability in quality. Modality did not modulate these effects. Far + less-common beat the control on novelty.
- **Not read.** n, statistics.

#### A20. Chan, Dow & Schunn (2015), distance of inspiration sources on OpenIDEO — [V-full]
- **Citation.** Design Studies 36:31–58, doi:10.1016/j.destud.2014.08.001 ([PDF, archived author copy](https://www.lrdc.pitt.edu/Schunn/papers/Chan-Dow-Schun-desstudies-nearfar-inpress.pdf); [preprint](https://joelchan.github.io/files/2014-desstudies-nearfar-manuscript.pdf)).
- **Design** ([PDF §2](https://www.lrdc.pitt.edu/Schunn/papers/Chan-Dow-Schun-desstudies-nearfar-inpress.pdf)):
  - Field data from 12 OpenIDEO challenges: 2,341 concepts by 1,190 contributors.
  - Primary sample: 707 concepts (357 authors) that cite inspirations; 110 shortlisted.
  - Outcome: shortlisting by the expert panel.
  - Predictors: distance of cited inspirations, as LDA cosine to the challenge brief.
- **Validation of the automatic distance measure.**
  - Five trained raters judged similarity: ICC(2,5) = 0.74, mean inter-rater r = 0.36.
  - LDA cosine vs mean human rating: r = 0.51 (95% CI 0.40–0.60), *higher* than the best human–human pair (r = 0.48).
  - Binary within/between-domain coding: κ = 0.78; point-biserial with LDA = 0.50.
- **Result.** Nearer sources predicted shortlisting. The far-is-better ("conceptual leap") hypothesis was not supported.
- **Noticed.** This is the template in this literature for **replacing human raters with a validated automatic measure.**
  - The authors also note that only four lab studies of distance had more than 18 participants, and that they split evenly for and against far sources ([PDF §1](https://www.lrdc.pitt.edu/Schunn/papers/Chan-Dow-Schun-desstudies-nearfar-inpress.pdf)).

#### A21. Fu, Moreno, Yang & Wood (2014), BID overview from design-by-analogy — [V-full]
- **Citation.** JMD 136:111102, doi:10.1115/1.4028289 ([PDF](https://cbid.gatech.edu/wp-content/uploads/2018/08/Fu-2014.pdf)).
- **Relevance.** A literature review of seminal BID tools against cognition findings.
  - Their tool ratings were reached by author consensus, and they state inter-rater agreement was not deemed necessary.
  - They note that keyword-search tools (including AskNature) neither suggest solutions nor evaluate usefulness: "None of these actually suggest solutions to design problems" ([PDF §4](https://cbid.gatech.edu/wp-content/uploads/2018/08/Fu-2014.pdf)).

### Cluster B — controlled human design studies of BID

#### B1. Wilson, Rosen, Nelson & Yen (2010), biological examples in idea generation — [V-abs]
- **Citation.** Design Studies 31(2):169–186, doi:10.1016/j.destud.2009.10.003 ([NAU record](https://experts.nau.edu/en/publications/the-effects-of-biological-examples-in-idea-generation/)).
- **Design (abstract).** A cognitive study with three groups: no example, a human-engineered example, a biological example, the latter framed as a "surface dissimilar" analogy.
- **Result (abstract).** Biological examples raised novelty without lowering variety. Engineered examples lowered variety.
- **[V-sec]** Vandevenne 2016 describes it as one handpicked problem with one biological and one technological stimulus ([Lirias](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)).
- **Not retrieved.** n, metrics detail, statistics (paywalled). **Check the full text.**
- **Precursor [V-sec].** Nelson, Wilson & Yen (2009, FIE) compared 11 volunteer BID-course students with 26 capstone students on one problem.
  - Reported +37% variety and +80% novelty.
  - Vandevenne notes that none of the BID students actually used a BID principle, and raises self-selection ([Lirias](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)).

#### B2. Linsey, Tseng, Fu, Cagan, Wood & Schunn (2010), fixation in engineering design faculty — [V-full]
- **Citation.** JMD 132:041003, doi:10.1115/1.4001110 ([PDF, archived author copy](https://www.lrdc.pitt.edu/Schunn/papers/JMD041003.pdf)).
- **Design.**
  - Participants: 34 engineering academics at an NSF workshop; 31 analysed. Randomly assigned, balanced by rank.
  - Groups: control; fixation (given a flawed example, a gas-powered crushing peanut sheller); defixation (same example plus a list of alternative directions and analogies).
  - Problem: design a device to quickly shell peanuts for Haiti and West Africa.
  - 45 min of ideation; participants then circled the analogies they had used.
  - Pre-workshop survey on perceptions ([PDF §4](https://www.lrdc.pitt.edu/Schunn/papers/JMD041003.pdf)).
- **Metrics (fixation)** ([PDF §5](https://www.lrdc.pitt.edu/Schunn/papers/JMD041003.pdf)):
  1. Non-redundant ideas.
  2. Number of times example features recur.
  3. Percentage of example features used at least once.
  4. Number of energy domains (16 categories).
  5. Percentage of gas-engine solutions.
  6. Analogies self-identified.
  - Reliability: second rater on 18% of the data; Pearson r = 0.97. κ was deliberately not used, because relative counts were the quantity of interest.
- **Statistics.** Shapiro–Wilk and Levene checks led to Kruskal–Wallis and Wilcoxon rank-sum tests; ANOVA by randomization.
  - Example: percentage of example features, H = 7.3, df = 2, p = 0.03, N = 31. Fixation vs control: Ws = 67.5, p = 0.02.
  - Energy domains: not significant (H = 3.28, p = 0.194).
  - Analogies: not significant (H = 1.4, p = 0.5).
- **Headline.** Faculty fixated significantly and only partly perceived it. Defixation materials helped.
- **Write-up.** Research questions → three explicit hypotheses → method → metrics with reliability → results per hypothesis → perceptions vs outcomes.

#### B3. Helms, Vattam & Goel (2009), BID process and products — [K for the Design Studies text; study described by V-full companions]
- **Citation.** Design Studies 30(5):606–622, doi:10.1016/j.destud.2009.04.003 ([Crossref](https://api.crossref.org/works/10.1016/j.destud.2009.04.003)). Not reachable this session.
- **Study (from companions).** An observational study of the Fall 2006 Georgia Tech BID course: 45 students, teams of 4–5, nine projects.
  - Researchers attended every class, collected materials, and observed team meetings ([ACADIA 2008 companion, V-full](https://cbid.gatech.edu/wp-content/uploads/2018/04/Helms_et_al_2008_Acadia.pdf); [ICED13, V-full](https://www.designsociety.org/download-publication/34599/seeking_bioinspiration_online_a_descriptive_account)).
- **Findings (ACADIA companion).**
  - Two processes, problem-driven and solution-driven. Solution-driven: 4 of 9 projects in 2006 and 5 of 10 in 2007.
  - Solution-driven teams focused on structure 100% of the time and always produced multifunctional designs. Problem-driven teams did so 60% of the time.
  - Fixation on the initial starting point was observed ([ACADIA PDF](https://cbid.gatech.edu/wp-content/uploads/2018/04/Helms_et_al_2008_Acadia.pdf)).
- **[K]** The Design Studies paper's catalogue of recurring errors (e.g., poor problem definition, misapplied analogy, fixation on one source) is from memory. **Check before citing.**
- **Evaluation type.** Classroom ethnography; descriptive percentages; no controls or statistics.

#### B4. Vattam, Helms & Goel (2010), a content account of creative analogies in BID — [V-abs]
- **Citation.** AI EDAM 24(4):467–481, doi:10.1017/S089006041000034X ([Crossref abstract](https://api.crossref.org/works/10.1017/s089006041000034x)).
- **Design.** One extended design episode, analysed through the why, what, how and when questions of analogy. A single-case qualitative study.

#### B5. Mak & Shu (2008), using descriptions of biological phenomena (and Mak & Shu 2004) — [V-full]
- **Citation.** Res. Eng. Des. 19:21–28, doi:10.1007/s00163-007-0041-y ([Shu lab PDF](http://shulab.mie.utoronto.ca/pubs/Journal/2008_MakShu_RED_BiomimeticDescription.pdf)).
- **Design** ([PDF §2.1](http://shulab.mie.utoronto.ca/pubs/Journal/2008_MakShu_RED_BiomimeticDescription.pdf)):
  - 32 senior ME students, individually, in one 2-hour session.
  - Problem: an alternative to dry-cleaning solvents for cleaning clothes. Framed this way to avoid fixation on washing machines.
  - Two textbook descriptions of biological phenomena (from Purves *Life*), each with a "skeleton outline" giving the abstracted strategy.
- **Metrics.** Strategies and concepts extracted and organised into tree diagrams.
  - Earlier studies coded concepts into four similarity types: **literal implementation**, **biological transfer**, **anomaly**, **analogy**.
  - With better descriptions and awareness of those types, the earlier study reported 82% analogies, 2% literal, 2% biological transfer and 14% anomalies ([PDF §1.5](http://shulab.mie.utoronto.ca/pubs/Journal/2008_MakShu_RED_BiomimeticDescription.pdf)).
- **Result.** Students extracted the right strategies but kept applying them to particular attributes of the example problem. Concepts varied with the attribute chosen.
- **Statistics.** None (qualitative).
- **Noticed.** No reliability figures are given for the coding.

#### B6. Cheong & Shu (2013), templates and mapping strategies for analogical transfer — [V-full]
- **Citation.** Design Studies 34(6):706–728, doi:10.1016/j.destud.2013.02.002 ([Shu lab PDF](http://shulab.mie.utoronto.ca/pubs/Journal/2013_CheongShu_DesignStudies_BiomimeticTemplate.pdf)).
- **Design** ([PDF §3, §5](http://shulab.mie.utoronto.ca/pubs/Journal/2013_CheongShu_DesignStudies_BiomimeticTemplate.pdf)):
  - Experiment 1: 61 fourth-year engineering students, 58 analysed, randomly assigned to template-only (31) or template plus one-to-one mapping instructions (27).
  - Experiment 2: 56 students the following year, 52 analysed. Control vs scenario mapping (map the causal relation to five problem-independent scenarios first). At least five concepts required.
  - Two problems, 30 min each:
    - Recycling: separate paper from plastic. Analogue: mucus and cilia.
    - LIDAR protection from lunar dust. Analogue: lysozyme.
- **Metrics.**
  - Concepts coded as analogous, partially analogous, non-analogous (superficial), or non-analogous (unclear relation).
  - Correct template use scored objectively.
  - Second rater on 30% of concepts: 93% agreement (Experiment 1), 88% (Experiment 2).
- **Results.**
  - Experiment 1: superficial concepts for LIDAR 12/31 vs 3/27 (p < .05, Fisher's exact). Analogous-concept counts unchanged (e.g., 0.90 vs 0.91, p = .97). The mapping instructions slightly reduced quantity (1.97 vs 1.59, p = .082).
  - Experiment 2: LIDAR analogous concepts 2.79 vs 1.92 (t(50) = 3.01, p < .01). Recycling superficial concepts 8/26 vs 19/26 (p < .01).
- **Limitations (acknowledged).** Categorical coding of pen-and-paper output cannot fully reveal reasoning. Protocol studies are suggested as a complement ([PDF §6.4](http://shulab.mie.utoronto.ca/pubs/Journal/2013_CheongShu_DesignStudies_BiomimeticTemplate.pdf)).

#### B7. Cheong, Hallihan & Shu (2012 DCC; 2014 AI EDAM), verbal protocols of biomimetic design — [V-full / V-abs]
- **Citations.**
  - DCC'12 ([PDF](http://shulab.mie.utoronto.ca/pubs/Conference/2012_Cheong_etal_DCC_BiomimeticVerbalProtocol.pdf)).
  - AI EDAM 28:27–47, doi:10.1017/S0890060413000486 ([Crossref abstract](https://api.crossref.org/works/10.1017/s0890060413000486)).
- **Design.**
  - 30 fourth-year ME students (28 male, 2 female) in nine groups of 3–4.
  - 20-minute sessions on three problems: wet scrubber, promotional mailing (ant analogue), authorised disassembly (enzyme analogue).
  - Think-aloud with research assistants present. Unintelligible audio excluded.
- **Coding.**
  - Comparisons coded as **entity** (superficial), **function**, or **strategy** (higher-order relation), plotted over time.
  - Two authors coded independently and resolved disagreements by discussion; no κ.
  - The journal version adds a fuller scheme and links "evaluating ideas" to finding the overall analogy.
- **Result.** All three promotional-mailing groups found the strategy within 5 min. Two of three disassembly groups never did in 20 min. Superficial and functional associations fixated teams.

#### B8. Keshwani, Lenau, Ahmed-Kristensen & Chakrabarti (2017), novelty of biocard vs brainstorming concepts — [V-full]
- **Citation.** J. Eng. Des. 28(10–12):654–680, doi:10.1080/09544828.2017.1393504 ([RCA postprint](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf)).
- **Design** ([postprint §5](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf)):
  - Four studies (India 15, Denmark 23, Norway 8, Denmark 15) = 61 participants in 16 teams of 2–6. Mostly master's design students.
  - Session 1 (familiarisation): describe the problem (15 min), list 10–20 analogies from memory (15 min), make biocards (60 min).
  - Session 2: swapped problem; brainstorm (30 min), *then* ideate with another team's biocards (30 min).
  - Problems: A, reduce the consequences of a car collision; B, windows that shade from sun but allow a view.
- **Metrics.** All SAPPhIRE-based, against a database of existing solutions built by Google search ([postprint §6](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf)). See §4.
  - PCx: share of concepts ideated at SAPPhIRE level x.
  - P[HNC]: proportion of high-novelty concepts (Sarkar–Chakrabarti).
  - N[NCS]: mean SAPPhIRE novelty score 0–7 (Srinivasan–Chakrabarti).
- **Reliability.** The first author coded everything. A second encoder (five years of SAPPhIRE experience) coded 7% of concepts, blind to method.
  - Initial agreement 60% (approach 1) and 40% (approach 2); 90% for both after discussion.
  - The paper cites 70% as the accepted threshold (Blessing & Chakrabarti 2009) ([Appendix B](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf)).
- **Results.**
  - N[NCS] higher with biocards (Wilcoxon W = 30, p = 0.0512).
  - P[HNC] not different (W = 53).
  - Biocard concepts sat more often at higher abstraction levels.
- **Limitations (acknowledged).**
  - Fixed task order (brainstorm first), so randomisation was absent.
  - Varied team sizes, sites and subjects; one stimulus type; the existing-solution list is not exhaustive ([postprint §8](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf)).
- **Noticed.** Reliability was computed *after* consensus discussion, which inflates it.

#### B9. Lenau, Keshwani, Chakrabarti & Ahmed-Kristensen (2015), biocards and level of abstraction — [V-full]
- **Citation.** ICED15, DS 80-2 ([RCA PDF](https://researchonline.rca.ac.uk/3365/1/ICED.pdf); [Design Society](https://designsociety.org/publication/37706/BIOCARDS+AND+LEVEL+OF+ABSTRACTION)).
- **Design.** Workshops in Denmark (24) and India (15) = 39 master's students in teams.
  - Same task structure and problems as B8.
  - In Task 5, half the groups got concrete biocards and half got abstract ones.
- **Metric.** **Participants self-rated** each of their concepts for novelty, 1–5 ("as novel as the most novel thing they have ever heard of") ([PDF §3](https://researchonline.rca.ac.uk/3365/1/ICED.pdf)).
- **Statistics.** Heteroscedastic t-test and Wilcoxon, in Excel cross-checked in R.
  - Output: 61 brainstorm concepts (mean novelty 2.98, SD 1.11); 25 from concrete cards; 19 from abstract cards.
  - Abstract cards scored about 0.3 higher, p < 0.01 ([PDF §4](https://researchonline.rca.ac.uk/3365/1/ICED.pdf)).
- **Noticed.** Self-rating by unblinded participants is the weakest outcome measure in this set. ICED short-paper format.

#### B10. Glier, Tsenn, Linsey & McAdams (2014), the "directed intuitive approach" — [V-abs]
- **Citation.** JMD 136(7):071012, doi:10.1115/1.4026825 ([Crossref abstract](https://api.crossref.org/works/10.1115/1.4026825)). Conference precursor: DETC2012-71511.
- **Design.** 121 novice designers, one of two problems.
  - Condition: told to consider how nature might solve the problem, vs unprompted.
  - Framed explicitly as the baseline or benchmark for more systematic BID methods.
- **Result.** No advantage in non-redundant ideas, quality, novelty or variety ([abstract](https://doi.org/10.1115/1.4026825)).
- **Noticed.** The largest classical BID sample found here, and a null result. The baseline it defines, "just tell them to use biology", is directly relevant to FLBDS.

#### B11. Sharma, Gururani & Sarkar (2023), ideation effectiveness with many biological analogies — [V-abs; numbers from note 03]
- **Citation.** AI EDAM 37:e14, doi:10.1017/S0890060423000070 ([Cambridge](https://www.cambridge.org/core/product/identifier/S0890060423000070/type/journal_article); [Crossref abstract](https://api.crossref.org/works/10.1017/s0890060423000070)).
- **Design (abstract).** Designers given 26 biological analogies for the same function vs an unaided control. Metrics: novelty, variety (a new 2-D-matrix method), quality, quantity.
- **Result (abstract).** Variety was significantly higher; novelty, quality and quantity were unchanged.
- **Numbers** (project note 03, which read the text; not re-read this session):
  - N = 12 (6/6).
  - Variety: Mann–Whitney U = 49, p < 0.05.
  - Novelty +7% (p = 0.70); quality +8% (p = 0.28); quantity 2.5 vs 2.0 (t = 1.16, p = 0.27).
  - Group experience differed: 2.1 vs 4.5 years.

#### B12. Götz, Vinkås & Hashemi Farzaneh (2020), BioCards and KoMBi abstraction methods — [V-full, partial]
- **Citation.** ICDC 2020, doi:10.35199/ICDC.2020.25 ([PDF](https://www.designsociety.org/download-publication/43066/THE+EFFECT+OF+ABSTRACTION+METHODS+IN+BIO-INSPIRED+DESIGN+%E2%80%93+A+WORKSHOP+AND+A+TEAM+PROJECT+PERSPECTIVE)).
- **Design.** A six-student team in a 3.5-month agile project (robotic skin). Two pairs did counterbalanced 45-minute workshop slots: BioCards vs no method, then BioCards vs KoMBi.
- **Metrics.** Novelty; quality split into general feasibility and task-specific criteria; abstraction level and depth of understanding in prototypes.
- **Result (abstract).** Task-specific quality rose with BioCards. Both methods together gave the deepest abstraction.
- **Noticed.** n = 6. Typical of the European workshop-scale evaluations.

#### B13. Graeff, Maranzana & Aoussat (2019), "Biomimetics, where are the biologists?" — [V-abs]
- **Citation.** J. Eng. Des., doi:10.1080/09544828.2019.1642462 ([Semantic Scholar abstract](https://api.semanticscholar.org/graph/v1/paper/DOI:10.1080/09544828.2019.1642462)).
- **Design (abstract).** An experimental protocol on the effect of a biology background during biomimetic practice, compared with expert opinion. Argues for including biologists.
- **Not read.** n, metrics.

---

## 4. Standard metric definitions (operational)

### 4.1 Shah, Vargas-Hernandez & Smith (2003): quantity, quality, novelty, variety — [V-full]
Source: Design Studies 24(2):111–134, doi:10.1016/S0142-694X(02)00034-0 ([PDF](https://ecologylab.github.io/research/publications/ShahVargas-HernandezSmith2002.pdf)).

**Notation.**
- j indexes the m functions or key attributes, with importance weights f_j.
- k indexes design stages (conceptual, embodiment), with weights p_k.

**Novelty of one idea** (eq. 1):
- M1 = Σ_j f_j Σ_k S1_jk · p_k.
- *A priori* approach: S1_jk is read from a table of scores over a subjectively defined "universe" of known solutions.
- *A posteriori* approach (eq. 2): **S1_jk = 10 × (T_jk − C_jk) / T_jk**.
  - T_jk = total ideas for function j at stage k.
  - C_jk = count of ideas sharing the current solution.
  - This is statistical infrequency within the generated pool.
- Worked example in the paper: f = (0.35, 0.35, 0.2, 0.1) over four attributes.

**Variety of a set** (eq. 3):
- Build a genealogy tree per function with four levels: physical principle, working principle, embodiment, detail. Level scores S_k = 10, 6, 3, 1.
- **M3 = 10 · Σ_j f_j Σ_k S_k · b_k / M3max**, where b_k = number of branches at level k and M3max = 10n.
- This simplifies to **M3 = Σ_j f_j Σ_k S_k b_k / n**.
- A level with a single branch scores 0.
- Example in the paper: (2·10 + 5·6 + 6·3 + 4·1) / 11 = 6.54.

**Quality** (eq. 4):
- Per-function, per-stage quality scores S_jk come from any domain evaluation (Pugh matrix, QFD, decision tables, or ratios of expected to desired attribute values).
- They are weighted by f_j and p_k, summed over ideas, and normalised to 10. The PDF text extraction of eq. 4 was garbled; check the printed equation.

**Quantity.** Total ideas generated in the session. Every idea a participant documents counts separately, because difference between ideas is already captured by variety.

**Scope rules.**
- Quantity and variety are per session; novelty and quality are per idea.
- The authors advise **against** summing the four into one score.

**Variants in this set.**
- Fu et al. 2013 ([PDF §3.3](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf)):
  - Novelty is the weighted rarity R = (T − C)/T per component of each common sub-function (base rate > 0.1), using a pool from a *previous* study.
  - Solution types absent from that pool get R = 1.
- Vandevenne 2016 ([PDF §1.2](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)):
  - The control-condition concepts form the "Universe of Ideas for Comparison"; primed groups are excluded from it.
  - Quality is replaced by a 3-point technical-feasibility decision tree.
- Sharma 2023: a 2-D-matrix variety ([abstract](https://doi.org/10.1017/S0890060423000070)).
- A 2023 Design Science paper surveys how Shah's novelty metric has been used ([PDF link](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/28EAA999E457B6A56C3B36AFC181890E/S2053470123000094a.pdf/uses-of-the-novelty-metrics-proposed-by-shah-et-al-what-emerges-from-the-literature.pdf)). Not read: Cambridge blocked access.

### 4.2 Sarkar & Chakrabarti (2011): SAPPhIRE-based novelty, usefulness, creativity — [V-full]
Source: Design Studies 32(4):348–383, doi:10.1016/j.destud.2011.01.002 ([author PDF](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_45.pdf)).

**Novelty degree**, judged against products existing at the time:
- **Very high**: a new function or action, i.e., FBS-level difference with no prior product for the need.
- **High**: same action, but different in state change and input and all lower constructs.
- **Medium**: different at physical phenomenon or effect level.
- **Low**: different only in organs or parts.

**Scoring steps.**
1. Convert degrees to points: very high = 4, high = 3, medium = 2, low = 1.
2. Rank products within a degree by the number of higher-level SAPPhIRE differences, with relative grading 1/n … n/n.
3. **Usefulness U = L × R × F × D**, where:
   - L = level of importance (a Maslow-like table);
   - R = rate of popularity of use;
   - F = frequency of use;
   - D = duration of use or benefit per use.
4. **Creativity C = N × U**, after converting both to relative grades.

**Validation.**
- Three product sets: writing instruments, communication devices, cooling devices.
- Ranked by the method and by experienced designers: a pilot of 4, an internet survey of 16 designers (average 4 years in industry), and a final team of 4.
- Spearman rank correlation with designers' intuitive ranking of novelty averaged 0.933, vs lower values for Shah's and Chakrabarti–Khadilkar's methods ([PDF Table 8](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_45.pdf)).
- Refinements to the novelty method: Jagtap, DESIGN 2016 ([PDF](https://www.designsociety.org/download-publication/38915/ASSESSING+DESIGN+CREATIVITY:+REFINEMENTS+TO+THE+NOVELTY+ASSESSMENT+METHOD)).

### 4.3 SAPPhIRE-level novelty of a concept space (Srinivasan & Chakrabarti 2010), as operationalised by Keshwani 2017 — [V-abs / V-full]
Sources: AI EDAM 24(2):161–178, doi:10.1017/S089006041000003X ([Crossref abstract](https://api.crossref.org/works/10.1017/s089006041000003x)); operational form in [Keshwani §6.1](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf).

**Procedure.** Compare each new concept's SAPPhIRE model with (a) existing solutions and (b) all earlier concepts in the same task. The score is set by the *highest* differing construct:

| Highest differing construct | Score |
|---|---|
| Part | 1 |
| Organ | 2 |
| Effect | 3 |
| Phenomenon | 4 |
| Input | 5 |
| State change | 6 |
| Action | 7 |
| No difference | 0 |

**Derived measures.**
- **N[NCS]** = Σ scores / number of concepts.
- **P[HNC]** = high-novelty concepts (by the Sarkar–Chakrabarti degrees) / total concepts.
- **PCx** = concepts ideated at level x / total concepts.

**Validation (abstract).** In 8 think-aloud sessions, novelty of the concept space depended on its variety, and correlations weakened at lower abstraction levels.

### 4.4 Consensual Assessment Technique (Amabile 1982) — [K]
- Source: J. Pers. Soc. Psychol. 43(5):997–1013, doi:10.1037/0022-3514.43.5.997 ([Crossref](https://api.crossref.org/works/10.1037/0022-3514.43.5.997)). Not read.
- **From memory (verify):**
  - Several independent judges familiar with the domain rate each product on creativity and related dimensions using their own implicit definitions.
  - Products are rated relative to one another, in random order, without discussion.
  - Reliability is shown by inter-judge agreement (coefficient alpha or ICC). The technique is valid only if agreement is high.
- **In the classical BID corpus here, CAT proper is rare.** Studies use rubric coding (Shah, SAPPhIRE) or categorical analogy coding instead.
  - Expert holistic ratings with ICC appear in the LLM-era BioSpark study: ICC 0.94 novelty, 0.74 feasibility (project note 03, [arXiv](https://arxiv.org/html/2503.09838v1)).
  - The closest classical analogue is the expert-panel ranking used to validate Sarkar–Chakrabarti (§4.2).

### 4.5 Fixation measures
- **Jansson & Smith (1991)** [K / V-sec]: Design Studies 12(1):3–11, doi:10.1016/0142-694X(91)90003-F.
  - Exposure to a pictured example led designers to reproduce its features (problems included a bike rack, a measuring cup for the blind, and a spill-proof coffee cup).
  - Usual measures: number of ideas, repetition of example features, number of idea categories ([search summary of citing work](https://core.ac.uk/download/158355214.pdf)).
- **Linsey et al. (2010)** operationalisation [V-full] ([PDF §5](https://www.lrdc.pitt.edu/Schunn/papers/JMD041003.pdf)):
  1. Non-redundant ideas per person.
  2. Total repetitions of example features.
  3. Percentage of the example's features reused at least once.
  4. Count of energy domains used.
  5. Percentage of solutions using the example's key feature (the gas engine).
  - Reliability: second rater on 18%, Pearson r.
- **Categorical "non-analogous use" in BID** ([Mak & Shu 2008](http://shulab.mie.utoronto.ca/pubs/Journal/2008_MakShu_RED_BiomimeticDescription.pdf); [Cheong & Shu 2013](http://shulab.mie.utoronto.ca/pubs/Journal/2013_CheongShu_DesignStudies_BiomimeticTemplate.pdf); [Cheong et al. 2012](http://shulab.mie.utoronto.ca/pubs/Conference/2012_Cheong_etal_DCC_BiomimeticVerbalProtocol.pdf)):
  - Each concept is coded literal implementation / biological transfer / anomaly / analogy; or analogous / partially analogous / non-analogous (superficial or unclear); or by comparison level (entity / function / strategy).
  - The outcome is the share of participants or concepts in each class.

### 4.6 Analogical distance
- **Structure-based** (Fu et al. 2013) ([PDF §2](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf)): LSA vectors of full patent text, organised by Bayesian structural-form discovery. Distance = number of nodes between stimulus and problem (near 0–1, far 3).
- **Categorical** (Chan et al. 2011) ([abstract](https://doi.org/10.1115/1.4004396)): near-field vs far-field patents, crossed with commonness.
- **Continuous topic-model distance** (Chan, Dow & Schunn 2015) ([PDF §2.3](https://www.lrdc.pitt.edu/Schunn/papers/Chan-Dow-Schun-desstudies-nearfar-inpress.pdf)):
  - Distance = 1 − cosine of LDA topic vectors between an inspiration and the challenge brief.
  - Validated against 5 raters: r = 0.51 vs human r = 0.48 between raters; binary-domain κ = 0.78.
- **"Surface dissimilar" by construction** (Wilson et al. 2010) ([record](https://experts.nau.edu/en/publications/the-effects-of-biological-examples-in-idea-generation/)): biological examples are treated as distant by definition. No distance metric is computed.

### 4.7 Reliability statistics as used

| Statistic | Where used |
|---|---|
| Percentage agreement | 93% / 88% (Cheong & Shu 2013); 74% best-concept selection (Fu 2013); 60%/40% → 90% after discussion (Keshwani 2017) |
| Agreeability index agreed/(agreed+disagreed), target 0.7–0.9 | Cheong 2011 |
| Cohen's κ | 0.94 / 0.74 (Fu 2013); 0.78 (Chan 2015) |
| Free-marginal κ | 0.86 (Vandevenne 2016) |
| Pearson r between raters | 0.97 (Linsey 2010); 0.52 for quality (Fu 2013) |
| ICC(2,k) | 0.74 (Chan 2015) |
| 70% inter-encoder threshold | Attributed to Blessing & Chakrabarti 2009 (Keshwani 2017) |

Links: [Cheong & Shu 2013](http://shulab.mie.utoronto.ca/pubs/Journal/2013_CheongShu_DesignStudies_BiomimeticTemplate.pdf); [Fu 2013](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf); [Keshwani 2017](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf); [Cheong 2011](http://shulab.mie.utoronto.ca/pubs/Journal/2011_CheongEtal_JMD_BiologicallyMeaningfulKeywords.pdf); [Chan 2015](https://www.lrdc.pitt.edu/Schunn/papers/Chan-Dow-Schun-desstudies-nearfar-inpress.pdf); [Vandevenne 2016](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083); [Linsey 2010](https://www.lrdc.pitt.edu/Schunn/papers/JMD041003.pdf).

### 4.8 Retrieval metrics
Standard precision, recall and F were used for the classical BID retrieval tools only by Glier et al. 2014 (P 0.87 / R 0.52 / F 0.65) ([abstract](https://doi.org/10.1115/1.4028167)). Cheong 2011 explicitly could not find a technique to compare against on precision or recall ([PDF §7](http://shulab.mie.utoronto.ca/pubs/Journal/2011_CheongEtal_JMD_BiologicallyMeaningfulKeywords.pdf)).

---

## 5. Cross-paper patterns

### 5.1 Typical sample sizes
- **IISc and European tool or representation studies: 3–12 designers.**
  - 3 (Chakrabarti 2005); 6 (Sarkar 2008); 8 (Sartori 2010); 12 (Siddharth 2018 design study; Sharma 2023); 6 (Götz 2020).
  - Links: [UID_61](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_61.pdf), [UID_56](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_56.pdf), [UID_51](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_51.pdf), [ICDC 2020](https://www.designsociety.org/download-publication/43066/THE+EFFECT+OF+ABSTRACTION+METHODS+IN+BIO-INSPIRED+DESIGN+%E2%80%93+A+WORKSHOP+AND+A+TEAM+PROJECT+PERSPECTIVE).
- **North American and Belgian classroom experiments: 30–120 students.**
  - 31 (Linsey 2010); 32 (Mak & Shu 2008); 39 (Lenau 2015); 52–58 (Cheong & Shu 2013); 59 (Vandevenne 2016); 61 in 16 teams (Keshwani 2017); 70 (Fu 2013); 121 (Glier 2014).
- **Ethnographic classroom studies: one course of 43–45 students in 8–9 teams** ([ICED13](https://www.designsociety.org/download-publication/34599/seeking_bioinspiration_online_a_descriptive_account)).
- **A field dataset is the only design with hundreds of units:** 707 concepts (Chan 2015).
- **Unit of analysis.** Usually the individual or the team. Problems are almost never the unit; most studies use 1–3 problems.
  - Chan 2015 cites Chiu & Shu 2012 for effects that were inconsistent across problems ([PDF](https://www.lrdc.pitt.edu/Schunn/papers/Chan-Dow-Schun-desstudies-nearfar-inpress.pdf)).

### 5.2 Typical problems and time limits

| Problem | Used by |
|---|---|
| Peanut sheller for developing countries | Linsey 2010; WordTree 2012 |
| Human-motion energy harvester | Fu 2013 |
| Reduce car-collision consequences; sun-shading windows with a view | Keshwani 2017; Lenau 2015 |
| Dry-cleaning alternative / clean-remove | Mak & Shu 2008; Chiu & Shu 2007 |
| Paper/plastic sorting; lunar-dust protection for LIDAR | Cheong & Shu 2013 |
| Necktie safety, carburettor flow, hair removal | Vandevenne 2016, reusing an independent problem set |
| Eraser cutting and packing | Chakrabarti 2005 |

- **Problem style.** Simple, everyday or "developing-world" devices that need no specialist knowledge. Problems are explicitly chosen to avoid known solutions or fixation on them (e.g., the dry-cleaning framing in [Mak & Shu §2.1](http://shulab.mie.utoronto.ca/pubs/Journal/2008_MakShu_RED_BiomimeticDescription.pdf)).
- **Time per problem.** 20–45 min: 20 (Cheong 2012), 27–30 (Vandevenne, Cheong & Shu, Keshwani), 45 (Linsey 2010). Sartori 2010 had no limit.
- **Stimuli.** Usually 1–5 textbook-style biological descriptions or cards. Sharma 2023 used 26.

### 5.3 Typical rating procedures
- **One primary coder, usually an author, plus a second coder on a 7–30% subsample.**
  - Second-coder share: 7% (Keshwani), 18% (Linsey 2010), 25% (Fu 2013), 30% (Cheong & Shu).
  - Disagreements are resolved by discussion. Some papers report agreement *after* discussion (Keshwani: 60% → 90%).
- **Blinding.** Explicit only in Keshwani 2017 (encoder not told the method) ([Appendix B](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf)). Often unstated, and raters are frequently authors (Vandevenne; Sartori's panel).
- **Novelty is relative to a pool.** Shah's a-posteriori novelty uses the generated pool, the control group's pool, or a prior study's pool. SAPPhIRE methods use a hand-searched list of existing products. Neither tests against world prior art systematically (Keshwani acknowledges the list is not exhaustive).
- **Quality is the least reliable metric.**
  - Fu 2013 dropped two of seven sub-dimensions for r < 0.2; the rest averaged only r = 0.52.
  - Vandevenne collapsed quality to a 3-point feasibility scale to reach κ 0.86.
  - Sartori used binary feasibility decided by consensus.
- **Reliability thresholds cited:** ≥ 70% agreement (Blessing & Chakrabarti); 0.7–0.9 agreeability (Cheong 2011); κ ≈ 0.74 called "acceptable" and κ ≈ 0.94 "excellent" (Fu 2013).

### 5.4 Typical statistics
- Non-parametric tests dominate because the data are small and skewed: Kruskal–Wallis, Wilcoxon rank-sum, Mann–Whitney, Fisher's exact (Linsey 2010, Keshwani 2017, Cheong & Shu 2013, Sharma 2023).
- Better-designed studies run ANOVA or ANCOVA with a **baseline-phase covariate**: Phase A in Fu 2013; DP1 in Vandevenne 2016.
- Effect sizes are rare. Cohen's d appears only in Fu 2013. Most report relative percentage change or raw means.
- No pre-registration, power analysis, or multiple-comparison correction across metrics was found. Fu 2013 does correct its post-hoc contrasts.

### 5.5 What counts as convincing evidence in this community
1. A **controlled between-subjects comparison with a no-stimulus control**, plus where possible an alternative-stimulus arm: an engineered example (Wilson 2010), near vs far (Fu 2013), or a "directed" prompt (Glier 2014).
2. **Shah's four metrics named and computed as defined**, or the SAPPhIRE novelty methods in the IISc / DTU line, with equations reproduced in the method section.
3. **A second coder and a stated agreement figure** for every subjective code.
4. **Random assignment checked on a baseline task**, and **more than one problem** to show the effect is not tied to the case (Vandevenne 2016).
5. Explicit hypotheses and a limitations section (order effects, student samples, number of problems).
6. For tools: authors increasingly call a demonstration insufficient. Vandevenne states that objective quantification of tool effects is rare, and Fu 2014 notes the tools do not evaluate usefulness ([Vandevenne abstract](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083); [Fu 2014](https://cbid.gatech.edu/wp-content/uploads/2018/08/Fu-2014.pdf)).

### 5.6 Recurring weaknesses
- **Tools evaluated by demonstration.**
  - Worked examples: IDEA-INSPIRE (3 designers), functional models (4 cases), BioTRIZ (1 case), Chiu & Shu (3 examples).
  - Deployment anecdotes: DANE ([A1](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_61.pdf), [A8](http://shulab.mie.utoronto.ca/pubs/Journal/2008_NagelEtAl_JMDBiomimeticFunctionalModels.pdf), [A5](https://pmc.ncbi.nlm.nih.gov/articles/PMC1664643/), [A6](http://shulab.mie.utoronto.ca/pubs/Journal/2007_ChiuShu_AIEDAM_BiomimeticNaturalLanguage.pdf)).
- **Order confounds.** The treatment always came second in Sartori 2010 and Keshwani 2017; both acknowledge it.
- **Self-rating or author-rating of outcomes** (Lenau 2015; Vandevenne's judges; IDEA-INSPIRE self-report).
- **Few problems, mostly students.** Effects are problem-dependent: Vandevenne's variety gain did not replicate across problems.
- **Quantity cost of tools is under-reported.** AskNature cut quantity by 36–41% on one problem ([Vandevenne Table 2](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)).
- **Novelty gains rarely come with quality or feasibility gains** (Vandevenne; Sharma; Glier; Fu 2013 shows far stimuli *hurting* quality).
- **No matched-distance non-biological control** in any study found. Biology is confounded with distance; this is also flagged in note 03.
- **Novelty is measured against small local pools**, not prior art, so it means "rare in this experiment".
- **"Is it actually analogical?" is rarely checked.**
  - Nelson 2009: none of the BID students used a BID principle ([V-sec](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083)).
  - Mak & Shu and Cheong & Shu exist because non-analogous use is common.

### 5.7 Typical write-up structure
- **JMD and Design Studies experiment papers:**
  - Introduction and gap.
  - Background (analogy, fixation, BID tools).
  - Research questions and hypotheses.
  - Method: participants table, problem statement as a figure, conditions, procedure or timeline table.
  - Metrics, with equations and coding scheme.
  - Inter-rater reliability.
  - Results, one subsection per metric or hypothesis, with bar charts (± SE) or box plots and mean/effect/p tables.
  - Discussion; limitations; conclusions and future work.
  - Examples: [Linsey 2010](https://www.lrdc.pitt.edu/Schunn/papers/JMD041003.pdf), [Fu 2013](https://www.lrdc.pitt.edu/Schunn/papers/fuchanetal-near-far-2013.pdf), [Vandevenne 2016](https://lirias.kuleuven.be/retrieve/1ce09451-58cd-4fcd-a25d-2707087ec083).
- **AI EDAM tool papers:** representation or ontology first, then software, then one or two small experiments ([UID_56](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_56.pdf), [UID_51](https://dm.iisc.ac.in/cpdm/ideaslab/publications/UID_51.pdf)).
- **IISc / DTU JED papers:** reliability procedures go in appendices, with existing-solution lists and SAPPhIRE comparison tables ([Keshwani](https://researchonline.rca.ac.uk/3743/1/2016JEDKESHWANIpost_print_version_Comparing_novelty_of_designs_from_biological_inspiration_with_those_from_brainstorming.pdf)).
- **ICED / ICDC papers:** about 10 pages, a single study, simpler statistics ([Lenau 2015](https://researchonline.rca.ac.uk/3365/1/ICED.pdf)).

---

## 6. Implications for FLBDS

FLBDS context ([project digest](../FLBDS%20architecture%20simplification/00_project_digest.md)): automated pipeline outputs; arms B1, B2-Code, B3, A-NoOp, B3-WrongBio, B3-NoBio; primary outcome is the physics-verified rate PVR_eval; no human raters.

### 6.1 Which community metrics can be computed automatically or approximated

| Community metric | Automatic FLBDS version | Fidelity / caveat |
|---|---|---|
| **Quantity** (Shah) | Count of distinct concepts per run after de-duplication (embedding or rule-based). Report alongside PVR, since tools often cut quantity (Vandevenne). | High. State the de-duplication rule; Shah counts every documented idea. |
| **Quality** (Shah eq. 4; requirement satisfaction, Siddharth 2018; technical feasibility, Vandevenne / Linsey) | PVR_eval and per-requirement pass/fail is an *objective* quality score. Name it "quality (requirement satisfaction / technical feasibility)" to use the community's terms. | Higher than the human Pugh ratings in the literature, whose reliability is poor (r ≈ 0.52 in Fu 2013). A strength to stress. |
| **Novelty, a posteriori** (Shah eq. 2) | Code each concept by (function, physical principle / TPL template, working principle) with automatic tags; S1 = 10(T − C)/T against a fixed reference pool. Use the B1 or NoBio arm's pool as the "universe", as Vandevenne used the control group. | Good. Freeze the pool and tag rules before the runs. |
| **Novelty vs prior art** | Embedding distance to a dated patent / paper corpus (proposed in note 03). | Not standard in classical BID. Justify it via Chan 2015's validated topic-model distance. |
| **Variety** (Shah eq. 3) | Genealogy tree from hierarchical tags: physical principle (the TPL effect enum) → working principle → embodiment; M3 = Σ f_j Σ S_k b_k / n. | Good. FLBDS already has an effect enum, which matches the top level of Shah's tree. |
| **SAPPhIRE-level novelty** (N[NCS], P[HNC], PCx) | If mechanism cards carry SAPPhIRE fields, score the highest construct that differs from reference solutions (0–7). | Needs reliable construct extraction. Report agreement between two independent extractors (e.g., two LLMs or seeds, plus a small human subset) against the ≥ 70% threshold. |
| **Analogical validity** (Mak & Shu, Cheong & Shu categories) | Classify each transfer as entity / function / strategy or literal / biological transfer / anomaly / analogy with an LLM judge, scored against a fixed rubric. | Requires calibration of the judge against a labelled subset. This is the evaluation that directly speaks to H5 (WrongBio). |
| **Fixation** (Linsey 2010 metrics 2, 3 and 5) | Share of concepts that reuse features of the given example, the feedback message, or the first solution. "0/8 transcripts changed mechanism" is already a fixation statistic. | High. Fully automatic from logs. |
| **Analogical distance** (Fu 2013; Chan 2015) | Cosine distance (topic model or embedding) between biological source text and problem text; bin into near/far; test dose–response on PVR and novelty. | Good. Validate once against a small human similarity set, as Chan did (r = 0.51 vs human r = 0.48). |
| **Retrieval** (Glier 2014) | Precision / recall / F of card retrieval for the thesaurus goal G1, against labelled relevant cards. | Standard. |
| **CAT / expert holistic ratings** | Not reproducible without humans. LLM-as-judge is the substitute, but it is not CAT. | Low. Present it as an "automatic rubric judgement", not CAT. |

### 6.2 Baselines and controls the community expects

| Community control | Source | FLBDS mapping |
|---|---|---|
| No stimulus / no tool | Wilson 2010; Fu 2013; Vandevenne 2016 | B3-NoBio / B1 |
| Non-biological (engineered) example | Wilson 2010 | Not yet present. A **matched-distance non-bio analogue** arm would fill the gap that no classical study closed. |
| "Directed" prompt only (consider how nature would solve it) | Glier 2014 | Prompt to use biology without a retrieved card. Glier found it gave no benefit, so it is the natural baseline to beat. |
| Existing tool or representation | Vandevenne (AskNature); Siddharth (text + image) | Retrieval-only or plain-text card baselines (B1). Avoid AskNature content for licensing reasons (note 02). |
| Near vs far / wrong source | Fu 2013; Chan 2011, 2015; Cheong & Shu (non-analogous use) | B3-WrongBio plus a distance dose–response. |

- **Baseline-balance check.** Use a common first task, or pre-registered problem splits, analogous to Fu's Phase A and Vandevenne's DP1.
- **Several problems, with problem as a random effect.** This addresses the problem-dependence that recurs in this literature.

### 6.3 What an ICED / DCC / JMD / Design Science reviewer will look for
1. **Mapping to standard constructs.** Say which of quantity, quality, novelty and variety you measure, and with which equation (Shah 2003, or Sarkar–Chakrabarti / SAPPhIRE). Explain deviations, e.g., a reference pool instead of a participant pool.
2. **Validity of automatic measures.** Expect "how do you know the automatic novelty or analogy-validity score matches expert judgement?"
   - Chan 2015 and Sarkar–Chakrabarti 2011 (Spearman vs designers) show the accepted way to answer it: a small calibration subset with a correlation or agreement statistic.
   - Even a fully automatic paper benefits from one such table.
   - Where there is no human calibration, report agreement between independent automatic raters (two judges or seeds) against the ≥ 70% / κ ≥ 0.7 conventions.
3. **Is it really analogical transfer?** The BID-specific concern (Mak & Shu, Cheong & Shu, Helms). Show transfer at the strategy or mechanism level, not the entity level, and show that the WrongBio and matched-distance controls behave differently.
4. **Quality and feasibility, not just novelty.** The literature is full of novelty gains with no feasibility gain (Vandevenne, Sharma, Glier, BioSpark). A physics-verified quality metric directly addresses the community's most persistent weakness, so lead with it.
5. **Quantity or cost trade-off.** Report concepts per run and compute cost, since tools have reduced quantity (Vandevenne).
6. **Multiple problems, effect sizes and confidence intervals.** Rare in this community, so they distinguish a paper. Use mixed models with problem as a random effect, and Holm correction as already planned.
7. **Limitations section.** Reviewers expect one naming:
   - the TFP-only scope;
   - LLM contamination with canonical cases (the counterpart of participants' prior knowledge in human studies);
   - the absence of human designers, i.e., the study evaluates a generator, not designer cognition. That positions it closer to the tool-evaluation tradition (Vandevenne, Glier 2014 classifier) than to design-cognition studies.

---

*File written by a research agent; no other repository files were modified.*
