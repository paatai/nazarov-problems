Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): a uniform bound for the forced energy-preserving chain (N235)

Input: `blind_statements_A.md` (md5 fe5cda389c3726af65790e014479b16b), opened 04:03 PT, 22 December 2026, and the common rules.

**Preliminary version, 04:37 PT.** Corollary 2 and Proposition 3: VALID, complete proofs below. Theorem 1: work in progress.

## Corollary 2: VALID (given Theorem 1)

Put v_j(t) = u_j(t/M)/M and g(t) = f(t/M)/M². Then g takes values in [0,1], 0 ≤ v_j(0) ≤ 1, v is bounded on finite time intervals, and for almost every t
  v_j'(t) = u_j'(t/M)/M² = v_{j−1}² − v_jv_{j+1} (j ≥ 1), v_0'(t) = g(t) − v_0v_1.
So v is the solution of Theorem 1 with the force g, v ≤ C, and u_j(t) = Mv_j(Mt) ≤ CM. ∎

## Proposition 3: VALID

Indices are modulo N ≥ 2 and u_k ≥ 0. Let E = Σ_ku_k² and S = Σ_ku_k. Then
  E' = 2Σ_k(u_ku_{k−1}² − u_k²u_{k+1}) = 0 (shift the index in the first sum), S' = Σ_k(u_k² − u_ku_{k+1}) = ½Σ_k(u_k − u_{k+1})² ≥ 0.
So u is bounded by E^{1/2}, hence u' is bounded and the function D = Σ_k(u_k−u_{k+1})² is Lipschitz on [0,∞). As S ≤ (NE)^{1/2}, ∫_0^∞D dt ≤ 2(NE)^{1/2} < ∞. A nonnegative Lipschitz function with a finite integral tends to 0, so u_k − u_{k+1} → 0 for every k, and all differences u_k − u_i → 0. Together with Σ_ku_k² = E this gives Nu_k² → E, i.e. u_k → (E/N)^{1/2} = c, because u_k ≥ 0.
If the solution is recurrent, i.e. u(t_n) → u(0) for some t_n → ∞ (this includes periodic and quasi-periodic solutions), then u(0) = (c,…,c), which is a stationary point; so u is constant. ∎
