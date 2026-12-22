Curated by Paata Ivanisvili

# N113: the eighth Busemann–Petty problem has a positive answer in ℝ⁵

**Target:** busemann-petty-8-small-n. **Constructor pass A, part 2.** 22 December 2026, started 11:38 PT. Continues `constructor_A.md` of this folder (n = 4; md5 f05faaf7c57d12653b9513a79c62e834), called [A]; Sections 2–5 of [A] are written for all n ≥ 3 and are used here.

**STATUS: PROVED for n = 5** (all origin-symmetric convex bodies in ℝ⁵, no smoothness, no closeness to the ball), with a finite computation in interval arithmetic (`code_A2/p8_n.py`, about 3 minutes), checked a second time by an independent program (`code_A2/verify_n5.py`). The route is that of [A]: a sharp form of Hölder's and the Blaschke–Santaló inequality for solutions, and the opposite inequality in isotropic position, which is a linear program for the distribution of the radial function. For n = 5 the version of [A] is not enough. New: (1) the support function is bounded from below by the section function (Lemma 6), which improves the Jensen gap by a factor of about 2 (Proposition 2, Lemma 7); (2) moment inequalities that use the central section (Lemma 8); (3) near the ball a splitting into small and large values of ρ, with the Faber–Krahn inequality and a kernel bound (Section 6). All lemmas are stated for general n. **Not claimed:** anything for n ≥ 6 (Section 8 says how far the method reaches), anything on Problem 5.

## 1. Claims

*Notation* as in [A]: K ⊂ ℝⁿ is an origin-symmetric convex body, A_K(u) = |K∩u^⊥|, S_K the surface area measure, S(K) its total mass, σ the uniform probability measure on S^{n−1}, E the mean over S^{n−1}; ρ, h the radial and the support function of K; f_k the part of degree k of f in spherical harmonics; R f(u) the mean of f over S^{n−1}∩u^⊥. K is normalised by a dilation:

(1.1)  Eρ^{n−1} = 1; a = A_K/κ_{n−1} = R(ρ^{n−1}), t = a−1, V = S(K)/(nκ_n) = 1+D, N = Eρⁿ = |K|/κ_n, v = N^{(n−1)/n}.

So E a = 1, E t = 0. For a, x > 0 put

(1.2)  Γ(a,x) = max_{y≥x} [a^{n+1}(1−y) + (1−y^{−n})/n].

> **Theorem A₅.** Let K ⊂ ℝ⁵ be an origin-symmetric convex body whose surface area measure is absolutely continuous and has the density C·A_K(u)⁶ for almost every u ∈ S⁴, C > 0 a constant. Then K is an ellipsoid.
>
> **Proposition 2 (all n ≥ 3).** Let dS_K = C·A_K^{n+1}du and (1.1). Then V/v − 1 ≤ E Γ(a, h/N^{1/n}).
>
> **Theorem B₅.** Let K ⊂ ℝ⁵ be an isotropic origin-symmetric convex body with (1.1). Then V/v − 1 ≥ E Γ(a, h/N^{1/5}), with equality only for the ball.

Theorem A₅ follows from Proposition 2 and Theorem B₅: the hypothesis is invariant under linear maps ([A], Section 2), so we may assume that K is isotropic; then there is equality in Theorem B₅ and K is a ball.

## 2. Proposition 2

The function y ↦ a^{n+1}(1−y)+(1−y^{−n})/n is concave with the maximum at y = 1/a. So

(2.1)  Γ(a,x) = G(a) := a^{n+1} − ((n+1)/n)aⁿ + 1/n = (a−1)²·(1/n)Σ_{j=1}^n j a^{j−1} if ax ≤ 1, and Γ(a,x) = a^{n+1}(1−x)+(1−x^{−n})/n ≤ G(a) if ax ≥ 1;

Γ(a,·) is nonincreasing.

*Proof of Proposition 2.* dS_K = nκ_nV·(a^{n+1}/A)dσ with A = E a^{n+1}. So N = |K|/κ_n = (1/(nκ_n))∫h dS_K = V·E[h a^{n+1}]/A. With x = h/N^{1/n} this is E[x a^{n+1}] = (v/V)A. By the Blaschke–Santaló inequality E h^{−n} = |K°|/κ_n ≤ 1/N, i.e. E x^{−n} ≤ 1. By (1.2), a^{n+1}(1−x) ≤ Γ(a,x) − (1−x^{−n})/n pointwise; so
 A(1−v/V) = E a^{n+1}(1−x) ≤ E Γ(a,x) − (1−E x^{−n})/n ≤ e := E Γ(a,x).
So v/V ≥ (A−e)/A and V/v − 1 ≤ e/(A−e), if A−e > 0. By (2.1) e ≤ E G(a) and A−e ≥ A−E G(a) = ((n+1)/n)E aⁿ − 1/n ≥ 1, as E aⁿ ≥ (E a)ⁿ = 1. And e ≥ 0, since V ≥ v by the isoperimetric inequality. So V/v−1 ≤ e. ∎

*Remark.* Γ ≤ G and log(1+E G(a)) is close to J of [A]; so Proposition 2 contains Proposition 1 of [A] in substance. The gain is that a direction with a large section has a large support function (Lemma 6), and there Γ is much smaller than G.

## 3. Facts from [A], for isotropic K with (1.1)

Let λ = Eρ^{n+2}/Eρⁿ, s = √λ/N, r = (3λ/(n+2))^{1/2}, R = ((n+1)λ/2)^{1/2}, y(x) = x^{n−1}−1, Q(x) = x^{n+2}−1.

(F1) E y(ρ) = 0, and Q(ρ)_2 = 0. (F2) r ≤ h, r ≤ ρ ≤ R. (F3) 1 ≤ N ≤ √λ, so s ≥ 1; and 1 ≤ λ ≤ (n+2)/3. (F4) Eρ^{n+p} ≤ c_pλ^{p/2}N for p > 2, and ≥ for 0 < p < 2, with the constants c_p of [A, Lemma 2 (d)].
(F5) For u ∈ S^{n−1} let f_u(τ) = |K∩{⟨x,u⟩ = τ}|/|K|, a probability density on [−h(u),h(u)], even, f_u^{1/(n−1)} concave, with second moment q² = λ/(n+2). f_u(0) = κ_{n−1}a(u)/(κ_nN), so
  f_u(0)·q = a(u)·s·φ_B, φ_B = κ_{n−1}/(κ_n(n+2)^{1/2}) (the value for the ball).
 By [A, Lemma 1 (b)], f_u(0)q ≤ n/(2(n+1)(n+2))^{1/2}, i.e. a ≤ M_n/s. As f_u ≤ f_u(0), the second moment is at least that of the uniform density with the same maximum, so f_u(0)q ≥ 1/√12, i.e. a ≥ Y_n/s, Y_n = 1/(√12·φ_B). (M_5 = 1.53960…, Y_5 = 0.81468….)
(F6) Let 0 < r₀ ≤ r, ω'(x)² = r₀x^{n−3}/(r₀+x), ω(1) = 0. Then D ≥ E|∇ω(ρ)|² ([A, Lemma 3]).
(F7) R acts on harmonics of even degree k by a multiplier of modulus ν_k, ν_2 = 1/(n−1), ν_k ≤ ν_4 = 3/((n−1)(n+1)) for k ≥ 4. So for all c', k'
  E t² ≤ E U(ρ), U = U_{c',k'} = ν_4²y² + (ν_2²−ν_4²)(y−c'Q−k')² ([A, Lemma 5]).

## 4. Three new lemmas

**Lemma 6.** For τ ∈ [0,1] let I_j(τ) = ∫_0^1x^j(1−τx)^{n−1}dx, φ(τ) = (I_2/I_0)^{1/2}/(2I_0), χ(τ) = (I_0/I_2)^{1/2}. *If a(u)sφ_B ≥ φ(τ), then h(u) ≥ χ(τ)q.* Always h(u) ≥ √3·q.

*Proof.* Let g(x) = g₀(1−τ|x|/H)^{n−1} on [−H,H], H = χ(τ)q, g₀ = φ(τ)/q. Then ∫g = 2g₀HI_0 = 1 and ∫x²g = H²I_2/I_0 = q². Let f = f_u; so f(0) ≥ g(0). Suppose h = h(u) < H. The function d = f^{1/(n−1)}−g^{1/(n−1)} is concave on [0,h] and d(0) ≥ 0, so {d ≥ 0} is an interval [0,x₁]; on (x₁,h] and on (h,H), where f = 0, we have f < g. So f−g changes its sign at most once on [0,∞), from + to −, and ∫_0^∞(f−g) = 0. Hence ∫x²(f−g) = ∫(x²−x₁²)(f−g) < 0, a contradiction. The last statement is (F2). ∎

Numbers χ(τ_i), φ(τ_i) on a grid give a nondecreasing step function χ_*: h(u) ≥ q·χ_*(a(u)s). Put Ĥ(a) = (q/N^{1/n})χ_*(as) ≤ h/N^{1/n}.

**Lemma 7.** Let C' > 0 and let γ ≥ 0 be a nondecreasing function on (0,∞) with

(4.1)  Γ(a, max(Ĥ(a),x)) ≤ C'(a−1)² − γ(x) for all a ∈ [Y_n/s, M_n/s], x > 0.

*Then* E Γ(a,h/N^{1/n}) ≤ C'·E t² − E γ(ρ/N^{1/n}).

*Proof.* h/N^{1/n} ≥ max(Ĥ(a), ρ/N^{1/n}), and Γ(a,·) is nonincreasing. ∎

For n = 5, λ = N = 1, C' = 5.58 is possible (sup G(a)/(a−1)² would be 10.8), and γ(1+ξ) = 1.3ξ²/(1+4.3ξ); for λ ≥ 1.7, C' is between 2.55 and 3.35.

**Lemma 8 (moments and central sections).** For β ∈ [0,1] let k_β(x) = 1 on [0,β] and (1−x)/(1−β) on [β,1], I_p^β = ∫_0^1x^pk_β^{n−1}dx, Φ(β) = (I_2^β/I_0^β)^{1/2}/(2I_0^β), and C_p(β) = (I_p^β/I_0^β)(I_0^β/I_2^β)^{p/2}/b_p, where b_p = e_p·(n/(n+p))·(n+2)^{p/2} is the value of E|⟨X,u⟩|^p/(E⟨X,u⟩²)^{p/2} for the ball (e_p = E|⟨w,u⟩|^p). Let l ≥ 0.
*If p > 2 and C_p(β) ≤ A+lΦ(β)/φ_B for all β, then Eρ^{n+p} ≤ (A+ls)λ^{p/2}N. If 0 < p < 2 and C_p(β) ≥ A−lΦ(β)/φ_B for all β, then Eρ^{n+p} ≥ (A−ls)λ^{p/2}N.*

*Proof.* Let p > 2, u ∈ S^{n−1}, f = f_u. Φ is continuous, Φ(1) = 1/√12 and Φ(0) = n/(2(n+1)(n+2))^{1/2}; by (F5) there is β with Φ(β) = f(0)q. Let g(x) = f(0)k_β(|x|/H')^{n−1}, H' = q(I_0^β/I_2^β)^{1/2}. As in Lemma 6, ∫g = 1, ∫x²g = q²; and g(0) = f(0). Let f ≠ g, d = f^{1/(n−1)}−g^{1/(n−1)}. On [0,βH'] f ≤ f(0) = g. On [βH',H'] g^{1/(n−1)} is linear. If h ≥ H', then d is concave on [βH',H'], ≤ 0 at the left and ≥ 0 at the right end point, and f ≥ 0 = g beyond H'; so f−g changes its sign once, from − to +, which contradicts ∫(f−g) = ∫x²(f−g) = 0. So h < H', and {d ≥ 0}∩[βH',h] is an interval [x₁,x₂]; f−g is ≤ 0 on [0,x₁), ≥ 0 on [x₁,x₂], ≤ 0 beyond x₂ (if there is no such interval, f ≤ g and f = g). As in [A, Lemma 1 (c)] (comparison of x^p with a function α+βx² that agrees with it at x₁, x₂), ∫|x|^pf ≤ ∫|x|^pg = q^pb_pC_p(β) ≤ q^pb_p(A+l·a(u)s). The left side is |K|^{−1}∫_K|⟨x,u⟩|^pdx, with the mean e_p(n/(n+p))Eρ^{n+p}/N over u. Take the mean over u and use E a = 1, q² = λ/(n+2). For 0 < p < 2 all inequalities for the p-th moments are reversed. ∎

For the ball (s = 1) the constants are much better than c_p: for n = 5, C_4 at Φ = φ_B is 1.215 and c_4 = 3/2.

## 5. The cells

Suppose that an isotropic K ⊂ ℝⁿ with (1.1) violates Theorem B₅ (n = 5), i.e.

(5.1)  V/v − 1 ≤ E Γ(a, h/N^{1/n}), K not a ball.

Let λ ∈ [λ_a,λ_b], N ∈ [N_a,N_b]. The distribution P of ρ(w) lives on [r₀,R₀], r₀ = r(λ_a), R₀ = R(λ_b), and satisfies E y = 0 and E H ≤ 0 for the functions

(5.2)  x^{n+2}−λ_bxⁿ, λ_axⁿ−x^{n+2}, xⁿ−N_b, N_a−xⁿ, x^{n+p}−c_pλ_b^{p/2}xⁿ and c_1λ_a^{1/2}xⁿ−x^{n+1} (p = 3, 4, 6, 8, 12, 20, 40),

and the same with c_p replaced by A_p+l_ps_max (by A_1−l_1s_max for p = 1), p = 1, 3, 4, 6, 8, 12, s_max = √λ_b/N_a (Lemma 8). **Certificates:** if f ≤ m₀+m₁y+Σ_jη_jH_j on [r₀,R₀] with η_j ≥ 0, then E f(ρ) ≤ m₀. If 0 < −m₀+m₁y+Σ_jη_jH_j on [r₀,R₀] with some m₀ > 0, the cell is empty.

The steps for one cell; every bound is proved by a certificate.
(i) N ≤ N₁ (f = xⁿ), and 0 ≤ b' ≤ −Eω(ρ) ≤ b (f = ±ω). As (Eω)² ≤ (b+b')(−Eω)−bb', [A, Lemma 4] gives, for all c, k,

(5.3)  D ≥ E W_{c,k}(ρ), W_{c,k} = 4(n+2)[ω²+(b+b')ω+bb'] − (2n+8)(ω−cQ−k)².

(ii) C' and γ with (4.1) for all s, λ, N of the cell. (iii) T ≥ C'E U_{c',k'}(ρ). By (5.1), Lemma 7 and (F7) V/v ≤ 1+C'E U−Eγ, so

(5.4)  log(1+D) ≤ L := ((n−1)/n)log N₁+log(1+T), D ≤ D_T := e^L−1.

(iv) D₁ ≥ 0 with E W_{c,k} ≥ D₁. **If D₁ > D_T, the cell is finished.** (v) Otherwise choose ϑ > 0 and α with log(1+x) ≥ α+ϑx at x = D₁ and at x = D_T, hence on [D₁,D_T]. Let N₀, w₀ > 0. As log is concave, log N ≤ log N₀−1+N/N₀ and log(1+w) ≤ log(1+w₀)+(w−w₀)/(1+w₀), w = C'E U−Eγ. So (5.1) implies E F(ρ) ≤ 0 for

(5.5)  F = α+ϑW_{c,k} − ((n−1)/n)(log N₀−1+xⁿ/N₀) − log(1+w₀) + (w₀−C'U_{c',k'}+γ(x/N_b^{1/n}))/(1+w₀).

*A certificate for E F ≥ m₀ > 0 finishes the cell.* The parameters c, k, c', k' may be different in (iii), (iv), (v). If necessary the cell can be split into parts T_0 ≤ C'E U ≤ T_1, with C'U−T_1 and T_0−C'U as further functions H and T = T_1 in (5.4).

**Result for n = 5.** The set 1.01 ≤ λ ≤ 7/3 (all λ > 1.01 by (F3)), 1 ≤ N ≤ √λ, is covered by 200 cells for (λ,N). Every cell is empty, or finished in step (iv) or (v). There is no body with λ ≥ 2.1126, 36 further cells are empty, 96 cells end in step (iv) and 68 in step (v); the splitting at the end of (v) is not needed.

## 6. The cell 1 ≤ λ ≤ λ₁ (λ₁ = 1.01 for n = 5)

Here F must be compared with (x−1)², and large values of ρ, which are possible only on a tiny set, are treated separately. Let x₀ > 1, y₀ = y(x₀), Q₀ = Q(x₀), ω₀ = ω(x₀); for the functions y, Q, ω of ρ write ŷ = min(y,y₀), y_f = (y−y₀)₊, etc. By certificates (with λ_a = 1, λ_b = λ₁) we get bounds B_Q ≥ E Q_f, B_y ≥ E y_f, B_σ ≥ σ{ρ > x₀}, b ≥ −Eω. Let d₂ = (n−1)(n+2)/2, m = n−1, and ε, ε' > 0, c, c' real.

(a) *Degree 2.* For f ≥ 0, ‖f_2‖² = E_wE_{w'}f(w)f(w')Z_2(⟨w,w'⟩) ≤ d₂(E f)², since the zonal kernel satisfies |Z_2| ≤ d₂. As Q_2 = 0, Q̂_2 = −(Q_f)_2. So for g = ω̂ or ŷ, g_2 = (g−cQ̂)_2−c(Q_f)_2 and
  ‖g_2‖² ≤ (1+ε)E(g−cQ̂)²+(1+1/ε)c²d₂B_Q·E Q_f.
(b) *Energy.* E|∇ω|² = E|∇ω̂|²+E|∇ω_f|². The first term is ≥ 4(n+2)(Eω̂²−(Eω̂)²)−(2n+8)‖ω̂_2‖². For the second term let Λ be the first Dirichlet eigenvalue of the geodesic ball of measure B_σ in S^{n−1}; by the Faber–Krahn inequality on the sphere E|∇ω_f|² ≥ Λ·Eω_f². If the ball has the radius β < π, then Λ ≥ (j/β)²−(n−1)(n−2)/6, where j is the first positive zero of the Bessel function J_{(n−3)/2}. [With u(θ) = (sin θ)^{−(n−2)/2}v(θ) the radial equation becomes −v''+(p²−p)(sin θ)^{−2}v−p²v = Λv, p = (n−2)/2 ≥ 1, and (sin θ)^{−2} ≥ θ^{−2}+1/3; the operator −v''+(p²−p)θ^{−2}v on (0,β) has the first eigenvalue (j_{p−1/2,1}/β)², and (p²−p)/3−p² = −(n−1)(n−2)/6.]
(c) *The mean of ω̂.* As a function of y, ω is concave with the slope ω'(1)/m at y = 0. So W₁ := (ω'(1)/m)y−ω̂ ≥ 0, E W₁ = −Eω̂ = −Eω+Eω_f ≤ b₁ := b+(ω'(1)/m)B_y, and (Eω̂)² ≤ b₁·E W₁.
(d) *Sections.* t = R y has mean 0, so ‖t‖ ≤ ‖(Rŷ)_{k≥2}‖+‖(R y_f)_{k≥2}‖ and
  E t² ≤ (1+ε')[ν_4²Eŷ²+(ν_2²−ν_4²)‖ŷ_2‖²]+(1+1/ε')E(R y_f)².
 R² has the kernel c_n(1−⟨w,w'⟩²)^{−1/2}, c_n = 1/E(1−⟨w,·⟩²)^{−1/2} (the density of w' ∈ S∩ζ^⊥ for random ζ ∈ S∩w^⊥). So E(R y_f)² = E[y_f·R²y_f] ≤ κ_f·E y_f with, for every β₀ ∈ (0,π/2),
  R²y_f ≤ κ_f := c_n[B_y/sin β₀+2(y(R₀)−y₀)·(∫_0^{β₀}((sin θ)^{−1}−(sin β₀)^{−1})(sin θ)^{n−2}dθ)/∫_0^π(sin θ)^{n−2}dθ].
(e) *Logarithms.* log v ≤ ((n−1)/n)(N−1) = E vol(ρ), vol(x) = [(n−1)(xⁿ−1)−n(x^{n−1}−1)]/n. With T ≥ C'E U and L = ((n−1)/n)log N₁+T, log(1+D) ≥ ϑD, ϑ = L/(e^L−1).

So (5.1) implies E F(ρ) ≤ 0 for the function F that is, with W₁, Q̂, … at x,

(6.1)  F = ϑ{4(n+2)(ω̂²−b₁W₁)−(2n+8)[(1+ε)(ω̂−cQ̂)²+(1+1/ε)c²d₂B_QQ_f]+Λω_f²}
   −C'{(1+ε')(ν_4²ŷ²+(ν_2²−ν_4²)[(1+ε)(ŷ−c'Q̂)²+(1+1/ε)c'²d₂B_QQ_f])+(1+1/ε')κ_fy_f}+γ(x/N_b^{1/n})−vol.

**Result for n = 5.** λ₁ = 1.01, x₀ = 3/2, ε = 0.2, ε' = 0.17, c = 0.026, c' = 0.26, C' = 5.5787, γ(1+ξ) = 1.3004ξ²/(1+4.3ξ) (ξ > 0); B_Q = 0.0111, B_y = 0.00148, B_σ = 0.00148, Λ ≥ 155, κ_f = 0.0096. Then
  F(x) ≥ ¼(x−1)² for all x ∈ [r(1),R(1.01)] = [0.6546…,1.7407…].
[At x = 1, F and F' vanish; F−¼(x−1)² has a positive second derivative on [0.97,1.03], and on the rest F > ¼(x−1)² is checked directly.] So 0 ≥ E F ≥ ¼E(ρ−1)², ρ = 1 and K is a ball, against (5.1). With Section 5 this proves Theorem B₅: (5.1) is impossible; and for K not a ball the inequality of Theorem B₅ is strict. For the ball both sides are 0. ∎

## 7. The computation

`code_A2/p8_n.py 5` (output `p8_n5.txt`). Floating-point linear programming proposes the parameters and the multipliers m₁, η_j; m₀ is enlarged a little. Then every inequality in one variable is *proved* on the whole interval in ball arithmetic (python-flint, 70 bits; first-order Taylor forms and bisection, `positive`). All constants (c_p, c_n, κ_n, zeros of Bessel functions from below, …) are balls or rounded in the safe direction.
Tables: (1) χ_* of Lemma 6 from 1500 values of τ, rounded outward. (2) (4.1) is checked on a grid of about 8000 intervals for a, for γ given by a formula near x = 1 (for ξ ≤ 0.02 by hand: for a(1+ξ) ≥ 1 Bernoulli's inequality gives C'(a−1)²−Γ(a,1+ξ) ≥ ξ²[((n+1)/2)(1−(n+1)/(2C'))−((n+1)(n+2)/6)ξ], and for a(1+ξ) ≤ 1 Γ = G(a) ≤ ((n+1)/2)(a−1)², |a−1| ≥ ξ/(1+ξ)) or by a step function with step 0.02 (for λ ≥ 1.35). This part is in double precision with safety margins 10⁻⁹ (relative) and 10⁻¹² (absolute); the numbers are smaller than 10³. (3) A_p, l_p of Lemma 8 are checked in ball arithmetic on 1600 intervals for β.
Final run (`p8_n5.txt`): region I and 200 cells, 280854 intervals, 135 tables for C', γ, 140 s; the smallest certified lower bound of E F is 9·10⁻⁶ (at λ = 1.01).

*Second verification.* All parameters and multipliers are stored in `p8_n5_certificates.json`. `verify_n5.py` (output `verify_n5.txt`) checks them again. It shares no code with `p8_n.py`: numpy interval arithmetic with outward rounding, mean value forms, bisection; it recomputes all constants, all functions H and F, the tables (4.1) and the constants of Lemma 8 on other grids, region I with its own Λ and κ_f, and it checks that the cells cover all λ ∈ [1,7/3] and all N. Result: 235 of 235 entries verified. It rejects certificates in which C', a multiplier, T, b, λ_a, D₁, A_p+l_ps_max, γ, B_Q or λ₁ is changed by 1–20 per cent in the wrong direction.

*Sanity checks.* (1) The final inequality is not empty: for the cube in ℝ⁵, log(V/v) = 0.361, while log(1+E G(a)) = 0.009 (Monte Carlo, 600 directions). (2) The program finds the ball: for λ → 1 the lower bounds tend to 0. (3) Near the ball ρ = 1+εg_4: V/v−1 = 12ε²‖g_4‖²+…, E Γ ≤ C'E t² = 5.6·ε²·(1/8)²·16‖g_4‖² = 1.4ε²‖g_4‖². (4) For degree 2 (ellipsoids) the two sides of Theorem B₅ would agree to second order in a position without (F1); this is why the position is used.

## 8. How far the method reaches; note for the other groups

(n = 6) The same method does not close: in floating point the lower bound of E F is between −0.01 and −0.2 in the cells with 1.05 ≤ λ ≤ 2. The loss has three sources: the degree-2 terms (they cost half of the energy; a tiny set with ρ ≈ 2 can balance the moment of inertia of a large set with ρ ≈ 1.35, because (Q)_2 = 0 involves ρ⁸); the far points themselves; and the linearised bound U ~ ν_4²y².
What helps in floating-point tests: (α) the *broad effect*: if ρ > x₁ on a set of measure μ, then h ≥ x₁cos θ on its θ-neighbourhood, which has at least the measure of two caps of measure μ/2 enlarged by θ. So E γ(h/N^{1/n}) is much larger than E γ(ρ/N^{1/n}). As a linear lower bound in the distribution of ρ this halves the deficit (n = 6, λ = 1.2: from about −0.03 to −0.015; λ = 1.4: from about −0.06 to −0.035). (β) Cells in the tail moment E(Q−Q₀)₊ with the splitting of Section 6: small tails close with a good margin (x₀ = 1.4: +0.4 to +1.8 in units of E(ρ−1)²). (α) for large tails and (β) for small tails should be combined. (n ≥ 7) The isoperimetric part alone (V ≥ v, with nothing on the right side) does not follow from the energy form of Section 5 for n = 8, and for n = 7 only for λ ≤ 1.4 (floating point), because r₀ = (3λ/(n+2))^{1/2} is too small. So for n ≥ 7 one needs a better isoperimetric inequality for even bodies (for example through the isoperimetric theorem in real projective spaces) or better a priori bounds (chain of deficits).
*A second identity for solutions* (not used here): with x = h/N^{1/n}, f = a^{n+1}/E a^{n+1}, E[x f] = v/V and E x^{−n} ≤ 1 give (1/n)E[x^{−n}−1+n(x−1)]+(1−v/V) ≤ −E[(x−1)(f−1)]. The linear part of the right side is −(n+1)Σ_kλ_kE[x_ky_k]; the degree 4 has λ_4 > 0 and helps, so near the ball only degrees ≥ 6 are left, with the ratio 15/((n+3)(5n+25)) (0.0375 for n = 5) instead of about 1/5 in Proposition 2.

## 9. Literature and credit

*Used:* the Blaschke–Santaló and the isoperimetric inequality; the Brunn–Minkowski theorem; the Faber–Krahn inequality on the sphere (E. Sperner jun. 1973; S. Friedland, W. K. Hayman 1976); the Funk–Hecke formula; [A] and the proof for n = 3 in `targets/volume-product-intersection-body/`. That solutions satisfy an inequality between volume products goes back to E. Lutwak (1986); sheet N113, item (ii). Comparison of marginals by counting sign changes is classical (V. D. Milman, A. Pajor 1989; K. Ball).
*Before this file:* n = 3 (this repository), n = 4 ([A]), n ≥ n₀ with a non-explicit n₀ (`targets/volume-product-global/constructor_A2.md`), a neighbourhood of the ball (Alfonseca, Nazarov, Ryabogin, Yaskin 2021), bodies with the symmetry O(p)×O(q). *Verdict for Theorem A₅:* NEW AS FAR AS WE CAN TELL.
*Open:* Problem 8 for 6 ≤ n < n₀.

## 10. What an auditor should attack hardest

1. Proposition 2: the step from A(1−v/V) ≤ e to V/v−1 ≤ e (A−e ≥ 1). 2. Lemma 6 and Lemma 8: the sign patterns, and that f_u(0), the mass and q are equal for f and g. 3. (4.1): the table for C' and γ, especially near a = 1, and that Ĥ uses lower bounds of s and of q/N^{1/n} in the cell. 4. Section 5 (iv), (v): D ∈ [D₁,D_T], the chord and the two tangents. 5. Section 6 (a), (c), (d): Q̂_2 = −(Q_f)_2, the bound b₁ for −Eω̂, and the kernel bound κ_f. 6. That the cells cover all λ > 1.01 and all N.

## 11. Proposed sheet text (LaTeX), for N113

```latex
\item[(v)] \emph{Dimension five.} \emph{If $K\subset\R^5$ is an origin-symmetric convex body satisfying (2), then $K$ is an ellipsoid.} No smoothness is assumed; the proof uses a finite
computation in interval arithmetic.
\emph{Idea of the proof.} Normalize $K$ so that $\int\varrho_K^{4}d\sigma=1$, and let $a=|K\cap u^\perp|/\kappa_4$, $V=S(K)/(5\kappa_5)$, $N=|K|/\kappa_5$. For a solution, the
Blaschke--Santal\'o inequality and the pointwise minimum of $xa^{6}+x^{-5}/5$ over $x\ge h_K/N^{1/5}$ give an upper bound for the isoperimetric deficit $V/N^{4/5}-1$ by an
integral of a function of $a$ and $h_K$, which is essentially at most $C'\int(a-1)^2d\sigma$. In isotropic position the opposite inequality is true. Since the marginals of $K$ have concave fourth roots, a large
central section forces a large support function in the same direction, and all moments of $\varrho_K$ are controlled. The deficit is bounded from below by an energy
$\int|\nabla\omega(\varrho_K)|^2d\sigma$, and $a-1$ is the spherical Radon transform of $\varrho_K^{4}-1$, whose multipliers are at most $1/8$ in degrees $\ge4$; the degree $2$ is controlled because
$\varrho_K^{7}$ has no part of degree $2$. Only the distribution of $\varrho_K$ enters, and the remaining inequality is a linear program, which is solved by dual certificates in one variable.
```

## Errata after the audit (22 December 2026)

The text above is the audited version (md5 58cf19c72d809974d9a1db47a2c362f4); it was not changed. Hostile audit A2 (`audit_hostile_A2.md`) found no error in the proofs. Corrections of wording:

1. *Section 6 (b).* The lower bound of Λ needs p = (n−2)/2 ≥ 1, that is n ≥ 4.
2. *Sections 1, 2, 5.* E Γ may be negative for a body that is not a solution; then Theorem B₅ is the isoperimetric inequality for this body. In Section 5 (v) log(1+w) is defined, because 1+w ≥ V/v > 0.
3. *Section 7, (2).* (4.1) is checked by the two programs in double precision with margins. A proof in interval arithmetic, for all a and all x, is in `code_audit_A2/verify5.cpp`.
4. *Output `p8_n5.txt`.* "E F >= 1.00000" is a marker: every cell of this λ-interval is empty or is finished in step (iv).
5. *Certificate file.* A new run of `p8_n.py` gives multipliers that differ by up to 1.1·10⁻⁶; the stored file `p8_n5_certificates.json` is the certificate.
6. *Section 11* is replaced by the text of the sheet N113.
