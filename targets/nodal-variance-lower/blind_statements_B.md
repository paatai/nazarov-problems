Curated by Paata Ivanisvili

# Blind statements B (level 1): explicit unconditional lower bounds for the variance of the number of nodal components of random spherical harmonics and of the random plane wave

Written 21 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- S² is the unit sphere in ℝ³, P_n the Legendre polynomial of degree n with P_n(1) = 1, J₀ the Bessel function of order 0, log the natural logarithm.
- f_n is the random spherical harmonic of degree n: the centred Gaussian random function on S² with 𝔼 f_n(x)f_n(y) = P_n(x·y). Equivalently f_n = Σ_{k=1}^{2n+1} ξ_k Y_k with ξ_k independent N(0,1) and (Y_k) a basis of the space of real spherical harmonics of degree n with Σ_k Y_k(x)Y_k(y) = P_n(x·y).
- N(f_n) is the number of connected components of the nodal set {f_n = 0}. Almost surely 0 is a regular value of f_n, the nodal set is a finite disjoint union of smooth closed curves, and the number of connected components of S² \ {f_n = 0} is N(f_n)+1.
- F is the random plane wave: the centred stationary Gaussian random function on ℝ² with 𝔼 F(x)F(y) = J₀(|x−y|). Almost surely F is smooth, ΔF = −F, and 0 is a regular value of F. For R > 0, N(R;F) is the number of connected components of {F = 0} that are contained in the open disc {|x| < R}.

## 2. Claims

**Theorem B.** There are constants c > 0 and n₀ such that for all n ≥ n₀

  Var N(f_n) ≥ c · n / log n.

(The same bound holds for the number of nodal domains, which differs from N(f_n) by 1 almost surely.)

**Theorem B′.** There are constants c > 0 and R₀ such that for all R ≥ R₀

  Var N(R;F) ≥ c · R / log R.

## 3. Published results that may be used as black boxes

1. The Kac–Rice formula for the expected number of critical points of a smooth Gaussian field, with marks, and for the second factorial moment (R. J. Adler, J. E. Taylor, *Random Fields and Geometry*, Springer 2007, Chapter 11; J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley 2009, Chapter 6).
2. The local limit P_n(cos(r/n)) → J₀(r), locally uniformly with all derivatives (Mehler–Heine; G. Szegő, *Orthogonal Polynomials*, Theorem 8.1.1), the bound |P_n(cos θ)| ≤ (2/(πn sin θ))^{1/2} (Szegő, Theorem 7.3.3), and |J₀(r)| ≤ Cr^{−1/2}.
3. Standard facts about Gaussian measures (support, conditional laws, Hermite expansion), interior elliptic estimates for Δu = −u, Ehresmann's fibration theorem (also for manifolds with boundary), the Morse lemma, the Faber–Krahn inequality.
4. Courant's nodal domain theorem: a spherical harmonic u ≢ 0 of degree n has at most n²+1 nodal domains, so N(u) ≤ n².

None of these has to be used.

## 4. Known results (for orientation)

- F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020) 123302: Var N(f_n) ≥ n^σ for some σ > 0 that is not quantified, for large n. The conjectured order is n^{2+o(1)}.
- For the random plane wave at level 0 only the analogous bound R^σ with a small unquantified σ > 0 is known; at levels ℓ ≠ 0 the variance is at least cR³ under a condition on the mean density (D. Beliaev, M. McAuley, S. Muirhead, Probab. Math. Phys. 3 (2022) 105–144).

## 5. Not claimed

- No bound of larger order than n/log n or R/log R; in particular nothing close to the conjectured order n².
- No values of c, n₀, R₀.
- Nothing about upper bounds, limit laws, or other Gaussian ensembles.
