Curated by Paata Ivanisvili

# Blind statements A (level 1): a lower bound for the variance of invariant functionals of random spherical harmonics

Written 21 December 2026, Pacific time. This file contains statements only. Task for the reader: prove the statements from this file alone, or refute them.

## 1. Setting and notation

- S² is the unit sphere in ℝ³, σ its area measure (σ(S²) = 4π), x·y the scalar product of ℝ³. P_n is the Legendre polynomial of degree n, P_n(1) = 1.
- ℋ_n is the (2n+1)-dimensional space of real spherical harmonics of degree n on S², with the scalar product
  ⟨u,v⟩ = ((2n+1)/4π) ∫_{S²} u v dσ, |u|² = ⟨u,u⟩.
  With this normalization P_n(x·y) is the reproducing kernel: u(x) = ⟨u, P_n(x·(·))⟩. In particular |P_n(e·(·))| = 1 for e ∈ S².
- SO(3) acts on ℋ_n by (gu)(x) = u(g^{−1}x); this action preserves ⟨·,·⟩. dg is the Haar probability measure on SO(3).
- f_n is the standard Gaussian vector of (ℋ_n,⟨·,·⟩): f_n = Σ_k ξ_k Y_k with ξ_k independent N(0,1) and (Y_k) an orthonormal basis of (ℋ_n,⟨·,·⟩). So 𝔼 f_n(x)f_n(y) = P_n(x·y).
- An *invariant functional* is a Borel function F : ℋ_n \ {0} → ℝ with 𝔼 F(f_n)² < ∞ and
  F(cu) = F(u) for every real c ≠ 0, F(gu) = F(u) for every g ∈ SO(3) (for all u ∈ ℋ_n \ {0}).
- For an invariant functional F and w ∈ ℋ_n put D_F(w) = 𝔼 F(f_n+w) − 𝔼 F(f_n). (The first expectation exists.)
- For e ∈ S², s > 0: Z_s(x) = s P_n(e·x) ∈ ℋ_n, and D_F(s) = D_F(Z_s) (this does not depend on e).
- N(u) is the number of connected components of the nodal set {u = 0} of u ∈ ℋ_n \ {0}. (For every u ∈ ℋ_n \ {0} one has N(u) ≤ n², by Courant's nodal domain theorem; and N is a Borel function. Both facts may be used. So N is an invariant functional for every n ≥ 1.)

## 2. Claims

**Theorem 1.** Let n ≥ 1, let F be an invariant functional on ℋ_n and w ∈ ℋ_n, w ≠ 0. Then

  Var F(f_n) ≥ D_F(w)² / ∫_{SO(3)} ( cosh⟨w,gw⟩ − 1 − ½⟨w,gw⟩² ) dg,

and the denominator is positive.

**Theorem 2.** There is an absolute constant C such that for all n ≥ 2, all invariant functionals F on ℋ_n and all s > 0

  Var F(f_n) ≥ n² D_F(s)² / ( C s⁸ e^{s²} log n ).

Moreover, for every fixed s > 0,

  ∫_{SO(3)} ( cosh⟨Z_s,gZ_s⟩ − 1 − ½⟨Z_s,gZ_s⟩² ) dg = (s⁸/16π²)·(log n)/n² + O_s(1/n²) as n → ∞.

**Corollary 3** (for the number of nodal components). Put D_n(s) = 𝔼 N(f_n + sP_n(e·(·))) − 𝔼 N(f_n).
- (i) Let ε ∈ (0,1). If n is larger than a constant that depends only on ε, and if |D_n(s)| ≥ n^{−ε} for at least one s > 0 with s² ≤ ε log n, then Var N(f_n) ≥ n^{2−4ε}.
- (ii) If there are s > 0 and c > 0 with |D_n(s)| ≥ c log n for all large n, then there is c′ > 0 with Var N(f_n) ≥ c′ n² log n for all large n.

## 3. Published results that may be used as black boxes

1. The Cameron–Martin formula for Gaussian measures on finite-dimensional spaces; the Wiener chaos (Hermite) decomposition of L² of a finite-dimensional Gaussian measure (for instance S. Janson, *Gaussian Hilbert Spaces*, Cambridge Tracts in Mathematics 129, 1997, Chapters 2, 3 and 14).
2. The representation of SO(3) on ℋ_n is irreducible over ℝ, and every SO(3)-invariant quadratic form on ℋ_n is a multiple of |·|².
3. Classical bounds and asymptotics for Legendre polynomials (G. Szegő, *Orthogonal Polynomials*, AMS Colloquium Publications 23, 4th edition 1975, Chapters 7 and 8), for instance |P_n(cos θ)| ≤ (2/(πn sin θ))^{1/2} for 0 < θ < π, and the formula of Laplace–Hilb type.

None of these has to be used.

## 4. Not claimed

- No unconditional lower bound for Var N(f_n) is claimed here. In particular it is not claimed that the hypotheses of Corollary 3 hold.
- No statement about upper bounds for Var N(f_n), about the sign of D_n(s), or about a limit law.
- No value of the constant C.
- Nothing is claimed about the random plane wave or about other Gaussian ensembles.
