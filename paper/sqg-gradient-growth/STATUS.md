Curated by Paata Ivanisvili

# Status — paper/sqg-gradient-growth, version 3 (draft)

Status: draft 1 of version 3, before the paper audits; waits for the checks of `targets/sqg-gradient-growth-3` (hostile audit and blind reconstruction).

- 08:42 PT, 22 December 2026. Title unchanged: Lower bounds for gradient growth in the critical surface quasi-geostrophic equation. 26 pages.
- `main.tex` md5 `7f0adb183d6f9bdbacfddf8572be4575`, `main.pdf` md5 `d5bc875677efc51fbcb305c5739a23b6`.
- Problem N165, which stays partial.
- **The last checked version is version 2:** `main_v2.tex` (md5 077bc4faf5dbc00844b0e69fe63b63f2), `main_v2.pdf` (md5 45e154a8dbbdcb0b66e6dd28ef914bf9, 11 pages), record in `STATUS_v2.md`. The lines of `README.md`, `REPORT.md` and the sheet N165 that call the paper final link to `main.pdf`, which is now the draft. Until the checks are done they should point to `main_v2.pdf`. (Not changed here.)
- The date line on page 1 says that the text is a draft and that the proofs of Theorems 1 and 2 are being checked. It must be changed to "Version 3, <date>" at the end.

**Possible replacement of the main theorem.** `targets/sqg-gradient-growth-4` (09:06 PT, not yet checked) has a proof for every exponent below 2/3. If it passes the checks, Sections 4 to 6 and the exponents of this draft are to be replaced by Sections 4 to 6 of `proof_A.tex` there; Sections 3 and 7 need only the new exponents. The LaTeX macros are the same.

## Results, and what covers them
| in version 3 | content | checks |
|---|---|---|
| Theorem 1 | c_a M^a ≤ G(M) ≤ Ce^{CM} for every a < 4/7, on 𝕋² and ℝ² | **lower bound new, not yet checked**; upper bounds as in version 2 |
| Theorem 2 | torus, viscosity κ: gradient ≥ cκ^{−4/7+10ε} before the time log(1/κ) | **new, not yet checked** |
| Proposition 3.1 | inequality for the functional p, with a set D | **new, not yet checked** (Proposition C and Lemma 11 of the report) |
| Theorem 3 | data MΘ₀, bound c(M/log M)^{1/2} | Proposition 3.1 of version 2; proof unchanged (Section 8) |
| Theorem 4 | G_𝕋(M) ≤ G_ℝ(2M) | Theorem 2 of version 2; proof unchanged (Section 9) |
| Theorem 5 | small and moderate M | Theorem 3 of version 2; proof unchanged (Section 10) |

## Sources
| file | md5 |
|---|---|
| `targets/sqg-gradient-growth-3/constructor_A.md` | a40d32b734d95e341c36ef93bef652c3 |
| `targets/sqg-gradient-growth-3/constructor_A2.md` (errata; E1 is used in the paper) | 0a4eba9090e0763f0fbe42447e073d2a |
| `main_v2.tex` | 077bc4faf5dbc00844b0e69fe63b63f2 |

## Deviations from the report
1. The error in Lemma 5 (iii) of the report (erratum E1) is corrected: Lemma 5.4 (iii) is on 𝒩_{s/20}, with a cut-off supported where the plateau of the datum is complete.
2. New parameter: ε = (1/14 − η)/10. Then b = κ^{3/7+10ε}, ω = κ^{2/7+ε}; the plateau error H_* of the report is κω. The auxiliary length ℓ₁ is replaced by l = κ^{4/21}, a pure power (allowed, and simpler).
3. The contradiction hypothesis is made on the whole interval [0, log(1/κ)] (erratum E2).
4. The equation for the comparison front is proved with the conjugate Poisson kernel instead of the Fourier transform.
5. Lemma 6.4: the cut-off in x ends at 3X/2 instead of 2X.

## What a referee should check first
Lemma 5.3 (gain b^{1/3} in (5.12)); Lemma 6.2 and the products of cut-offs after it; Lemma 6.6 (definition of λ(t), the remainder on the set C); Lemma 6.7 (ii) (list of the sources); I₃ in the proof of Proposition 7.2; the recursion (7.3). The comparisons of exponents can be rerun with `code_v3/exponents.py` (exact arithmetic; not used in the paper).

## Length
26 pages, because Theorem 3 of this version (one fixed function) is kept with its proof (Section 8, 4 pages). It is not contained in Theorem 1: there the datum depends on M. Without it the paper has about 22 pages.

## Literature
New references, data compared with Crossref on 22 December 2026: Constantin–Majda–Tabak 1994, Dritschel 1988, Holm–Marsden–Ratiu–Weinstein 1985, Killworth–McIntyre 1985, McIntyre–Shepherd 1987. Formula (7.11) of McIntyre–Shepherd was compared with the text. Of Dritschel 1988 and Killworth–McIntyre 1985 only the abstract and the description in McIntyre–Shepherd were available; the paper says no more than these. A new search on 22 December 2026 found no lower bound for G in the literature.

## Build
pdfTeX, three runs in /tmp of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.
