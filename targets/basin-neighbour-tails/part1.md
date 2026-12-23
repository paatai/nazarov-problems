Curated by Paata Ivanisvili

(Superseded by `targets/neighbour-tail-lower`, which proves the stronger bound without epsilon. Kept only as a sketch.)

# N066: P{N_z ≥ N} ≥ exp(−N^{7/5+ε}). A tree of crests with N finely tuned near-connections

Target `basin-neighbour-tails`. Constructor A. Started Tuesday 22 December 2026, 02:35 PT; the text was not completed.

**STATUS: unfinished sketch, not checked, nothing here is claimed.**

---

## 1. Claims

> **Notation.** ξ_0, ξ_1, … independent standard complex Gaussian variables (density π^{−1}e^{−|u|²}); f(z) = Σξ_kz^k/√k!; 𝒵_f its zero set; U = log|f| − ½|z|². A *gradient curve* is a maximal trajectory of dZ/dτ = −∇U(Z) in ℂ∖𝒵_f. B(a) = {a} ∪ {z : the gradient curve through z ends at a} is the basin of a ∈ 𝒵_f. Two basins are neighbours if they share a boundary gradient curve; N_z is the number of basins that are neighbours of the basin containing z. (Its law does not depend on z.)
>
> **Theorem A.** For every ε > 0 there is N_0(ε) with P{N_z ≥ N} ≥ exp(−N^{7/5+ε}) for all N ≥ N_0(ε) and z ∈ ℂ.
@@CLAIMS@@

## 2. Claim ledger
@@LEDGER@@

## 3. Conventions and bars

The letter N is the number in Theorem A; it is large, depending on ε. C, c > 0 are absolute constants, C_β, c_β depend only on β, etc.; they may change. For an entire g ≢ 0 let g♭(z) = |g(z)|e^{−|z|²/2}, U_g = log g♭; off the zeros
 (3.1) ∂_xU_g − i∂_yU_g = g'/g − z̄, ΔU_g = −2.
k_w(z) = e^{zw̄−|w|²/2}, k_w♭(z) = e^{−|z−w|²/2}. For c ∈ ℂ, |u| = 1: (M_{c,u}g)(z) = g(ū(z−c))e^{zc̄−|c|²/2}; U_{M_{c,u}g} is U_g moved by z ↦ c+uz; compositions of such maps are again such maps up to unimodular constants; M_{s,1}k_{s'} = k_{s+s'} for real s, s', and M_{0,u}k_s = k_{us}; the law of f is invariant ([NSV], Lemmas 2.4–2.6). "Descending" and "ascending" refer to the flows of −∇U and ∇U. At a nondegenerate saddle the Hessian has eigenvalues β' > 0 and −(β'+2), as ΔU = −2.
**(F1)** ([Iva], Lemma "NS", a.s. facts.) Almost surely: *if s_1,…,s_n are saddles of U such that s_k has one descending separatrix ending at a and the other one at b_k, where b_1,…,b_n are distinct and different from a, then B(a) has at least n neighbours.*

**Lemma 1 (bars).** Let β ≥ 4, 𝔟 = β/(1+β), I ⊂ ℝ a compact interval, h ∈ C¹(I) with h' Lipschitz and −1/16 ≤ h'' ≤ 𝔟 a.e. Put A(ζ) = ∫_Ie^{h(s)}k_s(ζ)ds, Z_x = ∫_Ie^{h(s)−(s−x)²/2}ds, and let E_x, Var_x refer to the probability density Z_x^{−1}e^{h(s)−(s−x)²/2} on I. There is y_β ∈ (0,1) such that for x ∈ ℝ, |y| ≤ y_β, ζ = x+iy:
(a) |A(ζ)| ≥ ½A(x) > 0;
(b) 𝔪 = A'/A is holomorphic there, 𝔪(x) = E_x[s], 𝔪'(x) = Var_x(s) ∈ [0,1+β], and |𝔪^{(k)}(ζ)| ≤ C_β for k = 1, 2, 3; more generally, for a bounded measurable φ, E_ζ[φ] := ∫_Iφe^hk_s(ζ)ds/A(ζ) satisfies |E_ζ[φ]| ≤ 2 sup|φ|;
(c) ∂_xU_A−i∂_yU_A = 𝔪(ζ)−ζ̄, so |∂_yU_A(ζ)+y(1+Var_x(s))| ≤ C_β|y|³ and |∂_xU_A(ζ)−∂_xU_A(x)| ≤ C_βy²;
(d) ∂_xU_A(x) = E_x[h'(s)]−[e^{h(s)−(s−x)²/2}]_{∂I}/Z_x.
*Proof.* The density is e^{−φ} with φ'' ≥ 1−𝔟 = 1/(1+β). So Var_x ≤ 1+β (Brascamp–Lieb; elementary in dimension one). The same holds for the tilted densities, hence (log E_xe^{w(s−𝔪(x))})'' ≤ 1+β and E_xe^{w(s−𝔪(x))} ≤ e^{(1+β)w²/2} for real w. So |E_xe^{w(s−𝔪(x))}−1| ≤ E_x[e^{|w||s−𝔪|}−1−|w||s−𝔪|] ≤ C|w|²(1+β) ≤ ½ for complex |w| ≤ c/√(1+β). Since k_s(x+w) = k_s(x)e^{ws}, A(x+w) = A(x)E_xe^{ws}. So log(A(x+w)/A(x))−w𝔪(x) is holomorphic and bounded for |w| ≤ c/√(1+β). This gives (a) and (b) with Cauchy's estimates; |E_ζφ| ≤ sup|φ|·A(x)/|A(ζ)|. (c) is (3.1) with Taylor's formula in y; 𝔪 is real on ℝ. (d): ∫_I(h'(s)−(s−x))e^{h−(s−x)²/2}ds = [e^{h−(s−x)²/2}]_{∂I}, and ∂_xU_A(x) = E_x[s]−x. ∎

## 4. The junction

Fix β ≥ 4 and put v_1 = 4√(1+β), μ = 1/(100(1+β)), X = X_β ≥ 6 with e^{X²/2} ≥ 200(1+β), x_1 = 1/√(1+β),
 C(z) = √(2π(1+β))e^{−(1+β)z²/2} = ∫_ℝe^{𝔟v²/2}k_{iv}(z)dv, P(z) = ∫_0^∞e^{−v_1s−s²/32}k_s(z)ds, B(z) = μk_{−X}(z) = μe^{−Xz−X²/2},
 **G_* = C+P−B**, and for the root **G_*^0(z) = C(z)−B(z)−B(−z)**.
C is a bar on the imaginary axis with a minimum of U at its centre 0; P is the end of a second bar on the positive real axis; −B produces a zero on the left. All are real on the real axis. Let U = U_{G_*}.

**Lemma 2 (real axis).** (a) G_* has exactly one real zero b_* ; it is simple, b_* ∈ (−X,0), and G_* > 0 on (b_*,∞). (b) There is x_* ∈ (0,x_1) with U_x > 0 on (b_*,x_*) and U_x < 0 on (x_*,∞). (c) x_* is a nondegenerate saddle; U_{xy}(x_*) = 0, U_{yy}(x_*) = β_* ≥ 0.96β, U_{xx}(x_*) = −α_*, α_* = β_*+2.
For G_*^0 the same holds with x_* = 0, a second zero a_*^0 = −b_*^0 ∈ (0,X), and U_x < 0 on (0,a_*^0).
*Proof.* Integration by parts gives P'−xP = 1−v_1P−P'/16. So for real x
 (4.1) G_*U_x = G_*'−xG_* = −(2+β)xC+[1−v_1P−P'/16]+(X+x)B =: Ψ(x).
*x ≤ 0:* G_*' = −(1+β)xC+P'+XB > 0. G_*(0) ≥ P(0)−B(0) > 0, since P(0) ≥ 1/v_1−17/(16v_1³) and B(0) ≤ μe^{−18}. G_*(−X) ≤ 1+1/(v_1+X)−μe^{X²/2} < 0. So there is one zero b_*, and U_x = G_*'/G_*−x > 0 on (b_*,0].
*x ≥ 0:* B(x) ≤ B(0) < P(0) ≤ P(x), so G_* ≥ C > 0. On [0,x_1] all three terms of Ψ decrease strictly (xe^{−(1+β)x²/2} increases up to x_1; P, P' increase; X(X+x) > 1). Ψ(0) = P'(0)+XB(0) > 0, because 1−v_1P(0) = (17/16)P'(0). Ψ(x_1) ≤ −(2+β)√(2π/e)+1+10^{−6} < 0. For x ≥ x_1, Ψ(x) ≤ 1−v_1P(x_1)−P'(x_1)/16+(X+x)B(x). With V = v_1−x_1 and ϱ = v_1^{−2} ≤ 1/80: V = v_1(1−4ϱ), P(x_1) = ∫_0^∞e^{−Vs−17s²/32}ds ≥ V^{−1}−17/(16V³), so v_1P(x_1) ≥ (1+4ϱ)(1−1.18ϱ) ≥ 1+2.7ϱ, while (X+x)B(x) ≤ 7Xμe^{−X²/2} < ϱ/100. So Ψ < 0 on [x_1,∞). This proves (b).
(c) U_{xy} = 0 on the axis by symmetry. U_{xx}(x_*) = Ψ'(x_*)/G_*(x_*) ≤ −(2+β)(1−(1+β)x_*²)C(x_*)/G_*(x_*), as the other terms of Ψ' are negative. From Ψ(x_*) = 0 we get (2+β)x_*C(x_*) ≤ P'(0)+XB(0)+10^{−6}ϱ ≤ 1.01ϱ, so (1+β)x_*² ≤ 10^{−4}; and G_* ≤ C+P with P(x_*)/C(x_*) ≤ 0.11/(1+β) ≤ 0.022. So U_{xx}(x_*) ≤ −0.977(2+β), β_* = −2−U_{xx}(x_*) ≥ 0.977β−0.05 ≥ 0.96β.
For G_*^0 = C−2μe^{−X²/2}cosh(Xx) on ℝ: it is even, decreasing for x > 0, positive at 0 and negative at X; and U_{xx}(0) = G''(0)/G(0)−1 ≤ −(1+β)−1. ∎

**Lemma 3 (the strip).** Let G be G_* or G_*^0, z = x+iy, |x| ≤ x_1. Then G ≠ 0 and U_x = −(2+β)x+Re ℛ, U_y = βy−Im ℛ with ℛ holomorphic, real on ℝ, |ℛ(z)| ≤ 0.27x_1e^{−(1+β)y²/4}·C and |ℛ| ≤ 0.27x_1. Consequently: ∇U points strictly into {|x| < x_1/2} at its boundary points, and U_y·sgn y ≥ (β−1)|y| for |x| ≤ x_1/2. The ascending separatrices of x_* are graphs x = ω_*(y) over y ≥ 0 and over y ≤ 0, with |ω_*(y)| ≤ min(x_1/2, C_β/|y|).
*Proof.* Since C = G_*−P+B, G_*' = −(1+β)zC+P'+XB gives G_*'/G_* = −(1+β)z+ℛ, ℛ = [(1+β)z(P−B)+P'+XB]/G_*, and (3.1) gives the formulas for U_x, U_y. On the strip |P(z)| ≤ P(x) ≤ (v_1−x_1)^{−1} ≤ 0.264x_1, |P'(z)| ≤ (0.264x_1)², |B| ≤ μe^{X−X²/2} (negligible), and |C(z)| ≥ √(2π(1+β))e^{−1/2}e^{(1+β)y²/2} ≥ 1.52x_1^{−1}e^{Y²/2}, Y = |y|/x_1. So |G_*| ≥ 1.46x_1^{−1}e^{Y²/2}. The numerator is at most 0.264(1+Y)+0.015, because (1+β)|z|x_1 ≤ 1+Y. As (1+Y)e^{−Y²/2} ≤ 1.34, |ℛ| ≤ 0.27x_1, with the additional decay stated. (For G_*^0: the same with P = 0 and terms with B(±z), which are negligible.) At |x| = x_1/2, −U_xsgn x ≥ (2+β)x_1/2−0.27x_1 > 0. For |x| ≤ x_1/2 Cauchy's estimate in a disc of radius x_1/2 gives |ℛ'| ≤ 0.54, so |Im ℛ| ≤ 0.54|y|. The upper ascending separatrix starts at x_* ∈ (0,x_1/2) in a vertical direction. It cannot leave the strip and has U_y > 0, so it is a graph over y ≥ 0. Along it dω_*/dy = U_x/U_y, hence d|ω_*|/dy ≤ −|ω_*|/y+C_βe^{−y²} for y ≥ 1, i.e. (y|ω_*|)' ≤ C_βye^{−y²}. ∎

**Lemma 4 (perturbation and passing).** Let G be G_* or G_*^0, and 0 < γ < β_*/α_*. For every R ≥ R_β there are ϖ, δ_*, C_1 > 0, depending on β, γ, R only, such that the following holds for every g, holomorphic in |z| ≤ 3R with η := sup_{|z|≤3R}|g−G| ≤ ϖ.
(a) In |z| < 2R, U_g has a saddle s_g with |s_g−x_*| ≤ C_1η, and a simple zero b_g with |b_g−b_*| ≤ C_1η. One descending separatrix of s_g, the *left* one, stays in |z| < 2R and ends at b_g.
(b) G = G_*: the other descending separatrix, the *right* one, stays in |z| < 2R until it crosses the line {x = R}, at a point R+iy_g with |y_g| ≤ C_1η. G = G_*^0: the right one ends at a simple zero a_g, |a_g−a_*^0| ≤ C_1η; and the disc D(a_*^0,1/C_1) lies in the basin of a_g.
(c) The ascending separatrices of s_g cross {y = R} and {y = −R} at points ω_±+iR, ω_±−iR with |ω_±| ≤ C_β/R, and stay in |x| ≤ x_1 before.
(d) *Passing.* If a descending trajectory of g crosses {y = R} at ω_++δ+iR with 0 < δ ≤ δ_* (or {y = −R} at ω_−+δ−iR), then it stays in |z| < 2R until it crosses {x = R} at a point of distance ≤ C_1δ^γ from R+iy_g (G = G_*), or it ends at a_g (G = G_*^0).
*Proof.* On the compact set 𝒦 = {|x| ≤ x_1, |y| ≤ R+1} ∪ {dist(z,[b_*,R+1]) ≤ r} (with a_*^0+r in place of R+1 for the root), r small, G vanishes only at b_* (and a_*^0), and ∇U_g → ∇U_G in C² away from these points as η → 0, with differences O(η). (a), (b) without the bounds for the errors, and (c) follow from Lemmas 2, 3, the stable manifold theorem with parameters, continuous dependence of trajectories on compact time intervals, and the fact that a small disc around a simple zero is attracting, uniformly under small perturbations (|z−a|² has derivative ≤ −1 along the flow). s_g, b_g, a_g depend on g in a Lipschitz way by the implicit function theorem.
 *(b), the bound for y_g.* Since G is real on ℝ, ∂_yU_G = 0 there. Let Q = {|x−x_*| ≤ r_0, |y| ≤ r_0} with r_0 so small that −∇U_G has a derivative that differs from diag(α_*,−β_*) by at most a small ε_1 on Q; for small ϖ the same holds for g with 2ε_1. On the local unstable manifold of s_g the descending flow satisfies d|y|/dτ ≤ −½β_*|y|+Cη, and |y| ≤ C_1η at s_g; so |y| ≤ Cη on it in Q. From Q to {x = R} the separatrix needs a bounded time, and Gronwall's inequality gives |y_g| ≤ C_1η.
 *(d)* By the stable manifold theorem the local stable and unstable manifolds of s_g in Q are graphs x = w_s(y), y = w_u(x), with slopes ≤ ε_1 if r_0 and ϖ are small. Put ξ = x−w_s(y), ζ = y−w_u(x) and let (F_1,F_2) = −∇U_g. Then dξ/dτ = Φ(x,y), Φ = F_1−w_s'(y)F_2, which vanishes for x = w_s(y) by invariance; so by the mean value theorem in x, dξ/dτ = aξ with |a−α_*| ≤ Cε_1. Likewise dζ/dτ = −bζ with |b−β_*| ≤ Cε_1. A trajectory that crosses {y = R} at distance δ from the stable manifold reaches Q after a bounded time with 0 < ξ ≤ C_1δ, ξ ≥ δ/C_1 (Gronwall's inequality in both directions). It leaves Q through the right side at a time τ with ξ ≥ r_0/2, so τ ≥ (α_*+Cε_1)^{−1}log(r_0/(2C_1δ)), and there |ζ| ≤ 2r_0e^{−(β_*−Cε_1)τ} ≤ C_1'δ^γ, if ε_1 is small. From there it follows the right separatrix for a bounded time. ∎
