Curated by Paata Ivanisvili

# Final check of the sheets of solved problems, list b (25 problems)

22 December 2026, 07:14–07:55 PT. Rules: question, head line, old sentences, theorem, credit, form (`RULES_SHEETCHECK.md`).

**Result.** No mathematical doubt and no wrong status. The statements agree with the index and with the abstracts of the papers. All 25 sheets were changed: N094, N125, N150 and N151 only in the first line, N107, N144, N145 and N147 also in one internal phrase. Corrections of substance:

- N152 said that nothing is known about interior points in all of L^p, although the sheet itself answers this.
- The paper with the answer to question (a) of N083 was not named, and an unrefereed preprint was mentioned there without its author.
- N081, N148 and N155 did not name their final papers.
- N120, N135, N136, N137, N140, N146 and N152 did not have the disclosure sentence.
- The head lines of N120 and N124 did not say what is proved; those of N083, N140 and N146 used internal words ("second pass", "in the form recorded as open").

**One mistake of mine, N094.** I added the comment line at the top of this sheet at 07:31 PT, although its target folder had been changed at 07:02–07:13 PT. This is inside the 60 minutes in which a sheet must not be touched. I had checked the times only for the sheets with planned changes of the text. Nothing was lost: the file, the PDF and commit 9e22dff9 contain both my line and the line on the new paper that the recorder wrote at the same time. I have not touched N094 since then.

## How it was checked

- Every sheet was read completely (text), and every page of every PDF was looked at; the pages changed after that were looked at again.
- *Mathematics.* All proofs and outlines were read for consistency. I derived again: N120 (the root and the examples), N123 (the planar theorem, its second proof, the identities behind the affine perimeter inequality), N125 (Steps 3–5, C = 3500), N139 (Theorems 1 and 2), N143 (Cauchy classes, Chebyshev maximum), N144 (3), N145 (threshold law), N147 (Theorem 2(a)), N152 (iii), N155 (the constant L₀), N157 (the estimate at exponent 1). The proofs on the other sheets were **not** derived again.
- *Quotations.* 23 sheets were compared with the source by a script (words of the quotation; formulas by eye): 15 with arXiv, N123 and N124 with the journal PDF, N135, N136, N137, N139, N140 and the quotation of 1993 on N125 with the author's archived manuscripts. All are exact. **Not compared with the source:** N150 and N151 (the site of the journal refuses automated access) and the Russian quotation of 1992 on N125; these three agree word for word with the transcription in `catalog/papers/`.
- *Bibliographies.* All 98 DOIs and 112 arXiv numbers were compared with Crossref, DataCite and arXiv; the 59 different entries without a number were searched in Crossref: 27 were found there and agree (or were completed); 32 have no certain match (old books, Russian journals, theses, talks) and were only read.
- *Form.* First line, author line, disclosure sentence exactly once (text and PDF), no placeholders, no undefined references. N152 has one line that is 0.45 pt too long (not visible).

## One line per problem

"Form" means: the first line is now `% Curated by Paata Ivanisvili`. "Sentence" means: the disclosure sentence was missing and is added. "Search" means: "openness check" → "search".

| Problem | Result | Changed |
|---|---|---|
| N081 | OK | form; the final paper is named; "from the blind reconstruction" removed |
| N083 | OK | form; head line rewritten without "passes"; paper for (F), (G) named; preprint of Z. Wang (arXiv:2609.11444) named and in the bibliography; "no obstruction to (b) is known" → "it is no obstruction to (b)" |
| N087 | OK | form; issue and pages of Rozenshein |
| N094 | OK | form only, see above |
| N107 | OK | form; one internal remark removed |
| N120 | OK | form; sentence; head line says what is proved; search |
| N123 | OK | form; "first" to "fifth pass" and "blind reconstruction" → numbers of the items, "second proof"; search |
| N124 | OK | form; head line says what is proved; search |
| N125 | OK | form only |
| N135 | OK | form; sentence; search; status of Theorem 1.6 in plain words |
| N136 | OK | form; sentence; search |
| N137 | OK | form; sentence; search; three bibliography entries completed. The sentence on the results without a blind reconstruction is unchanged |
| N139 | OK | form; the status sentence now covers the exponential cost in Theorem 2 (one proof, one check, as in `AUDIT.md`) |
| N140 | OK | form; sentence; head line rewritten; version 2.1 of the paper; search |
| N143 | OK | form; "one of our checks reports the same issue in the proof of Theorem A" → stated directly (compared with the printed proof: its counting argument gives the sum only over j > ⌈log 1/‖f‖⌉); search |
| N144 | OK | form; "our remarks" |
| N145 | OK | form; search |
| N146 | OK | form; sentence; head line rewritten; "passes" removed; search |
| N147 | OK | form; "our remark" |
| N148 | OK | form; the final paper is named; search |
| N150 | OK | form only |
| N151 | OK | form only |
| N152 | OK after a change | form; sentence; "Nothing is known about interior points in all of L^p" → "is left open there" (in the source); search |
| N155 | OK | form; the final paper is named; pages of Lubinsky 2017; search |
| N157 | OK | form; address of a personal web page removed |

## Fields of the index

Files in `/tmp/coord/sheetcheck/` (only `id` and the changed fields; no status, progress or result changes):

- `N083.yaml`: `papers` = quasisymmetry-scale, local-asymmetry-sharp (the second one answers question (a)); `our_status` without "pass".
- `N146.yaml`: `papers` = sublevel-logarithmic-potentials, mini-observations (both are named on the sheet).
- `N123.yaml`, `N135.yaml`, `N137.yaml`, `N140.yaml`: `our_status`, internal words replaced, nothing else.
- `N145.yaml`, `N157.yaml`: `short_title` with at most 200 characters (before: 217 and 212).

## Remarks

1. **REPORT.md, Section 4, is wrong in one line.** It lists `targets/cauchy-pv-zero-density/` among the targets without a verified answer. This target is VERIFIED and belongs to N054. Cause: `scripts/build_report.py`, line 55, removes `\allowbreak` but not the blank after it, so it cannot read the name on the sheet. Correction: `re.sub(r"\\allowbreak\s*", "", text)` in place of `.replace("\\allowbreak", "")`. With it exactly this one line disappears. I did not change the script.
2. **CATALOG.md has four outdated notes** (source files `catalog/papers/`, not changed). Proposed additions at the end of the line "Assessment":
   - P068-Q1 ("periodic points of period m ≥ 3 remain open") and P076-Q1 ("period m ≥ 3 open"): "Since then: answered for every m ≥ 1 and every T ∈ GL(d), sheet N107; for I^m K = cK also by Lin and Tang, arXiv:2611.23812v2 (unrefereed)."
   - P139-Q2 ("the true sup of (**) is thus open"): "Since then: the best constant is κ = 0.0902865829…, the positive root of an explicit polynomial of degree 6, sheet N120."
   - P005-Q2 ("openness check needed"): "Since then: answered yes, sheet N125."
3. **Papers named on a sheet but not linked in the index** (other lists; perhaps only related papers, I did not judge this): N027 weak-type-multipliers; N066, N068 gef-basins; N089 spherical-harmonic-components; N133 rademacher-fourier-exponent-two; N161 density-zero-spectrum; N181 backward-uniqueness; N191 packing-cantor-sums; N230 triangle-dissection; N231 mini-observations.
4. **N140.** The constant 7.70 in the head line is marked "by the paper", because it is outside the verified record (complete proof, checked by both paper audits). The body says so.
5. **N139.** The head line and the index give Theorem 2 for a cost Aδ^(−θ). The theorem on the sheet also allows A·exp(bδ^(−α)), α < 2/3. I left the head line, because the stronger form has only one proof and one check.
6. **N146, suggestion.** The sheet says that a version of (5) uniform in δ "is not claimed". By (3) a constant that does not depend on δ₀ is impossible (let a → 0 there). This is my remark and not audited, so it is not on the sheet.
7. **Reuter (N123, N113).** The sheets say "published electronically February 2026"; our final paper has Trans. Amer. Math. Soc. 379 (2026), 3043–3061. Crossref and OpenAlex have no volume, so I could not confirm it.

## Sheets changed

N081, N083, N087, N094, N107, N120, N123, N124, N125, N135, N136, N137, N139, N140, N143, N144, N145, N146, N147, N148, N150, N151, N152, N155, N157. All were rebuilt. Copies of the sheets before the changes: `/tmp/coord/bak_sheetcheck_b/`.
