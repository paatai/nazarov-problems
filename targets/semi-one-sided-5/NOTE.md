Curated by Paata Ivanisvili

# Note — N134: a weaker bound for the minimizer; two routes and where they stop (semi-one-sided-5)

Tuesday 22 December 2026, 12:25 PT. Task: a bound cost_μ(K) ≤ c_0e^{B|K|+Aμ(𝕋)} with A < (1−β)/β, by a well-chosen path of measures or by removing one
frequency at a time. **No theorem; N134 and Conjecture X stay open.** Notation of constructor_A.md and constructor_A2.md: n = |K|, M = μ(𝕋), μ = Mμ̄, v = v_{μ,K},
C_k = P_+(δ̄z^k), V_J = span{C_k : k ∈ J}. Numerics are in `code_A/`; no proof uses them.

## 1. Removing one frequency
For k ∈ K put R_k = cost_μ(K)²/cost_μ(K∖{k})² ≥ 1. **Removal lemma (R) [open]:** there are C, p such that for all μ and all finite nonempty K some k ∈ K has
R_k ≤ C(1+M/n)^p.
- *(R) implies N134 [proved].* Remove one element at a time, with μ fixed: cost_μ(K)² ≤ Π_{j≤n}C(1+M/j)^p ≤ C^n2^{p(n+M)}, because
  Σ_{j≤n}log(1+M/j) ≤ ∫_0^nlog(1+M/x)dx = (n+M)log(n+M) − n log n − M log M ≤ (n+M)log 2. This is (1.1) of constructor_A.md for all measures, with
  A = (p/2)log 2, and its Theorem 1 applies with β = 1/(2(1+A)). The gain 1/n matters: with C(1+M)^p one only gets a bound of Nazarov's type, with the logarithm.
- *Equivalent form [proved].* Let ê_k ∈ V_K be a unit vector orthogonal to C_j for j ∈ K∖{k}. By Pythagoras dist(1,V_{K∖{k}})² = dist(1,V_K)² + |ê_k(0)|²,
  so R_k = 1 + cost_μ(K)²|ê_k(0)|². The constant 1 lies within 1/cost_μ(K) of V_K, and (R) says that some dual direction ê_k is nearly orthogonal to it.
- *What a proof has to use.* |δ| ≤ e^M is not enough: for δ = 1+tz−z², t > 0 (|δ| ≤ t+2 on 𝕋, but δ has a zero in 𝔻, so it is not a δ_μ) and K = {1,2},
  R_1 = (1+t²)² and R_2 = t²+2; as t → ∞ both exceed every power of 1+log(t+2). So positivity of μ, for instance |(log δ)^(q)| ≤ 2M, must enter.
  The good k depends on μ: for K = {1,…,n} and mass M/n at each n-th root of unity, R_n = 1+4M² but R_k = 1 for k < n; for one atom, K = {1,…,5} and M = 40,
  R_5 is the smallest ratio and R_1 = 115(1+M/n)².
- *The Euler multiplier does not suffice.* Let x = 1 + Σ_{j∈K}p_jC_j be the residual of 1 (x ⊥ V_K) and y = Σ_{j∈K}jp_jC_j. Then x − y/k contains no C_k and y ⊥ x, so
  R_k ≤ 1 + ‖y‖²/(k²‖x‖²) for every k ∈ K [proved]. At k = n this is an equality for the periodic measure above, but for one atom, K = {1,…,7} and M ≈ 4.9 the
  smallest of these bounds is 155(1+M/n)² (`euler_removal.out`). A proof needs a multiplier adapted to x.
- *Evidence [numerical].* Hill climbs over measures (≤ 6 atoms), mass and head: min_kR_k ≤ 3.82(1+M/n)² (M ≤ 40, n ≤ 8) and ≤ 3.67(1+M/n)² (M ≤ 20, n ≤ 14);
  the maxima are at K = {1,…,n} and, up to negligible weights, one atom (`removal_test_B.out`, `removal_test_B2.out`). There R_n/(1+M/n)² → 4 as M → ∞,
  because E_n(M) ~ (2M)^n/n! (`dense_growth.out`).
- *First case.* For one atom, R_k is the quotient of the squared distances of 1 to span{L_j : j ∈ K∖{k}} and to span{L_j : j ∈ K} in
  L²([2M,∞), e^{−(s−2M)}ds), L_j the Laguerre polynomials (constructor_A2.md, proof of Corollary 5.1).

## 2. Paths
Along an increasing path, ν_s = dμ_s/ds ≥ 0, (log cost²)′ = 2(∫|v_s|²dν_s/‖v_s‖² − ν_s(𝕋)) (Proposition 3(c)).
- *The ray.* In all searches, over all measures and not only maximizers, U = ∫|v|²dμ̄/‖v‖² ≤ 1.36(1+(n/M)^{1/2}) (≤ 6 atoms; M ≤ 30 with n ≤ 8, M ≤ 6 with n ≤ 14;
  one atom with dense heads up to n = 64, M = 2^i ≤ 256; `u_growth.out`, `dense_growth.out`). Such a bound for all μ would give N134 by integration, as in Corollary 3(iii) of
  `semi-one-sided-maximizers`. For μ = lχ_Edm, |E| = β, we have U = NC/β, NC = ∫_E|v|²dm/‖v‖², and the trivial bound NC ≤ 1 gives exactly the borderline
  A = (1−β)/β. It is enough that NC ≤ 1−ε for l ≥ κn, for some ε, κ > 0. Found numerically (E a union of few arcs; `nonconc.out`, `nonconc_scales.out`): β = 0.1, l ≥ n: NC ≤ 0.48;
  β = 0.3: NC ≤ 0.93, 0.73, 0.58 for l ≥ n, 2n, 4n (n ≤ 6); heads with up to 4 terms in each of up to 6 scales, β = 0.1, n ≤ l ≤ 4n: NC ≤ 0.44.
- *Other orders of filling E.* If mass is added only where |v_s|² ≤ C‖v_s‖², with C < 1/β, the path need not reach lχ_Edm: the set where the inequality fails has measure
  < 1/C, but it may contain all of E that is still missing. The last part of every path needs that v_s does not concentrate on small sets, as on the ray. With
  max_𝕋|v|² in place of ∫|v|²dμ̄ the constant is at least 7.5 for general measures (`sup_test.out`).
- *Constant mass.* For μ_r = P_r∗μ, 0 ≤ r ≤ 1, from M·m (cost 1) to μ, the derivative formula that follows Proposition 4 of `semi-one-sided-maximizers`, applied
  to each μ_r and integrated, gives the identity (checked in `note_checks.out`)
      log cost_μ(K) = ∫_0^1 f(μ_r) dr/r,    f(μ_r) = Σ_q q|v̂_r(q)|²/‖v_r‖²,  v_r = v_{μ_r,K}.
  So (1.1) with c_0 = 1 says exactly that ∫_0^1f(μ_r)dr/r ≤ Bn + AM. Proposition 4 there and |μ̂_r(i)| ≤ Mr^i give f(μ_r) ≤ min(max K, 2Mr/(1−r)²), hence
  cost_μ(K) ≤ exp(5(M max K)^{1/2}) for M ≤ max K. This is the known order D(M,max K), with max K in place of |K|. A pointwise bound of f by |K| is false: for K = {k} and the
  k-periodic measure, f(μ_r) ≥ k/2 for r ≥ (2M)^{−1/k}, although ∫_0^1f dr/r = ½log(1+4M²). The integral has to be estimated as a whole.

## 3. Recommendation
(R) seems the best target: it is finite-dimensional, contains no derivative in the mass, and its extremal case appears to be that of Conjecture X. The ideas of removing a
frequency and of a path come from the coordinator's notes. No literature search was made for (R).
