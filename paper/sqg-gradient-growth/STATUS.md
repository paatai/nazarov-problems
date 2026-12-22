Curated by Paata Ivanisvili

# Status — paper/sqg-gradient-growth, version 3 (draft 2)

Status: draft 2 of version 3, before the paper audits; waits for the checks of `targets/sqg-gradient-growth-4` (hostile audit and blind reconstruction).

- 09:22 PT, 22 December 2026. Title unchanged: Lower bounds for gradient growth in the critical surface quasi-geostrophic equation. 22 pages.
- `main.tex` md5 `9fbc012852d9a26f7630fbd94134977d`, `main.pdf` md5 `af569733860a31c9ca141a1675026ec8`.
- Problem N165, which stays partial.
- It replaces draft 1 of version 3 (`main.tex` md5 7f0adb183d6f9bdbacfddf8572be4575, 08:42 PT, exponents below 4/7). An audit of draft 1 does not apply to this text; Sections 3 and 7 are the same argument with new exponents, Sections 4 to 6 are new.
- **The last checked version is version 2:** `main_v2.tex` (md5 077bc4faf5dbc00844b0e69fe63b63f2), `main_v2.pdf` (md5 45e154a8dbbdcb0b66e6dd28ef914bf9, 11 pages), record in `STATUS_v2.md`. Until the checks are done, links to a final paper should point to `main_v2.pdf`.
- The date line on page 1 says that the text is a draft and that the proofs of Theorems 1 and 2 are being checked. It must be changed to "Version 3, <date>" at the end.

## Results, and what covers them
| in version 3 | content | checks |
|---|---|---|
| Theorem 1 | c_α M^α ≤ G(M) ≤ Ce^{CM} for every α < 2/3, on 𝕋² and ℝ² | **lower bound new, not yet checked**; upper bounds as in version 2 |
| Theorem 2 | torus, viscosity κ: gradient ≥ cκ^{−2/3+10ε} before the time log(1/κ) | **new, not yet checked** |
| Proposition 3.1 | inequality for the functional p, with a set D | **new, not yet checked** |
| Theorem 3 | sup_t‖∇θ(t)‖_∞ ≤ G_ℝ(M)‖∇θ₀‖_∞ for periodic data of mean zero; G_𝕋(M) ≤ G_ℝ(2M) | Theorem 2 of version 2, final; proof unchanged (Section 8) |
| Remark 1.1 | three facts from version 2, quoted without proof | version 2, final |

**Left out, only in version 2:** the bound c(M/log M)^{1/2} for the multiples MΘ₀ of one fixed function (Theorem 1 and Proposition 3.1 there), and the theorem on small and moderate M (Theorem 3 there). Neither follows from the new theorem. Remark 1.1 quotes both.

## Sources
| file | md5 |
|---|---|
| `targets/sqg-gradient-growth-4/proof_A.tex` | 24a8c78163f9b2cc7f594879b2e3d167 |
| `targets/sqg-gradient-growth-4/constructor_A.md` | ec5f9fdb1d0544f0ae35fce822c92f82 |
| `main_v2.tex` (Section 1.1, three paragraphs of Section 1.3, Theorem 3 and its proof) | 077bc4faf5dbc00844b0e69fe63b63f2 |

## Deviations from the report
No statement and no constant is changed. In the proof:
1. Notation, to avoid clashes: the L² norm of the perturbation is W (M there), the coefficients of the modes are α₁, β₁, α₃, β₃, γ₁, γ₃, the quadratic form is 𝓔, the weight in Proposition 5.4 is Ξ, the levels in Lemma 5.3 are s_i, the function in Lemma 6.1 is v, the quotients in Proposition 7.3 are Π_i, the distance from x to π/a + (2π/a)ℤ is d₃.
2. Lemma 5.2 says that √P is Lipschitz continuous and that the inequality holds for almost every t (this covers times at which P vanishes).
3. Before (6.1) the bound for ∇χ is κ^{−1/2} (κ^{−1} there; with κ^{−1} the error term would be Cκ, not κ). All cut-offs satisfy it.
4. Proof of Lemma 5.1 (ii): the bounds for ϑ(0) and ψ are written with the distance from 2πℤ.
5. Two unused facts of the preliminaries are left out (logarithmic bound for Λf, inequality for convex functions).

## What a referee should check first
Lemma 5.2 (which modes lie below the frequency 5/4, the cancellation, the constant 0.179); Proposition 5.4 (linear functional ℓ, absolute constants in front of s, bootstrap); Lemma 6.2 (sign of every term of D_tχ, bound for x₁(t)); Lemma 4.1 (b), (c); Lemma 6.4 (support of the cut-off near (0,π), list of the contributions); I₃ in the proof of Proposition 7.2; the recursion (7.3).
Scripts, not used in the paper: `code_v3/exponents.py` (all comparisons of exponents in exact arithmetic, 0 failures), `code_v3/modes.py` (frequencies, Jacobians and the quadratic form of Section 5.3).

## Literature
References that are new against version 2, data compared with Crossref on 22 December 2026: Constantin–Majda–Tabak 1994, Dritschel 1988, Holm–Marsden–Ratiu–Weinstein 1985, Killworth–McIntyre 1985, McIntyre–Shepherd 1987, Wang–Zuo 2023. Formula (7.11) of McIntyre–Shepherd was compared with the text. Of Dritschel 1988 and Killworth–McIntyre 1985 only the abstract and the description in McIntyre–Shepherd were available, of Holm et al. only the data; the paper says no more than these support. Wang–Zuo: abstract and introduction. A search on 22 December 2026 (also for the stability of cellular SQG flows) found no lower bound for G and no source for the steady state of Section 4 or for Lemma 5.2.

## Build
pdfTeX, three runs in /tmp of `TZ=America/Los_Angeles pdflatex -interaction=nonstopmode main.tex`: no warnings, no undefined references, no overfull or underfull boxes. No git command that writes was run.
