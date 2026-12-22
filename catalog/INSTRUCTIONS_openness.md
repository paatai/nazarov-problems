# Instructions for openness-check subagents

Project: private catalogue of open problems from Fedor (Fedja) L. Nazarov's papers. Repository root: `/workspace`.
Today is Dec 6, 2026. **Do NOT run any git write command.** Write only the files named in your task.

## Input
Candidate problems are in `catalog/papers/<Pid>.md` (sections `### <Pid>-Q<k>`) and `catalog/attributed/*.md`.
Your task message lists which candidates you own.

## Goal
For each candidate decide, with evidence, one of:
- **SOLVED** — give the citation (authors, title, year, arXiv id/DOI) and the exact statement that solves it.
- **PARTIALLY SOLVED** — what has been proved (exact exponents/constants, with citations) and exactly what remains.
- **STILL OPEN** — list the searches done and the most recent paper (ideally 2023–2026) that states or implies it is open
  (quote the sentence if possible).
- **UNCLEAR** — say why (e.g. the question is vague, or a claimed solution is unrefereed / disputed).

## Searches to run (record every query, tool and hit count)
1. Citing works through OpenAlex: find the work id with
   `curl -s "https://api.openalex.org/works?filter=doi:<doi>"` or a title search
   `https://api.openalex.org/works?search=<title words>`; list citing works with
   `https://api.openalex.org/works?filter=cites:<Wid>&per-page=200&sort=publication_year:desc&select=id,title,publication_year,doi,primary_location`.
   Scan all titles (and abstracts of the relevant ones: `abstract_inverted_index`); open the relevant ones (prefer arXiv
   versions; arXiv source via `curl -sL https://arxiv.org/e-print/<id>`, or the PDF + `pdftotext -layout`) and grep for the problem.
2. OpenAlex full-text search for distinctive phrases of the problem: `filter=fulltext.search:%22...%22`.
3. arXiv search: `https://export.arxiv.org/api/query?search_query=all:%22...%22+AND+all:...&max_results=100` (title/abstract/comments),
   especially for 2020–2026.
4. The WebSearch tool (several phrasings, including the problem name and "solved", "answer", "counterexample", "resolve").
5. MathOverflow / math.stackexchange search pages; Tao's and Kalai's blogs when relevant; surveys and ICM proceedings in the area.
6. zbMATH Open API (`https://api.zbmath.org/v1/document/_search?search_string=...`) for reviews.
the main scholarly search engine is blocked. Semantic Scholar API is rate limited (sleep between calls).

Do not stop at the first hit: a problem is SOLVED only if a paper actually proves the stated claim (check hypotheses match:
same setting, same quantifiers, same exponent). Note weaker or related results under PARTIALLY SOLVED.

## Output
Write `catalog/openness/<your-file>.md` (name given in your task), one block per candidate:
```
### <Pid>-Q<k>: <short title>
- Statement: <one precise sentence>
- Status: SOLVED | PARTIALLY SOLVED | STILL OPEN | UNCLEAR
- Evidence: <citations with arXiv ids/DOIs and what exactly they prove>
- Most recent confirmation of openness: <citation + quote, if open>
- Best known results now: <exact exponents / constants>
- Searches done: <query strings, tool, number of hits, date>
- Attack assessment: precision=<precise/semi/vague>; tractability in a 2-day intense effort=<low/medium/high>; key difficulty=<one line>;
  suggested angle=<one line, if any>
```

## Final reply to the coordinator
At most 300 words: counts per status, and a ranked list of the 3–6 STILL OPEN / PARTIALLY SOLVED problems you consider most
precise and most tractable, one line each with the reason.

## Writing rule
Never write company names (technology companies, AI labs, their products or email domains) in any file. Refer to such works neutrally, e.g. "an unrefereed 2026 preprint". Author name on any paper: Paata Ivanisvili.

## Status policy for unrefereed claims (coordinator decision, 2026-12-05)
- Refereed publication, or a preprint by established human researchers that is not disputed: SOLVED (say "preprint" if unrefereed).
- Claims made only in AI-generated / AI-assisted unrefereed preprints, or supported only by machine-checked formalizations without a
  refereed human-readable proof: UNCLEAR (write "claimed solved by ..."). We do not attack such problems either way.
- Clarification (coordinator, 2026-12-20): an undisputed human-written preprint by students counts under the first bullet
  when the work was done under the documented supervision of established researchers in the area, and the project has
  checked all of its proofs line by line in an independent check that found no gap (first applied to N177, P124-Q1).
- Clarification (coordinator, 2026-12-21): an undisputed unrefereed manuscript that contains a complete human-readable proof counts
  as SOLVED (preprint) if two independent checkers of this project have each read the complete proof line by line, without finding a
  gap; this holds also when the authors disclose automated assistance. The proof must not rest on a machine-checked formalization
  or on a computation that was not verified here. The sheet then says: preprint, date and version, "proof checked independently twice
  by this project", and "automated assistance disclosed by the authors" where this applies. If a serious objection to the manuscript
  becomes known, the status goes back to UNCLEAR. (First applied to N032.) If the curator of this collection is a co-author of the
  manuscript, the sheet records this conflict of interest.

## Repository hygiene
Do not save third-party paper sources (arXiv TeX/PDF downloads) inside the repository except under data/src/ or data/pdf/ (git-ignored); put them in /tmp. Keep data files small (< 1 MB each); do not save large .npy/.npz arrays.
