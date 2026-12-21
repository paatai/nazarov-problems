Curated by Paata Ivanisvili.

# Blind reconstruction A — statements-only brief (target `busemann-k-intersection`, problem N118)

You are a BLIND RECONSTRUCTOR at level 1: you get the hypotheses and the claimed conclusions only. Prove or refute the claims
below independently, with your own complete proofs.

**Allowed reading:**
- this brief and `targets/ROLES.md`;
- the problem sheet `problems/N118-*/problem.tex`;
- the literature: Koldobsky–Paouris–Zymonopoulou, arXiv:1105.2629; Yaskin, arXiv:2208.03882; Alfonseca–Nazarov–Ryabogin–Yaskin (2023); Koldobsky, *Fourier Analysis in
  Convex Geometry*; Adamczak–Paouris–Pivovarov–Simanjuntak, arXiv:2211.16263; Haddad–Ludwig, arXiv:2212.12194; standard analysis textbooks; and anything else in print. Keep
  third-party sources in /tmp.

**Forbidden:**
- every other file in `targets/busemann-k-intersection/` (constructor report, code, audits, `AUDIT.md`);
- every other folder under `targets/`; `STATE.md`, `PROGRESS.md`, planning notes and briefs in `targets/`, and the git history of this target.

**Write only** `targets/busemann-k-intersection/blind_reconstruction_A.md` and code in `targets/busemann-k-intersection/code_blind_A/`.

## Setting
A star body is a compact set K ⊂ ℝ^n with K = {0} ∪ {x ≠ 0 : |x| ≤ ρ_K(x/|x|)}, ρ_K positive and continuous on S^{n−1}. For an origin-symmetric star body K and an integer
1 ≤ k ≤ n−1, L = I_kK means: L is an origin-symmetric star body with vol_k(L ∩ H) = vol_{n−k}(K ∩ H^⊥) for all H ∈ G(n,k). (For k > 1 it need not exist.) B_K is the centred ball
with |B_K| = |K|. σ is the rotation invariant probability measure on S^{n−1}. The conjecture on the sheet reads |I_kK| ≤ |I_kB_K| for 1 ≤ k < n/2.

## Claims
**C1 (k divides n).** If k divides n and 1 ≤ k < n/2, then |I_kK| ≤ |I_kB_K| for every origin-symmetric star body K ⊂ ℝ^n whose k-intersection body exists, with equality if and only
if K is a centred ellipsoid. (No convexity and no closeness to the ball is assumed.)

**C2 (several bodies).** Let l ≥ 3, k_1, …, k_l ≥ 1 integers with k_1 + … + k_l = n, and let K_1, …, K_l be origin-symmetric star bodies such that L_i = I_{k_i}K_i exist. Then
∫_{S^{n−1}} Π_i ρ_{L_i}^{k_i} dσ is at most the same integral with K_i replaced by B_{K_i} for every i, with equality if and only if K_1, …, K_l are dilates of one centred ellipsoid.

**C3 (reversed inequality).** If n/2 < k < n and n − k divides n, then |I_kK| ≥ |I_kB_K| whenever I_kK exists, with equality if and only if K is a centred ellipsoid.

**C4 (dual quermassintegrals, all k).** Let 1 ≤ k < n/2, L = I_kK, j ≥ 2 an integer with jk < n, and E a centred ellipsoid. Then
∫ρ_L^{jk}ρ_E^{n−jk} dσ ≤ ∫ρ_{I_kB_K}^{jk}ρ_{B_E}^{n−jk} dσ, with equality if and only if K is a dilate of the polar ellipsoid of E.

**C5 (asymptotic answer for all k).** There is an absolute constant C such that for all n ≥ 3, all integers 1 ≤ k < n/2 and all K for which I_kK exists,
(|I_kK|/|I_kB_K|)^{1/n} ≤ exp(min{3k²/n², C log n/k}). In particular the left side is at most exp(C'(log n/n)^{2/3}) = 1 + o(1), uniformly in k and K. (Any bound of the form
1 + o(1) as n → ∞, uniform in k and K, counts as a reconstruction of the last sentence; say which rate you get.)

**C6 (even n, bodies with symmetry, all k).** Let n = 2N, ℝ^n = ℝ^N × ℝ^N, 1 ≤ k < N, and let G be a subgroup of O(N) × O(N) such that the image of G under each of the two projections
to O(N) acts transitively on S^{N−1}. If K is G-invariant and I_kK exists, then |I_kK| ≤ |I_kB_K|, with equality if and only if K is a centred ellipsoid. (Examples: ‖(y,z)‖_K depends only on
|y|, |z|, y·z; or n = 8, K ⊂ ℍ² invariant under right multiplication by unit quaternions, k = 3.)

**C7 (a sufficient condition for even n).** For 0 < k < N and positive smooth χ on ℝ^N with |∂^αχ| ≤ C_α(1+|w|)^{−(2N−k)−|α|} consider
(M) ‖∫_0^∞ r^{k−1}|χ̂(r·)|² dr‖_{L^{N/k}(S^{N−1})} ≤ D_{N,k}‖χ‖²_{L^{2N/(2N−k)}(ℝ^N)}, where D_{N,k} is the constant that gives equality for χ = (1+|w|²)^{−(2N−k)/2}.
If (M) holds for (N,k), then the conjecture holds for (2N,k).

**C8 (literature).** For integers k ≥ 2 the inequality C1 is not in print, nor are C4–C6. For k = 1, C1 is Busemann's inequality. Check this; in particular compare with arXiv:2211.16263 (Theorem 2.3) and
arXiv:2304.00794.

## What to deliver
- For each claim: VALID (with your own complete proof), INVALID (with the failing step or a counterexample), or NOT RECONSTRUCTED (with the precise
  missing step). Order of priority: C1 (inequality, then equality cases), C2, C3, C4, C5, C6, C7, C8.
- Constants are not to be chased.
- For every imported result, state it with its exact hypotheses and check them, with the numbering of the version you read.
- Numerics in `code_blind_A/` are welcome as evidence, never as proof (at most 2 cores, `nice -n 10`).
