**(4.2) Addition to Lemma 4.** The points R+iy_g and ω_±(g)±iR are Lipschitz functions of g: they change by at most C_1sup_{|z|≤3R}|g−g'| if g is replaced by g' (both as in Lemma 4). *Proof.* On the segment g_θ = g+θ(g'−g) the local stable and unstable manifolds are C¹ in θ (stable manifold theorem with parameters), hence so are the crossing points. The derivatives with respect to the direction (g'−g)/sup|g'−g| are bounded uniformly, since the functions in question form a compact family in C³(|z| ≤ 5R/2) (Montel). ∎

## 5. The tree and the family F_t

### 5.1 Parameters
Let 0 < ε < ½ and κ = ε/60. Fix β ≥ 8 so large that γ := 1−4/β satisfies log_2(1/γ) ≤ κ; then γ < 1−2/(0.96β+2) ≤ β_*/α_* for both functions of Section 4. Put ρ = 2^{1/2+κ}. R is a constant depending on β only, large enough for Lemma 4 and for Lemmas 6–8. K = 20. N is large depending on all this. Let L = log N and, with a large constant C_2 = C_2(β,R),
 v_0 = R_1 = C_2√L, R_2 = 2R_1, M = L², T = N^{2/5}, m = ⌈log_2N⌉, ℓ_j = Mρ^j (0 ≤ j ≤ m), v_j = max(v_0, ℓ_j/T) (j ≥ 1), σ = N^{−K/2}.
*Profiles:* h_j is even on [−ℓ_j,ℓ_j], h_j(0) = 0, and for 0 ≤ s ≤ ℓ_j
 h_j'(s) = min{𝔟s, v_j, v_1+(ℓ_j−s)/16} (j ≥ 1), h_0'(s) = min{𝔟s, v_0}.
So −1/16 ≤ h_j'' ≤ 𝔟. Let D_j = Σ_{i≤j}h_i(ℓ_i). As v_i ≤ v_0+ℓ_i/T and ρ ≥ √2,
 (5.1) D_j ≤ Σ_{i≤j}ℓ_iv_i ≤ C(ℓ_jv_0+ℓ_j²/T).

### 5.2 The tree
The *root* is the bar [−ℓ_m,ℓ_m], of level m, centre 0. A bar B of level j is a segment {c_B+u_Bs : |s| ≤ ℓ_j} with centre c_B and direction ±u_B. If j ≥ 1 it has two *children*, bars of level j−1 with centres at the ends c_B±u_Bℓ_j of B and with the direction iu_B (perpendicular to B). So there are 2^{m−j} bars of level j and 2^{m+1}−1 ≥ N bars. Let Γ be the union of the bars, Γ_B the union of B and its descendants. The *height* is H(p) = −D_j+h_j(s) at the point p = c_B+u_Bs of a bar of level j. It is well defined at the centre of a child (h_j(ℓ_j) = D_j−D_{j−1}), −D_j ≤ H ≤ 0 on Γ_B, and H grows from the centre of the root to the leaves. (U will be close to H+const on Γ. So the centre of a bar is a minimum of U along the bar; the bar is a crest; and at the centre of a child C the descending flow leaves C sideways, on one side along the parent.)
 *Bumps.* A bar C that is not the root has one bump, at the point p_C at distance X from c_C on the prolongation of the parent beyond its end c_C. The root has two bumps, at distance X from 0, on both sides, perpendicular to the root.
 *Phases.* For a bar C that is not the root, with parent B, let χ_C : Γ → [0,1] be 1 on Γ_C and at the points of B at distance ≤ R_2 from c_C, linear at the points of B at distances between R_2 and R_2+1, and 0 elsewhere on Γ. For t = (t_C) ∈ [−1,1]^{#}, # = 2^{m+1}−2, let φ_t = σΣ_Ct_Cχ_C; |φ_t| ≤ σ(m+1).

**(5.2) Definition of F_t.** F_t = Σ_BF_B−Σ(bumps), F_B = κ_BM_{c_B,u_B}[∫_{−ℓ_j}^{ℓ_j}e^{(H+iφ_t)(c_B+u_Bs)}k_sds], and the bump of C is κ_C'μe^{(H+iφ_t)(c_C)}k_{p_C}. The unimodular constants are chosen successively from the root such that in the *junction frame* of every C (C not the root, level j, parent B): origin c_C, positive real axis towards c_B, so that C lies on the imaginary axis,
 F_B+F_C−(bump of C) = κe^{(H+iφ_t)(c_C)}M_{c_C,u}G_C,
 G_C(z) = ∫_{−ℓ_j}^{ℓ_j}e^{h_j(v)+iφ_*}k_{iv}(z)dv+∫_0^{2ℓ_{j+1}}e^{h_{j+1}(ℓ_{j+1}−s)−h_{j+1}(ℓ_{j+1})+iφ_*}k_s(z)ds−μk_{−X}(z),
where φ_* = φ_t−φ_t(c_C). In the junction frame of the root (root on the imaginary axis) F_{root}−(2 bumps) = κe^{−D_m}M(∫e^{h_m(v)+iφ_t}k_{iv}dv−B(z)−B(−z)). This is possible because the graph is a tree. (The scalars are irrelevant for U.)

### 5.3 Geometry and the rest
Let ϑ = (1−2ρ^{−2})/(1−ρ^{−2}); since ρ² = 2^{1+2κ}, ϑ ≥ 1−2^{−2κ} ≥ κ. Let L_j = ℓ_j/(1−ρ^{−2}), so L_j = ℓ_j+L_{j−2} (also with ℓ_i := Mρ^i for i < 0). By induction, in the frame of a bar B of level j (centre 0, direction 1):
 (G1) Γ_B ⊂ {|x| ≤ L_j, |y| ≤ L_{j−1}}; (G2) the trees of the two children lie in {x ≥ ϑℓ_j} and {x ≤ −ϑℓ_j}, the trees of the grandchildren in {|y| ≥ ϑℓ_{j−1}},
because ℓ_j−L_{j−2} = ϑℓ_j. By (5.1), and since ℓ_a ≥ L², v_0 = O(√L), T = N^{2/5}, for N large
 (5.3) ½(ϑℓ_{a−1}−2X−3R)² ≥ D_a+3KL for 1 ≤ a ≤ m.
For a point p of a bar B of level j at distance s from c_B define the set O(p) of *own* elements (elements = bars and bumps): (i) if s ≤ R_1: B, its bump(s), its parent; (ii) if j ≥ 1 and s ≥ ℓ_j−R_1: B, the child C at the nearest end, the bump of C; (iii) otherwise only B.

**Lemma 5 (the rest).** Let p ∈ Γ, |z−p| ≤ 3R. The sum over all elements e ∉ O(p) of the ♭ of their terms in F_t is at most N^{−K}e^{H(p)} at z.
*Proof.* The term of a bar e is at most ∫_ee^{H(p')−|z−p'|²/2}|dp'|, that of a bump μe^{H(c_C)−|z−p_C|²/2}. Let p ∈ B, s as above.
 (1) *e is the parent or a bump of B.* Then s > R_1; e lies on the line through c_B perpendicular to B, and has height ≤ H(c_B) ≤ H(p). So the term is ≤ Ce^{H(p)}e^{−(R_1−3R)²/2}.
 (2) *e is a child C of B, or its bump,* at the end at distance r > R_1 from p. As h_j' ≤ v_1+(ℓ_j−·)/16, H(c_C)−H(p) ≤ v_1r+r²/32. For p' ∈ C at distance v from c_C, H(p')−H(c_C) ≤ 𝔟v²/2 and |p−p'|² = r²+v². So the exponent is ≤ v_1r+r²/32+𝔟v²/2−½(√(r²+v²)−3R)² ≤ −r²/5−v²/(4(1+β))+C_{β,R}. The bump of C has distance r+X.
 (3) *All other e.* Let A, of level a ≥ 1, be the lowest bar such that p and e belong to the tree of A, where a bump belongs to the trees that contain the parent of its bar (the bumps of the root to the tree of the root). If A = B, then e is in the tree of a grandchild of B or is the bump of a grandchild, so its distance to B is ≥ ϑℓ_{a−1}. If A ≠ B, then p ∈ Γ_C for a child C of A. If e is in the tree of the other child or is its bump, the distance is ≥ 2ϑℓ_a−X. If e = A or e is the bump of C, then B ≠ C (otherwise we are in (1) or e is own), p lies in the tree of a grandchild of A, and the distance is ≥ ϑℓ_{a−1}, as e lies on the axis of A. If e is a bump of the root A, the distance is ≥ ϑℓ_a. In all cases H ≤ 0 on e and H(p) ≥ −D_a, so by (5.3) the term is ≤ C e^{H(p)}exp(D_a−½(ϑℓ_{a−1}−2X−3R)²) ≤ Ce^{H(p)}N^{−3K}.
 There are at most 8N elements. Choose C_2 large. ∎

**Corollary 6.** In the junction frame of C (level j), F_t = κe^{(H+iφ_t)(c_C)}M(g), with |g−G_*| ≤ N^{−K+1} for |z| ≤ 3R; for the root the same with G_*^0. This holds uniformly in t.
*Proof.* Lemma 5 with p = c_C. In G_C we have φ_* = 0 on C and on the part s ≤ R_2 of the parent, except at distances ≥ ℓ_j−R_2−1 from c_C; h_j(v) = 𝔟v²/2 for 𝔟|v| ≤ v_0 and h_j ≤ 𝔟v²/2 always; h_{j+1}(ℓ_{j+1}−s)−h_{j+1}(ℓ_{j+1}) = −v_1s−s²/32 for s ≤ 16(v_{j+1}−v_1), which is ≥ 8v_0, and is ≤ 0 always. So the difference between G_C and G_* is at most C_{β,R}(e^{−v_0²/(4(1+β))}+e^{−R_2²/4}) ≤ N^{−K}. ∎

## 6. The flow along the arms

Let B be a bar of level j ≥ 1 and C one of its children. *Arm frame:* origin c_B, positive real axis towards c_C; so the arm is 0 ≤ x ≤ ℓ_j, y = 0. We write r = ℓ_j−x and
 A(ζ) = ∫_{−ℓ_j}^{ℓ_j}e^{h_j(s)}k_s(ζ)ds, S(x) = ∂_xU_A(x), 𝓡 = {R ≤ x ≤ ℓ_j−R, |y| ≤ y_β}.
Lemma 1 applies to A. As h_j(x+u)+h_j(x−u) ≥ 2h_j(x)−u²/16, Z_x ≥ ce^{h_j(x)} for |x| ≤ ℓ_j−1; so A♭(ζ) ≥ ce^{h_j(x)} for |y| ≤ y_β.

**Lemma 7 (speed).** For R ≤ x ≤ ℓ_j−R: c_βmin{x, v_j, 1+r} ≤ S(x) ≤ 2v_j; in particular S ≥ c_β. Hence ∫_R^{ℓ_j−R}dx/S(x) ≤ C_β(T+L). The function x ↦ 𝔪(x) = x+S(x) is increasing.
*Proof.* The last claim is 𝔪' = Var_x ≥ 0. By Lemma 1(d), S(x) = E_x[g̃(s)]+O(e^{−r²/4}+e^{−x²/4}), g̃(s) = h_j'(|s|)sgn s, because h_j(ℓ_j)−h_j(x)−r²/2 ≤ v_1r+r²/32−r²/2 ≤ −r²/3 for r ≥ R. Since P_x has the density e^{2xs} > 1 at s relative to −s, E_x[g̃] ≥ 0; so 𝔪(x) ≥ x−1. g̃ is Lipschitz with constant 1 and Var_x ≤ 1+β, so E_x[g̃] ≥ g̃(𝔪(x))−√(1+β). For R−1 ≥ v_1/𝔟 we have g̃(𝔪(x)) ≥ v_1 = 4√(1+β), hence S(x) ≥ 0.7g̃(𝔪(x)). If g̃(𝔪) is 𝔟𝔪 or v_j, the lower bound follows. Otherwise g̃(𝔪) = v_1+(r−S)/16, and S ≥ 0.7(v_1+(r−S)/16) gives S ≥ 0.6(v_1+r/16). The upper bound is g̃ ≤ v_j. The integral is ≤ C_β(∫dx/x+∫dr/(1+r)+ℓ_j/v_j), and ℓ_j/v_j ≤ T. ∎

**Lemma 8 (F_t on an arm).** In 𝓡, in the arm frame and up to a scalar factor, F_t = A(1+q) with q holomorphic, |q| ≤ C_βe^{−R²/5}. Moreover, on the real axis for R_1 ≤ x ≤ ℓ_j−R
 (6.1) −∂_yU_{F_t}(x) = σt_Cw(x)+O(N^{−K+1}), 0 ≤ w(x) ≤ C_β,
where w(x) ≤ N^{−K} for r ≥ 4R_1, and w ≥ c_β on an interval of length ≥ c_β inside {2R_1 < r < 4R_1}.
*Proof.* The factor is chosen such that the phase on the arm is σt_Cχ, χ = χ_C. The own elements of the point x contribute: B, i.e. A(ζ)E_ζ[e^{iσt_Cχ}] (the phases at the other end of B and, for r ≤ R_1, those in the interior of Γ_C far from c_C are negligible, ≤ N^{−2K}); for x ≤ R_1 the parent and the bump(s) of B: their ♭ is ≤ C_βe^{−x²/2} by the formula for P, B(±z) in Section 4, while A♭ ≥ c; for r ≤ R_1 the child C and its bump, with the common phase e^{iσt_C}: their sum is e^{iσt_C}Aq_r, where q_r is real on the real axis (the density on C is even) and |q_r| ≤ C_βe^{v_1r+r²/32−r²/2} ≤ C_βe^{−r²/4}. We use q_r for all x; for r ≥ R_1 it is ≤ N^{−2K}. With Lemma 5,
 1+q = E_ζ[e^{iσt_Cχ}]+e^{iσt_C}q_r+(terms of size C_βe^{−x²/3} if x ≤ R_1)+O(N^{−K+1/2}),
and |E_ζ[e^{iσt_Cχ}]−1| ≤ 2σ. This proves the bound for q. Now let x ≥ R_1. On the real axis
 1+q = e^{iσt_C}{1+q_r−iσt_CE_x[1−χ]}+O(σ²+N^{−K+1/2}), so Im log(1+q) = σt_C(1−E_x[1−χ]/(1+q_r))+O(N^{−K+1/2}),
as σ² = N^{−K}. All functions here are restrictions of holomorphic functions of the band, so we may differentiate, with Cauchy's estimate for the error. As dE_x[χ]/dx = Cov_x(s,χ),
 Im(log(1+q))' = σt_C{Cov_x(s,χ)/(1+q_r)+E_x[1−χ]q_r'/(1+q_r)²}+O(N^{−K+1}/2).
By Lemma 1(c), −∂_yU_{F_t}(x) = Im(𝔪(x)+(log(1+q))') = Im(log(1+q))'. Put w = Cov_x(s,χ)/(1+q_r); it is ≥ 0 because χ is nondecreasing, and ≤ C_β. The other term is ≤ N^{−K}: if r ≤ R_1, then 𝔪(x) ≥ x−1 has distance ≤ R_1+1 to the end, while 1−χ ≠ 0 only at distances ≥ 2R_1, and P_x is sub-Gaussian about 𝔪(x) with parameter 1+β (proof of Lemma 1); if r ≥ R_1, then |q_r'| ≤ N^{−2K+1}.
 *Location.* Let r' = ℓ_j−𝔪(x) = r−S(x), an increasing function of r. χ is not constant only on the segment I_χ of the points at distances in [2R_1,2R_1+1] from the end. At r = 2R_1, r' < 2R_1. At r = 4R_1 the density of P_x lives, up to e^{−c_βL}, where h_j' = v_1+(ℓ_j−s)/16, so S(x) = v_1+(r−S(x))/16+o(1), r' ≥ (16/17)4R_1−v_1−1 ≥ 3.5R_1. So for r ≥ 4R_1 the distance of 𝔪(x) to I_χ is ≥ R_1, and Cov_x(s,χ) ≤ N^{−K}. In between there are points x with |𝔪(x)−(midpoint of I_χ)| ≤ ¼; they form an interval of length ≥ 1/(2(1+β)), as 𝔪' ≤ 1+β. There Cov_x(s,χ) = ½∬(s−s')(χ(s)−χ(s'))dP_xdP_x ≥ c_β, because the density e^{−φ} of P_x has 1/(1+β) ≤ φ'' ≤ 17/16 and hence is ≥ c_β at distance ≤ 1 from its mean. ∎

**Lemma 9 (trajectories on an arm).** There are y_0 ∈ (0,y_β/2) and ϖ_1 > 0, depending on β only, and Λ = Λ(β), such that the following holds for every function f_1 = A(1+q) with q holomorphic in 𝓡, |q| ≤ ϖ_1, U = U_{f_1}, in 𝓡_0 = {R ≤ x ≤ ℓ_j−R, |y| ≤ y_0}.
(a) ½S(x) ≤ ∂_xU ≤ 2S(x); −∂_yU·sgn y ≥ ¼|y| for y_0/4 ≤ |y| ≤ y_0; and −∂²_{yy}U ∈ [¾,C_β].
(b) Let y_1(x) > y_2(x), x ∈ [x',x''], be two descending trajectories in 𝓡_0, as graphs. Then y_1−y_2 does not increase with x, and (y_1−y_2)(x') ≤ e^{Λ(T+L)}(y_1−y_2)(x'').
(c) If f_2 = A(1+q_2) is of the same type and |f_1−f_2| ≤ ω|A| in 𝓡, and y_i(x) are descending trajectories of f_i in 𝓡_0 on [x',x''], then |y_1−y_2|(x') ≤ e^{Λ(T+L)}(|y_1−y_2|(x'')+C_βℓ_jω).
*Proof.* ∂_xU−i∂_yU = 𝔪(ζ)−ζ̄+(log(1+q))', and the derivatives of log(1+q) of orders 1, 2 are ≤ C_βϖ_1 for |y| ≤ y_β/2. By Lemma 1(c), |∂_xU−S| ≤ C_β(y_0²+ϖ_1) ≤ ½S; −∂_yU sgn y ≥ |y|−C_β|y|³−C_βϖ_1; −∂²_{yy}U = 1+Re 𝔪'(ζ)+O_β(ϖ_1) ≥ 1−C_β(y_0²+ϖ_1); |∂²_{xy}U|+|∂_yU| ≤ C_β(y_0+ϖ_1). Choose y_0 and then ϖ_1 small. This gives (a). A trajectory is a graph with dy/dx = Φ(x,y) = ∂_yU/∂_xU, and ∂_yΦ = ∂²_{yy}U/∂_xU−∂_yU∂²_{xy}U/(∂_xU)² lies between −C_β/S(x) and −1/(4S(x)), as S ≥ c_β. The mean value theorem and Lemma 7 give (b). For (c), |Φ_1−Φ_2| ≤ C_βω, and Gronwall's inequality applies. ∎

We fix R so large that |q| ≤ ½ϖ_1 in Lemma 8 and C_β/R ≤ y_0/8 in Lemma 4(c).
