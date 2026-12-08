# Paper audit 2 — `paper/saw-maximal-paths/main.tex` / `main.pdf`

Auditor: paper auditor 2 (independent; `AUDIT_paper_1.md` was not read).
Version audited: `main.tex` md5 `5c31c733159e8ee905f95747d78e1606`, `main.pdf` md5 `618825c75d409b6e9ddd50380af7bc6a`
(both confirmed at the start of the audit), 19 pp.
Scratch code: `paper/saw-maximal-paths/code_audit2/`.

**Status of this file: in progress.**

## Verdict

(pending)

## 0. Build, metadata, writing rule

- A copy of `main.tex` was compiled in `/tmp/audit2_build` with four `pdflatex` passes: exit code 0 each time; the log has no
  LaTeX or package warnings, no undefined references or citations, and no over- or underfull boxes (the only match for
  "warning" is the `infwarerr` package banner). The result has 19 pages and 499555 bytes, like `main.pdf`;
  `pdftotext -layout` of the two PDFs is identical (the md5 differs only through the creation date).
- PDF metadata of `main.pdf`: Title = the paper's title, Author = "Curated by Paata Ivanisvili", Creator and Producer empty,
  no engine banner string in the file. `\author{\NoCaseChange{Curated by Paata Ivanisvili}}` in the tex; the running head
  shows the same mixed-case line. No affiliation, address or e-mail.
- The required acknowledgment sentence appears exactly once (`main.tex` line 860, unnumbered section "Acknowledgments"),
  verbatim in the required wording, and it is the only mention of companies, products or software agents: a
  case-insensitive grep of `main.tex`, the PDF text, `STATUS.md` and `code/` for company, product and AI-lab names finds
  nothing else.
- The self-citation [Iva26] has the author line "Curated by Paata Ivanisvili", as required.

## 1. Probabilistic core, re-derived

(in progress)
