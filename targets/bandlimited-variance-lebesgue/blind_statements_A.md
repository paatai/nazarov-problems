Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `bandlimited-variance-lebesgue`, problem N094)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N094-*/problem.tex` (all items with their proofs in brief, credits and "What remains"; item (9)
  provides the variance bound used in P3);
- the verified files behind N094 item (7), with their audit and blind files: `targets/bandlimited-variance/`; and those behind item
  (3): `targets/trig-variance/`;
- the literature: Hörmander (1968, the spectral function; 1969, Riesz means), Avakumović, Levitan, Seeley (1967), Duistermaat–
  Guillemin, Sogge (books and papers), Colzani–Travaglini (J. Funct. Anal. 96, 1991), Gronwall (1914), Kushpel, and anything else in
  print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/bandlimited-variance-lebesgue/` (constructor report, code, audits, `AUDIT.md`);
- `targets/bandlimited-variance-upper/` (all of it), the in-flight folders `targets/highlevel-variance-order/`,
  `targets/bandlimited-upper-tail/`, `targets/dini-threshold/`, and any other folder under `targets/` not named above;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

**Write only** `targets/bandlimited-variance-lebesgue/blind_reconstruction_A.md` and code in
`targets/bandlimited-variance-lebesgue/code_blind_A/`.

## Setting
- (M, g) is a closed connected Riemannian manifold of dimension m ≥ 2 with Riemannian measure dV; V ∈ C^∞(M) is real;
  P = −Δ_g + V has eigenvalues μ_1 ≤ μ_2 ≤ … and a real orthonormal eigenbasis (φ_j) of L²(M, dV).
- 0 ≤ α < 1 and T ≥ 1. The band is B_T = {j : α²T² ≤ μ_j ≤ T²}; at α = 0 either B_T = {j : μ_j ≤ T²} or B_T = {j : 0 ≤ μ_j ≤ T²}.
- K_T(x, y) = Σ_{j∈B_T} φ_j(x)φ_j(y) is the kernel of the band projector and the covariance of f_T = Σ_{j∈B_T} ξ_jφ_j (ξ_j i.i.d.
  N(0, 1)); K̃_T(x, y) = K_T(x, y)/(K_T(x, x)K_T(y, y))^{1/2} where the diagonal is positive.
- N(f_T) is the number of connected components of the zero set of f_T, and Ω(f_T) the number of components of its complement.
- Constants depend on (M, g, V, α) only.

## Claims
**P1 (Lebesgue constants of the band projector).** sup_{x∈M} ∫_M |K_T(x, y)| dV(y) ≤ C T^{(m−1)/2} for all T ≥ 1.

**P2 (the diagonal and the normalized kernel).** Uniformly in x, K_T(x, x) = (2π)^{−m} ω_m (1 − α^m) T^m + O(T^{m−1}), ω_m the volume
of the unit ball of ℝ^m. Hence there is T_1 with min_x K_T(x, x) > 0 and ∬_{M×M} |K̃_T| dV dV ≤ C T^{−(m+1)/2} for T ≥ T_1.

**P3 (the variance).** With the first bound of N094 item (9) (Var N(f_T) ≤ C T^m (1 + T^m ∬|K̃_T|) for T ≥ T_0), Var N(f_T) ≤
C T^{(3m−1)/2} and Var Ω(f_T) ≤ C T^{(3m−1)/2} for all large T, on every closed manifold.

**P4 (sharpness of P1 in order).** On the round 𝕊^m with V = 0 and α = 0, sup_x ∫|K_T(x, y)| dV(y) ≥ c T^{(m−1)/2} for large T. (A proof
or an exact citation with its hypotheses checked is enough.)

**P5 (literature).** P1 is classical (bounds of this order for Lebesgue constants, or L¹ norms of Riesz means of order 0, of
eigenfunction expansions on compact manifolds are in print); P3 is not in print: no upper bound o(T^{2m}) with a rate for
Var N(f_T) on a general closed manifold was published other than N094 item (9).

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them (in particular any local Weyl law you use for an
  operator with a potential V, and any statement taken from the verified targets listed above — say exactly which), with the
  numbering of the version you read.
- For P5: the exact citation of a published bound implying P1 (theorem number and hypotheses, in the version you read), or say
  that none was found; and the searches done for P3.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
