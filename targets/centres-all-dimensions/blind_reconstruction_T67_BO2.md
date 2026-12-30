Curated by Paata Ivanisvili

# Blind reconstruction: N121, BO2 (claims 5-7) and T67 (statements 6, 7)

Start time: Wed Dec 30 04:42:59 AM PST 2026

Not opened: targets/centres-*, n121_T67_*, n121_BO2_*, n121_BO_*, integration/n121*.

| statement | verdict | level |
|---|---|---|
| BO2 Claim 5: |b−o| < (d/(d+1))R | PROVED | 1 |
| BO2 Claim 6: B_d = 1−1/d−((9/8)^{1/3}+o(1))d^{−4/3} | PROVED | 1 |
| BO2 Claim 7: projection lemma | PROVED | 1 |
| T67 Statement 6: d = 10, 11 | PROVED (exact check + interval arithmetic) | 1 |
| T67 Statement 7: lower bounds for large d | PROVED (two exact rational checks) | 1 |

**Notation for Sections 1–3.** o = 0, R = 1; x is a random point of ∂K with the law dS/|∂K|, E its expectation, ν = ν(x) the outer normal; b = E x, z = x−b, V = E|z|². p_j are contact points, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0; T = conv{p_j} ⊂ K, 0 ∈ T. w(x) = ½(1−|x|²) ≥ 0 on K. div_T is the tangential divergence on ∂K.

**(D) Divergence principle.** If ∂K is C² and X is a Lipschitz field on R^d with ⟨X,ν⟩ ≥ 0 on ∂K, then E div_TX ≥ 0, because ∫_{∂K}div_TX dS = ∫_{∂K}H⟨X,ν⟩dS and the mean curvature H (sum of the principal curvatures) is ≥ 0. ⟨X,ν⟩ ≥ 0 holds for X = ψ(x)(x−k(x)) with ψ ≥ 0 and k(x) ∈ K.

## 1. Claim 5

Let first ∂K be C². X = w(x)x (k = 0 ∈ K): div_T(wx) = (d−1)w+⟨∇_Tw,x⟩ = (d−1)w−|x|²+⟨x,ν⟩². With 2w = 1−|x|², (D) gives
 (1) (d+1)E|x|² ≤ d−1+2E⟨x,ν⟩².
Both sides are integrals of continuous functions of (x,ν) against the support measure of K on the normal bundle, which is weakly continuous in K [Schneider, Convex Bodies, 2nd ed., Thm 4.2.1]; approximation by smooth bodies in the unit ball that contain 0 gives (1) for all K.
Since 0 ∈ K ⊂ B(0,1): 0 ≤ ⟨x,ν⟩ ≤ 1, and Eν = 0. So
 (2) E⟨x,ν⟩² ≤ E⟨x,ν⟩ = E⟨x−b,ν⟩ ≤ E|x−b| ≤ V^{1/2}.
Hence |b|² = E|x|²−V ≤ (d−1)/(d+1)+(2/(d+1))V^{1/2}−V ≤ (d−1)/(d+1)+1/(d+1)² = d²/(d+1)², by 2V^{1/2}/(d+1) ≤ V+1/(d+1)².
*Strictness.* Equality in (2) forces |⟨x,ν⟩| ∈ {0,1} and x−b = |x−b|ν with |x−b| = V^{1/2} for almost all x ∈ ∂K. Then ∂K is a sphere with centre b, so K is a ball, b = o and |b| = 0 < d/(d+1). ∎

**Verdict Claim 5: PROVED.**

## 2. Claim 7 (in a form with an extra parameter h ≥ 0; h = 0 is the claim)

For c > 0 D_c is closed, convex and contains B(0,c) (|p_j| = 1). Let
 g_c(y) = max_{q∈D_c}(⟨y,q⟩−½|q|²) = ½|y|²−½dist(y,D_c)².
It is convex and C¹ with ∇g_c = π_c, and 0 ≤ g_c(y) ≤ ½|y|², g_c(y) ≥ c|y|−½c². For h > 0 put Φ_c = (1/h)∫_c^{c+h}g_rdr, χ_c(y) = (1/h)∫_c^{c+h}1_{D_r}(y)dr; for h = 0 put Φ_c = g_c, χ_c = 1_{D_c}.

**Lemma.** *Let E z = 0, E|z|² ≤ σ², 0 < ε ≤ ¼, a = √3σ(1−4ε²)^{−1/2}, h ≥ 0. There are c ∈ [εa,a] and x_0 with E∇Φ_c(z−x_0) = 0 and Eχ_c(z−x_0) ≥ c/a.*

*(i) r ↦ g_r(y) is concave, nondecreasing, and if y ∉ D_r, then limsup_{s→0}s^{−2}(g_{r+s}(y)+g_{r−s}(y)−2g_r(y)) ≤ −1.* Lagrange duality (q = 0 is strictly feasible): g_r(y) = min_{μ≥0}{½|y+Σμ_jp_j|²+rΣμ_j}, a minimum of affine functions of r. Let μ be optimal, q = y+Σμ_jp_j = π_r(y). If y ∉ D_r, some μ_i > 0, and then ⟨q,p_i⟩ = −r. For −r < s ≤ μ_i insert μ−se_i for the parameter r+s:
 g_{r+s}(y) ≤ ½|q−sp_i|²+(r+s)(Σμ_j−s) = g_r(y)+sΣμ_j−½s².
Add this for s and −s.
*(ii)* Let G(c) = min_{x_0}EΦ_c(z−x_0). The minimum exists, since EΦ_c(z−x_0) is finite, convex and ≥ c(|x_0|−E|z|)−½c². At a minimum point x_0(c) the gradient vanishes: E∇Φ_c(z−x_0(c)) = 0 (|∇Φ_c(y)| ≤ |y|). G is concave (minimum of concave functions of c), nondecreasing, and 0 ≤ G(c) ≤ EΦ_c(z) ≤ ½σ².
*(iii)* G(c+s)+G(c−s)−2G(c) ≤ E[Φ_{c+s}+Φ_{c−s}−2Φ_c](z−x_0(c)), and the integrand is ≤ 0. By (i) and Fatou's lemma (twice: for the mean over r and for E) limsup_{s→0}s^{−2}(G(c+s)+G(c−s)−2G(c)) ≤ −E[1−χ_c(z−x_0(c))]. So −G''(c) ≥ E[1−χ_c(z−x_0(c))] at almost every c, and G'(c)−G'(c') ≥ ∫_c^{c'}(−G'')ds for c < c' (one-sided derivatives of a concave function).
*(iv)* Suppose Eχ_c(z−x_0(c)) < c/a for all c ∈ [εa,a]. Then −G''(s) ≥ 1−s/a a.e. on [εa,a], and G' ≥ 0, so G'(c) ≥ (a−c)²/(2a) for c ∈ [εa,a), and G'(c) ≥ a(1−ε)²/2 for c < εa. As G ≥ 0,
 G(a) ≥ εa·a(1−ε)²/2+∫_{εa}^a(a−c)²/(2a)dc = a²(1−ε)²(1+2ε)/6 > a²(1−2ε)(1+2ε)/6 = σ²/2,
a contradiction to G ≤ ½σ². ∎ (The points p_j can be arbitrary unit vectors.)

**Verdict Claim 7: PROVED.**

## 3. Claim 6

Let κ = (9/8)^{1/3}.

**3.1 The numbers c_n; lower bound.** Put h = 1−s, γ = n(1−s)/(n+1), s = θn^{−4/3} with fixed θ > 0. For t = 1−u, 0 ≤ u ≤ s: t−γ = (1/n)(1+O(n^{−1/3})), t^{n−2} = 1+O(n^{−1/3}), (1−t²)^{1/2} = (2u)^{1/2}(1+O(u)). So the left side is (2√2/3)θ^{3/2}n^{−3}(1+O(n^{−1/3})) and the right side (1−s)^n/((n−1)n(n+1)) = n^{−3}(1+O(n^{−1/3})). The left side is larger for θ > θ_0 and smaller for θ < θ_0 (n large), θ_0 = (3/(2√2))^{2/3} = κ. Hence s = (κ+o(1))n^{−4/3} at the solution, c_n = (1−s)n/(n+1), and with n = d−1: c_{d−1} = 1−1/d−(κ+o(1))d^{−4/3}. As B_d ≥ c_{d−1}, only the upper bound for B_d is left.

**3.2 Assumption.** b, o, R are continuous in K, so it is enough to consider smooth K. Fix ε ∈ (0,¼]. Let o = 0, R = 1 and |b| ≥ 1−1/d−κd^{−4/3} (otherwise nothing is to be shown), d → ∞. O(·), o(·) are uniform in K (they may depend on ε). As |b|² = E|x|²−V:
 (3) 2Ew+V = 1−|b|² ≤ 2/d+2κd^{−4/3}. By (1), (2): (d+1)Ew ≥ 1−V^{1/2}.
So V ≤ 2κd^{−4/3}+2/d²+2V^{1/2}/d, V = O(d^{−4/3}), Ew = 1/d+O(d^{−4/3}), and e_0 := E⟨x,ν⟩ ≤ V^{1/2} = O(d^{−2/3}).

**3.3 Cut-offs.** (a) Let 0 ≤ f ≤ 1 have the Lipschitz constant Λ. (D) for X = f w x: (d−1)E[fw] ≥ E[f(|x|²−⟨x,ν⟩²)]−ΛEw ≥ Ef−2Ew−e_0−ΛEw.
(b) (D) for X = min(w,s)x: (d−1)E min(w,s) ≥ P(w<s)−2Ew−e_0. So E(w−s)₊ ≤ (1/d)(P(w ≥ s)+O(d^{−1/3})). With s = L/(2d), P(w ≥ s) ≤ Ew/s ≤ 4/L (d large) and w ≤ 2(w−s) for w ≥ 2s: E[w1_{w≥L/d}] ≤ (2/d)(4/L+O(d^{−1/3})).
(c) Let N = Σλ_jp_j⊗p_j; N ≥ 0, tr N = 1. ⟨x,ν⟩ and ⟨x−p_j,ν⟩ are ≥ 0 and have the mean e_0 (Eν = 0). So E|⟨p_j,ν⟩| ≤ 2e_0 and E|Nν| ≤ 2e_0. With L = d^{1/3} in (b): E[w|Nν|] ≤ (L/d)2e_0+E[w1_{w≥L/d}] = o(1/d).

**3.4 The main field.** Let σ² = max{V,εd^{−4/3}}, a = √3σ(1−4ε²)^{−1/2}, h = ε²a; so a, h are of the exact order d^{−2/3}. Apply the Lemma of Section 2 to z = x−b: we get c ∈ [εa,a], x_0; write Φ = Φ_c, χ = χ_c. Let
 k(x) = (c+h)^{−1}N∇Φ(x−b−x_0).
*k(x) ∈ T:* y' = ∇Φ(·) is a mean of points of D_r, r ≤ c+h, so y' ∈ D_{c+h} and k = Σλ_j(1+⟨y',p_j⟩/(c+h))p_j, a convex combination of the p_j (Σλ_jp_j = 0). *Ek = 0* by the choice of x_0. *Derivative:* ∇Φ is Lipschitz, 0 ≤ D²Φ ≤ I, and D²Φ ≥ χI a.e., since g_r = ½|y|² on D_r. χ has the Lipschitz constant 1/h, because χ(y) depends only on max_j(−⟨y,p_j⟩).
Replace Φ by a mollification Φ^τ and let τ → 0 at the end; then k ∈ T, 0 ≤ D²Φ^τ ≤ I, D²Φ^τ ≥ (χ−τ/h)I, Ek → 0. On ∂K
 div_Tk = (c+h)^{−1}(tr(N D²Φ^τ)−⟨D²Φ^τν,Nν⟩) ≥ (c+h)^{−1}(χ−τ/h−|Nν|).
(D) for X = w(x−k), with ⟨∇_Tw,x−k⟩ = −|x|²+⟨x,k⟩+⟨x,ν⟩⟨x−k,ν⟩ ≤ −1+2w+⟨x,k⟩+2⟨x,ν⟩ and E⟨x,k⟩ = ⟨b,Ek⟩+E⟨z,k⟩ ≤ o_τ(1)+V^{1/2}, gives for τ → 0
 (d+1)Ew ≥ 1−V^{1/2}−2e_0+(c+h)^{−1}(E[wχ]−E[w|Nν|]).
By 3.3(a) with Λ = 1/h: E[wχ] ≥ (1/d)(Eχ−o(1)), since Ew/h = O(d^{−1/3}). By 3.3(c), Eχ ≥ c/a and c/(c+h) ≥ 1−ε:
 (4) (d+1)Ew ≥ 1+(1−ε−o(1))/(da) (the errors O(d^{−2/3}) are o(1/(da))).

**3.5 End.** By (4), V ≥ σ²−εd^{−4/3} and 1/a = (1−4ε²)^{1/2}/(√3σ):
 Ew+½V ≥ 1/d+A/(√3d²σ)+½σ²−½εd^{−4/3}−o(d^{−4/3}), A = (1−ε)(1−4ε²)^{1/2}−o(1).
min_{σ>0}(β/σ+½σ²) = (3/2)β^{2/3}, and with β = A/(√3d²) this is (3/2)3^{−1/3}A^{2/3}d^{−4/3} = κA^{2/3}d^{−4/3}. So 1−|b|² = 2Ew+V ≥ 2/d+2(κA^{2/3}−ε/2−o(1))d^{−4/3}, and |b| ≤ 1−½(1−|b|²) ≤ 1−1/d−(κA^{2/3}−ε/2−o(1))d^{−4/3}. ε is arbitrary, so B_d ≤ 1−1/d−(κ−o(1))d^{−4/3}. ∎

**Verdict Claim 6: PROVED.**

## 4. T67 Statement 7

**4.1 Reduction to the plane.** Let L ⊂ ℝ² be a convex polygon with the edge E = [−a,a]×{0}, a > 0, contained in {y ≥ 0}, max_Ly = H, and f(x) = max{1−t : x ∈ (1−t)E+tL}, the concave function on L whose hypograph is the hull of E×{1} and L×{0}. For ε > 0 let K_ε = {(x,z) ∈ L×ℝ^{d−2} : |z| ≤ εf(x)}; it is convex and K_ε → L. So diam K_ε → diam L, R(K_ε) → R(L), s(K_ε) → s(L), and s(L) does not depend on the dimension of the space (h_L(u) = h_L(Pu) for the projection P to the plane; so ∫h_L(u)u du is a constant times the planar integral, and one-point sets L show that the normalised formula is the same); for a polygon s(L) = Σ(exterior angle/2π)·vertex. The centroid of K_ε is the centroid of L with the density f^{d−2}. The part |z| = εf of ∂K_ε has the density f^{d−3}(1+ε²|∇f|²)^{1/2}, f is Lipschitz, and the rest (over ∂L) has a relative measure O(ε); so c(∂K_ε) → centroid of L with the density f^{d−3}.
With g_p = height of the centroid for the density f^p, s = height of s(L), both statements for g (p = d−2) and for c(∂K) (p = d−3) follow from
 (5) diam L ≤ 1, s−g_p > ½−1/(p+3) for all p ≥ 5; (6) R(L) ≤ 1, s−g_p > 1−2/(p+3) for all p ≥ 7
(p+3 = d+1 resp. d; d ≥ 7, 8 in the first case, d ≥ 9, 10 in the second).

**4.2 Formula for g_p.** Let A = |L|, M = ∫_Ly. {f ≥ 1−t} = (1−t)E+tL has the width 2a(1−t)+tℓ(y') at the height ty' (ℓ = width of L), so its area is 2at(1−t)H+t²A and its first moment at²(1−t)H²+t³M. Integrating with p(1−t)^{p−1}dt (Beta integrals):
 g_p = (paH²+3M)/((p+3)(A+paH)), (p+3)g_p = H+(3M−AH)/(A+paH).
If 3M > AH, (p+3)g_p is decreasing in p. *One p is enough:* let s > ½ [s > 1] and let (5) [(6)] hold for p_0. With q_p = (p+3)g_p−1 [−2] the claim is s−½ > q_p/(p+3) [s−1 > q_p/(p+3)]. For p ≥ p_0 this is trivial if q_p ≤ 0, and otherwise q_p/(p+3) ≤ q_{p_0}/(p_0+3).

**4.3 The two polygons.** (A) Trapezoid with the vertices (±3/53,0), (±25/53,45/53): its diagonals have the length 1, the other distances are < 1. s = (45/53)(½+arctan(22/45)/π) ≥ 0.547422, g_5 = 765/4558 = 0.16784, s−g_5−3/8 ≥ 0.00458.
(B) Hexagon with the vertices (±15/113,−112/113), (±280/449,351/449), (±12/37,35/37) on the unit circle. Heights are measured from the bottom edge: y_1 = 351/449+112/113, y_2 = 35/37+112/113, s = y_2/2+(y_1δ_1−(y_2−y_1)δ_2)/π, tan δ_1 = (280/449−15/113)/y_1, tan δ_2 = (280/449−12/37)/(y_2−y_1). s ≥ 1.065102, g_7 ≤ 0.263498, s−g_7−4/5 ≥ 0.0016.
`n121_T67_BO2_blind_code/s7_exact.py` checks these inequalities, 3M > AH and the distances in exact rational arithmetic (arctan and π between partial sums of alternating series; all assertions hold). ∎

**Verdict Statement 7: PROVED** (computer part: a finite check of two inequalities with rational numbers).

## 5. T67 Statement 6 (d = 10, 11)

This is a sharper form of my proof of S4 (d ≥ 12) in `n121_higher_blind_reconstruction.md`, Section 2 (cited as [H]); it is a different way than the hint.

**5.0 Setting ([H] 1.0, 1.1, 2.0).** n = d−1, α = √(2/π), G a standard Gaussian vector, w_K the width function, κ = (d−2)/(2dα); W/γ_d = E w_K(G)/α. Let o = 0, R = 1, p_j ∈ K contact points, Σλ_jp_j = 0. Let c(∂K) ≠ 0, e its direction, h = h_K(e), k = h_K(−e), b = h+k, D = E w_K(G)−αb > 0, and c_e the height of c(∂K) above the lowest point of K in the direction e. The statement is equivalent to
 (7) (c_e−((d−1)/d)b)+½(h−k) < κD.
Put γ = 1.36, c_* = γα = 1.0851…, r = κ−1/(2c_*) = ((d−2)/(2d)−1/(2γ))/α (0.04054… for d = 10, 0.05194… for d = 11). (7) is the sum of
 (A) E w_K(G) ≥ α(h+k)+c_*(h−k) if h > k (every dimension); so ½(h−k) ≤ D/(2c_*) in all cases;
 (B) c_e−((d−1)/d)b < rD (d = 10, 11).

**5.1 Proof of (A).** *Step 1 (duality function).* Let F be linear between the following points and beyond the last ones:
 y > 0: F(0+) = 1, F(0.2) = 1.52, F(0.5) = 1.77, F(1) = 2, F(2.5) = 4.31, slope 1.51 beyond 2.5;
 y < 0: F(0−) = 0.95, F(−0.2) = 0.83, F(−0.82) = 1.64, F(−1.12) = 2.24, slope −2.48 beyond −1.12.
 (C) mF(a)+aF(−m) ≤ (a+m)(max(1,a)+m) for all a, m > 0.
On each of the 20 boxes of linearity the difference of the two sides is a quadratic polynomial; `s6_dual_exact.py` computes its minimum exactly (rational numbers): all are ≥ 0. A mean-zero distribution is a mixture of δ_0 and of two-point distributions {a,−m} with the weights m/(a+m), a/(a+m). So for X > 0 and real a_j ≠ 0 with Σλ_ja_j = 0: Σλ_jXF(a_j/X) ≤ max(X,max a_j)−min a_j.
*Step 2.* Let z be a unit vector, K' = conv(K∪{z}). With X = |⟨z,G⟩|, a_j = sgn⟨z,G⟩·⟨p_j,G⟩ we get E w_{K'}(G) ≥ αΣλ_jΨ(⟨p_j,z⟩), αΨ(τ) = 2E[XF(Y/X); X > 0], X, Y standard normal with correlation τ. Let y_i be the break points of F, s_i half of the jump of F' at y_i. F is a combination of 1, y, sgn y, |y−y_i|, and 2E[X;X>0] = α, 2E[Y;X>0] = 2E[X sgn Y;X>0] = ατ, 2E[|Y−y_iX|;X>0] = α(1−2τy_i+y_i²)^{1/2}. So
 Ψ(τ) = 0.975−0.46τ+Σs_i((1−2τy_i+y_i²)^{1/2}−|y_i|), Ψ(±1) = F(±1) = 2.
*Step 3.* Let ρ(m) = (2(1+γ²)−2(γ²−1)m)^{1/2}; ρ is decreasing and concave, ρ(1) = 2.
 (E) (aΨ(−m)+mΨ(a))/(a+m) ≥ ρ(m) for all a, m ∈ (0,1], and Ψ(0) = 2.3933… ≥ ρ(0) = 2.3872… .
`s6_psi_iv.cpp` proves (E) with interval arithmetic: 597 cells outside of the corner square [15/16,1]²; in the corner Ψ' ≥ 1.18 > (γ²−1)·16/15 on [−1,−15/16], Ψ ≥ 2 on [15/16,1] (the term s_i(2−2τ)^{1/2} of y_i = 1 dominates, checked by the program) and ρ(m)−2 ≤ ½(γ²−1)(1−m), which gives (E). With m_z = max_j(−⟨p_j,z⟩) ∈ [0,1] the decomposition into two-point distributions gives
 E w_{K'}(G) ≥ αρ(m_z).
*Step 4 (from z to e).* Let x ∈ K, ⟨x,e⟩ = h > k, ϱ = |x| ≤ 1, z = x/ϱ, ⟨z,e⟩ = cos θ, k = cos ϑ (θ,ϑ ∈ [0,π/2]). As h_K ≥ 0, E w_K ≥ E w_{K'}−(1−ϱ)α. With A = α+c_*, B = c_*−α it remains to show αρ(m_z) ≥ (1−ϱ)α+Aϱcos θ−Bcos ϑ. The right side is affine in ϱ. ϱ = 0: it is ≤ α, and ρ ≥ 2. ϱ = 1: h > k gives θ < ϑ. Every p_j has an angle ≥ ϑ with −e, hence ≥ χ := ϑ−θ with −z; so m_z ≤ cos χ, and
 Acos θ−Bcos(θ+χ) ≤ (A²+B²−2ABcos χ)^{1/2} ≤ (A²+B²−2ABm_z)^{1/2} = αρ(m_z). ∎

**5.2 Proof of (B): reduction.** Scale b = 1; heights are measured from the lowest point 0 of K, (1,y_0) is a highest point, ℓ = (1+|y_0|²)^{1/2}; a, P, ω, q = (P/c_n)^{1/(n−1)}: sections as in [H] 1.0; J_±, J⁰ as in [H] 1.1, 1.2. Let x_1 = 1−1/d, w(x) = d(1−x)−1, N = ∫_{∂K}(1−d(1−x_e))dS = d|∂K|(c_e−(d−1)/d). To show: N < drD|∂K|.
*Upper bounds for N.* [H] (2) gives N ≤ d|K| = d∫a. [H] (9) (all d ≥ 3) gives N ≤ −∫wP+d∫_{x_1}^1(2x^{−n}−1)a dx+(ℓ−1)d∫_{x_1}^1(x−x_1)P dx. Take (1−s) times the first and s times the second one, s = 1/10 for d = 10, s = 1/5 for d = 11.
*Lower bound for D.* D = E[J_+(|t|)+J_−(|t|)]. The two points 0 and (1,y_0) give E J_−(|t|) ≥ E J⁰(|t|) = ½α(ℓ−1). For 0 < u ≤ 1, as in [H] (13): J_+(τ) ≥ E(h_{A(1−u)−y_0}(G')−τu)₊ ≥ E(|G'|q(1−u)−τu)₊ (Jensen over the directions of G', q ≤ ω). So D ≥ ½α(ℓ−1)+X_0,
 X_0 = sup_{0<u≤1}uΓ_0(q(1−u)/u), Γ_0(σ) = E(σ|G'|−|t|)₊.
*Combination.* With a ≤ qP/n, |∂K| ≥ ∫P, P = c_nq^{n−1}:
 (drD|∂K|−N)/c_n ≥ 𝓣+(ℓ−1)d∫_0^1q^{n−1}(½rα−s(x−x_1)⁺)dx, 𝓣 = ∫_0^1q^{n−1}{drX_0+sw−K_2(x)q}dx,
 K_2(x) = (d/n)(1−s) for x ≤ x_1 and (d/n)(1−s+s(2x^{−n}−1)) for x > x_1.
The second term is ≥ 0: ∫q^{n−1}(τ_d−(x−x_1)⁺)dx ≥ 0 for τ_d = n∫_{x_1}^1(x−x_1)x^{n−1}dx ([H] 4.4), and ½rα > sτ_d (0.0161 > 0.0035; 0.0207 > 0.0064). So (B) follows from 𝓣 > 0.

**5.3 Two parameters ([H] 4.5).** Let ϱ = q(x_1)/x_1 > 0, q̂ = q/ϱ, χ = X_0/ϱ. Concavity of q gives ϱx ≤ q ≤ ϱ(d−1)(1−x) on [0,x_1] and ϱ(d−1)(1−x) ≤ q ≤ ϱx on [x_1,1]; the definition of X_0 gives q̂(1−u) ≤ V(u) = (u/ϱ)Γ_0^{−1}(χϱ/u). V increases in u and χ and decreases in ϱ. As ∫_0^1wx^{n−1}dx = 0,
 𝓣/ϱ^n = ∫_0^1[q̂^{n−1}(drχ−K_2q̂)+s(q̂^{n−1}−x^{n−1})w/ϱ]dx.
For fixed x the integrand is z^{n−1}(k_1−k_2z)+const, z = q̂(x), k_2 > 0; on an interval its minimum is attained at an end point. Let T̂(ϱ,χ) be the integral of the minimum over the admissible z (between x and min{(d−1)(1−x),V(1−x)} for x ≤ x_1, between (d−1)(1−x) and min{x,V(1−x)} for x ≥ x_1).
 **(P)** *For d = 10 and d = 11, T̂(ϱ,χ) > 0 for all ϱ > 0, χ ≥ 0 for which all these intervals are nonempty.*
If χ ≥ (d−1)E_n, then V ≥ χ/E_n ≥ d−1 is not active and T̂ increases in χ; so χ ≤ (d−1)E_n is enough. `s6_profile_iv.cpp` (interval arithmetic, outward rounding) covers ϱ ∈ (0,∞) by 302 intervals (two end cells (0,0.002], [50,∞)) and χ ∈ [0,(d−1)E_n] by at least 100, bisected if necessary; on each cell it computes a lower Riemann sum of T̂ with all monotone quantities at the unfavourable end. In the end cell ϱ ≤ 0.002 the top layer is written in the variable u/ϱ, in which V does not depend on ϱ; for ϱ ≥ 50 the terms with w/ϱ are ≥ 0 and are omitted. Result: d = 10: 30566 cells, d = 11: 30200 cells, no exception; every admissible cell has a lower bound > 10^{−6} (d = 11: > 0.027). ∎

So (B) and (7) hold for d = 10 and d = 11. *Why d = 10 is the limit of this method:* for thin cones (c_e−(d−1)/d)/D → 1/(dE_n) = 0.0342… (d = 10), and this must be < r; for d = 9 r = 0.0266 < 0.0405.

**5.4 Best possible.** The bodies K_ε = conv({e,−e}∪{(1−ε²)^{1/2}e+y : y ⊥ e, |y| ≤ ε}) of [H] 2.3: W → 2γ_d, |c(∂K_ε)−o| → (d−2)/d.

**5.5 Independent numerical tests (no part of the proof).** Ψ by direct quadrature agrees with the formula to 7 digits. Minimising (E w_K−α(h+k))/(α(h−k)) over configurations in R³ gave 1.404 (the lemma has 1.36). For 6000 random bodies of revolution in each dimension the inequalities [H] (2), (9) and (B) hold; the smallest value of r−(c_e−(d−1)/d)/D is 0.0063 (d = 10) and 0.0225 (d = 11), which is r−1/(dE_n), the value for thin cones; the quotient of the two sides of Statement 6 was < 1 (largest value 0.9999, near the segment).

**Verdict Statement 6: PROVED** (computer part: an exact rational check of (C), interval arithmetic for (E) and (P)).

## 6. Files and end

Folder `n121_T67_BO2_blind_code/` (own code): `s7_exact.py` (Section 4.3; rational numbers), `s6_dual_exact.py` (condition (C); rational numbers), `s6_psi_iv.cpp` ((E); interval arithmetic), `s6_profile_iv.cpp` ((P); interval arithmetic; run `./s6_profile_iv 10 1 10 300` and `./s6_profile_iv 11 1 5 300`, about 20 seconds each), `iv.h` (interval class with outward rounding), outputs `*.out`. [H] = `n121_higher_blind_reconstruction.md` is my own earlier report; from it Section 5 uses 1.0–1.3 (inequality (2)), 4.1 (inequality (9)), 4.4, 4.5 and 2.3, all of them valid for every d ≥ 3.
What is taken from the input without proof: B_d ≥ c_{d−1} and the uniqueness of c_n with the stated monotonicity (only in Claim 6).

End time: Wed Dec 30 06:00:02 AM PST 2026
