Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `bandlimited-variance-upper`, problem N094)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheets `problems/N094-*/problem.tex` (in particular items (1), (3), (5) and (7) with their proofs in brief and
  credits, and "What remains"), `problems/N096-*/problem.tex` and `problems/N095-*/problem.tex` (item (19));
- the verified files behind those items, with their audit and blind files: `targets/bandlimited-variance/` (N094 item (7)),
  `targets/trig-variance/` (N094 item (3)), `targets/kostlan-variance/` (N094 item (1)), `targets/nodal-variance/` (N096) and
  `targets/bandlimited-lower-tail/` (N095 item (19));
- the literature: Beliaev–McAuley–Muirhead, Nazarov–Sodin, Sarnak–Wigman, Gass–Stecconi, local Weyl laws (Hörmander and others),
  Szegő's book, Lebesgue constants (Yudin and others), and anything else in print. Keep third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/bandlimited-variance-upper/` (constructor report, code, audits, `AUDIT.md`);
- the in-flight folders `targets/spike-lower-tail/` and `targets/algebraic-variance-limit/`, and any other folder under `targets/`
  not named above;
- the planning notes `targets/*_PASS_CANDIDATES.md`, `STATE.md`, `PROGRESS.md`, and the git history of this target.

**Write only** `targets/bandlimited-variance-upper/blind_reconstruction_A.md` and code in `targets/bandlimited-variance-upper/code_blind_A/`.

## Setting (as in N094 item (7))
- (M, g) is a closed connected Riemannian manifold of dimension m ≥ 2, V ∈ C^∞(M) is real, and (φ_j) is a real orthonormal
  eigenbasis of −Δ_g + V with eigenvalues λ_j. Fix 0 ≤ α < 1.
- f_T = Σ ξ_j φ_j, summed over α²T² ≤ λ_j ≤ T², with ξ_j i.i.d. N(0, 1). For α = 0 the claims are made for both conventions: all
  λ_j ≤ T² (negative eigenvalues included) and 0 ≤ λ_j ≤ T².
- N(f_T) is the number of connected components of Z(f_T), and Ω(f_T) the number of nodal domains.
- K_T(x, y) = Σ φ_j(x)φ_j(y) (same summation range), and K̃_T(x, y) = K_T(x, y)/(K_T(x, x)K_T(y, y))^{1/2}.
- C and T_0 denote constants depending on (M, g, V, α) only; they need not be effective.

## Claims
**P1 (reduction).** For T ≥ T_0: Var N(f_T) ≤ C T^m (1 + T^m ∫∫_{M×M} |K̃_T(x, y)| dV(x) dV(y)).

**P2 (power saving on every closed manifold).** For T ≥ T_0: ∫∫_{M×M} |K̃_T| dV dV ≤ C T^{−m/2}. Hence Var N(f_T) ≤ C T^{3m/2} and
Var Ω(f_T) ≤ C T^{3m/2}.

**P3 (spheres and tori).** On the round sphere S^m and on the flat torus ℝ^m/2πℤ^m, with V constant and every 0 ≤ α < 1:
∫∫ |K̃_T| ≤ C T^{−(m+1)/2} for T ≥ T_0, hence Var N(f_T) ≤ C T^{(3m−1)/2} and Var Ω(f_T) ≤ C T^{(3m−1)/2}.

**P4 (two-point non-degeneracy).** For T ≥ T_0, the covariance matrix of the pair of vectors ((f_T, ∇f_T)(p), (f_T, ∇f_T)(q)) is
non-degenerate for every p ≠ q in M.

**P5 (the limit of the reduction).** ∫∫_{M×M} |K̃_T| dV dV ≥ c T^{−m} for some c > 0 and all large T, so P1 cannot give a bound
better than T^m.

**P6 (novelty).** (a) No upper bound Var N(f_T) = o(T^{2m}) with a power saving for band-limited ensembles (0 ≤ α < 1) on a general
closed manifold, and no power-saving bound on round spheres, is in print. (b) Say whether a Euclidean counterpart of P1 (stationary
fields on ℝ^m, component counts in boxes) is in print, and where.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED
  (with the precise missing step).
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, in particular every statement you take from the
  verified targets listed above (say exactly which, and which of their inputs are specific to the torus or the sphere), and every
  spectral or kernel estimate you use (local Weyl law, local scaling limits, Lebesgue-constant bounds), with the normalisations.
- A literature check for P6, with the searches done.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
