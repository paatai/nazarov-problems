# Paper audit 1 — paper/centers-mean-width

**Status: IN PROGRESS (started 2026-12-07 18:45 UTC).** Audited version: `main.tex` md5 303a5e5b47353d2ece54295897500d4a,
`main.pdf` md5 62f705d4b325b4028dbcdb87172316ef (both as recorded in `STATUS.md`). Scratch: `/tmp/cmw_audit1/` (outside the
repository). No git write command was run; nothing in the repository other than this file was written.

## Duty 6 — build, PDF, metadata, names
- Three `pdflatex` passes on a scratch copy (`/tmp/cmw_audit1/build/`): exit code 0 each time; `main.log` of the third pass
  has no `LaTeX Warning`, no `Package … Warning`, no undefined reference or citation, no `Overfull`/`Underfull` box, no
  "Rerun" request (the only matches of "warning"/"rerun" are the package banners of `infwarerr` and `rerunfilecheck`).
  Output: 18 pages, 476 723 bytes.
- Committed PDF versus rebuilt PDF: same size; `pdftotext -layout` of both is identical; `cmp` finds 64 differing bytes,
  all in the creation/modification dates and the document ID. So the committed PDF matches the source.
- Metadata of the committed PDF (`pdfinfo`): Title = the paper title, Author = "Curated by Paata Ivanisvili", Creator and
  Producer empty, no XMP stream; `strings` finds no `pdfTeX`/`PTEX` banner (`\pdfsuppressptexinfo=-1` works).
- Author line: `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`, no affiliation, address or e-mail; it is printed as
  "Curated by Paata Ivanisvili" on p. 1 and in the even running heads.
- The line "This work was done with Grok Bot and Cursor agents." (under `\subsection*{Acknowledgments}`, the convention of the
  other papers in `paper/`) is the last text before `\begin{thebibliography}`. A case-insensitive scan of `main.tex` and of the
  PDF text for company, lab, product, agent and software names (and "@", "github", "python", …) finds nothing else.
- **Verdict: PASS.**

## Duty 5 — numerics
- `code/numerics.py` was copied to `/tmp/cmw_audit1/code/` (the script writes `numerics_output.txt` next to itself, so it
  must not be run in place by an auditor) and run with `OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 python3 -B numerics.py`
  (seed 2026): about one minute, single-threaded.
- The new `numerics_output.txt` is **byte-identical** to the committed `code/numerics_output.txt`.
- Every number in §8 of the paper was compared with the output: the table of D_d and D_d/γ_d (d = 2, 3, 4, 5, 10, 20, 100,
  200), 0.2016193, 0.2526923, 0.2516, 0.2521; the wedge values 0.5850020, …, 0.6666658 and 0.6738765, …, 0.7499992; the
  agreement "within 10^{-15}" (output 8.88e-16); the polygon figures 8·10^{-12}, 0.0006, 0.0251, 0.0049, 0.296, 0.217; the
  polytope figures 2·10^{-12}, 0.046, 0.098, 0.214; the MLB figures 1500, 763, 0.329, 0.250001. All agree (correctly
  rounded). The sample descriptions in §8 (3–11 points for polygons, 5–12 for polytopes, scales e^{±3}, 12 Nelder–Mead
  starts, rectangles parametrized by log side lengths, two angles and an offset) match the code. The values D_4 + 3/4 =
  0.9393457… and D_5 + 4/5 = 0.9923324… quoted after Theorem 1.2 also agree with the output.
- The claim in §8 that T and T^+ of a polytope are computed exactly is justified: on a slab between consecutive vertex
  levels the section is the Minkowski combination of the two end sections, so each width is affine there (it is both
  concave, by Lemma 2.4, and a maximum of affine functions).
- Cosmetic only (no change needed): the docstring says "about one minute", `STATUS.md` says "about 38 s"; line 357 of the
  script (`m_rhs = … = 1.0` followed by `m_rhs = 0.0`) is harmless.
- **Verdict: PASS.**

(Duties 1–4 and 7 follow.)
