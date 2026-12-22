Curated by Paata Ivanisvili

# Note — N134: a weaker bound for the minimizer; where two routes stop (semi-one-sided-5)

Tuesday 22 December 2026, 12:31 PT. Task: cost_μ(K) ≤ c_0e^{B|K|+Aμ(𝕋)} with A < (1−β)/β, by a path of measures or by removing one frequency at a time.
**No theorem; N134 and Conjecture X stay open.** Notation of constructor_A.md and constructor_A2.md; n = |K|, M = μ(𝕋), V_K = span{C_k : k ∈ K}. Numerics (no proof uses
them; `code_A/`): hill climbs over measures (≤ 6 atoms or ≤ 9 arcs), mass and head; the identities and examples below were also checked numerically (`note_checks.out`).

## 1. Removing one frequency
Let R_k = cost_μ(K)²/cost_μ(K∖{k})² ≥ 1 for k ∈ K. **Removal lemma (R) [open]:** for some C, p, every μ and every K ≠ ∅ there is k ∈ K with R_k ≤ C(1+M/n)^p.
- *(R) ⟹ N134 [proved].* Removing elements one by one, cost_μ(K)² ≤ Π_{j≤n}C(1+M/j)^p ≤ C^n2^{p(n+M)}, since Σ_{j≤n}log(1+M/j) ≤ ∫_0^nlog(1+M/x)dx ≤ (n+M)log 2.
  This is (1.1) of constructor_A.md for all μ, with A = (p/2)log 2; its Theorem 1 applies with β = 1/(2(1+A)). Without the gain 1/n, that is with C(1+M)^p, one only gets a
  bound of Nazarov's type, with the logarithm.
- *Equivalent form [proved].* R_k = 1 + cost_μ(K)²|ê_k(0)|², ê_k ∈ V_K the unit vector orthogonal to C_j, j ∈ K∖{k} (Pythagoras). So (R) asks for a dual direction ê_k that
  is nearly orthogonal to the constant 1, while 1 itself has distance only 1/cost_μ(K) from V_K.
- *Obstructions.* (i) |δ| ≤ e^M is not enough: for δ = 1+tz−z², t > 0 (|δ| ≤ t+2, but a zero in 𝔻, so not a δ_μ) and K = {1,2}, R_1 = (1+t²)² and R_2 = t²+2. Positivity of μ
  must enter. (ii) The good k depends on μ: for K = {1,…,n} and mass M/n at the n-th roots of unity, R_n = 1+4M² but R_k = 1 for k < n. (iii) The Euler multiplier
  p_j ↦ (1−j/k)p_j gives R_k ≤ 1+‖y‖²/(k²‖x‖²), x = 1+Σp_jC_j ⊥ V_K, y = Σjp_jC_j [proved]; for one atom, K = {1,…,7}, M ≈ 4.9, the smallest of these bounds is
  155(1+M/n)² (`euler_removal.out`).
- *Evidence.* min_kR_k ≤ 3.82(1+M/n)² (M ≤ 40, n ≤ 8, and M ≤ 20, n ≤ 14), extremal for one atom and {1,…,n}, where R_n/(1+M/n)² → 4 as M → ∞ (`removal_test_B*.out`).
- *First case: one atom, k = max K.* With a = 2M, cost_μ(K) is the largest |c_0| of a Laguerre sum F = c_0+Σ_{k∈K}c_kL_k with ∫_a^∞|F(s)|²e^{−(s−a)}ds ≤ 1. In all searches
  (M ≤ 40, n ≤ 10, positions ≤ 100) removing max K lowers cost² at most by the factor 3.82(1+M/n)² (`one_atom_last.out`, 400 bits). A proof would give
  cost ≤ e^{C(n+M)} for one atom and every head. This is my recommendation for the next step.

## 2. Paths
- *Ray μ = Mμ̄.* Numerically U = ∫|v|²dμ̄/‖v‖² ≤ 1.36(1+(n/M)^{1/2}) for the measures searched (≤ 6 atoms; M ≤ 30, n ≤ 8; M ≤ 6, n ≤ 14; one atom, dense heads, n ≤ 64;
  `u_growth.out`, `dense_growth.out`). *Corrected 12:46 PT:* this bound cannot hold for all measures. By Proposition B of `audit_hostile_A2.md` (one reader) ∫|v|²dμ̄ is unbounded for
  fixed M and heads with one element, while ‖v‖ ≤ e^M; the searches did not reach the measures with about max K atoms that show this. So only special measures can be used, for
  example the maximizers (Corollary 3(iii) of `semi-one-sided-maximizers`). For μ = lχ_Edm, |E| = β, the trivial bound U ≤ 1/β is exactly
  borderline; it would be enough that v does not concentrate on E: NC = ∫_E|v|²dm/‖v‖² ≤ 1−ε for l ≥ κn. Numerically NC ≤ 0.48 (β = 0.1, l ≥ n), NC ≤ 0.93 and 0.58
  (β = 0.3, l ≥ n and l ≥ 4n), NC ≤ 0.44 for heads with several terms in each of several scales (β = 0.1, l ≥ n) (`nonconc*.out`).
- *Filling E in another order* ends with the same problem: the set where |v_s|² > C‖v_s‖², C < 1/β, has measure < 1/C, but may contain all of E that is still missing.
- *Constant mass, μ_r = P_r∗μ [proved].* log cost_μ(K) = ∫_0^1f(μ_r)dr/r, f(μ_r) = Σ_qq|v̂_r(q)|²/‖v_r‖² the mean frequency of the minimizer for μ_r (integrate the derivative
  formula after Proposition 4 of `semi-one-sided-maximizers` from r = 0, where the cost is 1). The bounds f ≤ max K and f ≤ 2Mr/(1−r)² give cost ≤ exp(5(M max K)^{1/2}) for
  M ≤ max K: max K in place of |K|. A bound f ≤ C|K| is false (K = {k}, k-periodic measure), so the integral has to be estimated as a whole.

The ideas of removing a frequency and of a path come from the coordinator's notes. No literature search was made for (R).
