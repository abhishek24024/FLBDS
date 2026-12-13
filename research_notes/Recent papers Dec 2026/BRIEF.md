# Brief: find recent papers we can implement in FLBDS

Today is 10 December 2026. Find papers published recently, most valuable if published in the last month (10 Nov – 10 Dec 2026); also acceptable: Sept–Nov 2026 if clearly important. Include arXiv preprints, journal articles (Design Studies, J. Mech. Des., J. Eng. Des., AI EDAM, Res. Eng. Des., JCISE, Design Science), and conference papers (ICED, DCC, IDETC, DESIGN, CHI, NeurIPS 2026, EMNLP 2026, AAAI, ICLR 2027 submissions on OpenReview).

## The project (FLBDS), for context
- Question: does biology (starting from an organism photo) help a language model produce engineering concepts that are both feasible and NEW, where new = uses a physical effect that no prior art uses for the same function (SAPPhIRE-based novelty score; Sarkar & Chakrabarti; Keshwani et al. 2017).
- System: photo -> BioCLIP 2 species recognition -> organism mechanism -> linked by a shared physical effect (fixed list of 77) to requirement cards (23 engineering needs) -> design types (11, with physics equations) -> optimiser sets numbers. A separate concept path: Qwen2.5-72B writes free concepts from 5 sources (none, "consider nature" sentence, known organism, far organism, far principle = same mechanism with biology removed).
- Open-weight models only (Qwen, gpt-oss, phi). One GPU node via a broker. No AskNature data (its terms forbid mining).
- Current problems to solve:
  1. Novelty check fails: LLM judges reading 14 retrieved papers, and an index of 18,980 Crossref/OpenAlex papers tagged with function + effect; misses old inventions; no patents yet.
  2. Physics/feasibility check fails: gpt-oss-120b with a 5-question Linsey decision tree and 10 votes, kappa 0.54 vs reference 0.76; unstable.
  3. Generator produces known solutions or physically wrong "new" ones; zero feasible-and-new concepts found.
  4. No human raters yet (2–3 can be recruited); an AI model is the reference rater.
  5. Organisms are famous (memorised); need less famous ones found by function.
  6. Photo -> new concept path not yet run.

## Rules
- Verify every paper against a primary source: open the arXiv abstract page, the publisher/DOI page, or OpenReview. Record the exact date of first posting/publication. Do NOT include a paper you could not open. Do not invent titles, authors, numbers or links.
- For each paper record: title; authors (first author et al.); date; venue; link; one-paragraph summary of the method and evidence; code/data availability (link if any, licence if visible); which FLBDS problem (1–6 above) it addresses; how exactly we would use it (concrete experiment: what is kept the same, what is changed, what is measured); effort (S = ~1 week, M = 2–3 weeks, L = longer); risks.
- Prefer papers with released code or a method simple enough to reimplement with open-weight models.
- Do not put any personal details in searches. Read-only: do not edit any file in the repository the repository.
- Write your report in Markdown to the path given in your task (under ~1,500 words), ranked best first, with a final "Top 3 to implement" list. Also list near-misses you checked and rejected, in one line each, so work is not repeated.
