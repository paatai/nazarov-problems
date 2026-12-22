Curated by Paata Ivanisvili

# SKETCH: Problem 5 of Busemann and Petty by a linear method (N112)

Tuesday 22 December 2026, started 10:56 PT. Main problem: N112. Notation: E = mean over S^{n-1}, R = mean over great subspheres, q = ρ^{n-1}, m = Eq, p = q/m, b = Rp. A solution, suitably dilated, satisfies b = 1/h.

1. **The coordinator's covariance inequality alone.** Cov(p,b) = Σν_l|p_l|² ≥ −|ν_6|Var(p) in the position with p_2 = 0. *Fails* as the only tool: for n = 3 the ball with small caps cut off satisfies it; for large n Var(p) can a priori be exponentially large (weights q = ρ^{n−1}).
2. **The missing frequency information: a pointwise inequality. SURVIVES, this is the key.** For X = ∇h(v) ∈ K and ξ = ∇‖v‖_K ∈ K° we have ⟨X,ξ⟩ ≤ 1. On the sphere this reads ⟨∇h,∇ρ⟩ ≥ ρ(h−ρ) ≥ 0 almost everywhere, for every convex body. Integrated against g'(log q) with g nondecreasing it gives, for a solution,
   (n−1)E[g'(log q) b (1−ρ/h)] ≤ E[g(log q)Δb], Δb = ΔRp, and ΔR has the small multipliers λ_lν_l (12/n for l = 4, 90/n² for l = 6).
   So h−ρ is controlled by a very smooth function of p. Checked numerically (`code_A/check_basic.py`).
3. **Large n. SURVIVES, complete.** Let ε = ‖Δb‖_2 and θ = E|p−1|.
   (a) θ ≤ Cε if ε(log n)² ≤ 1: the inequality of 2 with cut-offs g at the levels log q = −1,−2,…,−Cn (the sum Σ1/M gives only log n), Urysohn's inequality for the upper bound of m.
   (b) ε ≤ C n^{−1/2+o(1)}(log(e/θ))⁴ θ: only the degree-4 part of p matters; it is a quartic form, and quartic forms without trace concentrate on K (Poincaré constant of isotropic convex bodies, Klartag 2023, C log n; any bound n^{1/2−c} would do).
   (a) and (b) contradict each other unless θ is smaller than every power of 1/n. Then K is so close to a ball that the L² form of 1 and 2 closes: Var(p) ≤ (C/n²)Var(p).
4. **Opposite direction (counterexample).** A solution of revolution near the ball would have to have a non-Gaussian marginal of p in the direction of the axis; the equation then makes h flat near the equator up to 1/n², where all the mass sits, and the marginal is Gaussian. No candidate.
5. **R³ (and small n).** 2 gives the new necessary condition Σλ_lν_l|q_l|² + (n−1)E[aq(1−ρ/h)] ≤ 0. For n = 3 the multipliers λ_l|ν_l| grow like l^{3/2}, so 3 does not apply. Looked at only after 3 is written.
