Curated by Paata Ivanisvili

# Deep check (first independent checker, A) of the claimed solutions of N086 (Yau's conjecture, upper bound)

First version, Monday 21 December 2026, 22:40 PT. All three manuscripts have been read completely once, and every statement below was derived again. The second pass (attack on the weak points, numerical tests, search for reception) is in progress; the table will be updated. No formalization was used or looked at. The sweep files of this folder were not read before the verdicts were written down.

## 1. Verdicts

| Part of the question | Verdict | Basis |
|---|---|---|
| **n ≥ 3** (is H^{n−1}(Z_u) ≤ C(M,g)√λ for every closed smooth manifold?) | **SOLVED in the negative** (unrefereed manuscripts; proofs complete; no gap found; needs the second check) | [C34], Theorem 1.1 (metrics on S³ arbitrarily close to the round one, H²(Z)/√λ → ∞) plus products with closed manifolds for all n ≥ 3; independently [C34], Theorem 1.2 (S²×T²) for n = 4 and [C5], Theorem 1.1 (S⁴×S¹, power excess λ^{ε₀}) for n ≥ 5. |
| **n = 2** (is Length(Z_u) ≤ C(M,g)√λ on every closed smooth surface?) | **SOLVED in the affirmative** (unrefereed manuscript; proof complete modulo one refereed theorem of Roy-Fortin; no gap found; needs the second check) | [S], Theorem 1.1; its Theorem 5.5 is the bounded mean doubling asked for by Nazarov–Polterovich–Sodin. |

## 2. Sources

- [C34] *Smooth counterexamples to Yau's nodal upper bound in dimensions three and four*, manuscript without named human authors, dated 23 September 2026, released 6 October 2026, 60 pages, DOI 10.83295/duty-da3s (TeX source and PDF; PDF md5 54fcf6ed6f0c5c357c2441d58df56b73).
- [C5] *Power-law violations of Yau's nodal upper bound*, same source and dates, 34 pages, DOI 10.83295/pfjx-26d3 (PDF md5 34fb50258a68923ec1aeba6444940586).
- [S] *Sharp nodal length on smooth surfaces*, same source and dates, 26 pages, DOI 10.83295/hjra-nn68 (PDF md5 4156d6792e3c6f0f0795bea0de514fde).
- [RF] G. Roy-Fortin, *Nodal sets and growth exponents of Laplace eigenfunctions on surfaces*, Anal. PDE 8 (2015), 223–255; arXiv:1408.7101 (refereed; TeX source opened).

One version of each manuscript exists (checked 21 December 2026). All three are unrefereed. Automated assistance is disclosed.

## 3. Match with the sheet

The sheet asks: H^{n−1}(Z(u)) ≤ C(M,g)√λ for every eigenfunction with eigenvalue λ ≥ 1 on every closed C^∞ Riemannian manifold of dimension n.

- [C34], Theorem 1.1, verbatim: "Let g_* be the round metric on S³. Every neighborhood of g_* in the C^∞ topology contains a smooth Riemannian metric g_∞ for which there are nonzero smooth real functions u_j and positive numbers λ_j satisfying −Δ_{g_∞}u_j = λ_j u_j, λ_j → ∞, H²_{g_∞}(Z_{u_j})/√λ_j → ∞." One metric, exact eigenfunctions, λ → ∞: this is the negation of the sheet's inequality for M = S³. For n > 3 take (S³,g_∞)×N with N closed of dimension n−3 and pull back u_j: the eigenvalues do not change and H^{n−1}(Z) = vol(N)·H²(Z_{u_j}).
- [C34], Theorem 1.2: the same on S²×T² with H³. [C5], Theorem 1.1, verbatim: "There exist a smooth Riemannian metric g on S⁴×S¹, a number ε₀ > 0, and nonzero real smooth functions u_j with positive eigenvalues λ_j such that −Δ_g u_j = λ_j u_j, λ_j → ∞, H⁴_g(Z(u_j))/λ_j^{1/2+ε₀} → ∞. The metric and ε₀ are fixed throughout the sequence."
- [S], Theorem 1.1, verbatim: "Let (M,g) be a closed connected C^∞ Riemannian surface. There is a finite constant C = C(M,g) such that every nonzero real Laplace eigenfunction satisfying −Δ_g u = λu, λ > 0, obeys H¹_g(Z_u) ≤ C√λ." This is the sheet's conjecture for n = 2, for all eigenfunctions, also in multiple eigenspaces.
- The related questions on the sheet: boundedness of B₁(λ) (Nazarov–Polterovich–Sodin (7.1)) follows from [S], Theorem 5.5, directly, and also from Theorem 1.1 through (7.1). See Section 6.

Tables, proofs in our own words, attacks and proposed text: in the next version (in progress).
