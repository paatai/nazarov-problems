Curated by Paata Ivanisvili

# N213: heat smoothing on the cube without logarithm for p ≥ log d (30 December 2026)

**Version 2, 30 December 2026** (integrator). Base: the audited text `LARGEP_constructor_A.md`, md5 ceab187f6d36f7f5b2c3b2cee5faac06. The points F1 to F6 of the hostile audit are carried out at the places marked [F1] … [F6]; additions of the integrator are marked [I]. No statement and no constant was changed.
Status: complete proof; hostile audit VALID, blind reconstruction PROVED (level 1), see `AUDIT.md`. Numerical checks: `code_LARGEP/bigp_check.py`.

## 0. Statement
{−1,1}ⁿ with the uniform probability, f = Σ f̂(S)w_S real, Nw_S = |S|w_S, T_d = {f : f̂(S) = 0 for |S| < d}, d ≥ 1, ‖·‖_p the norm of L^p.

**Theorem 8.** For all p ≥ 2, n ≥ d ≥ 1 and f ∈ T_d:
  **E|f|^{p−2}f·Nf ≥ (2/(17p))·d^{1−1/p}·E|f|^p**, hence ‖e^{−tN}f‖_p ≤ exp(−(2/(17p))d^{1−1/p}t)·‖f‖_p, t ≥ 0.
In particular, for p ≥ log d: E|f|^{p−2}f·Nf ≥ (d/(24p))·E|f|^p and ‖e^{−tN}f‖_p ≤ e^{−td/(24p)}‖f‖_p.
[F3] The same is true, with the same constants, for functions with values in a real or complex Hilbert space, with Re E⟨|f|^{p−2}f,Nf⟩ on the left; see the end of Section 2.

*Remarks.* (i) The order d/p cannot be improved: for g_j independent standard Gaussian, f = ∏_{j=1}^d|g_j|^{2/p}sgn(g_j) is orthogonal to all polynomials of degree < d, |f|^{p/2} = ∏|g_j|, and E|f|^{p−2}f·Nf/E|f|^p = d·(p−1)(2/p)² = 4(p−1)d/p² < 4d/p (Ornstein–Uhlenbeck N, (p−1)E|f|^{p−2}|∇f|²). On the cube take g_j = normalised sums of m variables, m → ∞. [F4] For d = 1 this example is Remark 3.4 of Heilman, Mossel and Oleszkiewicz. For fixed p and d → ∞ Theorem 5 of Cortooms gives the better upper bound 2/p+o(1) for the constant in front of d. (ii) The exponent is really 1−(2/π)arcsin(1/p); the classical argument (analytic semigroup on L^p itself) gives 1−(2/π)arcsin(1−2/p), which is smaller for p > 3. [F5] For fixed p and very large d the known bounds with powers of log d are better: for 2 < p ≤ 4 the rate c·d/log(ed), for all p ≥ 2 the rate (p−1)d/(256p²(1+⌊log₂d⌋)²) of Cortooms. The bound of the theorem is larger than the last one for every p ≥ 2 and all d ≤ 2³¹ (p = 3: up to about 2⁵⁰, p = 4: up to about 2⁷⁰; computed by the hostile auditor). The theorem does not remove the logarithm for fixed p. [I] The proof gives the theorem with the exponent 1−(2/π)arcsin(1/p) in place of 1−1/p and the same constant. (iii) p = ∞ is the argument for bounded f in `targets/heat-smoothing-9/constructor_SC_v2.md` [I]; the new point is that for finite p the two factors can be taken in L^{2p'}, 2p' → 2. (iv) [I] The theorem contains the bound E R·NR ≥ c·min(p,d)·E R² of that text, because d^{1−1/p} ≥ e^{−1/e}·min(p,d).

## 1. Three lemmas
For r ∈ (1,∞) let φ_r = arcsin|1−2/r|, and u* = |u|^{r−2}u for u ∈ ℂ.

**Lemma 1 (Liskevich–Perelmuter).** e^{−zN} is a contraction of the complex space L^r for |arg z| ≤ π/2−φ_r.
Proof. For a, b ∈ ℂ, h = a−b, v_t = b+th: a*−b* = ∫_0^1|v_t|^{r−2}[(r/2)h+((r−2)/2)(v_t/|v_t|)²h̄]dt. So h·conj(a*−b*) is an integral of positive multiples of numbers r/2+((r−2)/2)ζ, |ζ| = 1, whose argument is at most arcsin(|r−2|/r) = φ_r in modulus; it lies in the cone |arg| ≤ φ_r. Hence so does E(Ng)conj(g*) = ¼Σ_jE(g(x)−g(x^j))conj(g*(x)−g*(x^j)), where x^j = x with the j-th sign changed. For |ϑ| ≤ π/2−φ_r and g_ρ = e^{−ρe^{iϑ}N}g we get (d/dρ)‖g_ρ‖_r^r = −r·Re e^{iϑ}E(Ng_ρ)conj(g_ρ*) ≤ 0. ∎
The same holds for functions with values in ℓ²: apply Lemma 1 to ω_1g_1+ω_2g_2 with independent standard complex Gaussian ω_i, and E|ω_1a_1+ω_2a_2|^r = c_r(|a_1|²+|a_2|²)^{r/2}.

**Lemma 2.** Let π/3 ≤ ψ < π/2, a = π/(2ψ), ρ_0 = 1+π/√3, and let Ω be the interior of {e^{−z} : |arg z| ≤ ψ}. If h is a polynomial in w with a zero of order at least d at w = 0 and |h| ≤ 1 on Ω, then |h(e^{−s})| ≤ exp(−d(s/ρ_0)^a) for 0 < s ≤ ρ_0.
Proof. Let u = log|h| ≤ 0, r_0 = e^{−π/√3}. Since π·cot ψ ≤ π/√3, every w with |w| < r_0 is e^{−z} with |Im z| ≤ π, |arg z| < ψ; so {0 < |w| < r_0} ⊂ Ω. [F2] The point w = 0 is not of the form e^{−z}; but |h| ≤ 1 on Ω implies |h| ≤ 1 on the closure of Ω, in particular on the disc |w| ≤ r_0. There u−d·log(|w|/r_0) is subharmonic, bounded above at 0 and has boundary values ≤ 0, so u ≤ d·log(|w|/r_0), and u ≤ −d for |w| = e^{−ρ_0}. Put v(z) = u(e^{−z}) in Z = {|arg z| < ψ, 0 < Re z < ρ_0}. The function H(z) = Re z^a = |z|^a cos(a·arg z) is harmonic in Z and 0 on the two rays. On the side Re z = ρ_0, with θ = arg z, H = ρ_0^a·cos(aθ)/(cos θ)^a ≤ ρ_0^a, because log cos(aθ)−a·log cos θ has derivative a(tan θ−tan aθ) ≤ 0 for θ ≥ 0. So v+dH/ρ_0^a is subharmonic in Z with boundary values ≤ 0; hence v(s) ≤ −d(s/ρ_0)^a. ∎

**Lemma 3.** Let f_± = max(±f,0), A_± = f_±^{(p−1)/2}, R = |f|^{p/2−1}f, R_± = max(±R,0), P_s = e^{−sN}, s ≥ 0. Then
  Φ(s) := E f·[(P_sA_+)²−(P_sA_−)²] ≥ E R²−3s·E R·NR.
Proof. For g, A ≥ 0 functions of R_+ of the form g = R_+^{1+δ}, A = R_+^{1−δ}, 0 ≤ δ ≤ 1, and a, b ≥ 0: (a^{1+δ}−b^{1+δ})(a^{1−δ}−b^{1−δ}) ≤ (a−b)², because a^{1+δ}b^{1−δ}+a^{1−δ}b^{1+δ} ≥ 2ab. P_s has a symmetric positive kernel with total mass 1, so
  (1) E g(1−P_s)A ≤ E R_+(1−P_s)R_+ ≤ s·E R_+NR_+.
Use this with δ = 1/p: A = A_+, g = f_+A_+. By Cauchy–Schwarz, with X = E f_+A_+² = E R_+²: E f_+(P_sA_+)² ≥ (E f_+A_+P_sA_+)²/X ≥ (X−s·E R_+NR_+)²/X ≥ X−2s·E R_+NR_+. [F1] (If X < s·E R_+NR_+ or X = 0, the inequality between the first and the last term is trivial, because the first one is ≥ 0.) The same holds for f_−, A_−.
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
[F6] (With d/log 2 in place of d one gets 13.3 in place of 17. The blind reader has 8.4 in place of 17 and 12 in place of 24.)

**Values in a Hilbert space [F3]** (hostile auditor; derived again by the integrator). f has finitely many values; let v be a standard Gaussian vector in their real span and f_v = ⟨f,v⟩ (real scalar product), a real function in T_d. For vectors w ≠ 0, w' write w' = (⟨w',w⟩/|w|²)w+w'' with w'' ⊥ w; then ⟨w'',v⟩ has mean 0 and is independent of ⟨w,v⟩, so E_v|⟨w,v⟩|^{p−2}⟨w,v⟩⟨w',v⟩ = c_p|w|^{p−2}⟨w,w'⟩ with c_p = E|g|^p, g standard Gaussian. Integrate the inequality for f_v over v and divide by c_p. (This is the argument of Heilman, Mossel and Oleszkiewicz, Remark 3.1.)

## 3. Not claimed
The full rate for fixed p; optimal numerical constants. The method cannot give more for fixed p: it uses only that the two factors lie in L^{2p'}, and e^{−zN} is not bounded on L^{2p'} outside the sector.

## 4. Credits [F4]
Lemma 1: V. A. Liskevich, M. A. Perelmuter, *Analyticity of sub-Markovian semigroups*, Proc. Amer. Math. Soc. 123 (1995), 1097–1104, Corollary 3.2 (number as given by the hostile auditor). The scheme of Section 2 (pairing of e^{−sN}f with a dual function, lower bound 1−CsE at a time s of order 1/E, zero of order d at w = 0, maximum principle in a sector with vertex 1 that is almost a half plane) is that of the second proof in Section 6 of B. Cortooms, *Almost linear heat smoothing on the Hamming cube for exponents at least two*, Hexagon preprint 2612.03357 (2026). New here is the dual function itself, |f|^{p−1}sgn f = A_+²−A_−², without a cut to low degree, and that the two factors are controlled in L^{2p'} in the large sector.
[I] For times t ≥ t₀ > 0 a rate of the order d/p is contained in formula (105) of Mendel and Naor (Publ. Math. IHÉS 119 (2014), proof of Lemma 5.4): ‖e^{−tN}f‖_p ≤ exp(−(2/p)(1−e^{−2t})dt)‖f‖_p for all p ≥ 2. So the new range is small t (and the inequality for E|f|^{p−2}f·Nf). For all t ≥ 0 a rate without logarithm was known for special cases only: d = 1; functions with values in {−1,0,1} (Heilman, Mossel, Oleszkiewicz); narrow spectra; levels d ≥ θn for p = 6, 10, 14, …; levels d ≤ p (`targets/heat-smoothing-9`).
