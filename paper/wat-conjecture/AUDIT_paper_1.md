# Paper audit 1 — `paper/wat-conjecture/main.tex` (12 pp.)

STATUS: IN PROGRESS (paper auditor 1, 2026-12-08). Verdict pending.

Audited version: `main.tex` md5 c045b9bd289e06dec322ae5cc7604024, `main.pdf` md5 d29c7ab1d52c2e3bf102b13ecca8d554 (both match
`STATUS.md`). Scope fixed by `targets/wat-conjecture/AUDIT.md` (coordinator's verdict VERIFIED: λ₀ = ψ_*(m|_E) ≪ m for every
non-rotation; N166 and N228 SOLVED).

## Mechanical checks (done first)
- md5 of `main.tex` and `main.pdf`: match `STATUS.md`.
- Compiled in a /tmp copy with three pdflatex passes: exit 0, no errors, no undefined references or citations, no overfull
  boxes, 12 pages; the text of the rebuilt PDF equals the text of the shipped PDF. Three underfull boxes in the bibliography
  (badness 1117, 2035, 1242), as reported in `STATUS.md`.
- **Three hyperref warnings** "Token not allowed in a PDF string (Unicode): removing `math shift' / `subscript'" from
  line 507, `\subsection*{The family $S_w$}`. `STATUS.md` does not mention them. Fix P-1 below.
- PDF metadata: Author "Curated by Paata Ivanisvili", Creator and Producer empty. Author line renders as
  "Curated by Paata Ivanisvili" (title page and running heads); no affiliation, address or e-mail.
- Acknowledgment: unnumbered subsection "Acknowledgments", text exactly "This work was done with Grok Bot and Cursor agents."
- Hygiene search (a list of company, product and AI-lab names, run on `main.tex`, the PDF text, `STATUS.md` and `code/`):
  the only hits are the two names in the required acknowledgment line. Institutions in citations (a university, two
  university presses, a standards institute) are bibliographic and fine.
