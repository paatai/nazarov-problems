Curated by Paata Ivanisvili

# N213: heat smoothing on the cube without logarithm for p ≥ log d (30 December 2026)

Status: complete proof, not audited. Numerical checks: `code_A/bigp_check.py`.

## 0. Statement
{−1,1}ⁿ with the uniform probability, f = Σ f̂(S)w_S real, Nw_S = |S|w_S, T_d = {f : f̂(S) = 0 for |S| < d}, d ≥ 1, ‖·‖_p the norm of L^p.

**Theorem 8.** For all p ≥ 2, n ≥ d ≥ 1 and f ∈ T_d:
  **E|f|^{p−2}f·Nf ≥ (2/(17p))·d^{1−1/p}·E|f|^p**, hence ‖e^{−tN}f‖_p ≤ exp(−(2/(17p))d^{1−1/p}t)·‖f‖_p, t ≥ 0.
In particular, for p ≥ log d: E|f|^{p−2}f·Nf ≥ (d/(24p))·E|f|^p and ‖e^{−tN}f‖_p ≤ e^{−td/(24p)}‖f‖_p.

*Remarks.* (i) The order d/p cannot be improved: for g_j independent standard Gaussian, f = ∏_{j=1}^d|g_j|^{2/p}sgn(g_j) is orthogonal to all polynomials of degree < d, |f|^{p/2} = ∏|g_j|, and E|f|^{p−2}f·Nf/E|f|^p = d·(p−1)(2/p)² = 4(p−1)d/p² < 4d/p (Ornstein–Uhlenbeck N, (p−1)E|f|^{p−2}|∇f|²). On the cube take g_j = normalised sums of m variables, m → ∞. (ii) The exponent is really 1−(2/π)arcsin(1/p); the classical argument (analytic semigroup on L^p itself) gives 1−(2/π)arcsin(1−2/p), which is smaller for p > 3. For fixed p the known bounds with powers of log d are better when d is large; the theorem does not remove the logarithm for fixed p. (iii) p = ∞ is the argument of `heat-smoothing-9` (log, 12:41 PT) with a bounded f; the new point is that for finite p the two factors can be taken in L^{2p'}, 2p' → 2.

## 1. Three lemmas
For r ∈ (1,∞) let φ_r = arcsin|1−2/r|, and u* = |u|^{r−2}u for u ∈ ℂ.

**Lemma 1 (Liskevich–Perelmuter).** e^{−zN} is a contraction of the complex space L^r for |arg z| ≤ π/2−φ_r.
Proof. For a, b ∈ ℂ, h = a−b, v_t = b+th: a*−b* = ∫_0^1|v_t|^{r−2}[(r/2)h+((r−2)/2)(v_t/|v_t|)²h̄]dt. So h·conj(a*−b*) is an integral of positive multiples of numbers r/2+((r−2)/2)ζ, |ζ| = 1, whose argument is at most arcsin(|r−2|/r) = φ_r in modulus; it lies in the cone |arg| ≤ φ_r. Hence so does E(Ng)conj(g*) = ¼Σ_jE(g(x)−g(x^j))conj(g*(x)−g*(x^j)), where x^j = x with the j-th sign changed. For |ϑ| ≤ π/2−φ_r and g_ρ = e^{−ρe^{iϑ}N}g we get (d/dρ)‖g_ρ‖_r^r = −r·Re e^{iϑ}E(Ng_ρ)conj(g_ρ*) ≤ 0. ∎
The same holds for functions with values in ℓ²: apply Lemma 1 to ω_1g_1+ω_2g_2 with independent standard complex Gaussian ω_i, and E|ω_1a_1+ω_2a_2|^r = c_r(|a_1|²+|a_2|²)^{r/2}.

**Lemma 2.** Let π/3 ≤ ψ < π/2, a = π/(2ψ), ρ_0 = 1+π/√3, and let Ω be the interior of {e^{−z} : |arg z| ≤ ψ}. If h is a polynomial in w with a zero of order at least d at w = 0 and |h| ≤ 1 on Ω, then |h(e^{−s})| ≤ exp(−d(s/ρ_0)^a) for 0 < s ≤ ρ_0.
Proof. Let u = log|h| ≤ 0, r_0 = e^{−π/√3}. Since π·cot ψ ≤ π/√3, every w with |w| < r_0 is e^{−z} with |Im z| ≤ π, |arg z| < ψ; so {|w| < r_0} ⊂ Ω. There u−d·log(|w|/r_0) is subharmonic, bounded above at 0 and has boundary values ≤ 0, so u ≤ d·log(|w|/r_0), and u ≤ −d for |w| = e^{−ρ_0}. Put v(z) = u(e^{−z}) in Z = {|arg z| < ψ, 0 < Re z < ρ_0}. The function H(z) = Re z^a = |z|^a cos(a·arg z) is harmonic in Z and 0 on the two rays. On the side Re z = ρ_0, with θ = arg z, H = ρ_0^a·cos(aθ)/(cos θ)^a ≤ ρ_0^a, because log cos(aθ)−a·log cos θ has derivative a(tan θ−tan aθ) ≤ 0 for θ ≥ 0. So v+dH/ρ_0^a is subharmonic in Z with boundary values ≤ 0; hence v(s) ≤ −d(s/ρ_0)^a. ∎

**Lemma 3.** Let f_± = max(±f,0), A_± = f_±^{(p−1)/2}, R = |f|^{p/2−1}f, R_± = max(±R,0), P_s = e^{−sN}, s ≥ 0. Then
  Φ(s) := E f·[(P_sA_+)²−(P_sA_−)²] ≥ E R²−3s·E R·NR.
Proof. For g, A ≥ 0 functions of R_+ of the form g = R_+^{1+δ}, A = R_+^{1−δ}, 0 ≤ δ ≤ 1, and a, b ≥ 0: (a^{1+δ}−b^{1+δ})(a^{1−δ}−b^{1−δ}) ≤ (a−b)², because a^{1+δ}b^{1−δ}+a^{1−δ}b^{1+δ} ≥ 2ab. P_s has a symmetric positive kernel with total mass 1, so
  (1) E g(1−P_s)A ≤ E R_+(1−P_s)R_+ ≤ s·E R_+NR_+.
Use this with δ = 1/p: A = A_+, g = f_+A_+. By Cauchy–Schwarz, with X = E f_+A_+² = E R_+²: E f_+(P_sA_+)² ≥ (E f_+A_+P_sA_+)²/X ≥ (X−s·E R_+NR_+)²/X ≥ X−2s·E R_+NR_+. The same holds for f_−, A_−.
Mixed terms: (P_sA_+)² ≤ P_s(A_+²), and f_− = R_−^{2/p}, A_+² = R_+^{2−2/p}. Let E' be the integral with respect to the measure p_s(x,x') of the kernel on pairs with R(x) < 0 < R(x'), α = |R(x)|, β = |R(x')|. By symmetry of the kernel
  E f_−(P_sA_+)²+E f_+(P_sA_−)² ≤ E'[α^{2/p}β^{2−2/p}+α^{2−2/p}β^{2/p}] ≤ E'(α²+β²) ≤ E'(α+β)² ≤ E R(1−P_s)R ≤ s·E R·NR.
Finally E R_+NR_++E R_−NR_− ≤ E R·NR (compare the edges: α²+β² ≤ (α+β)² for opposite signs). Add up. ∎

## 2. Proof of Theorem 8
Let f ∈ T_d, E|f|^p = 1, so E R² = 1; k := E R·NR. Put
  H(z) = E f·[(e^{−zN}A_+)²−(e^{−zN}A_−)²].
*Zero at w = 0.* With w = e^{−z}, H is a polynomial in w. Its coefficient of w^m is a sum of terms E f·P_iA_±·P_{m−i}A_± (P_i = projection on level i); the product has degree ≤ m, so the coefficient vanishes for m < d.
*Bound.* Let r = 2p' ∈ (2,4], p' = p/(p−1). Then 1−2/r = 1/p, so Lemma 1 (for ℓ²-valued functions) applies for |arg z| ≤ ψ := π/2−arcsin(1/p), and ψ ≥ π/3. By Hölder
  |H(z)| ≤ ‖f‖_p·‖(|e^{−zN}A_+|²+|e^{−zN}A_−|²)^{1/2}‖_{2p'}² ≤ ‖f‖_p·‖(A_+²+A_−²)^{1/2}‖_{2p'}² = ‖f‖_p·(E|f|^{(p−1)p'})^{1/p'} = 1.
So Lemma 2 gives |H(s)| ≤ exp(−d(s/ρ_0)^a) for 0 < s ≤ ρ_0, a = π/(2ψ). By Lemma 3, H(s) ≥ 1−3sk.
If 6kρ_0 < 1, take s = ρ_0: 1/2 < H(ρ_0) ≤ e^{−d} ≤ e^{−1}, a contradiction. So s := 1/(6k) ≤ ρ_0, and 1/2 ≤ exp(−d(6kρ_0)^{−a}), i.e. (6ρ_0k)^a ≥ d/log 2 ≥ d. Since 6ρ_0 < 17 and 1/a = 1−(2/π)arcsin(1/p) ≥ 1−1/p (arcsin x ≤ πx/2):
  k = E R·NR ≥ d^{1/a}/17 ≥ d^{1−1/p}/17.
By the two-point inequality (u*−v*)(u−v) ≥ (4(p−1)/p²)(|u|^{p/2−1}u−|v|^{p/2−1}v)² (here u* = |u|^{p−2}u), summed over the edges, E|f|^{p−2}f·Nf ≥ (4(p−1)/p²)k ≥ (2/p)k. This is the first claim. T_d is invariant under e^{−tN}, and (d/dt)‖e^{−tN}f‖_p^p = −p·E|f_t|^{p−2}f_tNf_t, which gives the second. If p ≥ log d, then d^{−1/p} ≥ e^{−1} and 2/(17e) > 1/24. ∎

## 3. Not claimed
The full rate for fixed p; optimal numerical constants. The method cannot give more for fixed p: it uses only that the two factors lie in L^{2p'}, and e^{−zN} is not bounded on L^{2p'} outside the sector.
