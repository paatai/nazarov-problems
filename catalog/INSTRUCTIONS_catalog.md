# Instructions for cataloguing subagents

Project: private research catalogue of explicitly stated open problems in the papers of Fedor (Fedja) L. Nazarov
(Kent State University; earlier Michigan State University). Repository root: `/workspace`.
Today is Dec 6, 2026.

**Git:** do NOT run any git write command (no add/commit/push/checkout). The coordinator commits.
**Write only** to `catalog/papers/<Pid>.md` (one per paper of your batch) and `data/pdf/` (scratch, git-ignored).

## Resources
- `catalog/batches/<batch>.json`: the metadata of your batch (id, title, authors, year, arXiv id, DOI, zbMATH id, venue).
- `data/src/<Pid>/`: downloaded arXiv TeX source (or `paper.pdf` + `paper.txt`) for items with an arXiv id
  (download may still be in progress for late items; if a folder is missing, fetch it yourself:
  `curl -sL https://arxiv.org/e-print/<arxiv-id> -o /tmp/x && file /tmp/x` then untar/gunzip into `data/src/<Pid>/`;
  or fetch `https://arxiv.org/pdf/<arxiv-id>` and run `pdftotext -layout`).
- `data/scan/<Pid>.txt`: keyword hits with line numbers (question / problem / conjecture / open / we do not know / ...).
  Use it as a guide only: also read the introduction, the final section(s), all remarks, and footnotes yourself.
  Run `python3 scripts/scan_sources.py` again if your scan file is missing after you fetched a source.
- Items without an arXiv source: obtain the text another way.
  (a) Nazarov's archived drafts page for 1990s papers: `https://web.archive.org/web/2022/https://users.math.msu.edu/users/fedja/Published/<file>`
      with files `paper.tex` (Local estimates for exponential polynomials, 1993), `smith.tex` (remarks on the Smith-Pigno-McGehee proof
      of Littlewood's conjecture), `kkr.tex` (Lebesgue constants, polygons), `simplest.tex` (weighted norm inequalities for Hilbert
      transform are now trivial), `fulbel.tex` (Hunt for a Bellman function), `carl.tex` (counterexample to infinite-dimensional
      Carleson embedding), `coe.tex` (Bang solution of the coefficient problem), `cauchy4.ps` (Cauchy integral on nonhomogeneous spaces),
      `l1-3.tex` (weak type estimates, nonhomogeneous), `qqq.tex` (Bellman function and two-weight inequalities for Haar multipliers).
      (Try both `.../web/2022/...` and `.../web/2019/...`; use `curl -sL`.)
  (b) mathnet.ru (Algebra i Analiz, Zap. Nauchn. Sem. LOMI/POMI, Mat. Zametki, Funkts. Anal. often have free PDFs).
  (c) Publisher open-access pages, coauthors' homepages, CORE/CiteSeerX/Semantic Scholar PDFs, conference proceedings online,
      a web search engine Books; the same paper on arXiv under a different title.
  (d) Shell `curl` works for PDFs (save to `data/pdf/<Pid>.pdf`, convert with `pdftotext -layout`); the WebFetch tool returns HTML
      pages as markdown; the WebSearch tool searches the web. the main scholarly search engine is blocked.
  If you truly cannot access the text, record what the abstract / zbMATH review (`https://zbmath.org/?q=an:<zbl>`) says and
  mark the entry `Text used: NOT ACCESSED`.

## What to extract
EVERY explicitly stated open problem, question, conjecture, or explicit "we do not know whether ..." / "it would be interesting to know
whether ..." statement (in the introduction, remarks, footnotes, final sections), stated by the authors of that paper.
Do NOT list as open: problems the paper itself solves (list them separately with the original poser; this helps the later openness
check). Vague "it would be interesting to extend" remarks with no definite mathematical question go under "Soft remarks" only.

For each problem give: ID `<Pid>-Q<k>`; type; exact location (section number/name, theorem/remark number, and page of the version used);
a VERBATIM quote (copy the exact text, TeX allowed, enough surrounding sentences to be self-contained, and the needed definitions);
a precise mathematical restatement with all notation defined; what the paper proves toward it (exact exponents/constants);
an assessment: precision (precise / semi-precise / vague), difficulty (famous-hard / hard / medium / possibly tractable), one line why.

## Output format (one file per paper: `catalog/papers/<Pid>.md`)
```
# <Pid> — <Title>
- Authors: ...
- Year, venue: ...
- Links: arXiv:..., DOI:..., zbMATH:...
- Text used: (e.g. arXiv v3 TeX source / journal PDF from <url> / archived draft <url> / NOT ACCESSED)
- Area: ...

## Open problems stated in the paper
### <Pid>-Q1: <short title>
- Type: ...
- Location: ...
- Verbatim:
  > ...
- Restatement: ...
- Known in the paper: ...
- Assessment: precision=..., difficulty=..., note=...

(If none: "None found." plus what was checked.)

## Soft remarks
- ...

## Problems solved in this paper (posed by others)
- ...

## Hints for openness check
- (anything you noticed about later work; no long literature search needed in this phase)
```

## Final reply to the coordinator
At most 250 words: papers processed, papers not accessed, and the list of problem IDs with one-line titles, marking with `*`
the 3-6 that look most precise and possibly tractable in a short, intense research effort.

## Writing rule
Never write company names (technology companies, AI labs, their products or email domains) in any file. Refer to such works neutrally, e.g. "an unrefereed 2026 preprint". Author name on any paper: Paata Ivanisvili.

## Repository hygiene
Do not save third-party paper sources (arXiv TeX/PDF downloads) inside the repository except under data/src/ or data/pdf/ (git-ignored); put them in /tmp. Keep data files small (< 1 MB each); do not save large .npy/.npz arrays.
