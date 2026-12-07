STATUS (2026-12-07 21:35 UTC): paper audit 2 IN PROGRESS. Duty 5 (build) done; duties 1–4 and 6 in progress.

# Paper audit 2 — `paper/intersection-twisted/main.tex` (16 pp.)

Auditor 2 of 2, independent (`AUDIT_paper_1.md` not read). Audited version: `main.tex` md5 `da5cab24dce18c56687516e10a87f974`
(checked), `main.pdf` as committed in 8934945, `STATUS.md` and `code/` as in that commit. Scratch: `/tmp/aud2/` and
`paper/intersection-twisted/code_audit2/`.

## Duty 5 — Build, metadata, hygiene

- Three `pdflatex` passes on a scratch copy (`/tmp/aud2/build`, TeX Live 2023): exit 0 each; `main.log` contains no
  `Warning`, no `undefined`, no `Overfull`/`Underfull`, no errors. 16 pages.
- Committed `main.pdf` vs fresh build: same size (438030 bytes); `pdftotext -layout` outputs identical; the binary files differ
  in 62 bytes only, namely `/CreationDate`, `/ModDate` and the trailer `/ID`. So the committed PDF matches the source.
- Metadata (`pdfinfo`): Title as in the paper; Author "Curated by Paata Ivanisvili"; Creator and Producer empty; Subject and
  Keywords empty.
- Author line on p. 1 and in the running head: "Curated by Paata Ivanisvili" (not capitalized; `\NoCaseChange` works).
- The line "This work was done with Grok Bot and Cursor agents." is the last line before `\begin{thebibliography}` (under the
  heading "Acknowledgments", which is the project's convention in the other papers). No other company/lab/product/agent name in
  `main.tex`, in the PDF text, in `STATUS.md` (except a neutral sentence about this line) or in `code/`.
- Remark (not a required change): the PDF info dictionary contains `/PTEX.Fullbanner (This is pdfTeX, Version 3.141592653-2.6-1.40.25
  (TeX Live 2023/Debian) kpathsea version 6.3.5)`. This names TeX software, not a company, lab or AI product; some project papers
  suppress it with `\pdfsuppressptexinfo=-1`, others (about half) do not. Optional.

Verdict for duty 5: PASS.

