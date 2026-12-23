Curated by Paata Ivanisvili

# N064 (P037-Q2): a superlinear bound for the tail of the length of the gradient curve to the sink

Target `gradient-curve-tail-2`. Constructor A, Monday 21 December 2026, 21:48–21:53 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction); a partial answer to the question of the sheet.** P{ℓ_z > R} ≤ exp(−cR^{4/3}/(log R)³) for large R. Hence Λ(R) = −log P{ℓ_z > R} satisfies Λ(R)/R → ∞, the statement the sheet names as missing. The exact order of Λ stays open between R^{4/3−o(1)} and R^{3/2+o(1)}.

---

## 1. Claims

> **Notation.** ζ_k independent standard complex Gaussian; f(z) = Σζ_kz^k/√k!; U = log|f|−½|z|². Γ_z is the trajectory of dZ/dτ = −∇U(Z) from z; almost surely it ends at a zero a_z after a time τ_z < ∞; ℓ_z is its length. The laws of ℓ_z, τ_z do not depend on z.
>
> **Theorem 1.** There are absolute constants c > 0, R_0 such that P{ℓ_z > R} ≤ exp(−cR^{4/3}/(log R)³) for R ≥ R_0 and all z ∈ ℂ.
>
> **Corollary 2.** Λ(R)/R → ∞ as R → ∞, where Λ(R) = −log P{ℓ_z > R}.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1, Corollary 2 | [proved], §§3–7 |
| Exact order of Λ(R) | not claimed |

## 3. Facts and notation
[NSV] = F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887–935 (numbers of arXiv:math/0510654v3).
**(F1)** For w ∈ ℂ let G_w(ζ) = T_wf(ζ) = f(w+ζ)e^{−ζw̄−|w|²/2}. G_w is again a Gaussian entire function, and U(w+ζ) = log|G_w(ζ)|−½|ζ|² ([NSV], Lemmas 2.4, 2.6). Write G_w = Σζ_k(w)ζ^k/√k!. In particular the law of U is translation invariant, and we may take z = 0.
**(F2)** Almost surely every basin is bounded by finitely many smooth gradient curves and has area π, and the basins cover ℂ up to a null set ([NSV], Theorem 1.2); zeros of f are simple; critical points of U are nondegenerate ([NSV], Lemma 7.2); trajectories are bounded (from Theorem 1.4 of [NSV] and the Borel–Cantelli lemma).
**(F3)** ([NSV], Theorem 1.4.) For ϱ ≥ 1 the probability that some gradient curve joins ∂Q(0,ϱ) to ∂Q(0,2ϱ) is ≤ Ce^{−cϱ(log ϱ)^{3/2}}; Q(0,ϱ) is the square with centre 0 and side 2ϱ.
**(F4)** P{τ_z > t} = e^{−2t}, t ≥ 0 (stated in [NSV], §12.2). *Proof.* Let B(a) be the basin of a and B_t(a) = {z ∈ B(a) : τ_z > t}. The time-t map of the flow maps B_t(a) bijectively onto B(a)∖{a}: backward trajectories from points of B(a)∖{a} exist for all times, since they are bounded and U increases along them. Since div(−∇U) = 2, areas are multiplied by e^{2t}, so |B_t(a)| = πe^{−2t}. For k, l ∈ ℤ² let m(k,l) = E Σ_{a∈k+[0,1)²}|B_t(a)∩(l+[0,1)²)|; it depends on k−l only. So P{τ_0 > t} = E|{z ∈ [0,1)² : τ_z > t}| = Σ_km(k,0) = Σ_lm(0,l) = πe^{−2t}·E#{zeros in [0,1)²} = e^{−2t}. ∎
**(F5)** Let X_w = Σ_k2^{−k}|ζ_k(w)|². By Cauchy–Schwarz |G_w(ζ)| ≤ X_w^{1/2}e^{|ζ|²}, and P{X_w > x} ≤ C_0e^{−x/2}, because E e^{X_w/2} = Π_k(1−2^{−k−1})^{−1} < ∞.
**(F6)** For a compact connected set E ⊂ ℂ, cap(E) ≥ ¼diam(E), and its equilibrium measure μ_E satisfies ∫log(1/|ζ−ξ|)dμ_E(ξ) ≤ log(1/cap(E)) for all ζ ∈ ℂ (T. Ransford, *Potential Theory in the Complex Plane*, Theorems 5.3.2 and 3.3.4).

C, c > 0 are absolute constants; R is large. **Parameters:**
 M = R^{2/3}, d = R^{−12}, N = ⌈R^{10}⌉, δ_0 = e^{−R^{3/2}}, r_0 = δ_0², κ = e^{−N/2}.
𝒩 = {w ∈ ¼ℤ[i] : |w| ≤ R²+5}; |𝒩| ≤ CR⁴; every point of D(0,R²+4) is within ¼ of 𝒩.

## 4. The good event
**Lemma 1.** The event 𝒢 that (E1)–(E6) hold has P(𝒢^c) ≤ Ce^{−R^{3/2}}.
 (E1) no gradient curve joins ∂Q(0,R²/4) to ∂Q(0,R²/2);
 (E2) τ_0 ≤ R²;
 (E3) for all w ∈ 𝒩: |G_w(ζ)| ≤ e^R for |ζ| ≤ 6, and |ζ_0(w)| ≥ e^{−R²/2};
 (E4) |ζ_k| ≤ e^k for all k > N;
 (E5) f has no multiple zero in D(0,R²+3), and no two zeros there at distance ≤ δ_0;
 (E6) the almost sure facts (F2) hold, and the polynomial f_N(z) = Σ_{k≤N}ζ_kz^k/√k! satisfies the hypothesis J̃ ≢ 0 of Lemma 4.
*Proof.* (E1): (F3) with ϱ = R²/4. (E2): (F4). (E3): by (F5) P{X_w > e^{2R−72}} ≤ C_0exp(−½e^{2R−72}), and P{|ζ_0(w)| < e^{−R²/2}} ≤ e^{−R²}; sum over 𝒩. (E4): Σ_{k>N}exp(−e^{2k}). (E6): see Lemma 4. (E5): suppose (E3) holds and there are zeros b, b' in D(0,R²+3), 0 < |b−b'| ≤ δ_0, or a multiple zero b = b'. Let 𝒩' be a δ_0-net of D(0,R²+3), |𝒩'| ≤ CR⁴δ_0^{−2}, and p ∈ 𝒩', |p−b| ≤ δ_0. If w ∈ 𝒩, |p−w| ≤ ¼, then |G_p(ζ)| = e^{U(p+ζ)+|ζ|²/2} ≤ |G_w(p−w+ζ)|e^{|ζ||p−w|} ≤ e^{R+1/4} for |ζ| ≤ 1; so K := sup_{|ζ|≤1/2}(|G_p'|+|G_p''|) ≤ 13e^R ≤ e^{2R}. G_p vanishes at β = b−p, |β| ≤ δ_0, so |G_p(0)| ≤ δ_0K. If b' ≠ b, G_p(b'−p) = 0 gives |G_p'(β)| ≤ ½|b−b'|K; if b is a multiple zero, G_p'(β) = 0. So |G_p'(0)| ≤ 2δ_0K. As ζ_0(p) = G_p(0) and ζ_1(p) = G_p'(0) are independent standard Gaussian, for given p this has probability ≤ (δ_0e^{2R})²(2δ_0e^{2R})² = 4δ_0⁴e^{8R}. Summing over 𝒩': ≤ CR⁴δ_0²e^{8R} ≤ e^{−R^{3/2}}. ∎

**Lemma 2 (consequences).** On 𝒢, for large R:
 (i) Γ_0 ⊂ Q(0,R²/2) ⊂ D(0,R²).
 (ii) |f|, |f'|, |f''| ≤ 2e^{R⁴} on D(0,R²+1).
 (iii) If z ∈ D(0,R²+1) has distance ≥ r_0 from all zeros of f, then |f(z)| ≥ e^{−R⁴}.
 (iv) If b ∈ D(0,R²+1) is a zero of f, every trajectory that meets D(b,r_0)∖{b} ends at b, and its length after the first entrance into D(b,r_0) is at most 2r_0.
 (v) |f−f_N|, |f'−f_N'| ≤ e^{−2N} on D(0,R²+1).
*Proof.* (i) If Γ_0 left Q(0,R²/2), it would contain an arc joining the two boundaries in (E1).
(ii) For |z| ≤ R²+2 take w ∈ 𝒩, |z−w| ≤ ¼: |f(z)| = e^{U(z)+|z|²/2} ≤ |G_w(z−w)|e^{|z|²/2} ≤ e^{R+(R²+2)²/2} ≤ e^{R⁴}; then use Cauchy's estimates with radius 1.
*Local factorization.* Let w ∈ 𝒩, b_1,…,b_n the zeros of G_w in D(0,3/2). By Jensen's formula and (E3), n ≤ ∫_{3/2}^{6}(#{zeros in D(0,t)})dt/t ≤ R+R²/2 ≤ R² (note log 4 > 1). Write G_w(ζ) = Π_{j≤n}(ζ−b_j)h(ζ). h has no zeros in D(0,3/2); |h| ≤ e^R on |ζ| = 5/2, hence in D(0,5/2); |h(0)| ≥ |ζ_0(w)|(3/2)^{−n} ≥ e^{−R²}. R−log|h| ≥ 0 is harmonic in D(0,3/2), so by Harnack's inequality it is ≤ 5(R+R²) ≤ 10R² on D(0,1), and |∇log|h|| ≤ 40R² on D(0,½). In particular
 (4.1) |G_w(ζ)| ≥ e^{−10R²}Π_{j≤n}|ζ−b_j| for |ζ| ≤ ¼.
(iii) With |z−w| ≤ ¼: |f(z)| ≥ e^{U(z)} ≥ e^{−1/32}|G_w(z−w)| ≥ e^{−1/32−10R²}r_0^{R²} = exp(−1/32−10R²−2R^{7/2}) ≥ e^{−R⁴}.
(iv) Let w ∈ 𝒩, |b−w| ≤ 0.2 (the grid allows this), and z ∈ D(b,2r_0)∖{b}. Then ∇U(z) = (z−b)/|z−b|²+V, where V is the gradient of Σ_{b_j≠b−w}log|ζ−b_j|+log|h|−½|ζ|² at ζ = z−w; the other zeros have distance ≥ δ_0 from b by (E5), so |V| ≤ R²/(δ_0−2r_0)+40R²+1 ≤ e^{1.5R^{3/2}} and |z−b||V| ≤ 2e^{−R^{3/2}/2} ≤ 1/10. Hence (z−b)·∇U ≥ 9/10 and |z−b||∇U| ≤ 11/10. So |z−b| decreases along the trajectory, at the rate ≥ (9/10)/|z−b|, the trajectory ends at b, and its length in D(b,r_0) is ≤ (11/9)r_0.
(v) For |z| ≤ R²+2 ≤ 2R² and k > N ≥ R^{10}: |z|^k/√k! ≤ (4eR⁴/k)^{k/2} ≤ (4e/R⁶)^{k/2} ≤ e^{−4k}; by (E4) |f−f_N| ≤ Σ_{k>N}e^{−3k} ≤ e^{−2N}; Cauchy's estimate with radius 1 for the derivative. ∎

## 5. The shallow part and the case of a deep curve that is not tiny
On 𝒢, Γ := Γ_0 ends at a := a_0 ∈ D(0,R²). U decreases strictly along Γ. Let Γ_+ be the part of Γ with U > −M and Γ' the rest, a connected curve ending at a on which U ≤ −M. If ℓ_0 > R, then length(Γ_+) ≥ R/2 or length(Γ') > R/2.

**Step 1: P{length(Γ_+) ≥ R/2} ≤ e^{−R^{4/3}/4}+exp(−e^{2M}).** Along Γ, dU/dτ = −|∇U|². If U(0) ≤ M, Cauchy–Schwarz gives length(Γ_+)² = (∫|∇U|dτ)² ≤ τ_0·∫_{Γ_+}|∇U|²dτ ≤ τ_0(U(0)+M) ≤ 2Mτ_0. So length(Γ_+) ≥ R/2 implies τ_0 ≥ R²/(8M) = R^{4/3}/8, an event of probability e^{−R^{4/3}/4} by (F4); and P{U(0) > M} = P{|ζ_0| > e^M} = exp(−e^{2M}).

**Step 2: P(𝒢∩{diam Γ' ≥ d}) ≤ exp(−cR^{4/3}/(log R)³).**
Let the event occur, x ∈ Γ', and w ∈ 𝒩 with |x−w| ≤ ¼. Γ'∪{a} contains a point at distance ≥ d/2 from x; so it contains an arc from x to ∂D(x,d/2) inside D̄(x,d/2). Let E be its translate by −w: a compact connected set, E ⊂ D(0,½), diam E ≥ d/2, cap(E) ≥ d/8, and log|G_w| ≤ −M+½|ζ|² ≤ −(M−1) on E.
*Two-constants estimate.* Let g(ζ,ξ) = log(|4−ζξ̄|/(2|ζ−ξ|)) be the Green function of D(0,2), and p(ζ) = ∫g(ζ,ξ)dμ_E(ξ). For |ζ| < 2, |ξ| < ½, |4−ζξ̄| ≤ 5; so by (F6) p ≤ P_0 := log(20/d) in D(0,2). p is harmonic off E and tends to 0 at |ζ| = 2; for |ζ| ≤ 1, p(ζ) ≥ log(3.5/3) ≥ 0.15. Let L = max{0,sup_{|ζ|≤2}log|G_w|}. The function log|G_w|−L+(M−1)p/P_0 is subharmonic in D(0,2)∖E, bounded above, and its upper limits at the boundary are ≤ 0: at |ζ| = 2 because p → 0, at E because log|G_w| is upper semicontinuous and ≤ −(M−1) there and p ≤ P_0. By the maximum principle
 (5.1) log|G_w(ζ)| ≤ L−2M', |ζ| ≤ 1, 2M' := 0.15(M−1)/P_0; M' ≥ cR^{2/3}/log R.
(On E itself (5.1) is trivial.)
*Probability.* For fixed w: by (F5) P{L > M'} ≤ P{X_w > e^{2M'−8}} ≤ C_0exp(−½e^{2M'−8}). If L ≤ M', then |G_w| ≤ e^{−M'} on |ζ| ≤ 1, and by Cauchy's estimates |ζ_k(w)| ≤ √k! e^{−M'} ≤ e^{−M'/2} for all k with k log k ≤ M', in particular for 0 ≤ k ≤ k_0 := ⌊M'/log M'⌋. This has probability ≤ Π_{k≤k_0}e^{−M'} ≤ exp(−M'²/log M'). Summing over the ≤ CR⁴ points w: P ≤ CR⁴[exp(−M'²/log M')+C_0exp(−½e^{2M'−8})] ≤ exp(−cR^{4/3}/(log R)³). ∎

## 6. The case of a tiny deep curve
**Step 3: on 𝒢, for large R, diam Γ' < d implies length(Γ') ≤ 1.**

**Lemma 3 (Crofton).** Let p(x,y) be a real polynomial, p ≢ 0, of degree ≤ n, and D a closed disc of radius d. Then ℋ¹({p = 0}∩D) ≤ πnd.
*Proof.* {p = 0} is a finite union of points and real-analytic arcs. By the Cauchy–Crofton formula, 2ℋ¹({p=0}∩D) = ∫_0^π∫_ℝ#({p=0}∩D∩L_{θ,s})ds dθ, L_{θ,s} the line {x cos θ+y sin θ = s}. For almost every line the number of points is ≤ n, and only s in an interval of length 2d contributes. ∎

**Lemma 4 (length bound for level sets of a polynomial potential).** Let P ≢ 0 be a polynomial of degree ≤ N, u = log|P|−½|z|², g = |∇u|², and J̃ = |P|⁶(g_xu_y−g_yu_x), a real polynomial in (x,y) of degree ≤ 6(N+1). Suppose J̃ ≢ 0. Let D be a closed disc of radius d ≤ 1 and, for v ∈ ℝ, μ(v) = min{|∇u(z)| : z ∈ D, u(z) = v} (∞ if there is no such z). Then ∫_ℝdv/μ(v) ≤ 100(N+1)d. The hypothesis J̃ ≢ 0 holds almost surely for P = f_N.
*Proof.* *Polynomiality:* 2∂_zu = P'/P−z̄ = Q/P with Q = P'−z̄P, so u_x−iu_y = QP̄/|P|², g = |Q|²/|P|². The first derivatives of g have the form (polynomial of degree ≤ 4N+1)/|P|⁴, those of u (polynomial of degree ≤ 2N+1)/|P|².
*The minimum.* {z ∈ D : u(z) = v} is compact (it stays away from the zeros of P). Let it be non-empty and let z_v be a point where the minimum μ(v) is attained. The critical set {∇u = 0} is a semialgebraic set, so it has finitely many connected components, on each of which u is constant; so for all but finitely many v, ∇u(z_v) ≠ 0. For such v, if z_v is an interior point of D, then g restricted to the smooth curve {u = v} has a local minimum at z_v, so ∇g is parallel to ∇u there, i.e. J̃(z_v) = 0. Hence z_v ∈ Y := ({J̃ = 0}∩D)∪∂D minus zeros of P and critical points of u.
*Coarea formula* for u on the 1-rectifiable set Y: ∫_ℝΣ_{z∈Y,u(z)=v}|∇u(z)|^{−1}dv = ∫_Y|∂_{tan}u||∇u|^{−1}dℋ¹ ≤ ℋ¹(Y). As 1/μ(v) is one of the terms of the sum for almost every v with μ(v) < ∞, ∫dv/μ(v) ≤ ℋ¹(Y) ≤ 6π(N+1)d+2πd by Lemma 3.
*J̃ ≢ 0 almost surely.* The coefficients of J̃ are real polynomials in the real and imaginary parts of ζ_0,…,ζ_N. So either J̃ ≡ 0 for all values of the coefficients, or only for a set of measure 0. For P = z−1 it does not vanish identically: J̃ ≡ 0 would mean that ∇u is everywhere an eigenvector of the Hessian of u (∇g = 2Hess(u)∇u), so that the integral curves of ∇u are straight lines; but u = log|z−1|−½|z|² has a critical point at z_0 = (1+√5)/2 (since z_0(z_0−1) = 1), where the eigenvalues of the Hessian are −1±|z_0−1|^{−2} = −1±2.618…, so z_0 is a nondegenerate saddle, near which the integral curves are not straight. ∎

*Proof of Step 3.* Let 𝒢 hold and diam Γ' < d. D := D̄(a,d) ⊂ D(0,R²+1) contains Γ'. By Lemma 2(iv), Γ' does not meet D(b,r_0) for any zero b ≠ a, since it ends at a; and its part inside D(a,r_0) has length ≤ 2r_0. Let Γ'' be the part of Γ' outside D(a,r_0); it is an initial arc of Γ'. On Γ'' all zeros of f have distance ≥ r_0, so |f| ≥ e^{−R⁴} by Lemma 2(iii), and by Lemma 2(ii),(v), with U_N = log|f_N|−½|z|²,
 (6.1) |U−U_N| ≤ 2|f−f_N|/|f| ≤ e^{−1.9N}, |∇U−∇U_N| = |f'/f−f_N'/f_N| ≤ (|f'||f−f_N|+|f||f'−f_N'|)/(|f||f_N|) ≤ e^{−1.9N},
because |f_N| ≥ ½|f| ≥ ½e^{−R⁴} there and N ≥ R^{10}; moreover
 (6.2) ‖Hess U‖ ≤ 1+|(f'/f)'| ≤ e^{5R⁴} on Γ''.
Parametrize Γ'' by u = U: z(u), u ∈ I, I an interval; dz/du = ∇U/|∇U|². Then length(Γ'') = ∫_Idu/|∇U(z(u))|. Let I_3 = {u ∈ I : |∇U(z(u))| > κ}, κ = e^{−N/2}.
*Slow part.* As du = |∇U|²dτ up to sign, ∫_{I∖I_3}du/|∇U| = ∫_{|∇U|≤κ}|∇U|dτ ≤ κτ_0 ≤ κR².
*Fast part.* Let V(u) = U_N(z(u)). By (6.1), |V(u)−u| ≤ e^{−1.9N}, and V'(u) = ∇U_N·∇U/|∇U|² satisfies |V'−1| ≤ e^{−1.9N}/|∇U(z(u))|. *V is injective on I_3.* Let u, u' ∈ I_3, V(u) = V(u'). Then |u−u'| ≤ 2e^{−1.9N}. For G(u) = |∇U(z(u))|² we have |G'| ≤ 2‖Hess U‖ ≤ 2e^{5R⁴}, so between u and u', G ≥ κ²−4e^{5R⁴−1.9N} ≥ κ²/4 (κ² = e^{−N}). So |V'−1| ≤ 2e^{−1.9N}/κ ≤ ½ between u and u', V is strictly increasing there, and u = u'. On I_3, V' ≥ ½ and |∇U_N| ≤ |∇U|+e^{−1.9N} ≤ 2|∇U|. As z(u) ∈ D and U_N(z(u)) = V(u), |∇U_N(z(u))| ≥ μ(V(u)) with μ from Lemma 4 for P = f_N. Hence
 ∫_{I_3}du/|∇U(z(u))| ≤ ∫_{I_3}2du/μ(V(u)) ≤ 4∫_{I_3}V'(u)du/μ(V(u)) ≤ 4∫_ℝdv/μ(v) ≤ 400(N+1)d.
Altogether length(Γ') ≤ 2r_0+κR²+400(N+1)R^{−12} ≤ 1 for large R. ∎

(The idea of controlling the length of a gradient trajectory by the curve where |∇u| is minimal on the level sets is due to D. D'Acunto and K. Kurdyka.)

## 7. Conclusion
If ℓ_0 > R and 𝒢 holds, then length(Γ_+) ≥ R/2, or diam Γ' ≥ d, since diam Γ' < d and length(Γ') > R/2 > 1 is impossible by Step 3. By Lemma 1 and Steps 1, 2,
 P{ℓ_0 > R} ≤ Ce^{−R^{3/2}}+e^{−R^{4/3}/4}+exp(−e^{2M})+exp(−cR^{4/3}/(log R)³) ≤ exp(−c'R^{4/3}/(log R)³) for R ≥ R_0.
This is Theorem 1; Corollary 2 is immediate. ∎

## 8. Edge cases and sanity checks
1. *U(0) ≤ −M:* then Γ_+ is empty and Γ' = Γ.
2. *Γ' starts inside D(a,r_0):* then Γ'' is empty and length(Γ') ≤ 2r_0.
3. *Balance of the exponents:* time costs R²/M, depth costs M²/(log)³ in one unit disc; M = R^{2/3} balances them. If the deep part had to visit R^{1−o(1)} unit squares, depth would cost M·R^{1−o(1)} or more and the balance would give R^{3/2}: this packing statement is not proved.
4. *No contradiction with the known lower bound* P{ℓ_z > R} ≥ exp(−R^{3/2+o(1)}) (4/3 < 3/2), nor with P{|z−a_z| > R} = exp(−Θ(R^{8/5})).
5. *Why the depth and time bounds do not add up to 4R as before:* the earlier bound e^{−4R} used one deep point (cost 2M), here a deep continuum (cost M²/log).
6. *Trajectories that spiral in a tiny disc* are excluded by Step 3; without it a curve of diameter < R^{−12} could a priori be long.
7. (E3) gives |G_w| ≤ e^R only; in Step 2 the sharper bound L ≤ M' is used, which costs exp(−½e^{2M'−8}), negligible because M' ≥ cR^{2/3}/log R.

## 9. Match with the sheet
Question 12.2 of [NSV]: "Find the order of decay of the tails P{ℓ_z > R} as R → ∞." **Partial answer:** cR^{4/3}/(log R)³ ≤ Λ(R) ≤ CR^{3/2}(log R)^{1/4} for large R, the upper bound for Λ being the project's verified theorem. The sheet says: "What is missing is a superlinear lower bound: is Λ(R)/R → ∞?" — **yes** (Corollary 2). *Stays open:* the exact order (heuristically R^{3/2+o(1)}). Missing lemma for R^{3/2−o(1)}: off an event of probability e^{−R^{3/2}}, a piece of a gradient curve of length ≥ R/4 with total drop of U at most R^{2/3} visits at least R^{1−o(1)} unit squares.

## 10. Literature and novelty
*Read:* [NSV] (§§1, 2, 4, 6–9, 12; Theorem 4.3 there bounds the probability of a long curve on which U is very negative, but in terms of its diameter, not its length); D. D'Acunto, K. Kurdyka, *Bounds for gradient trajectories and geodesic diameter of real algebraic sets*, Bull. London Math. Soc. 38 (2006) 951–965, DOI 10.1112/s0024609306018911, and their preprint on definable functions (lengths of gradient trajectories in definable families). *Searched (21 December 2026):* OpenAlex and arXiv for lengths of steepest descent lines on random surfaces, Morse–Smale complexes of Gaussian fields, gravitational allocation, critical points of Gaussian entire functions. No result on ℓ_z was found.
*Verdict:* Theorem 1: NEW AS FAR AS WE CAN TELL. *Credit:* the Cauchy–Schwarz argument in Step 1 is from [NSV] (length and area estimate) and the project's earlier paper; Step 2 combines the two-constants theorem with the small-ball estimate for Taylor coefficients (as in the proof of the hole probability by Sodin–Tsirelson); Step 3 uses the idea of D'Acunto–Kurdyka.

## 11. Steps an auditor should attack hardest
1. Lemma 4: existence of the minimum, the case z_v ∈ ∂D, critical values, the degree count, the coarea formula on Y, J̃ ≢ 0 for f_N.
2. Step 3: injectivity of V on I_3; that Γ'' avoids all D(b,r_0); the ordering e^{−1.9N} ≪ κ ≪ 1/R² and e^{5R⁴} ≪ e^{0.1N}.
3. Lemma 1 (E5): the net argument and the independence of ζ_0(p), ζ_1(p).
4. Step 2: the maximum principle on D(0,2)∖E; that E is connected with diameter ≥ d/2; the count of Taylor coefficients.
5. (F3) is used for a trajectory starting inside Q(0,R²/4).

## 12. Proposed sheet text
```latex
\textbf{Upper bound for the tail (third pass).} There are absolute constants $c>0$ and $R_0$ such that
\[
\mathbb P\{\ell_z>R\}\le\exp\Bigl(-\frac{c\,R^{4/3}}{(\log R)^3}\Bigr)\qquad(R\ge R_0),
\]
so $\Lambda(R)/R\to\infty$, and $cR^{4/3}(\log R)^{-3}\le\Lambda(R)\le CR^{3/2}(\log R)^{1/4}$ for large $R$.

\emph{Proof in brief.} Put $M=R^{2/3}$. If the part of the curve on which $U>-M$ is longer than $R/2$, then by the Cauchy--Schwarz inequality the travel time is
at least $cR^2/M=cR^{4/3}$, which has probability $e^{-cR^{4/3}}$. Otherwise a connected curve of length $R/2$ lies in $\{U\le-M\}$. If its
diameter is at least $R^{-12}$, the two-constants theorem gives $U\le-cM/\log R$ on a disc of radius $\frac12$, so that about $M/(\log R)^2$ Taylor
coefficients of a translate of $f$ are at most $e^{-cM/\log R}$; this has probability $\exp(-cM^2/(\log R)^3)$. If the diameter is smaller, the length is at most
$1$: after replacing $f$ by its Taylor polynomial of degree $R^{10}$, the length is at most the length of the algebraic curve on which $|\nabla U|$ is
minimal along the level lines of $U$, and Crofton's formula and B\'ezout's theorem apply.

\emph{Still open:} the exact order of $\Lambda(R)$; heuristically $R^{3/2+o(1)}$.
```

## Errata after the audit
Added 21 December 2026, 22:50 PT, by the recorder. The text above is unchanged; no step of the proof is changed. Numbering as in `audit_hostile_A.md`.

**W1 (Sections 6 and 10, credit).** The method of Lemma 4 is that of D. D'Acunto, K. Kurdyka, *Bounding the length of gradient trajectories*, Ann. Polon. Math. 127 (2021), 13–50, DOI 10.4064/ap200527-3-6 (the published version of the preprint mentioned in Section 10). The article of 2006 treats linear projections restricted to algebraic sets.

**W2 (statement).** With M = R^{2/3}log R the same proof gives exp(−cR^{4/3}/log R) (`constructor_A2.md`; checked in `audit_hostile_A.md`, Section 4). A different proof gives exp(−cR^{4/3}(log R)^{−1/3}) (`blind_reconstruction_A.md`; checked in `audit_hostile_B.md`). All these forms are superseded by the bound exp(−cR^{3/2}/log R) of the target `gradient-curve-tail-3`, which is the one on the sheet.

**W3 (small corrections).** In the proof of Lemma 4, "for all but finitely many v" can be replaced by "for almost every v" (Sard's theorem). In Section 8, item 5, read "cost M²/(log R)³" in place of "cost M²/log".

**W4 (Section 10).** The list of the parts of [NSV] that were read is corrected in `constructor_A2.md`.
