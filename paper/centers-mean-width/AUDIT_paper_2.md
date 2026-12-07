# Paper audit 2 (independent) — paper/centers-mean-width

**Status: IN PROGRESS (started 2026-12-07 18:45 UTC; last saved 19:05 UTC).** Duties 5 and 6 done; duties 1, 2, 4, 7
drafted below; duty 3 (citations) in progress.

Audited version: `main.tex` md5 303a5e5b47353d2ece54295897500d4a, `main.pdf` md5 62f705d4b325b4028dbcdb87172316ef (both
re-checked; they agree with `STATUS.md`). `AUDIT_paper_1.md` was not read. Scratch: `/tmp/cmw_paper_audit2_x7/` only.

## Duty 5 — numerics (done)
- `code/numerics.py` copied to scratch and run with `OMP_NUM_THREADS=1 python3 -B numerics.py` (seed 2026): 35.8 s wall
  time, single-threaded. The output file it writes is **byte-identical** to the committed `code/numerics_output.txt`
  (md5 03073c88e78e509e3c4739ef2806963d for both).
- Every number in §8 agrees with that output: the table of D_d and D_d/γ_d (8 columns), 0.2016193, 0.2526923, 0.2516,
  0.2521; the wedge values s₁ − c₁ = 0.5850020 … 0.6666658 and s₁ − b₁ = 0.6738765 … 0.7499992; the closed-form check
  8.88·10⁻¹⁶ (< 10⁻¹⁵); polygons 8·10⁻¹², 0.0006, 0.0251, 0.0049, 0.296, 0.217; polytopes 2·10⁻¹², 0.046, 0.098, 0.214;
  MLB 763, 0.329, 0.250001. The sample descriptions (3 to 11 points, 5 to 12 points, scales e^{±3}, 12 Nelder–Mead starts,
  1500 bodies of two kinds) match the code.
- The exact computation of T for polytopes is sound: on each slab between vertex levels, t ↦ h_{K_t}(ω) is both convex (a
  maximum of affine functions) and concave (Lemma 2.4(iii)), hence affine, so T is the last vertex level at which some width
  increases on the slab below it, which is what `peak_times` computes.
- Cosmetic, outside the paper: the docstring of `numerics.py` says "about one minute"; `STATUS.md` says about 38 s.

## Duty 6 — build, PDF, metadata, names (done)
- Three pdflatex passes in a scratch copy: exit 0 each time; the final log has no warnings, no undefined references or
  citations, and no overfull or underfull boxes (the first two passes show only the usual undefined-reference and "Rerun"
  messages).
- The fresh PDF has 18 pages and differs from the committed `main.pdf` in exactly 72 bytes: the CreationDate, ModDate and
  /ID entries. The extracted text (`pdftotext -layout`) is identical. So the committed PDF matches the source.
- Metadata (`pdfinfo`): Title as in the paper, Author "Curated by Paata Ivanisvili", Creator and Producer empty.
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, no affiliation, address or e-mail.
- The line "This work was done with Grok Bot and Cursor agents." is under `\subsection*{Acknowledgments}` directly before
  `\begin{thebibliography}`, as in the other papers of the repository.
- A case-insensitive search of `main.tex` and of the PDF text for company, laboratory, product and agent names (and for "@",
  software names, Python, numpy, scipy, Qhull, a public code repository, zbMATH, OpenAlex) finds only that line.

(Duties 1–4 and 7 to follow.)
