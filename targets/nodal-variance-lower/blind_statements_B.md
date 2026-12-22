Curated by Paata Ivanisvili

# Blind statements B (level 1): an explicit unconditional lower bound for the variance of the number of nodal components of random spherical harmonics

Written 21 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statement from this file alone, or refute it.

## 1. Setting and notation

- S² is the unit sphere in ℝ³, P_n the Legendre polynomial of degree n with P_n(1) = 1.
- f_n is the random spherical harmonic of degree n: the centred Gaussian random function on S² with 𝔼 f_n(x)f_n(y) = P_n(x·y). Equivalently f_n = Σ_{k=1}^{2n+1} ξ_k Y_k with ξ_k independent N(0,1) and (Y_k) a basis of the space of real spherical harmonics of degree n with Σ_k Y_k(x)Y_k(y) = P_n(x·y).
- N(f_n) is the number of connected components of the nodal set {f_n = 0}. Almost surely 0 is a regular value of f_n, the nodal set is a finite disjoint union of smooth closed curves, and the number of connected components of S² \ {f_n = 0} is N(f_n)+1.
- log is the natural logarithm.

## 2. Claim

**Theorem.** There are constants c > 0 and n₀ such that for all n ≥ n₀

  Var N(f_n) ≥ c · n / log n.

(The same bound holds for the number of nodal domains, which differs from N(f_n) by 1 almost surely.)

## 3. Published results that may be used as black boxes

1. The Kac–Rice formula for the expected number of critical points of a smooth Gaussian field, with marks, and for the second factorial moment (R. J. Adler, J. E. Taylor, *Random Fields and Geometry*, Springer 2007, Chapter 11; J.-M. Azaïs, M. Wschebor, *Level Sets and Extrema of Random Processes and Fields*, Wiley 2009, Chapter 6).
2. The local limit P_n(cos(r/n)) → J₀(r), locally uniformly with all derivatives (Mehler–Heine; G. Szegő, *Orthogonal Polynomials*, Theorem 8.1.1), and the bound |P_n(cos θ)| ≤ (2/(πn sin θ))^{1/2} (Szegő, Theorem 7.3.3).
3. Standard facts about Gaussian measures (support, conditional laws, Hermite expansion), interior elliptic estimates for Δu = −u, Ehresmann's fibration theorem (also for manifolds with boundary), the Morse lemma.
4. Courant's nodal domain theorem: N(u) ≤ n² for every spherical harmonic u ≢ 0 of degree n.

None of these has to be used.

## 4. Known results (for orientation)

F. Nazarov, M. Sodin, J. Math. Phys. 61 (2020) 123302: Var N(f_n) ≥ n^σ for some σ > 0 that is not quantified, for large n. The conjectured order is n^{2+o(1)}.

## 5. Not claimed

- No bound of larger order than n/log n; in particular nothing close to the conjectured order n².
- No value of c or n₀.
- Nothing about upper bounds, limit laws, or other Gaussian ensembles.
