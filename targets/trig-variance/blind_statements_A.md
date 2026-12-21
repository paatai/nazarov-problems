# Blind reconstruction A — statements-only brief (target `trig-variance`, problem N094, trigonometric ensembles)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N094-*/problem.tex` and `problems/N096-*/problem.tex`;
- the verified material on neighbouring ensembles:
  - Kostlan's ensemble on the sphere (N094): `targets/kostlan-variance/` (constructor, audits, blind reconstruction);
  - the planar and spherical variance argument of N096: `targets/nodal-variance/`;
- the literature, in particular:
  - F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets
    of Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016), arXiv:1507.02017 (NS16), §1.5.2, §2.1, Theorem 3;
  - D. Beliaev, M. McAuley, S. Muirhead, arXiv:2303.07823 (Ann. Inst. Henri Poincaré Probab. Stat. 61 (2025)) (BMM25) and
    arXiv:2205.09085 (BMM24);
  - D. Beliaev, S. Muirhead, A. Rivera, arXiv:1811.08169 (BMR20); M. McAuley, arXiv:2601.04002;
  - classical facts on Lebesgue constants (Dirichlet kernels, spherical partial sums of multiple Fourier series), Bessel
    functions, Milnor's bound on Betti numbers of real varieties.

**Forbidden:**
- every other file in `targets/trig-variance/` (constructor reports, audits, code);
- `targets/SIXTH_PASS_CANDIDATES.md` and `targets/SEVENTH_PASS_CANDIDATES.md`.

Write only `targets/trig-variance/blind_reconstruction_A.md` and code in `targets/trig-variance/code_blind_A/`.

## Setting
Let m ≥ 2 and L ≥ 1 be integers, 𝕋^m = ℝ^m/2πℤ^m. Two frequency sets are considered:
- **cube cutoff** Λ_L = {k ∈ ℤ^m : |k|_∞ ≤ L} (this is the trigonometric ensemble of NS16, §2.1, after the dilation
  x ↦ x/2π);
- **ball cutoff** Λ_L = {k ∈ ℤ^m : |k| ≤ L} (Euclidean norm).

Let D = #Λ_L and let Λ_L^+ be a set of representatives of (Λ_L ∖ {0})/±. The Gaussian trigonometric polynomial is

  f_L(x) = D^{−1/2} ( ξ_0 + Σ_{k ∈ Λ_L^+} √2 (ξ_k cos(k·x) + η_k sin(k·x)) ),

with ξ_0, ξ_k, η_k i.i.d. N(0,1). Its covariance is K_L(x − y), where K_L(x) = D^{−1} Σ_{k∈Λ_L} e^{ik·x}. N(f_L) is the number of
connected components of the zero set Z(f_L) ⊂ 𝕋^m (almost surely a smooth hypersurface). Write
‖K_L‖_1 = ∫_{[−π,π]^m} |K_L(x)| dx. For the rescaled field F_L(u) = f_L(u/L) on 𝐌_L = ℝ^m/2πLℤ^m, write k_L(w) = K_L(w/L), and take
representatives w ∈ Q_L = [−πL, πL]^m, so that |w| is the distance from 0 to w in 𝐌_L.

The sheet's question asks for Var N(f_n) of order L^m (the order of the mean) for the ensembles of NS16. For Kostlan's ensemble
the upper bound Var N ≤ C_m n^{m/2} is verified (see `targets/kostlan-variance/`). The claims below concern the trigonometric
ensembles.

## Claims
**T1 (a variance bound through the kernel).** For each of the two cutoffs and each m ≥ 2 there is C_m < ∞ such that for all
L ≥ 1

  Var N(f_L) ≤ C_m L^m (1 + L^m ‖K_L‖_1).

**T2 (the two cutoffs).** For all L ≥ 1:
- (a) cube cutoff: Var N(f_L) ≤ C_m L^m (1 + log L)^m;
- (b) ball cutoff: Var N(f_L) ≤ C_m L^{(3m−1)/2}.
Both follow from T1 and the kernel bounds ‖K_L‖_1 ≤ C_m ((1 + log L)/L)^m (cube) and ‖K_L‖_1 ≤ C_m L^{−(m+1)/2} (ball). Check
these kernel bounds too.

**T3 (two-point non-degeneracy, uniform in L).** Let U(p) = (F_L(p), ∇F_L(p)) ∈ ℝ^{m+1}, A = Cov U(p), and for w = q − p ≠ 0 let
S(w) = Cov(U(q) | U(p)) (it depends only on w) and S̃(w) = A^{−1/2} S(w) A^{−1/2}, with eigenvalues σ̃_1(w) ≤ σ̃_2(w) ≤ … ≤ σ̃_{m+1}(w).
For each cutoff:
- (a) for every L ≥ 2 and every w ∈ 𝐌_L ∖ {0}, the 2m + 2 Gaussian variables U(p), U(p + w) are linearly independent
  (σ̃_1(w) > 0);
- (b) there is c > 0, depending only on m and the cutoff, such that σ̃_2(w) ≥ c min(|w|, 1)² for all L ≥ 2 and
  w ∈ Q_L ∖ {0};
- (c) there is C, depending only on m and the cutoff, such that |∂^α k_L(w)| ≤ C/|w|_∞ for all L ≥ 1, w ∈ Q_L ∖ {0} and
  multi-indices |α| ≤ 2.
If your proof of T1 does not need T3, or needs a different non-degeneracy statement, say so; T3 is checked on its own merits.

**T4 (what the literature gives).** For the cube cutoff, NS16 Theorem 3 (with test function 1) together with an almost-sure
bound N(f_L) ≤ C_m L^m gives Var N(f_L) = o(L^{2m}), with no rate.

**T5 (novelty).** For m ≥ 2 no variance upper bound with a power saving over L^{2m} was previously known for N(f_L), for
either cutoff. In particular BMM25, Theorem 4, does not apply (check its Assumption 1 against a periodic field, and whether it
is uniform along a sequence of fields).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT
  RECONSTRUCTED (with the precise missing step).
- Constants are not to be chased; non-effective constants (from compactness) are allowed.
- If you transplant any step from the verified Kostlan or N096 proofs, state exactly which statement you use and check that
  its hypotheses hold on the torus: the structure of the discriminant {ξ : f_ξ has a singular zero}, the jump of N across it,
  the interpolation (pivotal) identity for the variance, and the two-point Kac–Rice bound.
- Pay particular attention to points where |k_L| is small but its derivatives are not (correlations of trigonometric
  polynomials decay only like 1/|w| along the coordinate axes), and to the case L = 1 and small L.
- A literature check for T5.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
