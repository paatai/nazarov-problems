STATUS (2026-12-07 23:10 UTC): paper audit 2 IN PROGRESS. Build and numerics checked (both clean); mathematics and citations
under way. No verdict yet.

# Paper audit 2 (independent) — paper/disc-capacity

Author: Curated by Paata Ivanisvili. Role: paper auditor 2 of 2 (`targets/ROLES.md`).

Version audited: `paper/disc-capacity/main.tex` (md5 be9c19e6c1839627949bbcb626470a06), `main.pdf`, `STATUS.md`, `code/`.
Sources: `targets/disc-capacity/` (`NOTE.md` with its closing fixes, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction.md`,
`AUDIT.md`). I did not read `AUDIT_paper_1.md`.

## Duty 5 — build, PDF, metadata, names
- Scratch copy in `/tmp/audit2_build`, three `pdflatex -interaction=nonstopmode` passes, all exit 0. `main.log` contains no
  `Warning`, no undefined reference or citation, no `Overfull`/`Underfull` box (the only grep hit is the package banner of
  `infwarerr`).
- Committed `main.pdf`: md5 27f37439fd31ff0a261ffbcd2a53a0a3 (as in `STATUS.md`), 11 pages. The fresh build has the same size
  (416194 bytes) and identical `pdftotext -layout` output. A byte comparison shows 62 differing bytes, all in `/CreationDate`,
  `/ModDate` and the document `/ID`. So the committed PDF is built from this `main.tex`.
- `pdfinfo`: Title as in the paper, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- Author line on page 1 (and running heads): "Curated by Paata Ivanisvili", not capitalized (`\NoCaseChange`). No affiliation,
  address or e-mail.
- The last text before the bibliography is the unnumbered heading "Acknowledgments" followed by the single sentence "This work was
  done with Grok Bot and Cursor agents." (`main.tex` lines 525–526, PDF p. 11).
- Name scan of `main.tex`, `STATUS.md` and `code/` (case-insensitive, company, lab and product names): the only hits are the
  required sentence and a false positive ("Mathematical Society" in [Ra]). The [Iv] entry uses "Curated by Paata Ivanisvili", as
  required for the project's own papers.
- Verdict: PASS.

## Duty 4 — numerics (evidence only)
- `code/check_numbers.py` (0.9 s) and `code/lemma_S_lp.py` (6.9 s), run with OMP/OPENBLAS/MKL threads set to 1. Both outputs
  are byte-identical to the committed `check_numbers_output.txt` and `lemma_S_lp_output.txt`; nothing is written to the repository.
- All 19 checks pass. The numbers quoted in the paper agree with the outputs: Remark 7.2(c) θ_m = 0.210, 0.345, 0.398 at
  1 − |a| = 10⁻⁴ (paper: 0.21, 0.35, 0.40); LP values at 10⁻³ and 10⁻⁴ differ by 0.14 %, 0.34 %, 1.03 % (paper: "about 1 % or
  less"); runtimes "about one second" and "about seven seconds".
- (independent spot checks: see the section "Independent checks" below)
