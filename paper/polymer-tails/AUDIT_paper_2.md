# Paper audit 2 (independent) — paper/polymer-tails

**Status: IN PROGRESS (started 2026-12-07 18:30 UTC; last saved 18:45 UTC). Duties 5, 6 done; Duty 1 checked through §5, being
written up; Duties 2–4, 7 pending.**

Paper audited: `paper/polymer-tails/main.tex` (md5 76e179850c66a64cc521dd50045157db) / `main.pdf` (md5
bbe170b699968c7ce902aed115c58c0d, 16 pp.), "The right tail of the free energy of directed polymers in weak disorder", with
`STATUS.md` (md5 59f22e6d1a723dd79d5c49e514b6f299) and `code/`. Verified list: `targets/polymer-tails/AUDIT.md` (coordinator's
conclusion, 09:36 PT). Sources read: `NOTE.md`, `constructor_A.md`, `audit_hostile.md`, `blind_reconstruction_A.md`,
`blind_reconstruction_B.md`. I did not read `AUDIT_paper_1.md`. Scratch: `/tmp/pa2/` only. No git write command was run.

Equation numbers below are those of the compiled paper: (5.1) bound on 1 − ϱ, (5.2) conditions defining n₂, (5.3) u_D and c_D,
(5.4) bound on Σ₂, (5.5) mixture identity, (5.6) comparison Z^N ≥ e^{−D−u/2}F̄_N, (5.7) spreading, (5.8)–(5.9) steps (a)–(b) of
Lemma 5.3, (5.10) growth of R, (5.11) reduction.

## Duty 5 — numerics

- `code/collisions.py` was copied to `/tmp/pa2/code/` and rerun single-threaded (numpy 2.5.5, `OMP_NUM_THREADS=1`): 46 s; the
  output is **byte-identical** to the committed `code/collisions_out.txt`.
- Code review: the offset law μ(w) = P(y − y′ = w) is a zero-padded FFT autocorrelation of 1_{Λ_n} (padding 4n+1 per axis, so no
  wrap-around; Λ_n is symmetric, so the reversed array is the same set); the step law is P(±e_i) = (1 ± d v ω_i)/(2d) with ω uniform
  in the ball, i.e. μ_{dv_sω} of §5.2; collisions at time n+s are γ_{n+s} = γ′_{n+s} ⇔ y − y′ = −X_s, so E[L_T] = Σ_s E μ(−X_s) is
  correct; T = int(20·s_*) = 120n; the drift is never switched off (S ≫ T), as the paper says.
- Every entry of the table in §6 agrees with the output after rounding (e.g. n = 32: 0.9345 → 0.935, since the unrounded value is
  5.4758·10⁻³·1024/6 = 0.93454). Local exponents recomputed: log₂ ratios 1.4527, 1.6547, 1.7978 → 1.45, 1.65, 1.80. The increments
  of n²v̄E[L_T] are 0.233, 0.199, 0.140 (decreasing), as stated.
- The truncation explanation for the plain walks is sound: the omitted collisions after T are ≍ T^{−1/2} = (120n)^{−1/2}, whose
  ratio to n^{−1} is (n/120)^{1/2} (0.26 at n = 8, 0.73 at n = 64). The drifted-case remark (a fixed fraction of E[L] is removed
  when T/s_* is fixed) is consistent with the decay (s/s_*)^{−6/5} of the collision probability for d = 3. The paper correctly
  says the range of n is too small to confirm the exponent d − 1. "About one minute" is accurate.
- **Verdict: PASS.**

## Duty 6 — build, PDF, metadata, names

- Scratch copy `/tmp/pa2/build/`, three `pdflatex -interaction=nonstopmode` passes, all exit 0. The final log contains no
  `LaTeX Warning`, no `Package … Warning`, no undefined reference or citation, no `Rerun` request, and no over- or underfull box
  (the only grep hits for "warning"/"rerun" are the package banners of `infwarerr` and `rerunfilecheck`).
- 16 pages. `pdftotext` of the rebuild and of the committed `main.pdf` are identical (layout and raw modes); file sizes are
  identical (463192 bytes). So the committed PDF matches the source.
- `pdfinfo`: Title = paper title; **Author "Curated by Paata Ivanisvili"; Creator and Producer empty** (raw `/Producer()`,
  `/Creator()`); no XMP metadata stream. (The `PTEX.Fullbanner` key naming the TeX engine is standard and not a company name.)
- `\author{\NoCaseChange{Curated by Paata Ivanisvili}}`; the running head on even pages is the same string. No affiliation, address
  or e-mail.
- The line "This work was done with Grok Bot and Cursor agents." is the only text of the unnumbered *Acknowledgments* subsection
  and is immediately followed by `\begin{thebibliography}`. A case-insensitive search of `main.tex`, the PDF text, `STATUS.md` and
  `code/` for company, lab, product and agent names finds nothing else. (`STATUS.md` mentions the bibliographic registry used for
  DOI lookups; that is a non-profit registry, not a technology company or AI lab.)
- **Verdict: PASS.**

(Duties 1–4 and 7 follow.)
