STATUS (2026-12-08, paper auditor 1): IN PROGRESS (hygiene done; proofs read once; references pending). Verdict pending.

# Paper audit 1 — `paper/density-zero-spectrum/main.tex` (revision 0)

Audited files: `main.tex` (md5 d0f6e5b7af80fca38d7d7f438a80eac6), `main.pdf` (md5 6989ddada2e666aec013191ccefb97c8), `STATUS.md`.
Scope fixed by `targets/density-zero-spectrum/AUDIT.md` (coordinator's verdict: Theorem B, Theorem H with Corollaries H.1–H.2
VERIFIED; N161 PARTIAL). Underlying files read: `NOTE.md`, `audit_hostile.md`, `blind_reconstruction.md`, `constructor_A.md`
(parts). `AUDIT_paper_2.md` not read.

## Hygiene (done)
- Compiled a copy in `/tmp/audit1_build` with three `pdflatex` passes: exit 0, no warnings, no undefined references, no
  overfull or underfull boxes (grep of `main.log`). 14 pages.
- md5 of `main.tex` and `main.pdf` match `STATUS.md`.
- `pdfinfo`: Title = paper title, Author = "Curated by Paata Ivanisvili", Creator and Producer empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; no address, email or affiliation; running heads show the same line
  (not capitalized).
- The acknowledgment is exactly "This work was done with Grok Bot and Cursor agents." (unnumbered subsection, last text before
  the bibliography). No other company, product or lab name in `main.tex`, `STATUS.md`, `code/` or the PDF text.
- `code/checks.py` runs in about 2 s (single-threaded, pure Python); its output is identical to `code/checks_out.txt`.

## Interim notes (to be expanded)
- All proofs read once; no fatal error found so far. Details and fixes below once references are checked.
