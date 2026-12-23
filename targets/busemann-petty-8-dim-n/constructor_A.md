Curated by Paata Ivanisvili

# N113: the eighth Busemann–Petty problem in ℝ³, ℝ⁴ and ℝ⁵ by one short argument (the L₂ form of the criterion)

**Target:** busemann-petty-8-dim-n (N113, uniform argument in the dimension). **Constructor pass A.** 22 December 2026, started 10:26 PT, this text 13:55 PT.

**STATUS.** (1) **PROVED: Problem 8 has a positive answer for n = 3, 4, 5**, for all origin-symmetric convex bodies, without smoothness and without closeness to the ball. This is a second proof, by one argument for the three dimensions; the results themselves are due to `targets/volume-product-intersection-body` (n = 3, [V]) and `targets/busemann-petty-8-small-n` (n = 4, [A]; n = 5, [A2]). New is the *L₂ form of the criterion* (Proposition 1): the isoperimetric deficit is replaced by a quantity that is exactly a Dirichlet energy, so that nothing is lost at points where the boundary is steep. The computation becomes short: three polynomial inequalities for n = 3, 5+24 cells for n = 4 (a few seconds), 3+355 cells for n = 5 (less than one minute). No Faber–Krahn inequality, no splitting of ρ and no correction function are needed. (2) **NOT PROVED: any n ≥ 6, and no uniform argument in n.** `NOTE.md` says precisely where the method stops.

## 1. Claims

*Notation.* K ⊂ ℝⁿ is an origin-symmetric convex body, n ≥ 3; |·| volume, κ_m = |B^m|, S = S^{n−1}, σ the uniform probability measure on S, E the mean with respect to σ; ρ and h the radial and the support function of K, S_K the surface area measure on S, A_K(u) = |K∩u^⊥|; du = nκ_nσ. f_k is the projection of f to the spherical harmonics of degree k, R f(u) the mean of f over S∩u^⊥. K is *isotropic* if ∫_K⟨x,u⟩²dx does not depend on u ∈ S; every K has an isotropic linear image. K is *normalised* if

(1.1) Eρ^{n−1} = 1; then a := A_K/κ_{n−1} = R(ρ^{n−1}), E a = 1, N := Eρⁿ = |K|/κ_n, θ := (n−2)/n, and
 V₂ := Eρ^{n−2} + (4/(n−2)²)·E|∇ρ^{(n−2)/2}|².

For a, x > 0 let

(1.2) Γ(a,x) = sup_{y≥x} [ a^{n+1}(1/y − y) + (2/n)(1 − y^{−n}) ].

> **Proposition 1 (all n ≥ 3).** Let K be normalised and dS_K = C·A_K^{n+1}du with a constant C > 0. Then V₂/N^θ − 1 ≤ E Γ(a, h/N^{1/n}).
>
> **Theorem B_n (n = 3, 4, 5).** Let K ⊂ ℝⁿ be isotropic and normalised. If K is not a ball, then V₂/N^θ − 1 > E Γ(a, h/N^{1/n}).
>
> **Theorem A_n (n = 3, 4, 5).** Let K ⊂ ℝⁿ be an origin-symmetric convex body whose surface area measure is absolutely continuous with the density C·A_K(u)^{n+1} for almost every u, C > 0 a constant. Then K is an ellipsoid.

*Theorem A_n follows:* the hypothesis is invariant under linear maps ([A], Section 2: TK satisfies it with the constant C|det T|^{1−n}) and under dilations, so K may be taken isotropic and normalised. By Proposition 1 and Theorem B_n it is a ball.

*Remark (other exponents).* The proof of Proposition 1 gives for 1 ≤ p < n: E[ρ^{n−p}sec^pα]/N^{(n−p)/n} − 1 ≤ E Γ_p, Γ_p(a,x) = sup_{y≥x}[a^{n+1}(y^{1−p}−y)+(p/n)(1−y^{−n})], α the angle between the radius and the normal; p = 1 is Proposition 2 of [A2]. Here p = 2. At the ball, for ρ = 1+φ_k: left side (p/2)(k(k+n−2)−n+p)‖φ_k‖², right side ½p(n+1)²/(n+2−p)·‖a−1‖². For p = 2 and k = 4 the quotient of the two sides is n(3n+10)/9 (Section 8, item 3).

## 2. Proof of Proposition 1

Let A = E a^{n+1} and dS_K = nκ_nV·(a^{n+1}/A)dσ, V = S_K(S)/(nκ_n). Put x = h/N^{1/n}.

*(i)* |K| = (1/n)∫h dS_K gives N = V·E[h a^{n+1}]/A.
*(ii)* The part of ∂K over the direction w ∈ S has the area element ρ^{n−1}sec α dw, and h = ρ cos α at the corresponding normal; ρ is Lipschitz and |∇ρ| = ρ tan α for almost all w. So
(1/(nκ_n))∫h^{−1}dS_K = E[ρ^{n−1}sec α/(ρ cos α)] = E[ρ^{n−2}(1+|∇ρ|²/ρ²)] = V₂, because ρ^{n−4}|∇ρ|² = (4/(n−2)²)|∇ρ^{(n−2)/2}|².
Hence V₂ = V·E[a^{n+1}/h]/A, and with (i) V₂ = N^θ·E[a^{n+1}/x]/E[a^{n+1}x].
*(iii)* By the Blaschke–Santaló inequality E h^{−n} = |K°|/κ_n ≤ κ_n/|K| = 1/N, i.e. E x^{−n} ≤ 1. By (1.2), a^{n+1}(1/x−x) ≤ Γ(a,x)−(2/n)(1−x^{−n}) pointwise, so E[a^{n+1}(1/x−x)] ≤ E Γ(a,x).
*(iv)* By the inequality of the arithmetic and geometric means a^{n+1}x+x^{−n}/n ≥ ((n+1)/n)aⁿ; so E[a^{n+1}x] ≥ ((n+1)/n)E aⁿ−1/n ≥ 1, as E aⁿ ≥ (E a)ⁿ = 1.
*(v)* V₂·N ≥ V² by the Cauchy–Schwarz inequality for h dS_K and h^{−1}dS_K, and V ≥ N^{(n−1)/n} is the isoperimetric inequality. So V₂ ≥ N^θ, hence E[a^{n+1}(1/x−x)] ≥ 0, and by (iv)
V₂/N^θ−1 = E[a^{n+1}(1/x−x)]/E[a^{n+1}x] ≤ E[a^{n+1}(1/x−x)] ≤ E Γ(a,x). ∎

*The function Γ.* The derivative in y of the bracket in (1.2) has the sign of 2−a^{n+1}(y^{n−1}+y^{n+1}). So the bracket has one maximum, at y = y_*(a), y_*(1) = 1, and decreases after it. Consequently Γ(a,·) is nonincreasing; Γ(a,x) is the value at y = max(x,y_*(a)); and for fixed x Γ(a,x) is a convex function of b = a^{n+1} (a supremum of affine functions).

**Lemma 1.** Γ(a,x) ≤ (1/n)(a^{n+1}−1)² for a ≥ 1. If a₁ ≤ a ≤ 1, then Γ(a,x) ≤ ½G(y_*(a₁))·(1−a^{n+1})², G(y) = y^{n−2}(1+y²)³/(2(n−1+(n+1)y²)).
*Proof.* Γ(a,x) ≤ Γ(a,0) =: g(b). By the envelope theorem g′(b) = 1/y_*−y_*, and differentiating b(y^{n−1}+y^{n+1}) = 2 one gets g″(b) = G(y_*). G is increasing: (log G)′ = (n−2)/y+6y/(1+y²)−2(n+1)y/(n−1+(n+1)y²) and 3(n−1+(n+1)y²) ≥ (n+1)(1+y²) for n ≥ 3. G(1) = 2/n, g(1) = g′(1) = 0, and y_* decreases in b. So g″ ≤ 2/n for b ≥ 1 and g″ ≤ G(y_*(a₁)) for a₁^{n+1} ≤ b ≤ 1. Integrate twice. ∎

## 3. What isotropy gives

Let K be isotropic and normalised, λ = Eρ^{n+2}/Eρⁿ, s = √λ/N, q² = |K|^{−1}∫_K⟨x,u⟩²dx, y(x) = x^{n−1}−1, Q(x) = x^{n+2}−1. The following is contained in [A], Lemmas 1, 2 and [A2], Lemmas 6, 8; short proofs are repeated.

For u ∈ S let f_u(τ) = |K∩{⟨x,u⟩ = τ}|/|K|, an even probability density on [−h(u),h(u)] with second moment q²; f_u^{1/(n−1)} is concave there (Brunn–Minkowski).

*Comparison principle.* Let f, g be even probability densities with the same second moment, f^{1/(n−1)} and g^{1/(n−1)} concave on their supports [−H_f,H_f], [−H_g,H_g]. If f−g changes its sign exactly once on [0,∞), then ∫τ²(f−g) ≠ 0 (subtract τ₁²∫(f−g), τ₁ the point of change), a contradiction. So a non-zero f−g changes its sign at least twice.

(F1) *(Q(ρ))₂ = 0 and q² = λ/(n+2).* In polar coordinates q² = n/((n+2)N)·E[ρ^{n+2}(w)⟨w,u⟩²] for all u; take differences, and the mean over u.
(F2) *√3·q ≤ h ≤ ((n+1)(n+2)/2)^{1/2}q; so r ≤ ρ ≤ R with r = (3λ/(n+2))^{1/2}, R = ((n+1)λ/2)^{1/2}.* f_u is nonincreasing on [0,h], so q² ≤ h²/3. For the upper bound compare with the double cone g(τ) = (n/(2H))(1−|τ|/H)₊^{n−1} of the same second moment, H² = ((n+1)(n+2)/2)q²: if h > H, then f_u^{1/(n−1)}−g^{1/(n−1)} is concave on [0,H] and ≥ 0 at H, and f_u ≥ 0 = g beyond H, so there is at most one change of sign. Finally K contains the ball of radius min h, and ρ ≤ h.
(F3) *1 ≤ N ≤ √λ, so s ≥ 1, and λ ≤ (n+2)/3.* With the probability measure μ = ρ^{n−1}σ: N = E_μρ ≥ (Eρ^{n−1})^{n/(n−1)} = 1 and (E_μρ)³ ≤ E_μρ³ = λN. As Eρ^{n−1} = 1, r ≤ 1.
(F4) *Eρ^{n+p} ≤ c_pλ^{p/2}N for p > 2, Eρ^{n+1} ≥ c₁λ^{1/2}N*, c_p = ((n+p)/(n e_p))·(p!n!/(n+p)!)·((n+1)/2)^{p/2}, e_p = E|⟨w,u⟩|^p. [A, Lemma 2 (d)]: compared with the cone g the density f_u is smaller, larger, smaller on three consecutive intervals; subtract from τ^p the function α+βτ² that agrees with it at the two points of change; average over u.
(F5) *f_u(0)q = a(u)·s·φ_B with φ_B = κ_{n−1}/(κ_n(n+2)^{1/2}); and Y_n ≤ a·s ≤ M_n, M_n = n/((2(n+1)(n+2))^{1/2}φ_B), Y_n = 1/(12^{1/2}φ_B).* f_u(0) = κ_{n−1}a(u)/(κ_nN). The upper bound is the value for the cone (if f_u(0) were larger, there would be at most one change of sign), the lower one the value for the uniform density with the same maximum.

**Lemma 2 ([A2, Lemma 6]).** For τ ∈ [0,1] let I_j = ∫₀¹x^j(1−τx)^{n−1}dx, φ(τ) = (I₂/I₀)^{1/2}/(2I₀), χ(τ) = (I₀/I₂)^{1/2}. *If a(u)sφ_B ≥ φ(τ), then h(u) ≥ χ(τ)q.*
*Proof.* g(x) = g₀(1−τ|x|/H)^{n−1} on [−H,H] with H = χ(τ)q, g₀ = φ(τ)/q is a probability density with the second moment q², and f_u(0) ≥ g(0). If h(u) < H, then f_u^{1/(n−1)}−g^{1/(n−1)} is concave on [0,h(u)] and ≥ 0 at 0, and f_u = 0 < g on (h(u),H); so there is at most one change of sign, and f_u ≠ g. Contradiction. ∎
So h(u) ≥ q·χ_*(a(u)s) with a nondecreasing step function χ_* ≥ √3 obtained from finitely many τ.

**Lemma 3 ([A2, Lemma 8]; used only for n = 5).** For β ∈ [0,1] let k_β = 1 on [0,β] and (1−x)/(1−β) on [β,1], J_p = ∫₀¹x^pk_β^{n−1}dx, Φ(β) = (J₂/J₀)^{1/2}/(2J₀), C_p(β) = (J_p/J₀)(J₀/J₂)^{p/2}/b_p, b_p = e_p·(n/(n+p))(n+2)^{p/2}. *If p > 2 and C_p ≤ A+lΦ/φ_B on [0,1], l ≥ 0, then Eρ^{n+p} ≤ (A+ls)λ^{p/2}N. If C₁ ≥ A−lΦ/φ_B on [0,1], then Eρ^{n+1} ≥ (A−ls)λ^{1/2}N.*
*Proof.* Φ is continuous with Φ(0) = M_nφ_B, Φ(1) = 12^{−1/2}; by (F5) there is β with Φ(β) = f_u(0)q. The density g with g^{1/(n−1)} proportional to k_β(|x|/H′), g(0) = f_u(0) and second moment q² satisfies f_u ≤ g on [0,βH′]; as in (F2) and (F4), f_u−g is ≤ 0, ≥ 0, ≤ 0 on three consecutive intervals, so ∫|x|^pf_u ≤ ∫|x|^pg = q^pb_pC_p(β) ≤ q^pb_p(A+l·a(u)s) for p > 2, and the reverse for p = 1. Average over u and use E a = 1. ∎

## 4. A lower bound for V₂ and an upper bound for E Γ

Let F = F(x) = x^{(n−2)/2}.

**Lemma 4.** *For all real c, k:* E|∇F(ρ)|² ≥ 4(n+2)·(E F² − (E F)²) − (2n+8)·E(F−cQ−k)², *all functions at ρ; and E F(ρ) ≤ 1.*
*Proof.* F(ρ) is even and Lipschitz; the eigenvalues of −Δ on even harmonics are 0, 2n, 4(n+2), …. So the left side is ≥ 4(n+2)Var F−(4(n+2)−2n)‖F₂‖², and F₂ = (F−cQ−k)₂ by (F1). F is a concave function of x^{n−1}, so E F ≤ F(1) = 1 by (1.1). ∎

**Lemma 5.** *Let Ĥ(a) ≤ h/N^{1/n} be a lower bound that depends on a only, and Γ(a,Ĥ(a)) ≤ C(a−1)² for all a ∈ [Y_n/s,M_n/s]. Then for all real c′, k′*
E Γ(a,h/N^{1/n}) ≤ C·E(a−1)² ≤ C·E U(ρ), U = ν₄²y²+(ν₂²−ν₄²)(y−c′Q−k′)², ν₂ = 1/(n−1), ν₄ = 3/((n−1)(n+1)).
*Proof.* Γ(a,·) is nonincreasing. a−1 = R y(ρ), E y(ρ) = 0, and by the Funk–Hecke formula R multiplies the harmonics of degree k by a number of modulus ν_k, with ν_k ≤ ν₄ for even k ≥ 4 ([A, Lemma 5]). So E(a−1)² ≤ ν₂²‖y₂‖²+ν₄²(E y²−‖y₂‖²), and y₂ = (y−c′Q−k′)₂. ∎

## 5. The final inequality

Suppose that K is isotropic, normalised, not a ball, and

(5.1) V₂/N^θ − 1 ≤ E Γ(a, h/N^{1/n}).

Let λ ∈ [λ_a,λ_b] and N ∈ [N_a,N_b]. Let P be the distribution of x = ρ(w). It lives on [r₀,R₀] = [r(λ_a),R(λ_b)], E y = 0, and E H_j ≤ 0 for the functions

(5.2) x^{n+2}−λ_bxⁿ, λ_axⁿ−x^{n+2}, xⁿ−N_b, N_a−xⁿ, x^{n+p}−c_pλ_b^{p/2}xⁿ (p = 3, 4, 6, 8, 12, 20, 40), c₁λ_a^{1/2}xⁿ−x^{n+1},
and for n = 5 also x^{n+p}−K_pλ_b^{p/2}xⁿ (p = 8, 12), K₁λ_a^{1/2}xⁿ−x^{n+1} with K_p = A+l·s_max, K₁ = A−l·s_max, s_max = √λ_b/N_a (Lemma 3).

*Certificates.* If f − m₀ − m₁y + Σ_jη_jH_j > 0 on [r₀,R₀] with η_j ≥ 0, then E f(ρ) ≥ m₀. If Σ_jη_jH_j − m₁y > 0 on [r₀,R₀], then no body belongs to the cell.

*The function.* Let B₁ ≤ E F(ρ) (a certificate for F). As B₁ ≤ E F ≤ 1, (E F)² ≤ (1+B₁)E F − B₁. As t^θ is concave, N^θ ≤ N₀^θ+θN₀^{θ−1}(N−N₀) for every N₀ > 0. Let C be the constant of Lemma 5 for Ĥ(a) = (q/N^{1/n})_min·χ_*(a·s_min), (q/N^{1/n})_min = (λ_a/(n+2))^{1/2}N_b^{−1/n}, s_min = max(1,√λ_a/N_b). By Lemmas 4 and 5, (5.1) implies E 𝓕(ρ) ≤ 0 for

(5.3) 𝓕(x) = x^{n−2} + (4/(n−2)²)·{4(n+2)[F²−(1+B₁)F+B₁] − (2n+8)(F−cQ−k)²} − N₀^θ − θN₀^{θ−1}(xⁿ−N₀) − N_b^θ·C·U(x).

(a) *Cells away from the ball.* A certificate for E 𝓕 ≥ m₀ > 0 is a contradiction.

(b) *Cells near the ball.* Take N₀ = 1, k = 1, k′ = 0 and add m₁y with m₁ = −8(n+2)(1−B₁)/((n−1)(n−2)). Then 𝓕+m₁y vanishes at x = 1 together with its first derivative. *If 𝓕(x)+m₁y(x) ≥ ε(x−1)² on [r₀,R₀] with ε > 0, then 0 ≥ E 𝓕 ≥ εE(ρ−1)², so ρ = 1 and K is a ball,* a contradiction.

All functions are polynomials in x (n even) or in x^{1/2} (n odd).

## 6. The computation

> **Proposition 2.** *n = 3.* (b) holds with ε = 2 for λ ∈ [1,1.2], [1.2,1.4], [1.4,5/3].
> *n = 4.* (b) holds with ε = 1 on five intervals that cover [1,1.4]. For λ ∈ [1.4,2] there are 24 cells: 18 are empty and in 6 of them (a) holds with m₀ ≥ 0.065.
> *n = 5.* (b) holds with ε = ½ on [1,1.01], [1.01,1.02], [1.02,1.03]. For λ ∈ [1.03,7/3] there are 355 cells: 222 are empty and in 133 of them (a) holds with m₀ ≥ 0.0012.

By (F3) all λ and N are covered. This proves Theorem B_n. ∎

*The numbers for n = 3.* Here F = √x, θ = 1/3, y = x²−1, Q = x⁵−1, and the claim is, for x ∈ [(3λ_a/5)^{1/2},(2λ_b)^{1/2}],
x−1−(x³−1)/3 + 80(√x−1)(√x−B₁) − 56(√x−1−cQ)² − λ_b^{1/6}C[(9/64)y²+(7/64)(y−c′Q)²] − 20(1−B₁)y ≥ 2(x−1)²

| λ | C | 1−B₁ | c | c′ |
|---|---|---|---|---|
| [1,1.2] | 6.995 | 0.01466 | 0.03631 | 0.19194 |
| [1.2,1.4] | 6.542 | 0.01901 | 0.02891 | 0.1626 |
| [1.4,5/3] | 6.241 | 0.01553 | 0.02169 | 0.13229 |

(The exact parameters are in `code_A/p8_short_n3.json`. The bounds for 1−B₁ = 1−E F are certificates with one multiplier: λ ≤ λ_b in (5.2) for the first two intervals and the moment p = 12 for the third. In floating point the best possible ε is about 7.5, 6.3, 5.0, so there is a lot of room.)

*How it is done* (`code_A/p8_short.py n`, outputs `p8_short_n3.txt`, `_n4.txt`, `_n5.txt`, all parameters in the .json files). A linear program in floating point proposes B₁, c, k, c′, k′, m₁, η_j. Then every inequality is proved in ball arithmetic (python-flint, 80 bits): the polynomials by bisection with mean value forms; in (b) the double zero is divided out first (the parameters are dyadic numbers, so the division is exact up to the balls). The constant C: the interval for a is divided into about 550 pieces; on a piece [a₁,a₂] Γ(·,x) is at most the maximum of its values at a₁, a₂ (convexity in a^{n+1}), x = Ĥ(a₁); the maximum over y is enclosed after y_* has been enclosed by a change of sign; for |a−1| ≤ 0.004 Lemma 1 is used. χ_* comes from 601 values of τ. The inequalities for C_p(β) in Lemma 3 are proved on 2400 intervals. Cells that do not close are divided. The total time is about one minute.

*Second verification.* `code_A/verify_short.py` (output `verify_short.txt`) reads the parameters and multipliers from the .json files and proves all inequalities again. It shares no code with `p8_short.py`: numpy interval arithmetic with outward rounding, constants recomputed with mpmath, own tables for C (about 4000 pieces) and for Lemma 3 (6000 intervals), and a check that the cells cover all λ ∈ [1,(n+2)/3] and N ∈ [1,√λ]. (The table for C is in double precision with the margins 10⁻¹¹ and 10⁻¹².) Result: all entries verified, n = 3: 3 cells, n = 4: 29, n = 5: 358. Changed certificates (C or B₁ by a few per cent, m₀, ε, a removed cell, a larger λ_b) are rejected.

## 7. What this gives

*Verbatim question* (Alfonseca–Nazarov–Ryabogin–Yaskin, Adv. Math. 390 (2021), 107920, p. 1): "Problem 8. If for an origin-symmetric convex body K ⊂ ℝⁿ, n ≥ 3, we have f_K(θ) = C(vol_{n−1}(K∩θ^⊥))^{n+1} ∀θ ∈ S^{n−1}, where the constant C is independent of θ, must K be an ellipsoid?" For n = 3, 4, 5: yes, in the measure sense of that paper. With `targets/volume-product-global/constructor_A2.md` (n ≥ n₀, n₀ not explicit) the range 6 ≤ n < n₀ is open. **This file adds no new dimension.** Its use: an independent and much shorter proof for n = 3, 4, 5, and a stronger criterion for n ≥ 6.

## 8. Checks (not used)

1. `code_A/check_short.py` (`check_short.txt`): cube, cross-polytope and random polytopes in ℝ³, ℝ⁴, ℝ⁵, isotropic and normalised, Monte Carlo. The left side of Theorem B_n is between 0.13 and 1.06, the right side (with the true h) between −0.03 and −0.42. So the inequality is far from sharp except near the ball; the loss in the proof is that h is replaced by a lower bound that depends on a only. (F2), (F3), (F5) and the spectral bound were tested at the same time.
2. *Ellipsoids.* In isotropic position they are balls. In other positions Proposition 1 holds for them; for degree 2 the two sides agree up to the factor 1−1/(n+1)².
3. *Second order.* ρ = 1+φ, φ of degree k ≥ 4: left side (k(k+n−2)−n+2)‖φ‖², right side at most ((n+1)²/n)·ν_k²(n−1)²‖φ‖². For k = 4 the quotient is n(3n+10)/9 = 6.3, 9.8, 13.9 for n = 3, 4, 5. With C in place of (n+1)²/n it is still 4.8, 6.3, 7.0.
4. The first version of the program had a wrong sign in the certificate for empty cells; this was found by hand and corrected before the final runs.

## 9. Literature and credit

*Used:* Blaschke–Santaló, isoperimetric and Brunn–Minkowski inequalities, the spectrum of the Laplacian on the sphere, the Funk–Hecke formula. The L₂ (more generally L_p) Minkowski inequality is due to E. Lutwak (J. Differential Geom. 38 (1993)); here only its elementary case with the ball is used, through (v) in Section 2. The scheme (deficit of the solution against the same deficit in isotropic position, linear programs for the law of ρ) is that of [V] (with the blind reconstruction), [A], [A2]; Lemmas 2 and 3 were found in [A2]; Lemma 2 also here, independently. *Verdict:* Proposition 1 NEW AS FAR AS WE CAN TELL; Theorem A_n for n = 3, 4, 5: known from the files quoted above, new proof.

## 10. What an auditor should attack

1. Section 2: (ii), the identity V₂ = (1/nκ_n)∫h^{−1}dS_K for a general convex body; the direction of (iii); that (v) is needed for the last step.
2. Lemma 1 and the use of convexity in a^{n+1} for the constant C; that Ĥ uses s_min and (q/N^{1/n})_min.
3. (5.3): the sign of every term; (E F)² ≤ (1+B₁)E F−B₁; N^θ against N_b^θ.
4. The sign in the certificate for empty cells (Section 8, item 4).
5. (b): the double zero at x = 1 and the division by (t−1)².

## 11. Proposed sheet text (N113), as an addition to the items for n = 3, 4, 5

```latex
\emph{A common short proof for $n=3,4,5$.} Let $\int\varrho_K^{n-1}d\sigma=1$, $a=|K\cap u^\perp|/\kappa_{n-1}$, $N=|K|/\kappa_n$. If $dS_K=C\,|K\cap u^\perp|^{n+1}du$, then testing with $h_K$ and with
$h_K^{-1}$ and using the Blaschke--Santal\'o inequality one gets
\[
\frac1{N^{(n-2)/n}}\Big(\int\varrho_K^{n-2}d\sigma+\frac4{(n-2)^2}\int\big|\nabla\varrho_K^{(n-2)/2}\big|^2d\sigma\Big)-1\le\int\Gamma\,d\sigma,\qquad
\Gamma=\sup_{y\ge h_KN^{-1/n}}\Big[a^{n+1}\Big(\frac1y-y\Big)+\frac2n(1-y^{-n})\Big].
\]
The left side is the deficit in the $L_2$ Minkowski inequality of $K$ and the ball, and it is exactly a Dirichlet energy. In isotropic position large central sections force a large width, so $\Gamma\le C(a-1)^2$ with a
moderate constant; $\int(a-1)^2$ is bounded through the multipliers of the spherical Radon transform, the energy through the spectral gap, and the degree $2$ through the isotropy ($\varrho_K^{n+2}$ has no part
of degree $2$). What remains is an inequality for the distribution of $\varrho_K$. For $n=3$ it is a polynomial inequality in one variable on three intervals of the parameter
$\int\varrho_K^{n+2}/\int\varrho_K^n$; for $n=4,5$ a short linear program with dual certificates.
```
