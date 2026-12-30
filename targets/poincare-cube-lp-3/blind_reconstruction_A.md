Curated by Paata Ivanisvili

# Blind reconstruction, N207, statements A (Poincaré constants on the cube, 1 <= p <= 2)

| claim | verdict | level |
|---|---|---|
| 1 (upper bounds for c_p, T_p from the line) | PROVED | 1 |
| 2 (phi_0, p up to 2231/2000, computer) | PROVED, computer-assisted, margin 7.19e-6 | 1 |
| 2' (phi_1, p up to 44623/40000, computer) | PROVED, computer-assisted, margin 2.15e-7 | 1 |
| 3 (c_p <= T_p < 1 on [1, 1.115575]) | PROVED, from 1 and 2' | 1 |
| 4 (explicit upper bound for T_p) | PROVED | 1 |
| 4' (lower bound for odd functions, p <= 1.1) | PROVED, with a better constant | 1 |
| 4'' (shooting characterisation) | PROVED | 1 |
| 5, Gauss space (formula for T^G) | PROVED | 1 |
| 5, cube (formula for T) | REFUTED as stated (n = 1, g(x) = x); PROVED with an extra factor x_j in the j-th component | 1 |

Input: only targets/poincare-cube-lp-3/blind_statements_A.md (md5 f43f6db6839f7b2498880340f814511f), copied to /tmp. No other file on N207 was opened. Started: 30 December 2026, 12:49 Pacific.

## 0. Plan

- 1: f_n(x) = phi((x_1+…+x_n)/sqrt n) and the central limit theorem. 3: from 1 and 2'. 4: phi(x) = sign(x) min(|x|/(p-1), 1) in claim 1.
- 2, 2': p -> int|g|^p is convex. On [1,P] (one interval is enough): chord above for int|phi'|^p, extrapolated chord below for int|phi|^p; enclosures of the integrals with ball arithmetic.
- 4': Hardy inequality from an explicit supersolution of the Riccati equation. 4'': the same argument with the supersolution given by the ODE; truncation at the first zero of u.
- 5: semigroup formulas. Warning: on the cube the j-th component seems to need an extra factor x_j (test g(x) = x, n = 1).

Notation: ρ(x) = (2π)^{−1/2}e^{−x²/2}, c = √(2/π) = 2ρ(0), ε = p−1, q = p/(p−1).

## 1. Claims 1, 4 and the first half of 3

**1.1. Claim 1.** Let S_n = (x_1+…+x_n)/√n, f_n = φ(S_n), K the Lipschitz constant of φ, ω the modulus of continuity of φ′ on the components of ℝ∖E, δ_n = 2/√n.
*Gradient.* d_jf_n(x) = ½(φ(S_n)−φ(S_n−2x_j/√n)), so |d_jf_n| ≤ K/√n and |∇f_n| ≤ K. Let A_n = {dist(S_n,E) > δ_n}. On A_n the closed segment from S_n to S_n−2x_j/√n lies in one component of ℝ∖E, and by the mean value theorem d_jf_n = x_jφ′(ξ_j)/√n with |ξ_j−S_n| ≤ δ_n. So |d_jf_n − x_jφ′(S_n)/√n| ≤ ω(δ_n)/√n for all j. The vector (x_jφ′(S_n)/√n)_j has length |φ′(S_n)|, hence | |∇f_n|−|φ′(S_n)| | ≤ ω(δ_n) on A_n.
Put ψ = φ′ on ℝ∖E, ψ = 0 on E. Then E| |∇f_n|^p−|ψ(S_n)|^p | ≤ pK^{p−1}ω(δ_n)+K^pP(A_n^c). For fixed δ > 0, limsup P(A_n^c) ≤ lim P(dist(S_n,E) ≤ δ) = γ(dist(·,E) ≤ δ) by the central limit theorem, and this tends to 0 for δ → 0 because E is finite. |ψ|^p is bounded and continuous outside the γ-null set E, so E|ψ(S_n)|^p → ∫|φ′|^pdγ. Hence **E|∇f_n|^p → ∫|φ′|^pdγ**.
*Moments.* |φ(x)| ≤ |φ(0)|+K|x| and E S_n⁴ ≤ 3, so |φ(S_n)|^p, p ≤ 2, is uniformly integrable. So E|f_n|^p → ∫|φ|^pdγ, E f_n → m, and, as | |a|^p−|b|^p | ≤ p|a−b|(|a|+|b|)^{p−1}, E|f_n−Ef_n|^p → ∫|φ−m|^pdγ.
*End.* Let C be admissible in the definition of c_p. Insert f_n and let n → ∞: C(∫|φ|^pdγ−|m|^p) ≤ ∫|φ′|^pdγ. If the bracket is positive, C is at most the quotient; so is c_p. In the same way T_p∫|φ−m|^pdγ ≤ ∫|φ′|^pdγ, and ∫|φ−m|^pdγ > 0 if the continuous function φ is not constant. **Claim 1 is proved.** ∎

**1.2. c_p ≤ T_p.** Apply the inequality with c_p to g = f−Ef: Eg = 0 and d_jg = d_jf, so c_pE|f−Ef|^p ≤ E|∇f|^p for all n, f. So c_p is admissible for T_p. ∎

**1.3. Claim 4.** Let ε = p−1 ∈ (0,1], φ(x) = sign(x)min(|x|/ε,1). It is Lipschitz, E = {−ε,ε}, φ′ is constant on each component of ℝ∖E, m = 0. We have
∫|φ′|^pdγ = ε^{−p}·2∫_0^ερ ≤ ε^{−p}·2ερ(0) = c ε^{−ε},
∫|φ|^pdγ = 1−2∫_0^ε(1−(x/ε)^p)ρ dx ≥ 1−cε(1−1/(p+1)) = 1−c p(p−1)/(p+1) ≥ 1−2c/3 > 0,
because p(p−1)/(p+1) increases on [1,2]. Claim 1 gives T_p ≤ c(p−1)^{−(p−1)}/(1−c p(p−1)/(p+1)). **Claim 4 is proved.** ∎

## 2. Claims 2, 2' and 3

Code: n207_A_blind_code/check_claims_2.py (md5 c87a4198aa496d0ac7c55e7058508f39), output check_claims_2.log (md5 c382263a0db132a9d7bd9c37aec16316).

**2.1. Uniformity in p: four integrals are enough.** Let φ be φ_0 or φ_1, N(p) = ∫|φ′|^pdγ, D(p) = ∫|φ|^pdγ, P the right end point of the claim, P₂ = 6/5 > P. For fixed t ≥ 0 the function p ↦ t^p is convex on [1,∞), so N and D are convex (and finite, φ and φ′ are bounded). For 1 ≤ p ≤ P:
N(p) ≤ [(P−p)N(1)+(p−1)N(P)]/(P−1) (chord), D(p) ≥ D(P)+(P−p)(D(P)−D(P₂))/(P₂−P) (the slope of D on [p,P] is at most the slope on [P,P₂]).
The difference of the two right sides is affine in p, so it is at least the smaller one of its values at p = P and p = 1. Hence **D(p) > N(p) for all p ∈ [1,P]** as soon as
(A) D(P)−N(P) > 0 and (B) D(P)+(P−1)(D(P)−D(P₂))/(P₂−P)−N(1) > 0.

**2.2. Bounds for head and tail.** On [0,∞) φ′(x) = (1+ax)^{−k}(1+bx) (b = 0 for φ_0). As k ≥ 1 and ak ≥ b, Bernoulli gives (1+ax)^k ≥ 1+akx ≥ 1+bx, so 0 < φ′ ≤ 1, φ is increasing and 0 ≤ φ(x) ≤ x. Moreover φ < 1: sup φ = ∫_0^∞φ′ is 1/(a(k−1)) = 0.1672… for φ_0 and (b/a)/(a(k−2))+(1−b/a)/(a(k−1)) = 0.1728… for φ_1. So with h₀ = 2^{−40}: 0 ≤ ∫_0^{h₀}φ′^pe^{−x²/2}dx ≤ h₀, 0 ≤ ∫_0^{h₀}φ^pe^{−x²/2}dx ≤ h₀²/2, and both integrals over [12,∞) lie in [0, e^{−72}/12].

**2.3. The part [h₀,12].** Panels: each dyadic interval [2^{−m},2^{1−m}], m = 40,…,1, is divided into 4 equal parts, [1,12] into intervals of length 1/8. On a panel with centre x₀ and half-length R, for even J (here J = 18),
∫f = Σ_{j<J, j even}2f_j(x₀)R^{j+1}/(j+1) + 2θR^{J+1}/(J+1), θ ∈ hull{f_J(x) : x in the panel}, f_j = f^{(j)}/j!
(Taylor with Lagrange remainder; t^J ≥ 0). All f_j are computed in outward rounded arithmetic with 128 bits: (1+ax)^s from its binomial recursion, e^{−x²/2} from the recursion jy_j = −xy_{j−1}−y_{j−2}, φ^p from y = A^p ⇒ mA_0y_m = Σ_{i=1}^m(ip−(m−i))A_iy_{m−i} with A_i = (φ′)_{i−1}/i; for f_J the variable x is the whole panel, and φ(panel) = [φ(left end), φ(right end)] by monotonicity. φ itself has the closed form φ = (b/a)(1−(1+ax)^{2−k})/(a(k−2))+(1−b/a)(1−(1+ax)^{1−k})/(a(k−1)).

**2.4. Results** (P = 2231/2000 for φ_0, P = 44623/40000 for φ_1; outward rounded):

| | N(1) | N(P) | D(P) | D(6/5) | (A) | (B) |
|---|---|---|---|---|---|---|
| φ_0 | 0.1295695446… | 0.1163050882… | 0.1163122868… | 0.0992155117… | ≥ 7.1986·10^{−6} | ≥ 0.010111 |
| φ_1 | 0.13380108030 (±10^{−12}) | 0.1204740761… | 0.1204742919… | 0.1030588867… | ≥ 2.1575·10^{−7} | ≥ 0.010514 |

All enclosures have width < 10^{−12}. The quadrature was run in interval arithmetic (mpmath.iv 1.4.1) and in ball arithmetic (python-flint 0.9.0), 1 core, about 20 seconds in total; the integrator of the ball arithmetic library (complex balls, another method) gives the same digits. (A) and (B) hold in all runs. **Claims 2 and 2′ are proved** (computer-assisted). ∎

**2.5. Claim 3.** c_p ≤ T_p is 1.2. φ_1 is odd (m = 0), not constant and Lipschitz (0 < φ_1′ ≤ 1); φ_1′ is even, continuous and tends to 0 at ∞, so it is uniformly continuous on ℝ. Claim 1 with E = ∅ and Claim 2′ give T_p ≤ N(p)/D(p) < 1 for every p ∈ [1, 44623/40000] = [1, 1.115575]. **Claim 3 is proved.** ∎

## 3. Claim 4′

**3.1. Lemma H.** Let 1 < p ≤ 2, λ > 0 and V: (0,∞) → (0,∞) locally absolutely continuous with V(x) = O(x^{−(p−1)}) for x → 0 and
(R) V′ + (p−1)ρ^{1−q}V^q + λρ ≤ 0 a.e. on (0,∞).
Then λ∫_0^∞|ψ|^pρ ≤ ∫_0^∞|ψ′|^pρ (possibly +∞ on the right) for every locally absolutely continuous ψ on [0,∞) with ψ(0) = 0.
Proof. Let the right side be finite. By Hölder |ψ(x)|^p ≤ x^{p−1}∫_0^x|ψ′|^p = o(x^{p−1}) for x → 0, so |ψ|^pV → 0 for x → 0. Young's inequality pab ≤ a^p+(p−1)b^q with a = ρ^{1/p}|ψ′|, b = ρ^{−1/p}V|ψ|^{p−1} (b^q = ρ^{1−q}V^q|ψ|^p) gives a.e.
(|ψ|^pV)′ ≤ p|ψ|^{p−1}|ψ′|V+|ψ|^pV′ ≤ ρ|ψ′|^p+|ψ|^p[(p−1)ρ^{1−q}V^q+V′] ≤ ρ|ψ′|^p−λρ|ψ|^p.
Integrate over (s,R): λ∫_s^R|ψ|^pρ ≤ ∫_s^R|ψ′|^pρ+|ψ(s)|^pV(s). Let s → 0, R → ∞. ∎

**3.2.** Let A(x) = 2∫_0^xρ, so A′ = 2ρ, A(0) = 0, A(∞) = 1. Then **ρ ≥ (c/2)(1−A²) on [0,∞)**.
Proof. D = ρ−(c/2)(1−A²) vanishes at 0 and at ∞, and D′ = ρ·(2cA−x). The function 2cA−x is concave on [0,∞), is 0 at x = 0, has there the derivative 2c²−1 = 4/π−1 > 0 and tends to −∞. So it is positive on some (0,x₀) and negative on (x₀,∞); D increases from 0 and then decreases to 0. ∎

**3.3. The supersolution.** Let 1 < p ≤ 1.1, ε = p−1, κ = ε/2, b = c(1+2ε)/(2ε), μ = b^{1/q}−κ. As b > 1, μ > 1−κ > 0. Put
V = (c/2)(1−A)v(A), v(A) = μ+κ(1+A)^{−(q−1)}, λ = c(μ−κ) = c(b^{ε/(1+ε)}−ε).
V is positive and smooth on [0,∞). From A′ = 2ρ and v′(A) = −κ(q−1)(1+A)^{−q},
−V′/ρ = c[v−(1−A)v′(A)] = c[μ+κ(1+A)^{−q}(q−(q−2)A)].
By 3.2 V/ρ ≤ v/(1+A) ≤ (μ+κ)/(1+A), so ρ^{−q}V^q ≤ (μ+κ)^q(1+A)^{−q} = b(1+A)^{−q}. So (R) follows from cκ(1+A)^q+cκ(q−(q−2)A) ≥ εb. By Bernoulli (1+A)^q ≥ 1+qA, so the left side is ≥ cκ(q+1+2A) ≥ cκ(q+1) = c(ε/2)(1+2ε)/ε = εb. So (R) holds, and by Lemma H, applied to x ↦ φ(x) and x ↦ φ(−x) on [0,∞),
**∫|φ′|^pdγ ≥ c(b^{ε/(1+ε)}−ε)∫|φ|^pdγ, b = c(1+2ε)/(2ε),** for every locally absolutely continuous φ with φ(0) = 0 (monotonicity is not needed).

**3.4. Comparison with the constant of the claim.** L = log(1/ε) ≥ log 10. log b ≥ L+log(c/2) ≥ L−0.92 > 0 and 1/(1+ε) ≥ 1−ε, so with εL ≤ 0.1·log 10 < 0.24 (ε log(1/ε) increases on (0,1/e)):
X := (ε/(1+ε))log b ≥ ε(1−ε)(L−0.92) ≥ ε(L−1.16) > 0.
e^X−ε ≥ e^X(1−ε) ≥ e^{X−ε−ε²} ≥ e^{ε(L−2.26)} (ε ≤ 0.1). So the constant is at least **√(2/π)exp((p−1)[log(1/(p−1))−2.26])**. As p/(p−1) ≥ 11 > e, log log(p/(p−1)) > 0, and −2.26 > −2.72; this is larger than the constant in the claim. **Claim 4′ is proved**, with a better constant (no log log term, 2.26 instead of 2.72). ∎

## 4. Claim 4″

**4.1. The initial value problem.** The right side is continuous. H = |u|^q/q+λ|φ|^p/p satisfies H′ = x|u|^q ≤ qxH, so H ≤ H(0)e^{qx²/2}: solutions exist on [0,∞) (Peano). *Uniqueness up to the first zero of u.* As long as u > 0, φ is increasing and positive for x > 0, and there the right side is locally Lipschitz. Near 0: let two solutions satisfy u, ũ ≥ ½ on [0,h]; then φ, φ̃ ≥ 2^{1−q}x, |φ^{p−1}−φ̃^{p−1}| ≤ (p−1)(2^{1−q}x)^{p−2}|φ−φ̃|, so w = |φ−φ̃|+|u−ũ| satisfies w(x) ≤ ∫_0^x(C+C′t^{p−2})w dt with an integrable kernel (p > 1); Gronwall gives w = 0. So whether u has a zero depends only on λ. As u(0) = 1, (0,∞) is the disjoint union of P and Z.

Let Λ be the infimum in the claim. An odd φ ∈ W^{1,p}(γ) has a locally absolutely continuous representative with φ(0) = 0, and both integrals are twice the integrals over (0,∞).

**4.2. 0 < Λ < ∞.** φ(x) = x gives Λ < ∞. Let T(x) = ∫_x^∞ρ, V = μT, μ > 0. T/ρ = ∫_0^∞e^{−xt−t²/2}dt ≤ √(π/2). So V′+(p−1)ρ(V/ρ)^q+λρ ≤ ρ(−μ+(p−1)(μ√(π/2))^q+λ) = 0 for λ = μ−(p−1)(μ√(π/2))^q, which is positive for small μ because q > 1. By Lemma H, Λ ≥ λ > 0.

**4.3. λ ∈ P ⇒ λ ≤ Λ.** Let u > 0 on [0,∞); then φ > 0 on (0,∞). V = ρuφ^{1−p} > 0. (ρu)′ = −λρφ^{p−1} and φ′ = u^{q−1} give V′ = −λρ−(p−1)ρu^qφ^{−p}, and ρ^{1−q}V^q = ρu^qφ^{−p} (since q(p−1) = p). So (R) holds with equality. For x → 0, φ(x) ~ x, so V = O(x^{−(p−1)}). By Lemma H, λ ≤ Λ.

**4.4. λ ∈ Z ⇒ λ > Λ.** Let x₀ > 0 be the first zero of u, ψ = φ on [0,x₀], ψ = φ(x₀) > 0 on [x₀,∞), extended as an odd function. ψ is bounded and Lipschitz, so ψ ∈ W^{1,p}(γ). On (0,x₀) (φ′)^{p−1} = u^{(q−1)(p−1)} = u, so
∫_0^∞|ψ′|^pρ = ∫_0^{x₀}φ′uρ = [φuρ]_0^{x₀}+λ∫_0^{x₀}φ^pρ = λ∫_0^{x₀}φ^pρ < λ∫_0^∞|ψ|^pρ. So Λ < λ.

**4.5.** So P ⊂ (0,Λ], Z ⊂ (Λ,∞), P∪Z = (0,∞), P∩Z = ∅. Hence **P = (0,Λ], Z = (Λ,∞)** and sup P = inf Z = Λ. **Claim 4″ is proved.** ∎

## 5. Claim 5

**5.1. Gauss space: true.** Let g be bounded and continuous, ḡ = ∫g dγ_n, P_t = e^{−tL}, s = e^{−t}. By Mehler's formula P_tg(x) = E g(Y), Y ~ N(sx,(1−s²)I_n), i.e. P_tg(x) = ∫g(y)k_s(x,y)dy with the Gaussian density k_s and ∇_xk_s = (s(y−sx)/(1−s²))k_s. As g is bounded, one may differentiate under the integral:
(5.1) ∇P_tg(x) = (s/(1−s²))E[(Y−sx)g(Y)], |∇P_tg(x)| ≤ B s(1−s²)^{−1/2}, B = √n‖g‖_∞.
Since ∫P_tg dγ_n = ḡ, |P_tg(x)−ḡ| ≤ ∫|P_tg(x)−P_tg(y)|dγ_n(y) ≤ B s(1−s²)^{−1/2}(|x|+√n). As ∫_0^∞s(1−s²)^{−1/2}dt = ∫_0^1(1−s²)^{−1/2}ds = π/2, the integral F(x) = ∫_0^∞(P_tg(x)−ḡ)dt converges locally uniformly, F is C¹ and ∇F = ∫_0^∞∇P_tg dt (the bound in (5.1) does not depend on x). In L²(γ_n), ‖P_tg−ḡ‖₂ ≤ e^{−t}‖g−ḡ‖₂ and ∫_0^∞e^{−t|α|}dt = 1/|α| on the Hermite polynomials H_α, α ≠ 0, so ∫_0^∞(P_tg−ḡ)dt = L^{−1}(g−ḡ); by Fubini this L²-valued integral is F almost everywhere. So F is the C¹ representative of L^{−1}(g−ḡ), and with dt = ds/s (up to orientation)
**T^Gg(x) = ∇F(x) = ∫_0^1E[(Y−sx)g(Y)]ds/(1−s²)** for every x; the integral converges absolutely by (5.1). ∎

**5.2. The cube: the formula as stated is FALSE.** Take n = 1, g(x) = x. Then Δg = d_1g = g, so Tg(x) = d_1g(x) = x. But E[(ξ−sx)ξ] = 1−s²x² = 1−s², so the stated right side is ∫_0^1ds = 1. At x = −1: −1 ≠ 1.

**5.3. Correct formula.** With grad = (d_1,…,d_n) as in the Setting, for every g on {−1,1}ⁿ and j = 1,…,n
**(Tg)_j(x) = x_j∫_0^1E[(ξ_j−sx_j)g(ξ)]ds/(1−s²).**
Proof. By linearity let g = x^S = Π_{i∈S}x_i. Then d_jx^S = 1_{j∈S}x^S, Δx^S = |S|x^S, so (Tg)_j = 1_{j∈S}x^S/|S| (S ≠ ∅; for S = ∅ both sides are 0 by the case j ∉ S). By independence Eξ^S = s^{|S|}x^S. If j ∈ S, then ξ_jξ^S = ξ^{S∖j} and x^{S∖j} = x_jx^S, so E[(ξ_j−sx_j)ξ^S] = (s^{|S|−1}−s^{|S|+1})x_jx^S. If j ∉ S, then E[ξ_jξ^S] = s^{|S|+1}x_jx^S and the difference is 0. So the integral is 1_{j∈S}x_jx^S∫_0^1s^{|S|−1}ds = 1_{j∈S}x_jx^S/|S|. Multiply by x_j. ∎
*Consequences.* (i) The stated formula is right if grad is read as the vector of the derivatives x_jd_jh(x) = ½(h(x^{j→1})−h(x^{j→−1})). (ii) As |x_j| = 1, **|Tg(x)| = |∫_0^1E[(ξ−sx)g(ξ)]ds/(1−s²)|** always. So arguments that use only the length |Tg| are not affected; arguments that use the direction of Tg(x) (duality with ∇f, scalar products, comparison with T^G) need the factor x_j.

## 6. Remarks

**What is proved.** Claims 1, 2, 2′, 3, 4, 4′, 4″ and the Gauss half of 5 as stated; the cube half of 5 is false as stated and proved with the factor x_j. No gap known to me. 2 and 2′ (and so 3) rely on the computation of Section 2.
**Standard facts used without proof.** Central limit theorem, Hölder, Young, Bernoulli, Gronwall, Peano, Mehler's formula and the Hermite expansion. No paper was used.
**Numerical checks (not part of the proofs).** Claim 1 on finite cubes with φ_1(S_n): E|∇f|^p/E|f−Ef|^p = 0.9106 (p = 1, n = 1000), 0.98495 (p = 1.1, n = 10⁵), 0.999926 (p = 1.1155, n = 10⁷), against the limits N/D = 0.89639, 0.98478, 0.999924. 4′: for p = 1.01, 1.05, 1.1 the constants are 0.8007, 0.7652, 0.7012 (claim), 0.8197, 0.8449, 0.8402 (3.3), 0.8336, 0.9167, 0.9837 (true value of Λ by shooting). 5: brute force for n ≤ 4 (corrected formula: error 10^{−15}; stated formula: errors of size 1), Gauss formula against the ODE for n = 1 (error ≤ 2·10^{−9}).
Finished: 30 December 2026, 12:56 Pacific.
