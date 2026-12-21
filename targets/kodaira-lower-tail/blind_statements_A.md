# Blind reconstruction A — statements-only brief (target `kodaira-lower-tail`, problem N095(b))

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR. Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N095-*/problem.tex` and `problems/N094-*/problem.tex`;
- the verified material on Kostlan's ensemble (N095 item (8)): every file in `targets/kostlan-lower-tail/`;
- the verified planar material on N095 part (a): `paper/nodal-concentration-bf/` and `targets/nodal-concentration-bf/`;
- the literature, in particular:
  - X. Dai, K. Liu, X. Ma, *On the asymptotic expansion of Bergman kernel*, J. Differential Geom. 72 (2006), arXiv:math/0404494;
  - X. Ma, G. Marinescu, *Holomorphic Morse inequalities and Bergman kernels*, Progr. Math. 254 (2007), and *Exponential estimate
    for the asymptotics of Bergman kernels*, Math. Ann. 362 (2015), arXiv:1310.3776;
  - F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of
    Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016) (NS16), Theorems 1 and 3; and *On the number of nodal domains of
    random spherical harmonics*, Amer. J. Math. 131 (2009) (NS09);
  - T. Letendre, arXiv:1608.05658; M. Ancona, arXiv:1806.10481; D. Gayet, J.-Y. Welschinger, *Exponential rarefaction of real curves
    with many components* (Publ. Math. IHÉS 2011);
  - T. Royen's Gaussian correlation inequality (arXiv:1408.1028) and R. Latała, D. Matlak (arXiv:1512.08776).

**Forbidden:**
- every other file in `targets/kodaira-lower-tail/` (constructor report, audits, code);
- every other target folder, in particular `targets/algebraic-variance/`, `targets/ns09-lower-tail/` and
  `targets/kostlan-variance-limit/`;
- `targets/NINTH_PASS_CANDIDATES.md`, `targets/TENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this
  target.

Write only `targets/kodaira-lower-tail/blind_reconstruction_A.md` and code in `targets/kodaira-lower-tail/code_blind_A/`.

## Setting
- X is a compact complex manifold of complex dimension m ≥ 1 with an antiholomorphic involution c_X, and ℝX = Fix(c_X) ≠ ∅ (a compact
  m-manifold, possibly disconnected or non-orientable).
- L → X is a holomorphic line bundle with an antiholomorphic involution c_L covering c_X, and h is a Hermitian metric on L with
  h(c_L a, c_L b) = conj h(a, b). Its curvature is R^h, and ω := (i/2π)R^h is assumed to be a Kähler form (so X is projective and L
  ample). ℝL is the real line bundle L|_ℝX^{c_L} over ℝX.
- g_ω := ω(·, J·), and **𝐠 := π g_ω** is the Riemannian metric whose Kähler form is (i/2)R^h. All distances, volumes and lengths on
  ℝX are taken in 𝐠; vol(ℝX) is the m-dimensional Riemannian volume of (ℝX, 𝐠|_ℝX).
- ℝH⁰_d is the space of real holomorphic sections of L^d (those with c_{L^d} ∘ s ∘ c_X = s), with the L² product
  ⟨s, t⟩ = ∫_X h^d(s, t) ω^m/m!. s_d = Σ_j ξ_j S_j, where (S_j) is an orthonormal basis and the ξ_j are i.i.d. N(0, 1).
- N_d is the number of connected components of Z(s_d) ∩ ℝX.
- The Bargmann–Fock field F_BF on ℝ^m has covariance e^{−|u−v|²/2}, and ν_BF > 0 is its Nazarov–Sodin constant (NS16, Theorem 1). For
  m = 1, ν_BF = 1/π.
- For X = ℂP^m, L = O(1), the standard real structures and the Fubini–Study metric, s_d is Kostlan's ensemble of degree d up to a
  constant factor, and N_d counts the components of its zero set in ℝP^m (the sheet's item (8) counts them on 𝕊^m).

## Claims
**L0 (normalization and local limit).** Let x_0 ∈ ℝX. In 𝐠-normal coordinates on ℝX at x_0, rescaled by √d, and in a real unit frame of
ℝL^d, the normalized covariance of s_d|_ℝX converges to e^{−|u−v|²/2} in C^k on compact sets, for every k, uniformly in x_0 ∈ ℝX. For
Kostlan's ensemble, 𝐠 restricts on ℝP^m to the round metric of 𝕊^m/{±1}.

**L1 (lower tail at speed d^{m/2}).** For every ε > 0 there are c > 0 and C < ∞, depending on (X, c_X, L, c_L, h) and ε, such that for
all d ≥ 1
  P{ N_d < (ν_BF − ε) vol(ℝX) d^{m/2} } ≤ C exp(−c d^{m/2})
(outer probability for the finitely many d where N_d may fail to be measurable).

**L2 (the mean, and the form asked for).** E N_d = (ν_BF + o(1)) vol(ℝX) d^{m/2} as d → ∞. Hence for every ε ∈ (0, 1),
P{N_d < (1 − ε) E N_d} ≤ C′ exp(−c′ d^{m/2}) for all large d.

**L3 (the speed is optimal along every sequence of degrees).** Let τ be a smooth section of ℝL → ℝX transversal to the zero section,
with zero set Σ. There are C″ and d_* such that for every d ≥ d_*:
- P{N_d = 0} ≥ exp(−C″ d^{m/2}) if d is even;
- P{Z(s_d) ∩ ℝX is homeomorphic to Σ} ≥ exp(−C″ d^{m/2}) if d is odd.

No sign condition on the covariance is assumed. If ℝL is trivial, P{N_d = 0} ≥ exp(−C″ d^{m/2}) for all large d.

**L4 (m = 1, real zeros on real curves).** For m = 1: E N_d ~ π^{−1} length(ℝX) √d,
P{N_d < (π^{−1} − ε) length(ℝX) √d} ≤ C exp(−c√d), and the minimal possible number of real zeros in the sense of L3 occurs with
probability at least exp(−C″√d).

**L5 (positive association can fail).** For every even d there is a real Hermitian metric h on O(1) → ℂP¹ with positive curvature,
arbitrarily close to the Fubini–Study metric in C^∞, such that E s_d(x)s_d(y) < 0 for some x, y ∈ ℝP¹. (For even d, ℝL^d is canonically
trivial, so the sign is well defined.)

**L6 (novelty).** For m ≥ 2, no lower-tail bound for N_d at speed d^{m/2}, or at any exponential or stretched-exponential speed, was
published for real algebraic ensembles other than Kostlan's. For m = 1 and real curves other than ℝP¹ with the Fubini–Study metric, only
polynomial deviation bounds were published.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular:
  - the Bergman-kernel theorems you use (near-diagonal expansion, off-diagonal decay), their normalization, and their uniformity in the
    base point;
  - NS16 Theorems 1 and 3, and how you identify the local limit;
  - every statement you take from `targets/kostlan-lower-tail/` or the planar paper: say exactly which, and why its hypotheses hold here;
  - Royen's inequality, if you use it.
- Say whether the lower-deviation argument of NS09 (concentration of the Gaussian coefficient vector) gives L1 directly, and if your
  proof goes that way, what it needs from the kernel.
- A literature check for L6.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
