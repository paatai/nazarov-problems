# AUDIT_paper_2 — paper/dilation-lifting (independent paper auditor 2 of 2)

**Status: IN PROGRESS** (started 2026-12-07 19:40 UTC). Audited version: `main.tex` md5 726572534a34a98a71691c7f4a83aa7e,
`main.pdf` md5 44e8d4f36099df12fe7dd9bef982430d (21 pp.). `AUDIT_paper_1.md` was not read.

## Duty 6 — Build (done)
- Three pdflatex passes in a scratch copy (`/tmp/dl_audit2_build_x7`): exit 0; the third pass has no warning, no undefined
  reference or citation, no over- or underfull box (the only warning in pass 2 is "Label(s) may have changed", gone in pass 3).
- `pdftotext -layout` of the rebuilt PDF is identical to that of the committed PDF (binary differs only in dates/IDs). 21 pages.
- Metadata: Title correct, Author "Curated by Paata Ivanisvili", Creator and Producer empty. Author line
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`.
- "This work was done with Grok Bot and Cursor agents." is the only text of the acknowledgment subsection, directly before
  `thebibliography`; no other company/lab/product/agent name in `main.tex`, `STATUS.md` or `code/`.

## Duty 5 — Numerics (in progress)
- `code/check_values.py` runs single-threaded in 0.27 s; output identical to `code/check_values_output.txt`.
- Label mismatch: the script prints "Remark 6.4(i)/(ii)" and a comment says "formula (6.3)"; in the compiled paper these are
  Remark 6.3 and formula (6.2).

(Other duties in progress.)
