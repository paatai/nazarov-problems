# Paper audit 2 — version 2 of `paper/reflectionless-growth/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1_v2.md` not read).
Audited version: "Power growth of reflectionless measures for Riesz transforms", 25 pp.,
`main.tex` md5 197bbc325e48643e7dba015c0ccb0772, `main.pdf` md5 e88870248c097b67c08643f2d0941833 (both checked at the start).
Scratch scripts: `paper/reflectionless-growth/code_audit2_v2/`.

Status of this file: IN PROGRESS (saved incrementally).

## 1. Build, metadata, author line, acknowledgment

- Rebuilt from a copy of `main.tex` in `/tmp/audit2v2`, four pdflatex passes, each exit code 0. The final log contains no
  warning, no undefined reference or citation, no over- or underfull box (the only match of "warning" in the log is the
  package banner of `infwarerr`). 25 pages, 551212 bytes, the same size as the committed `main.pdf`.
- Byte comparison with the committed `main.pdf`: 62 differing bytes, all inside `/CreationDate`, `/ModDate` and the
  document `/ID`; `pdftotext -layout` of the two files is identical. So the committed PDF is the output of the committed
  `main.tex`, as `STATUS.md` says.
- PDF metadata (`pdfinfo`): Title "Power growth of reflectionless measures for Riesz transforms", Author "Curated by Paata
  Ivanisvili", Creator and Producer empty. `main.tex` l. 5 sets `pdfauthor={Curated by Paata Ivanisvili}`; l. 59 is
  `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; the PDF title page shows "Curated by Paata Ivanisvili" in mixed
  case, with no affiliation, address or e-mail.
- Acknowledgment: `main.tex` l. 1129–1130, unnumbered subsection "Acknowledgments" whose only sentence is the required line,
  verbatim (checked character by character in the tex and in the PDF text). A case-insensitive search of `main.tex`, the PDF
  text, `STATUS.md`, `REVISIONS.md` and `code/` for company, product and lab names (and for generic terms for such systems)
  finds only that line. (This report deliberately does not reproduce the line.)

