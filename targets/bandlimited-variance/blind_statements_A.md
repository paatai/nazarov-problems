# Blind reconstruction A — statements-only brief (target `bandlimited-variance`, problem N094)

Curated by Paata Ivanisvili.

You are a BLIND RECONSTRUCTOR (level 1). Prove or refute the claims below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N094-*/problem.tex` and `problems/N095-*/problem.tex`;
- the verified material on N094: every file in `targets/trig-variance-lower/` (the one-bump theorem on the torus, N094 item (4)),
  `targets/kostlan-variance/` and `targets/trig-variance/`;
- the literature, in particular:
  - P. Sarnak, I. Wigman, *Topologies of nodal sets of random band-limited functions*, Comm. Pure Appl. Math. 72 (2019),
    arXiv:1510.08500;
  - F. Nazarov, M. Sodin, *Asymptotic laws for the spatial distribution and the number of connected components of zero sets of
    Gaussian random functions*, J. Math. Phys. Anal. Geom. 12 (2016) (NS16), and *Fluctuations in the number of nodal domains*,
    J. Math. Phys. 61 (2020) (NS20);
  - L. Hörmander, *The spectral function of an elliptic operator*, Acta Math. 121 (1968);
  - N. Berline, E. Getzler, M. Vergne, *Heat kernels and Dirac operators* (small-time heat kernel expansion);
  - L. Gass, M. Stecconi, *The number of critical points of a Gaussian field: finiteness of moments*, arXiv:2305.17586;
  - Y. Canzani, B. Hanin (arXiv:1411.0658, arXiv:1602.00730, arXiv:1610.09438).

**Forbidden:**
- every other file in `targets/bandlimited-variance/` (constructor report, audits, code);
- every other target folder not listed above, in particular `targets/bandlimited-lower-tail/`, `targets/potential-clusters/`,
  `targets/algebraic-variance/` and `targets/kostlan-variance-limit/`;
- `targets/NINTH_PASS_CANDIDATES.md`, `targets/TENTH_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this
  target.

Write only `targets/bandlimited-variance/blind_reconstruction_A.md` and code in `targets/bandlimited-variance/code_blind_A/`.

## Setting
- (M, g) is a closed (compact, no boundary) connected Riemannian manifold of dimension m ≥ 2, with volume measure dV.
- V ∈ C^∞(M) is real and P = −Δ_g + V (Δ_g ≤ 0). P has discrete spectrum μ_1 ≤ μ_2 ≤ … → ∞ with a real orthonormal eigenbasis
  φ_j ∈ C^∞(M), Pφ_j = μ_jφ_j. Finitely many μ_j may be negative.
- Fix α ∈ [0, 1). For T ≥ 1 the band is Λ_T := {j : α²T² ≤ μ_j ≤ T²} (negative eigenvalues are never in the band), and
  f_T := Σ_{j∈Λ_T} ξ_jφ_j with ξ_j i.i.d. N(0, 1). The law of f_T does not depend on the choice of eigenbasis. For V = 0 these are the
  band-limited ensembles of Sarnak–Wigman with 0 ≤ α < 1.
- If 0 is a regular value of f ∈ C^∞(M), N(f) is the number of connected components of Z(f) = f^{−1}(0), and Ω(f) is the number of
  connected components of M \ Z(f) (nodal domains).

## Claims
**V1 (variance of the number of components, volume order).** There are c > 0 and T_0, depending on (M, g, V, α), such that
  Var N(f_T) ≥ c T^m  for all T ≥ T_0.
(Non-effective constants are fine. No upper bound is claimed.)

**V2 (components and nodal domains).** If 0 is a regular value of f ∈ C^∞(M), then
  Ω(f) − 1 ≤ N(f) ≤ Ω(f) − 1 + b_1(M; 𝔽_2).

**V3 (nodal domains).** Almost surely 0 is a regular value of f_T for T ≥ T_0, and Var Ω(f_T) ≥ c′T^m for T ≥ T_0′.

**V4 (antipodal values on the round sphere).** On the round 𝕊² (curvature 1), let the band consist of the spherical harmonics of
degrees l_0 ≤ l ≤ l_1, with kernel K(x, y) = E f(x)f(y). Then K(x, −x)/K(x, x) = (−1)^{l_1}/(l_1 + 1 − l_0) if l_0 ≡ l_1 (mod 2), and
(−1)^{l_1}/(l_1 + 1 + l_0) otherwise. In particular the kernel at antipodal points is of order T^{m−1} = T, not o(T^{m−1}).

**V5 (novelty).** No lower bound Var N(f_T) ≥ cT^m, nor any lower bound by a positive power of T, was published for these ensembles
on a general closed manifold (any V), for any m ≥ 2.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular:
  - the spectral asymptotics you use (local Weyl law, heat kernel expansion, or other), their normalization, and their uniformity in
    the base point and in derivatives;
  - how you obtain non-degeneracy of the two-point jets (f_T(x), ∇f_T(x), f_T(y), ∇f_T(y)) for points at every distance ≫ 1/T,
    including antipodal-type points where the kernel does not decay (V4);
  - every statement you take from `targets/trig-variance-lower/`: say exactly which, and why its hypotheses hold here;
  - the finiteness of E N(f_T)², if you need it.
- A literature check for V5 (what NS20 gives on the round sphere, if anything; whether Sarnak–Wigman, Canzani–Hanin or later works
  contain a variance lower bound).
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
