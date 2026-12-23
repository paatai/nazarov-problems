Curated by Paata Ivanisvili

# Second literature sweep (from 19:20 PT, Monday 21 December 2026)

The first sweep (December 20, 2026; `INSTRUCTIONS.md`, `LOG.md`, reports `A.md` … `H2.md`) scanned the citing works of every source paper and searched for the problem under its own name. This second sweep covers all 134 problems that are still
open or partly open, and it looks where the first sweep did not look.

## Work under this assumption
**Assume that each problem has already been solved in the literature, but under another name, in another field, or as a corollary that nobody has noticed. Find that paper.** Only when the search is exhausted, say "no change".

For each problem of your batch:
1. Read the sheet (`problems/<id>-*/problem.tex`): verbatim statement, precise restatement, previous results, our progress, what is open. Read the block of the first sweep, so that you do not repeat it.
2. **Translate** the question into at least three other vocabularies (for example: operator theory, probability, geometric measure theory, PDE, control theory, signal processing, combinatorics, number theory, physics, statistics, computer science, optimization) and search with these words.
3. **New postings**: arXiv listings and searches for work submitted or updated since December 15, 2026, in the relevant categories; also journals that published online in the last weeks.
4. **Older and less visible work**: theses, lecture notes, conference proceedings, seminar abstracts, Russian-language journals (Zap. Nauchn. Sem. POMI, Algebra i Analiz, Mat. Sbornik, Doklady, Funkts. Anal.), habilitation theses, problem lists with comments, MathOverflow and Math StackExchange answers,
   talks (IAS, MSRI/SLMath, Oberwolfach reports, ICERM, HIM, IHES), homepages of the authors of the source, "private communication" and "to appear" references in the source and in the papers that cite it.
5. **Corollaries**: is there a recent strong theorem (last 15 years) that implies the answer, or a known counterexample that settles it? Say which theorem, with its exact hypotheses, and give the derivation in a few lines. A correct short derivation from published theorems is a very valuable result of this sweep.
6. Verify every hit in the paper itself (exact statement, hypotheses, quantifiers, exponents), not in the abstract only. Check every link (HTTP status, title, authors).

## Verdicts
SOLVED (refereed) / SOLVED (preprint by established researchers, not disputed) / CLAIMED (unrefereed manuscript written mainly by AI tools, or a machine-checked claim without a readable proof; stays open) / SOLVED BY COROLLARY (give the derivation) / PARTIAL – NEW RESULT / NO CHANGE.
Every verdict other than NO CHANGE needs the exact citation (authors, title, venue, year, arXiv id, DOI, theorem number), a match check, and what remains open. Such verdicts get a second independent check before anything is changed.

## Rules
- No git command that writes. Write only your report `catalog/recheck/sweep2_<batch>.md` in the repository. Downloads go to /tmp.
- First line of the report: "Curated by Paata Ivanisvili". No names of technology companies, AI labs or AI products, no e-mail addresses. (Neutral wording: "an unrefereed manuscript with AI assistance disclosed".)
- Do not contact anybody, do not post anything.
- Do not spend time on questions whose only content is a numerical constant.
- Order your work: first the problems where a hidden solution looks most likely. Save the report early and extend it as you go.
- Pacific time (`TZ=America/Los_Angeles date`). Finish within about three hours.

## Report format
A table first (problem, verdict, one line). Then one block per problem with: translations used, searches (tool, query, number of hits), papers opened (with what they prove and why it does or does not answer the question), verdict, citations. At the end: a list "promising leads" with statements that would follow from two or
three known theorems but need a proof of a page or more, each with a precise formulation; these go to the constructors.

## Final message
Under 40 lines: all verdicts other than NO CHANGE with the exact citation and the derivation or match check in two or three sentences, the list of promising leads (one line each), and the md5 of the report.

## Batches
- **A**: N010, N013, N015, N016, N017, N019, N020, N021, N023, N026, N027, N028, N029, N032, N033, N034.
- **B**: N037, N038, N040, N041, N045, N046, N047, N049, N050, N051, N052, N053, N054, N055, N056, N058, N060.
- **C1**: N062, N064, N066, N067, N068, N069, N076, N078, N080, N082, N084, N099, N100.
- **C2**: N086, N087, N088, N089, N091, N092, N093, N094, N095, N096, N097, N098, N225.
- **D**: N101, N104, N105, N106, N108, N109, N110, N112, N113, N114, N115, N116, N118, N121, N122, N230.
- **E1**: N125, N127, N129, N130, N131, N132, N133, N134, N138, N161, N187, N233, N234.
- **E2**: N139, N141, N142, N144, N145, N147, N149, N150, N151, N153, N156, N162, N223.
- **F**: N157, N158, N159, N160, N164, N165, N169, N183, N219, N235, N218, N210, N214, N215.
- **G**: N186, N188, N189, N190, N191, N193, N196, N197, N199, N200, N201, N202, N203, N206, N207, N212, N213.
