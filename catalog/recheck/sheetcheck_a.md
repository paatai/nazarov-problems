Curated by Paata Ivanisvili

# Final check of the sheets of solved problems, list a (26 problems)

22 December 2026, 07:14–08:27 PT. Rules: question, head line, old sentences, theorem, credit, form (`RULES_SHEETCHECK.md`).

**Result.** No mathematical doubt and no wrong status. All 26 sheets state what is proved, and the statements agree with the index and with the abstracts and theorem numbers of the papers. All 26 sheets were changed, most of them only in form. Two corrections of substance: a missing co-author (N004), and sentences that described our own result as open or expected (N004, N070, N071, N072, N077, N078).

## How it was checked

- Every sheet was read completely (text and PDF, page by page), together with the entry in `problems.yaml`, the abstract, the title, the number of pages and the version of each paper named on it.
- *Quotations.* 23 sheets were compared with the source by a script (all words of the quotation, with the page) and the formulas by eye: arXiv:math/9711209, 1202.2406, 1306.2653, 1602.05895, 1506.04710, 1701.01907, 1206.0907, math/0410341, math/0510654, 1003.4251, 1003.4237, 1301.0529, and the archived copy of the poster (N023, N024). N002 and N012 were compared with the authors' drafts. All are exact, and the page numbers are right. N036 (Acta Math. 190, pp. 166–167) could not be opened today; it was not compared again.
- *Bibliographies.* All 269 entries were read. The 217 entries with a DOI or an arXiv number were compared with Crossref and arXiv (title, authors, volume, pages, year), and the others were looked up in Crossref by title (about half of them are there). No wrong entry except the one on N004.
- *Form.* First line, author line, disclosure sentence (exactly once on each sheet), no placeholders, no names of companies or products, no overfull or undefined references after the last build.

## One line per problem

"Form" means: the first line is now `% Curated by Paata Ivanisvili` (before: comment of the template). "Sentence" means: the disclosure sentence was missing and is added.

| Problem | Result | Changed |
|---|---|---|
| N002 | OK | form; place of the complete proofs named (there is no paper); "nothing *in the literature* answers the question" |
| N004 | OK after changes | form; sentence; **co-author J. L. Luna-Garcia added** (text and bibliography); "What remains is a published proof …" described the state before our result, rewritten; the four testing conditions and the operator T₀ are now defined; the relation to the sentence on p. 911 of the published version is stated as in the paper (it depends on the class of sequences a); "expert reading is recommended before any public claim" → "an independent reading by an expert is especially desirable" |
| N006 | OK | form; sentence; numbers (8.5), (8.6) added, because the head line uses them; an inexact quotation mark ("left to the reader") removed |
| N012 | OK | form; paper named with title, pages and status |
| N019 | OK | form; Orlicz norm and "CZO" defined |
| N022 | OK | form; sentence |
| N023 | OK | form; place of the complete proofs of the second theorem named (the paper has weaker forms of two parts) |
| N024 | OK | form; sentence; the poster is undated (PDF of April 2015) and no longer online: citation now as on N023 |
| N026 | OK | form |
| N029 | OK | form; the head line had 20 lines: it now says in five sentences what is proved, and the summary for question (b) stands, unchanged, at the beginning of "Our progress"; "(first to sixth passes; the fifth unaudited)" explained; an undefined symbol in the list of open refinements replaced. (Edited at 08:23 PT, 59 minutes after the last change by the recorder; all his files were marked as done.) |
| N031 | OK | form; the preprint of Domelevo and Petermichl is now in the bibliography; pages of the survey of Petermichl |
| N036 | OK | form; sentence; label of (W3), (W4) stood in the margin |
| N049 | OK | form. See remark 2 |
| N061 | OK | form; sentence; page of the quotation (pp. 1–2) |
| N062 | OK | form |
| N064 | OK | form; "As above, Λ(R) = …" was not above: now a definition |
| N067 | OK | form; place of the complete proofs of part (b) named (at 07:36 PT its author added the new paper `allocation-tails`; sheet and index agree) |
| N068 | OK | form |
| N070 | OK | form; sentence; "What remains open", "Normality is not known in such cases" → state of the literature |
| N071 | OK | form; sentence; "nothing is known when …", suggestion to look for a counterexample → state of the literature |
| N072 | OK | form; sentence; "nothing is known", "What remains" → state of the literature |
| N073 | OK | form; the final paper was not named, now it is |
| N076 | OK | form; "first", "second", "third pass" removed from the table and the headings |
| N077 | OK | form; sentence; "no asymptotics are known" → "no asymptotics in the literature" |
| N078 | OK | form; "no matching lower bound … is known" → "was known"; the words "first" to "fourth pass" are explained |
| N080 | OK | form |

Completed in the bibliographies: volume, number and pages of Krishnapur–Yogeshwaran (N070–N072), Holden–Peres–Zhai (N064, N068), Abreu (N067, N068), Lerner 2026 (N029).

## Fields of the index

Files in `/tmp/coord/sheetcheck/` (only `id` and the changed fields; no status, progress or result changes, so `KEEP_RECORDED=1`):

- `N004.yaml`: `our_status` ("contradicts the authors' unproved 1999 remark" → "runs against the expectation of the authors, which they stated without proof"; the result is about the whole family; recommendation reworded as on the sheet).
- `N024.yaml`: `year` 2013 → 2015, as for N023 (the same poster).
- `N012.yaml`, `N019.yaml`, `N068.yaml`, `N078.yaml`: `short_title` with at most 200 characters (before: 375, 227, 218, 203).

## Remarks

1. **N017 (not in my list).** The same co-author is missing: in the bibliography item `AST25` "M. Alexis, E. Sawyer and I. Uriarte-Tuero" should be "M. Alexis, J. L. Luna-Garcia, E. T. Sawyer and I. Uriarte-Tuero" (*The T1 theorem for the Hilbert transform fails when p ≠ 2*, J. Anal. Math. 156 (2025), 27–33; Crossref and arXiv:2301.10046). The index and the papers have the right names.
2. **N049.** The sheet says that for max(p,q) ≥ 2 test functions on all cubes are not counted, because the proof was checked once. `short_title` does not say "dyadic cubes". Status audit 3 has read this proof as a second reader and left two ready files (`/tmp/coord/status_audit_3/N049.yaml`, `N049_second_reading.yaml`); one of them should be applied.
3. **First line of the other sheets.** At 08:26 PT 123 of the 195 sheets have the first line `% Curated by Paata Ivanisvili`; the others (not in my list) begin with the comment of the template or with `\documentclass`. A script is ready: `python3 /tmp/sheetcheck_a/firstline.py --write` (without `--write`: dry run). It changes only this comment line, skips files changed within the last hour, and no PDF has to be rebuilt.

## Sheets changed

N002, N004, N006, N012, N019, N022, N023, N024, N026, N029, N031, N036, N049, N061, N062, N064, N067, N068, N070, N071, N072, N073, N076, N077, N078, N080. All were rebuilt: 0 overfull, 0 undefined references. Copies of the sheets before the changes: `/tmp/sheetcheck_a/bak/`.
