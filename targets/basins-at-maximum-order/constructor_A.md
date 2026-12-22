Curated by Paata Ivanisvili

# N067(b): the order of −log P⁰{M ≥ m} is m. The factor log m can be removed

Target `basins-at-maximum-order`. Constructor A. Started Tuesday 22 December 2026, 03:52 PT; this version 04:36 PT.

**Status: PROVED (awaiting hostile audit and blind reconstruction); a complete answer to N067(b).** For the number M of basins that meet at a typical local maximum of U, e^{−Cm} ≤ P⁰{M ≥ m} for all m ≥ 1. The upper bound P⁰{M ≥ m} ≤ Ce^{−cm} was proved before in this project (`targets/basin-counts-chains`, Theorem 2; hostile audit and blind reconstruction passed) and is only quoted. So −log P⁰{M ≥ m} is of exact order m. The heuristic argument of the earlier report for the order m log m is refuted: a crest can branch at an arbitrarily small cost (Section 4). Not claimed: the existence of the limit of −(1/m) log P⁰{M ≥ m}, numerical constants, part (a) (solved elsewhere), N066.

---

## 1. Claims

> **Notation.** ξ_0, ξ_1, … independent standard complex Gaussian variables (density π^{−1}e^{−|u|²}); f(z) = Σξ_kz^k/√k!; 𝒵_f its zero set; U = log|f| − ½|z|². A *gradient curve* is a maximal trajectory of dZ/dτ = −∇U(Z) in ℂ∖𝒵_f; it starts at p if Z → p backwards in time and terminates at p if Z → p forwards. B(a) = {a} ∪ {z : the gradient curve through z terminates at a} is the basin of the zero a. For a local maximum p of U, M(p) is the number of zeros a with p in the closure of B(a), and A(p) is the set of points whose gradient curve starts at p. The local maxima form a stationary point process of intensity 1/(3π); P⁰ is its Palm probability: P⁰{M ≥ m} = 3π·E #{p ∈ [0,1)² local maximum of U : M(p) ≥ m}, and in the same way for A(p). |·| is the area.
>
> **Theorem 1.** There is an absolute constant C with P⁰{M ≥ m} ≥ e^{−Cm} for all integers m ≥ 1.
>
> **Corollary 2** (with the known upper bound). There are absolute constants C, c > 0 with e^{−Cm} ≤ P⁰{M ≥ m} ≤ Ce^{−cm} for all m ≥ 1, and e^{−Ca} ≤ P⁰{|A(p)| ≥ a} ≤ Ce^{−ca} for all a ≥ 1.
>
> **Theorem 3 (cheap branching; deterministic).** For all h ∈ [1,3] and δ > 0 there is a real polynomial p such that J(z) = e^{z²/2} + e^{−h−z²/2} + p(z²) and u = log|J| − ½|z|² satisfy: |u(x)| + |u'(x)| ≤ δe^{−x²/4} for real x, while y ↦ u(iy) equals (1/n)log(e^{−ny²}+e^{−nh}) + O(δe^{−y²/4}) for some n = n(δ); this main term decreases from about 0 at y = 0 to −h as |y| → ∞.

So a side crest whose level is lower by h is attached to a flat crest of level 0, and the disturbance of the main crest is as small as we like, for fixed h.

## 2. Claim ledger
| Claim | Tag |
|---|---|
| Theorem 1 | [proved], Sections 3–8 |
| Corollary 2, lower bounds | [proved], Section 8 |
| Corollary 2, upper bounds | [proved], from Theorem 2 of `targets/basin-counts-chains` (accepted there) and Fact (F3) |
| Theorem 3 | [proved], Section 4 |
| Numerical picture of the junction (`code_A/side_junction.txt`) | [numerical], not used |
| m log m as the true order (heuristic of the earlier report) | [refuted] |

## 3. Conventions and facts

C, c > 0 are absolute constants that may change from line to line. C_Q, c_Q > 0 depend only on the parameter Q of Section 5 (and on the polynomials chosen there, which depend only on Q). "Q large" means Q ≥ Q_0 with an absolute Q_0.

**(F1)** For an entire g ≢ 0 let g♭(z) = |g(z)|e^{−|z|²/2} and U_g = log g♭. Off the zeros of g,
 (3.1) ∂_xU_g − i∂_yU_g = g'/g − z̄, ΔU_g = −2.
Let k_w(z) = e^{zw̄−|w|²/2}; then k_w♭(z) = e^{−|z−w|²/2}. For c ∈ ℂ, |u| = 1 let (M_{c,u}g)(z) = g(ū(z−c))e^{zc̄−|c|²/2}. Then (M_{c,u}g)♭(z) = g♭(ū(z−c)), so U_{M_{c,u}g} is U_g moved by z ↦ c+uz; M_{c,u}M_{c',u'} = κM_{c+uc',uu'} with κ = e^{−i Im(ūcc̄')} independent of g; M_{s,1}k_{s'} = k_{s+s'} for real s, s'; M_{0,u}k_s = k_{us}. The law of f is invariant under all M_{c,u} ([NSV], Lemmas 2.4–2.6).
**(F2)** For g = Σg_kz^k/√k! let ‖g‖² = Σ|g_k|² = π^{−1}∫(g♭)²dA. If 𝒮 = −𝒮 is a measurable set of entire functions and ‖F‖ < ∞, then P{f−F ∈ 𝒮} ≥ e^{−‖F‖²}P{f ∈ 𝒮}. (In ℂ^N: ∫_𝒮π^{−N}e^{−|x+a|²}dx = e^{−|a|²}∫_𝒮cosh(2Re⟨x,a⟩)π^{−N}e^{−|x|²}dx; let N → ∞.) Šidák's inequality: for centred jointly Gaussian real variables X_i, P{|X_i| ≤ c_i for all i} ≥ ΠP{|X_i| ≤ c_i}; it extends to countable families.
**(F3)** Almost surely all zeros are simple, all critical points are nondegenerate, every basin has area π, and the basins cover ℂ up to a null set ([NSV], Theorem 1.2, Lemma 7.2). For such f, *M(p) ≥ |A(p)|/π for every local maximum p.* Indeed, almost every z ∈ A(p) lies in a basin B(a), z ≠ a; the gradient curve through z lies in B(a) and starts at p, so p is in the closure of B(a). Hence A(p) is covered up to a null set by M(p) basins of area π.

**Lemma 1 (bars).** Let I ⊂ ℝ be a compact interval, g : I → ℝ Lipschitz with |g'| ≤ 1/10, and b(ζ) = (2π)^{−1/2}∫_Ie^{−g(s)}k_s(ζ)ds. For x ∈ I let E_x be the expectation for the probability density proportional to e^{−g(s)−(s−x)²/2} on I. There is an absolute y_0 ∈ (0,1/8) such that for ζ = x+iy with D = dist(x,∂I) ≥ 4 (x ∈ I) and |y| ≤ y_0:
(a) b(ζ) ≠ 0 and ce^{−g(x)} ≤ b♭(ζ) ≤ Ce^{−g(x)};
(b) −∂_yU_b(ζ)·sgn y ≥ (9/10)|y|;
(c) ρ := b'/b − ζ is holomorphic near ζ and real on the real axis, ∂_xU_b − i∂_yU_b = ρ+2iy, and |ρ(ζ)+E_ζ[g']| ≤ Ce^{−D²/3}, where E_ζ[φ] = ∫_Iφe^{−g−(s−ζ)²/2}ds/∫_Ie^{−g−(s−ζ)²/2}ds and |E_ζ[φ]| ≤ 2E_x|φ|.
*Proof.* Since ζs−s²/2 = ζ²/2−(s−ζ)²/2, b(ζ) = (2π)^{−1/2}e^{ζ²/2}W(ζ), W(ζ) = ∫_Ie^{−g(s)−(s−ζ)²/2}ds = e^{y²/2}Z_xE_x[e^{i(s−x)y}], Z_x = ∫_Ie^{−g−(s−x)²/2}ds. As |g(s)−g(x)| ≤ |s−x|/10 and D ≥ 4, Z_x is comparable with e^{−g(x)} and E_x|s−x| ≤ 2. So |E_xe^{i(s−x)y}| ≥ 1−2|y| ≥ ½ for |y| ≤ ¼. With |e^{ζ²/2}|e^{−|ζ|²/2} = e^{−y²} this proves (a) and |E_ζ[φ]| ≤ 2E_x|φ|. Next, b'/b = ζ+W'/W, W' = ∫_I(s−ζ)e^{−g−(s−ζ)²/2}ds = −∫_Ig'e^{−g−(s−ζ)²/2}ds−[e^{−g(s)−(s−ζ)²/2}]_{∂I}. This gives (c); the formula for ∇U_b is (3.1), as b'/b−ζ̄ = ρ+ζ−ζ̄. For (b): b'/b is real on the real axis with (b'/b)'(x) = Var_x(s) ≥ 0, and |b'/b(ζ)−x| ≤ C for |y| ≤ ¼ (for D ≥ 3), so its derivatives are bounded for |y| ≤ 1/8, and Im(b'/b)(x+iy) = y·Var_x(s)+O(|y|³). By (3.1) −∂_yU_b = Im(b'/b)+y. ∎

## 4. The side junction

**Lemma 2 (weighted approximation).** Let 0 < β < β', let φ be holomorphic in {|Im X| < β'}, real on ℝ, with |φ(X)| ≤ C_φe^{−|Re X|/2}. For all c_0, τ > 0 there is a real polynomial p with |p(X)−φ(X)| ≤ τe^{c_0|Re X|} for |Im X| ≤ β.
*Proof.* Let S = {|Im X| ≤ β} and let 𝔅 be the Banach space of continuous functions ψ on S with ψ(X)e^{−c_0|Re X|} → 0 as |X| → ∞, with the norm sup_S|ψ|e^{−c_0|Re X|}. It contains φ and all polynomials. If φ is not in the closure of the polynomials, then by the Hahn–Banach and Riesz theorems there is a complex measure λ on S with ∫e^{c_0|Re X|}d|λ| < ∞, ∫X^kdλ = 0 for k = 0, 1, …, and ∫φdλ ≠ 0. The function Φ(ζ) = ∫e^{iζX}dλ(X) is holomorphic for |Im ζ| < c_0, because |e^{iζX}| ≤ e^{β|Re ζ|+|Im ζ||Re X|} on S; and Φ^{(k)}(0) = i^k∫X^kdλ = 0. So Φ ≡ 0. Let φ̂(ξ) = (2π)^{−1}∫_ℝφ(x)e^{−iξx}dx. Shifting the line of integration, |φ̂(ξ)| ≤ C'e^{−β''|ξ|} for a β'' ∈ (β,β'). Hence φ(X) = ∫φ̂(ξ)e^{iξX}dξ converges absolutely and uniformly on S, and by Fubini's theorem ∫φdλ = ∫φ̂(ξ)Φ(ξ)dξ = 0, a contradiction. Finally replace p by ½(p(X)+conj p(X̄)). ∎

(That polynomials are dense for the weight e^{−c|x|} on ℝ is the classical borderline case of Bernstein's problem.)

Let n ≥ 2 be an integer, h ∈ [1,3], Ω_n = {z : |Im z²| ≤ 1/n}, and
 (4.1) T_h(z) = e^{z²/2}(1+e^{−n(z²+h)})^{1/n} = e^{−h−z²/2}(1+e^{n(z²+h)})^{1/n} (principal branches),
which is holomorphic in {|Im z²| < π/n} ⊃ Ω_n, because e^{ζ} is not in (−∞,−1] if |Im ζ| < π. The two expressions agree on the real axis, hence everywhere.

**Lemma 3.** (a) |T_h(z)| ≥ (1/40)e^{|Re z²|/2} on Ω_n.
(b) Let u = log|T_h|−½|z|² and z = x+iy ∈ Ω_n. Then −x·u_x ≥ 0 and −y·u_y ≥ 0. If x²−y² ≥ −h, then −u_y sgn y ≥ ¾|y|. If x²−y² ≤ −h+1/(2n), then −u_x sgn x ≥ ½|x|.
(c) For every τ > 0 there is a real polynomial p_h with |p_h(z²)−φ_h(z)| ≤ τe^{|Re z²|/8} on Ω_n, φ_h(z) := T_h(z)−e^{z²/2}−e^{−h−z²/2}.
*Proof.* Let X = z² = ξ+iη, E = e^{n(ξ+h)}, φ = nη = 2nxy, |φ| ≤ 1. (a) |1+e^{−n(X+h)}| ≥ 1+cos(1)/E, so |T_h| ≥ 0.7·max(e^{ξ/2},e^{−h−ξ/2}) ≥ 0.7e^{−3}e^{|ξ|/2}. (b) From (4.1), (log T_h)' = z−2zσ, σ = 1/(1+e^{n(X+h)}), so by (3.1) u_x = −2Re(zσ), u_y = −2y+2Im(zσ). With 𝒟 = |1+Ee^{iφ}|² = 1+2E cosφ+E², σ = (1+E cosφ−iE sinφ)/𝒟, hence
 Re(zσ) = [x(1+E cosφ)+yE sinφ]/𝒟, −y+Im(zσ) = −[y(E²+E cosφ)+xE sinφ]/𝒟.
As sin φ has the sign of xy, y sinφ has the sign of x, and x sinφ has the sign of y. So u_x has the sign of −x and |u_x| ≥ 2|x|(1+E cosφ)/𝒟; u_y has the sign of −y and |u_y| ≥ 2|y|(E²+E cosφ)/𝒟. Here cosφ ≥ cos 1 ≥ 0.54 and 𝒟 ≤ (1+E)². If ξ ≥ −h, then E ≥ 1 and (E²+0.54E)/(1+E)² ≥ 1.54/4 ≥ 3/8. If ξ ≤ −h+1/(2n), then E ≤ e^{1/2} and (1+0.54E)/(1+E)² ≥ 1.89/7.02 ≥ ¼ (it decreases in E). (c) As a function of X, φ_h is e^{X/2}(1+e^{−n(X+h)})^{1/n}−e^{X/2}−e^{−h−X/2}, real on ℝ. For Re X → +∞ it is −e^{−h−X/2}+O(e^{(1/2−n)Re X}), for Re X → −∞ it is −e^{X/2}+O(e^{(n−1/2)Re X}), uniformly for |Im X| ≤ β'' < π/n. So Lemma 2 applies with β = 1/n and c_0 = 1/8. ∎

*Proof of Theorem 3.* Take J with p = p_h. On the real axis J = T_h+(p_h(z²)−φ_h), u(x) = (1/n)log(1+e^{−n(x²+h)})+log(1+(p_h−φ_h)/T_h), and |(p_h−φ_h)/T_h| ≤ 40τe^{−3x²/8} on Ω_n, with derivative ≤ Cn(1+|x|)τe^{−3x²/8} on the axis (Cauchy's estimate in a disc of radius c/(n(1+|x|))). On the imaginary axis u(iy) = (1/n)log(e^{−ny²}+e^{−nh})+O(τe^{−3y²/8}) by (4.1). First choose n large, then τ small. ∎

## 5. The tree of crests

### 5.1 Parameters
Q is an even integer, large. Put
 q = Q²/4, K = 2q = Q²/2, n = ⌈8 log Q⌉, θ = 1/(8q) = 1/(2Q²), θ_1 = θ/n², τ = Q^{−4}, ϖ = n^{−4}, λ = Q^{−3/2}, ℋ = {1.4, 1.5, …, 2.6}.
For h ∈ ℋ let p_h be the polynomial of Lemma 3(c) with these n and τ. Choose R = R(Q) ≥ 10 with e^{−R²/20} ≤ τ and |p_h(z²)|e^{−|z|²/2} ≤ e^{−|z|²/4} for |z| ≥ R−1, h ∈ ℋ. Finally Δ is an integer, Δ ≥ Δ_0(Q) ≥ 10R, chosen last. Let
 ℓ_j = ΔQ^{j+1} (j ≥ −1), R_0 = Δ, R_j = ℓ_{j−2} = ΔQ^{j−1} (j ≥ 1), μ_j = 1/(2ℓ_j), ε_j = e^{−Δ}ℓ_j^{−2}, s_{j,i} = (4i−2)R_j (j ≥ 1, 1 ≤ i ≤ q).
Note 4qR_j = ℓ_j, so the points s_{j,i} divide [0,ℓ_j] evenly: s_{j,1} = 2R_j, the spacing is 4R_j, and s_{j,q} = ℓ_j−2R_j. Also R_{j−1} ≤ R_j.

### 5.2 The tree
Let J ≥ 1. The *root* is the bar [−ℓ_J,ℓ_J], of level J, with *centre* 0; its *junctions* are the points c = ±s_{J,i}, with direction u_c = ±1 (away from the centre). Every other bar B has a level j ∈ {0,…,J−1}, a *foot* c_B and a direction u_B, B = c_B+u_B[0,ℓ_j]; if j ≥ 1 its junctions are c = c_B+u_Bs_{j,i}, with direction u_c = u_B. At every junction c of a bar of level j ≥ 1 there start two bars of level j−1 with foot c and directions ±iu_c, the *children*. So a bar of level j ≥ 1 has K children (the root 2K), and there are n_j = 2K^{J−j} bars of level j < J. The bars of level 0 are the *leaves*. Let Γ be the union of all bars, and Γ_B the union of B and of its descendants. By the *position* s of a point of B we mean its distance to the foot (to the centre for the root).

**(5.1) Levels.** Let η_j(v) = e^{−|v|}1_{|v| ≤ R_j} and
 G_j(s) = ∫_0^s[μ_j+θ_1η_j(v)+θΣ_{i≤q}η_j(v−s_{j,i})]dv (no last sum if j = 0), G^{root}(s) = ∫_0^s[μ_J+θΣ_iη_J(v−s_{J,i})]dv.
These functions increase, G_j(ℓ_j) ≤ ½+θ_1+2qθ ≤ 1, and their slopes are ≤ μ_j+θ ≤ 1/10; the supports of the terms are disjoint. The *amplitude* on the root is A(s) = e^{2.5J−G^{root}(|s|)}; on a bar B of level j < J it is A(s) = a_Be^{−G_j(s)} with a_B = A(c_B)e^{−h}, where A(c_B) is the amplitude of the parent at the foot, and h = h_c ∈ ℋ is chosen for the junction c = c_B (the same h for both children) such that
 (5.2) e^{2.5j} ≤ a_B ≤ e^{2.5j+0.1}.
This is possible, successively from the root: if the parent has level j+1 and satisfies (5.2) (or is the root), then x := log A(c)−2.5j ∈ [1.5,2.6], and [x−0.1,x] contains an element of ℋ. So on all bars of level j the amplitude is between e^{2.5j−1} and e^{2.5j+0.1}. (This is where levels are kept from spreading.)

**(5.3) The function F.** F = Σ_BF_B+Σ_cP_c, F_B = κ_BM_{c_B,u_B}[(2π)^{−1/2}∫_0^{ℓ_j}A(s)k_sds] (for the root: F_B = (2π)^{−1/2}∫_{−ℓ_J}^{ℓ_J}A(s)k_sds), P_c = κ_cA(c)M_{c,u_c}[p_{h_c}(z²)], with unimodular κ_B, κ_c. By (F1) we can choose them successively, starting with κ = 1 for the root, such that at every junction c (on the bar B of level j, with children B_±)
 (5.4) F_B+F_{B_+}+F_{B_−}+P_c = κ_cA(c)M_{c,u_c}Λ_c, Λ_c = b+V+p_{h_c}(z²),
 b(z) = (2π)^{−1/2}∫_{I_c}e^{−g(s)}k_s(z)ds, V(z) = (2π)^{−1/2}e^{−h_c}∫_{−ℓ_{j−1}}^{ℓ_{j−1}}e^{−G_{j−1}(|v|)}k_{iv}(z)dv,
with g(s) = G_j(s_c+s)−G_j(s_c) on I_c = [−s_c,ℓ_j−s_c] if B is not the root (s_c = position of c), and g(s) = G^{root}(|s_c+s|)−G^{root}(s_c) on I_c = [−s_c−ℓ_J,ℓ_J−s_c] for the root. So in the frame of c (coordinates z = x+iy, the actual point is c+u_cz) the *main* bar lies on the real axis with the direction +x away from the foot, and the two children on the imaginary axis. We have
 (5.5) |g'| ≤ 1/10; g'(s) = μ_j+θη_j(s) for |s| ≤ R_j, so g is odd there; g' ≥ μ_j on [−2R_j,2R_j]∩I_c; |g(s)| ≤ θ+μ_j|s| for |s| ≤ R_j; |g| ≤ 1.
(Neighbouring junctions have distance 4R_j, and the foot term lives on positions ≤ R_j, that is at distance ≥ R_j from s_{j,1}.)

### 5.3 Separation
**(G1)** In the frame of a bar B of level j < J (foot 0, direction 1): Γ_B ⊂ [0,ℓ_j]×[−ℓ_{j−1},ℓ_{j−1}] if j ≥ 1, and Γ_B = [0,ℓ_0]×{0} if j = 0. **(G2)** If j ≥ 1 (B may be the root), then the junctions of the children of B, and all Γ_{B'} for grandchildren B' of B, have distance ≥ R_{j−1} to the axis of B.
*Proof.* (G1) by induction: the tree of a child with foot s_{j,i} occupies |y| ≤ ℓ_{j−1} and |x−s_{j,i}| ≤ ℓ_{j−2} = R_j (|x−s_{j,i}| = 0 if j = 1), and 2R_j ≤ s_{j,i} ≤ ℓ_j−2R_j. (G2): for j ≥ 2 the junctions of a child have height ≥ s_{j−1,1} = 2R_{j−1} over the axis of B, and the tree of a grandchild extends from there by at most ℓ_{j−3} = R_{j−1} (by 0 if j = 2) in the direction of the axis of the child. ∎

Call *elements* the bars and the junctions (a junction carries the function P_c). For z on a bar B of level j, with position s, define the set O(z) of its *own* elements:
 (i) B has level j ≥ 1 and R_j ≤ |s| ≤ ℓ_j−R_j: O(z) = {B, c, the two children at c}, c the nearest junction of B (so |s−s_c| ≤ 2R_j);
 (ii) B is not the root and s ≤ R_j: O(z) = {B, the foot c of B, the parent, the sibling at c};
 (iii) B is a leaf and Δ ≤ s ≤ ℓ_0−Δ, or B is the root and |s| ≤ R_J: O(z) = {B}.

**Lemma 4.** Let e ∉ O(z), and let a be the level of the lowest bar A such that Γ_A contains z and e. Then a ≥ max(j,1) and dist(z,e) ≥ R_{a−1}.
*Proof.* Case A = B. Then j ≥ 1 (for a leaf, e = B is own). If e is a junction of B or a child at a junction c', then dist(z,e) is the distance of the positions, which is ≥ R_j in (ii), (iii), and ≥ 2R_j in (i), as c' is not the nearest junction. All other e have distance ≥ R_{j−1} by (G2).
 Case A ≠ B. Then z ∈ Γ_C for a child C of A. If z ∈ C and s ≤ R_{a−1} (case (ii), j = a−1), the elements A, the foot c of C and the sibling C' at c are own. Every other junction of A, and every tree of a child at another junction, has horizontal distance ≥ 4R_a−R_a from z in the frame of A; the elements of Γ_{C'} other than C' have height ≥ R_{a−1} on the other side of A by (G2). If z ∈ C and s > R_{a−1}, or z ∈ Γ_C∖C, then z has height ≥ R_{a−1} over the axis of A (by (G2) in the second case). So the distance of z to A, to the junctions of A and to all children's trees on the other side is ≥ R_{a−1}. A tree of a child C'' on the same side has horizontal distance ≥ 4R_a−2R_a. ∎

**Lemma 5 (the rest).** Let z_0 ∈ Γ be on a bar of level j, with amplitude A(z_0), and let F^{rest} be the sum of F_B, P_c over the elements not in O(z_0). Then (F^{rest})♭(z) ≤ ε_jA(z_0) for |z−z_0| ≤ 1, if Δ ≥ Δ_0(Q).
*Proof.* If D is the distance of z to a segment, then |z−p|² ≥ D²+|p−p_0|² for its points p (p_0 the nearest one), so a bar B' contributes at most max_{B'}A·e^{−D²/2}. A junction at distance D ≥ R contributes at most A(c)e^{−D²/4}. Elements of Γ_A, A of level a, have amplitude ≤ e^{2.5a+0.1}, and A(z_0) ≥ e^{2.5j−1}. Γ_A has at most C_Q^{a+1} elements. By Lemma 4 the sum is at most A(z_0)Σ_{a≥max(j,1)}C_Q^{a+1}e^{2.5a+2}e^{−(R_{a−1}−1)²/4}. Here R_{a−1} ≥ ΔQ^{max(a−2,0)}, and the double exponential decay in a beats C_Q^{a+1}e^{2.5a}2^aℓ_a² ≤ C_Q'^{a+1}Δ² for Δ ≥ Δ_0(Q), so that the a-th term is ≤ 2^{−a}ε_a. ∎

**(5.6) Standing assumption on f.** From now on f is an entire function with (f−F)♭(z) ≤ ε_je^{2.5j−1} whenever dist(z,B) ≤ 1, B a bar of level j. By Lemma 5, in the frame of a junction c, f = κ_cA(c)M_{c,u_c}(Λ_c+r) with r holomorphic and r♭ ≤ 2ε at the distance ≤ 1 of a point z_0 for which c and the two arms are own: here ε = ε_j near the main bar (case (i)) and ε = ε_{j−1} near a child (case (ii)); note that A(z_0) ≤ A(c)·e^{1}, which we absorb by writing r♭ ≤ Cε.
## 6. The local picture

Fix a junction c on a bar of level j ≥ 1, its frame, h = h_c, and put Λ = Λ_c+r = b+V+p_h(z²)+r as in (5.4), (5.6). U_Λ = log|Λ|−½|z|² is U_f in the frame of c, up to a constant. φ_h is as in Lemma 3(c), and
 w(t) = ϖ/(1+min(t,R)) (t ≥ 0).
If |x| ≤ R and |y| ≤ 3w(|x|), then |Im z²| ≤ 6ϖ ≤ 1/(4n), and the disc of radius 1/(16n(1+|x|)) around z lies in Ω_n; similarly with x and y exchanged. We use Cauchy's estimates in these discs, and in discs of radius y_0/2 (y_0 from Lemma 1) if |z| ≥ R.

**Lemma 6 (main bar).** Let z = x+iy, |x| ≤ 2R_j, dist(x,∂I_c) ≥ R_j (for the root also: position s_c+x ≥ R_J), |y| ≤ 2w(|x|). Then Λ(z) ≠ 0,
 −¼ ≤ ∂_xU_Λ(z) ≤ −c(μ_j+θe^{−|x|}) < 0, and −∂_yU_Λ(z)·sgn y ≥ ½|y| if |y| ≥ ½w(|x|).
*Proof.* By Lemma 1(a) and (5.5), b♭ ≥ c for |y| ≤ y_0. Write Λ = b(1+ω), ω = (V+p_h(z²)+r)/b. We claim that
 (6.1) |ω| ≤ Cδ_0e^{−x²/5}+Cε_j, δ_0 = θ_1+μ_{j−1}+τ+e^{−n/2},
on the discs mentioned above. Write V+p_h(z²) = (V−e^{−h−z²/2})+(p_h(z²)−φ_h)+(T_h−e^{z²/2}). *First term:* since e^{−z²/2} = (2π)^{−1/2}∫_ℝk_{iv}(z)dv, its ♭ is at most (2π)^{−1/2}∫|1−e^{−G_{j−1}(|v|)}1_{|v|≤ℓ_{j−1}}|e^{−(x²+(y−v)²)/2}dv ≤ Ce^{−x²/2}(θ_1+μ_{j−1}+e^{−Δ²/4}), because G_{j−1}(v) ≤ θ_1+μ_{j−1}v for v ≤ R_{j−1}. *Second term:* ♭ ≤ τe^{|x²−y²|/8−(x²+y²)/2} ≤ Cτe^{−3x²/8}. *Third term:* |(1+ζ)^{1/n}−1| ≤ |ζ| for |ζ| ≤ ½, and Re(z²+h) ≥ x²+¾; so ♭ ≤ e^{−y²}e^{−n(x²+3/4)}. If |x| ≥ R, we use instead V♭ ≤ Ce^{−x²/2}, |p_h(z²)|♭ ≤ e^{−x²/4} ≤ τe^{−x²/5}. This proves (6.1). By Cauchy's estimate, for |y| ≤ 2w(|x|),
 (6.2) |ω'| ≤ Cnδ_0e^{−x²/8}+C_Qε_j.
Next, let ρ = b'/b−z. By (5.5), E_x[g'] ≥ c(μ_j+θe^{−|x|}) and, for |y| ≤ y_0, |E_z[g']| ≤ C(μ_j+θe^{−|x|}): for |x| ≥ R_j−1 the terms with θ are ≤ e^{−R_j+1} ≤ μ_j, and values of g' at a distance ≥ R_j from x contribute at most e^{−R_j²/3} ≤ ε_j (g' may be negative there for the root). By Lemma 1(c) and Cauchy's estimate |ρ(z)−ρ(x)| ≤ C|y|(μ_j+θe^{−|x|})+C|y|ε_j. So −Re ρ(z) ≥ c(μ_j+θe^{−|x|}) for |y| ≤ 2ϖ. As ∂_xU_Λ−i∂_yU_Λ = ρ+2iy+ω'/(1+ω), it remains to compare: Cnδ_0e^{−x²/8} ≤ C'nδ_0e^{−|x|}, and nδ_0 ≤ C(θ/n+n/(ΔQ)+nQ^{−4}) is ≤ θ times a constant that is as small as we like (Q large, then Δ large); C_Qε_j ≤ cμ_j/10 by the choice of ε_j. This gives the bounds for ∂_xU_Λ. Finally Lemma 1(b) gives −∂_yU_Λ sgn y ≥ 0.9|y|−2|ω'|, and 2|ω'| ≤ w(|x|)/10: indeed Cnδ_0(1+|x|)e^{−x²/8} ≤ Q^{−3/2} ≤ n^{−4}/40, and C_Qε_j ≤ ϖ/(40(1+R)). ∎

**Lemma 7 (child, near the main bar).** Let z = x+iy, ϖ/2 ≤ |y| ≤ 2, |x| ≤ 3ϖ, and U_T = log|T_h|−½|z|². Then Λ(z) ≠ 0 and |∇(U_Λ−U_T)| ≤ λ. Hence ∂_xU_Λ sgn x ≤ λ and ∂_yU_Λ sgn y ≤ λ; if x²−y² ≥ −h, then −∂_yU_Λ sgn y ≥ ½|y|; if x²−y² ≤ −h, then −∂_xU_Λ sgn x ≥ ½|x|−λ.
*Proof.* On Ω_n∩{|x| ≤ 1, |y| ≤ 3} write Λ = T_h(1+ω), ω = [(b−e^{z²/2})+(V−e^{−h−z²/2})+(p_h(z²)−φ_h)+r]/T_h. By Lemma 3(a) T_h♭ ≥ (1/40)e^{−min(x²,y²)} ≥ c. As before, (b−e^{z²/2})♭ ≤ (2π)^{−1/2}∫|1−e^{−g(s)}1_{I_c}|e^{−((x−s)²+y²)/2}ds ≤ C(θ+μ_j+e^{−Δ²/4}), and the other terms are bounded as in Lemma 6. So
 (6.3) |ω| ≤ Cδ_1, δ_1 = θ+θ_1+μ_j+μ_{j−1}+τ+ε_{j−1}, and |ω^{(k)}| ≤ C_kn^kδ_1 at the points z of the lemma, k ≤ 3,
since |Im z²| ≤ 12ϖ ≤ 1/(4n). As nδ_1 ≤ Cn/Q² ≤ λ/C, the first claim follows, and the others from Lemma 3(b), as λ ≤ ϖ/100. ∎

**Lemma 8 (axis of the child).** Let 1 ≤ |y| ≤ R_{j−1} and ν(y) = μ_{j−1}+θ_1e^{−|y|}. Then −∂_yU_Λ(iy)·sgn y ≥ cν(y).
*Proof.* By symmetry let y > 0. Let 𝒩(y) = Λ(iy)e^{−y²/2}, so U_Λ(iy) = log|𝒩(y)|. We compute the four terms; γ denotes a standard real Gaussian variable.
 *Main bar.* b(iy)e^{−y²/2} = e^{−y²/2}(2π)^{−1/2}∫_{I_c}e^{−g(s)+isy−s²/2}ds. As g is odd on [−R_j,R_j], this is e^{−y²}+e_2(y)+ie_3(y)+(tails), e_2 = e^{−y²/2}E[(cosh g(γ)−1)cos(yγ)1_{|γ|≤R_j}], e_3 = −e^{−y²/2}E[sinh g(γ)·sin(yγ)1_{|γ|≤R_j}]. From |g(s)| ≤ θ+μ_j|s| we get |e_2|+|e_2'| ≤ C(θ+μ_j)²(1+y)e^{−y²/2} and |e_3|+|e_3'| ≤ C(θ+μ_j)(1+y)e^{−y²/2}. The tails and their derivatives are ≤ Ce^{−R_j²/3} ≤ ε_{j−1}. *(The point is that the slope of the main bar acts on the child only in second order.)*
 *Polynomial.* p_h(−y²)e^{−y²/2} = φ_h(iy)e^{−y²/2}+e_4(y), |e_4|+|e_4'| ≤ Cnτ(1+y)e^{−3y²/8} (Lemma 3(c) and Cauchy's estimate in the variable X = z², radius 1/(2n)).
 *Child.* V(iy)e^{−y²/2} = e^{−h}(1−m(y)), 1−m = Ψ*γ, Ψ(v) = e^{−G_{j−1}(|v|)}1_{|v|≤ℓ_{j−1}}, where γ also denotes the Gaussian density.
 By the definition of φ_h, φ_h(iy)e^{−y²/2}+e^{−y²}+e^{−h} = T_h(iy)e^{−y²/2} = t(y) := (e^{−ny²}+e^{−nh})^{1/n}. Hence
 (6.4) 𝒩 = t−e^{−h}m+e_2+e_4+ie_3+e_5, where |e_5|+|e_5'| ≤ C_Qε_{j−1} comes from r and the tails.
 t is decreasing and t ≥ e^{−h}. Ψ is even and nonincreasing in |v|, so
 m'(y) = ∫_{(0,∞)}(−dΨ(v))(γ(y−v)−γ(y+v)) ≥ 0,
and for y ≥ 1 the part v ∈ [y,y+1] gives m'(y) ≥ c·∫_y^{y+1}G_{j−1}'(v)dv ≥ c'ν(y) (for y ≥ R_{j−1}−1 note θ_1e^{−y} ≤ μ_{j−1}; G_{j−1} ≤ 1). So Re 𝒩' ≤ −c''ν(y)+C[(θ+μ_j)²+nτ](1+y)e^{−3y²/8}+C_Qε_{j−1} ≤ −(c''/2)ν(y), because (1+y)e^{−3y²/8} ≤ Ce^{−y}, (θ+μ_j)²+nτ ≤ θ_1/(large constant) [θ² = θ_1·n²θ, μ_j ≤ 1/Δ], and ε_{j−1} ≤ e^{−Δ}μ_{j−1}. Also Re 𝒩 ≥ e^{−h}(1−m)−small ≥ c, |𝒩| ≤ C, and |Im 𝒩·Im 𝒩'| ≤ C(θ+μ_j)²(1+y)²e^{−y²}+C_Qε_{j−1} is ≤ a small multiple of ν(y) for the same reason. Now (log|𝒩|)' = (Re 𝒩 Re 𝒩'+Im 𝒩 Im 𝒩')/|𝒩|² ≤ −cν(y). ∎

**Lemma 9 (child, off its axis).** Let z = x+iy, 1 ≤ |y| ≤ R_{j−1}, and |x| ≤ 3ϖ if |y| ≤ 2, |x| ≤ 2w(|y|) if |y| ≥ 2.
(a) If |y| ≥ 2, then −∂_xU_Λ sgn x ≥ ½|x| for |x| ≥ ½w(|y|), and ∂_yU_Λ sgn y ≤ λ.
(b) Λ(z) ≠ 0 and ∇U_Λ(z) ≠ 0.
*Proof.* Let y > 0. *Case y ≥ 2.* Write Λ = V(1+ω), ω = [(b−e^{z²/2})+(p_h(z²)−φ_h)+(T_h−e^{−h−z²/2})+r]/V. V is a bar function (Lemma 1 with ζ = −iz = y−ix and the density e^{−h−G_{j−1}(|v|)}), V♭ ≥ c. For |x| ≤ ½ in Ω_n: (b−e^{z²/2})♭ ≤ C(θ+μ_j+e^{−Δ²/4})e^{−y²/2}, (p_h−φ_h)♭ ≤ Cτe^{−3y²/8}, and by (4.1) (T_h−e^{−h−z²/2})♭ ≤ e^{n(x²−y²+h)} ≤ e^{−ny²/4}, as y²−h−x² ≥ y²−2.85 ≥ y²/4. For y ≥ R use b♭ ≤ Ce^{−y²/2}, |p_h(z²)|♭ ≤ e^{−y²/4} ≤ τe^{−y²/5}. So with δ_2 = θ+μ_j+τ+e^{−n/2}
 (6.5) |ω| ≤ Cδ_2e^{−y²/5}+Cε_{j−1}, |ω^{(k)}| ≤ ω_k(y) := Cn^kδ_2e^{−y²/8}+C_Qε_{j−1} (k ≤ 3), for |x| ≤ 2w(y).
Lemma 1(b) for V gives −∂_xU_Λ sgn x ≥ 0.9|x|−2ω_1, and 2ω_1 ≤ w(y)/10 as in Lemma 6. By Lemma 1(c), ∂_yU_V = Re ρ_V ≤ Ce^{−R_{j−1}²/3}+C|x|·(…) ≤ λ/2, and (a) follows. (b) Suppose ∇U_Λ(z) = 0. Then |x| ≤ 3ω_1(y). U_V is even in x, and ∂_yU_V(x+iy) = Re ρ_V(y−ix) with ρ_V real on ℝ and |ρ_V''| ≤ C(ν(y)+ε_{j−1}) near y (Lemma 1(c), as E_y[G_{j−1}'] ≤ Cν(y)); so |∂_yU_V(x+iy)−∂_yU_V(iy)| ≤ Cx²(ν(y)+ε_{j−1}). Hence
 |∂_yU_Λ(z)−∂_yU_Λ(iy)| ≤ Cx²(ν+ε_{j−1})+C|x|(ω_2+ω_1²) ≤ Cω_1²ν+Cn³δ_2²e^{−y²/4}+C_Qε_{j−1}.
The first term is ≤ small·ν. For the second, e^{−y²/4} ≤ Ce^{−y} and δ_2² ≤ C(θ²+τ²+e^{−n})+Cμ_j²; here n³(θ²+τ²+e^{−n}) ≤ small·θ_1 and n³μ_j² ≤ small·μ_{j−1}. The third is ≤ small·μ_{j−1}. So the sum is ≤ small·ν(y). By Lemma 8 ∂_yU_Λ(z) ≤ −(c/2)ν(y) < 0, a contradiction.
 *Case 1 ≤ y ≤ 2.* Use Λ = T_h(1+ω) and (6.3). If x²−y² ≥ −h, Lemma 7 gives ∂_yU_Λ ≠ 0. If x²−y² ≤ −h and ∇U_Λ(z) = 0, then ½|x| ≤ 2|ω'| by Lemma 3(b), so |x| ≤ Cnδ_1. The derivatives of order k of log T_h = z²/2+(1/n)log(1+e^{−n(z²+h)}) are ≤ C_kn^{k−1} (k ≥ 1) for |z| ≤ 3, |Im z²| ≤ 1/(4n), and U_T is even in x. So |∂_yU_Λ(z)−∂_yU_Λ(iy)| ≤ Cn²x²+C|x|n²δ_1 ≤ Cn⁴δ_1², and δ_1² ≤ C(θ²+μ_{j−1}²+τ²+ε_{j−1}²) makes this ≤ small·(θ_1+μ_{j−1}) ≤ (c/2)ν(y). Lemma 8 gives again ∂_yU_Λ(z) < 0. ∎

(In these comparisons "small" means: as small as we like if first Q and then Δ is large. Used: n is logarithmic in Q; θ ~ Q^{−2}, θ_1 = θ/n², τ = Q^{−4}, e^{−n/2} ≤ Q^{−4}; μ_j ≤ μ_{j−1} ≤ 1/Δ; ε_{j−1} ≤ e^{−Δ}μ_{j−1}².)

**Lemma 10 (plain parts).** (a) *Leaves.* In the frame of a leaf, at z = x+iy with Δ ≤ x ≤ ℓ_0−Δ, |y| ≤ 2w(R): U_f is finite, ∂_xU_f < 0, and −∂_yU_f sgn y ≥ ½|y| for |y| ≥ ½w(R).
(b) *Centre.* For |x| ≤ R_J, |y| ≤ 2w(R): −∂_yU_f sgn y ≥ ½|y| for |y| ≥ ½w(R); ∂_xU_f·sgn x < 0 if 1 ≤ |x| ≤ R_J; and U_f is strictly concave on [−1,1]×[−w(R),w(R)].
*Proof.* (a) Only the leaf is own, so f = κa_BM(b+r), b = (2π)^{−1/2}∫_0^{ℓ_0}e^{−G_0(s)}k_sds, r♭ ≤ C_Qε_0, b♭ ≥ c. By Lemma 1(c), −Re ρ ≥ cμ_0 (as in Lemma 6), and (r/b)' = O(C_Qε_0) is smaller. The second claim is Lemma 1(b).
(b) Here f = A(0)(b+r), b with the density e^{−g}, g(s) = G^{root}(|s|), and r♭ ≤ C_Qε_J. We have g'(s) = μ_Jsgn s for |s| ≤ R_J, and μ_J ≤ g'(s)sgn s ≤ 2μ_J for R_J ≤ |s| ≤ (3/2)R_J (there the next θ-term is ≤ θe^{−R_J/2} ≤ μ_J). So by Lemma 1(c), up to O(ε_J), −ρ(z) = E_z[g'], and |E_z[g']−E_x[g']| ≤ C|y|μ_J. For 1 ≤ |x| ≤ R_J, E_x[g']sgn x ≥ ½μ_J. For |x| ≤ 2 and |y| ≤ y_0, E_z[g']/μ_J converges, as Δ → ∞, with its derivatives and uniformly in J, to 𝒮_0(z) = E[sgn(γ+z)] = (2π)^{−1/2}∫sgn(s)e^{−(s−z)²/2}ds, which is entire, real on ℝ, with 𝒮_0'(x) = 2γ(x) ≥ 0.4 for |x| ≤ 1. So ∂_xU_f sgn x ≤ −½μ_J+C(|y|μ_J+C_Qε_J) < 0 for 1 ≤ |x| ≤ R_J. For |x| ≤ 1, |y| ≤ w(R), since ∂_xU_b−i∂_yU_b = ρ+2iy: ∂²_{xx}U_f = Re ρ'+O(C_Qε_J) ≤ −0.3μ_J, |∂²_{xy}U_f| ≤ 2μ_J, ∂²_{yy}U_f = −2−∂²_{xx}U_f ≤ −1. The determinant of the Hessian is ≥ 0.3μ_J−4μ_J² > 0. The first claim is Lemma 1(b). ∎
## 7. The trap

Let f satisfy (5.6). For a bar B that is not the root, of level j, let t(s) be the distance of s ∈ [0,ℓ_j] to the set {0,s_{j,1},…,s_{j,q}} (to 0 if j = 0), ℓ_j' = ℓ_j−R_j, and in the frame of B
 S_B = {(s,ν) : 0 ≤ s ≤ ℓ_j', |ν| ≤ w_B(s)}, w_B(s) = w(t(s))+ϖ(2−s)^+.
For the root S_B = {|s| ≤ ℓ_J−R_J, |ν| ≤ w_B(s)}, w_B(s) = w(t(s)), t(s) the distance to the nearest junction. Let S = ∪_BS_B, a compact connected set.

**Proposition 11.** f has no zeros in S. U_f has exactly one critical point p_* in S; it is a nondegenerate local maximum, and S∖{p_*} ⊂ A(p_*). It has distance ≤ 2 to the centre of the root.
*Proof.* *Step 1: S is invariant under the ascending flow ż = ∇U_f(z).* It is enough to find for every z ∈ ∂S a bar B with z ∈ S_B such that ∇U_f(z) points strictly into S_B at z. Let z ∈ ∂S∩S_B, (s,ν) its coordinates; write U_s, U_ν for the partial derivatives.
 – If B is not the root and s < ϖ/2, then in the frame of the foot c (main bar = parent) z has |y| = s < ϖ/2 and |x| = |ν| ≤ 3ϖ, and w(|x|) ≥ ϖ/(1+3ϖ) > ϖ/2; so z is an interior point of the strip of the parent, a contradiction.
 – *End:* s = ℓ_j' (|s| = ℓ_J−R_J for the root). Then U_s < 0 (outward direction) by Lemma 6 with the last junction, x = R_j, or by Lemma 10(a). So the field points inwards there.
 – *Sides:* |ν| = w_B(s). The field points inwards if 𝒬 := −U_νsgn ν+w_B'(s)U_s > 0 (for both one-sided derivatives w_B', where they differ), because d/dt(w_B(s)−|ν|) = 𝒬.
 *Main part,* s ≥ R_j (and |s| ≥ R_J for the root): in the frame of the nearest junction x = s−s_c, w_B = w(|x|), |w_B'| ≤ ϖ/(1+|x|)². By Lemma 6 −U_νsgn ν ≥ ½w(|x|). If x > 0, then w_B' ≤ 0 and U_s < 0, so 𝒬 > 0. If x < 0, then w_B'U_s ≥ −¼ϖ/(1+|x|)² for |x| ≤ R, and w_B' = 0 for |x| > R; so 𝒬 ≥ ¼w(|x|) > 0. For the root with |s| ≤ R_J, w_B' = 0 and Lemma 10(b) applies; for a leaf with s ≥ Δ, w_B' = 0 and Lemma 10(a) applies.
 *Foot part,* ϖ/2 ≤ s ≤ R_j: in the frame of the foot, s = |y|, |ν| = |x|, and U_s = ∂_yU_Λ sgn y. Let s ≤ 2. Then w_B(s) = ϖ/(1+s)+ϖ(2−s) ∈ [ϖ/3,3ϖ], −2ϖ ≤ w_B' ≤ −ϖ. By Lemma 7: if x²−y² ≥ −h, then 𝒬 ≥ −λ+ϖ·½s ≥ −λ+ϖ²/4 > 0; if x²−y² ≤ −h, then 𝒬 ≥ ½w_B−λ−2ϖλ > 0. (λ = Q^{−3/2} is much smaller than ϖ² = n^{−8}.) Let s ≥ 2. Then −ϖ/(1+s)² ≤ w_B' ≤ 0, w_B' = 0 for s > R, and by Lemma 9(a) 𝒬 ≥ ½w(s)−λϖ/(1+s)² > 0.
 *Step 2: critical points.* f ≠ 0 on S by the lemmas. Every point of S lies in the strip of a main part (Lemma 6: U_s < 0), or on a foot part with ϖ/2 ≤ |y| ≤ 1 (Lemma 7 with x²−y² ≥ −1 ≥ −h: U_s < 0), or with 1 ≤ |y| ≤ R_j (Lemma 9(b)), or on a leaf with s ≥ Δ (Lemma 10(a)), or on the root with |s| ≤ R_J (Lemma 10(b)). So all critical points of U_f in S lie in the rectangle |s| ≤ 1, |ν| ≤ w(R) around the centre. U_f is strictly concave there, so there is at most one, and it is a nondegenerate maximum.
 *Step 3.* By Step 1 an ascending curve that starts in S stays in the compact set S, which contains no zeros; so it exists for all times, and its limit set is a non-empty connected set of critical points in S. Hence there is a critical point p_*, it is unique, and all these curves converge to it. ∎

**Corollary 12.** There is c_Q > 0 with |A(p_*)| ≥ |S| ≥ c_Qn_0, n_0 = 2K^J the number of leaves.
*Proof.* The parts 2 ≤ s ≤ ℓ_0−Δ of the strips of different leaves are disjoint (Lemma 4, or directly from (G1)), and each has area ≥ 2(ℓ_0−Δ−2)w(R). ∎

## 8. Probability

**Lemma 13.** ‖F‖² ≤ C_Qn_0.
*Proof.* For an element e put A_e = max of the amplitude on it and φ_e(z) = C_Qe^{−dist(z,e)²/5}, so that F♭ ≤ Σ_eA_eφ_e for a suitable C_Q. At most C(1+ϱ)² elements e have distance ≤ ϱ to a given point z: choose z_e ∈ e with |z−z_e| ≤ ϱ; if e' ∉ O(z_e), then |z_e−z_{e'}| ≥ Δ by Lemma 4, and #O(z_e) ≤ 4, so at least one ninth of these elements have points z_e with mutual distances ≥ Δ. Hence Σ_eφ_e ≤ C_Q, and by the Cauchy–Schwarz inequality (F♭)² ≤ C_QΣ_eA_e²φ_e. As ∫φ_edA ≤ C_Q(1+length(e)) and A_e ≤ e^{2.5j+0.1} on level j, ‖F‖² ≤ C_QΣ_{j<J}n_jℓ_je^{5j}+C_Qℓ_Je^{5J}. Now n_jℓ_j = 2K^{J−j}ΔQ^{j+1} = n_0ΔQ(2/Q)^j, and 2e^5/Q ≤ ½. ∎

**Lemma 14.** Let 𝓔_J be the event that f satisfies (5.6). Then P(𝓔_J) ≥ e^{−C_Qn_0}.
*Proof.* By (F2) and Lemma 13 it suffices to bound from below the probability of the symmetric event that f♭(z) ≤ ε_j' := e^{−1}ε_j for dist(z,B) ≤ 1 and all bars B of level j, j ≤ J. Choose on each bar of level j points w with spacing ≤ 1, at most 3ℓ_j of them. It suffices that |T_wf(ζ)| ≤ ε_j' for |ζ| ≤ 2, where T_wf(ζ) = f(w+ζ)e^{−ζw̄−|w|²/2} = Σξ_k(w)ζ^k/√k! with independent standard complex Gaussian ξ_k(w). As Σ2^k/√k! ≤ 50, this holds if |ξ_k(w)| ≤ ε_j'/100 for k ≤ k_j and |ξ_k(w)| ≤ 2^k for k > k_j, provided Σ_{k>k_j}4^k/√k! ≤ ε_j'/2; since 4^k/√k! ≤ (16e/k)^{k/2} ≤ 2^{−k} for k ≥ 64e, we can take k_j ≤ C+C log(1/ε_j') ≤ C_Q(1+j). Apply Šidák's inequality to the real and the imaginary parts of all ξ_k(w), with the bounds divided by √2. For a real part X (variance ½) P{|X| ≤ r/√2} ≥ r/2 for r ≤ 1, and P{|X| > 2^k/√2} ≤ e^{−4^k/2}. So the probability is at least the product over all points w (of level j) of ½(ε_j'/200)^{2(k_j+1)} ≥ exp(−C_Q(1+j)²). The number of points of level j is at most C_Qn_0(2/Q)^j (also for j = J), and Σ_j(1+j)²(2/Q)^j < ∞. ∎

**Proof of Theorem 1.** Fix Q and then Δ so large that all statements above hold; C_Q, c_Q are now absolute constants. Let m ≥ 1 and let J ≥ 1 be the smallest integer with c_Qn_0 ≥ πm, n_0 = 2K^J; then n_0 ≤ C'm. On 𝓔_J (and outside a null set) Proposition 11, Corollary 12 and (F3) give a local maximum p_* ∈ [−2,2]² with M(p_*) ≥ |A(p_*)|/π ≥ m. By stationarity
 P⁰{M ≥ m} = 3π·E#{p ∈ [0,1)² : M(p) ≥ m} ≥ (3π/16)·E#{p ∈ [−2,2)² : M(p) ≥ m} ≥ (3π/16)P(𝓔_J) ≥ (3π/16)e^{−C_QC'm}.
As P⁰{M ≥ m} is positive for every m by this bound, the factor 3π/16 is absorbed by a larger constant (m ≥ 1). ∎

**Proof of Corollary 2.** The bounds for M are Theorem 1 and Theorem 2 of `targets/basin-counts-chains` (for m = 1 trivial). For the area: the same proof with c_Qn_0 ≥ a gives P⁰{|A(p)| ≥ a} ≥ e^{−Ca}. Conversely M(p) ≥ |A(p)|/π by (F3), so {|A(p)| ≥ a} ⊂ {M(p) ≥ a/π}. ∎

*Edge cases.* J ≥ 1 is needed for (5.4); for small m we have J = 1. The number of ascending separatrices that end at p is at least M(p) (`paper/gef-basins`, Lemma on sectors), so it has the same lower bound for its tail.

## 9. Bearing on the question
[NSV], §12.3: "It is also interesting to look at the decay of the tails of M." The sheet asks (b) to "Determine the order of decay of P⁰{M > m} as m → ∞". **Answer: exponential, P⁰{M > m} = e^{−Θ(m)}.** The factor log m of the earlier lower bound is not needed. The suggestion of [NSV] to use perturbations of z^n−1 gives only e^{−Cm²} (one crest around a disc with m zeros); one crest of length m gives m log m; the tree of crests gives m. Together with the project's answer to (a) (E⁰M < 8) the sheet N067 is then settled. *Open and not asked:* the limit of −(1/m)log P⁰{M ≥ m}.
*Why the heuristic for m log m failed.* It assumed that each branching of a crest costs a drop of the level bounded below, so that only e^{Ch} branches can be reached with a drop h. This is true for each fixed junction, but the exponent C can be made as large as we like: a bar of level j has K children and the drop is ≤ 2.6+1, while K is arbitrary. The equation ΔU = −2 is invariant under U(z) ↦ r²U(z/r), so there is no smallest cost of a junction.

## 10. Literature
Read: [NSV] (§§2, 7, 9, 12.3); the project's reports `targets/basin-counts-chains/constructor_A.md`, `targets/maxima-basin-tails` (statement), `paper/gef-basins` (§§2–7), the sheet N067 with its record of searches (the last ones of 21 December 2026: web, DOI registry, works citing [NSV] and Abreu's paper; nothing on the tail of M). No new search was made in this pass. *Verdict:* Theorem 1, Corollary 2 and Theorem 3 NEW AS FAR AS WE CAN TELL. *Credit:* crests as cheap long structures of U are from [NSV], §9; the inequality M ≥ |A|/π and the upper bound are from `targets/basin-counts-chains`; the density of polynomials for the weight e^{−c|x|} is classical (Bernstein's problem; see P. Koosis, *The Logarithmic Integral I*, Ch. VI); Z. Šidák, J. Amer. Statist. Assoc. 62 (1967) 626–633.

## 11. Steps an auditor should attack hardest
1. Lemma 8: the slope θ of the main bar is much larger than the slope θ_1 of the child near the foot, but acts on the axis of the child only in second order, because g is odd near the junction (this is why η_j is even and the constant slope μ_j is linear). Check the order of the parameters θ² ≪ θ_1 = θ/n² ≪ θ/n.
2. Lemma 6: the disturbance (6.1) of the main bar by child and polynomial, of size θ_1+μ_{j−1}+τ+e^{−n/2}, against the slope θe^{−|x|}+μ_j; that Cauchy's estimate costs only a factor n(1+|x|).
3. The widening of the strips near the foot (Step 1 of Proposition 11, foot part, s ≤ 2): for |y| small the child does not attract, and the flow drifts sideways with speed ≤ λ while it falls to the main bar with speed ≥ ½|y|.
4. The levels: (5.2) for all bars with one finite set ℋ; without it the levels of the leaves would spread and ‖F‖² would be a larger power of n_0.
5. Lemma 4 and Lemma 5: uniformity in J; the double exponential decay in the level a.
6. The order of the choices: Q; then n, θ, θ_1, τ, ϖ and the polynomials p_h; then R; then Δ.
7. Lemma 2: the measure λ lives on a strip, not on the line; Φ is holomorphic only for |Im ζ| < c_0.

## 12. Proposed text for the sheet N067, part (b)
```latex
\textbf{Part (b): the tail is exponential.} There are absolute constants $C,c>0$ such that for every integer $m\ge1$
\[
e^{-Cm}\ \le\ \P^0\{M\ge m\}\ \le\ Ce^{-cm},
\]
so $-\log\P^0\{M\ge m\}$ is of exact order $m$. (This removes the factor $\log m$ from the lower bound $e^{-Cm\log m}$ proved earlier.)

\emph{Lower bound (main steps).} If $p$ is a local maximum and $A(p)$ is the set of points whose gradient curve starts at $p$, then
$M(p)\ge\operatorname{area}(A(p))/\pi$. We construct a function $F$ whose potential $U_F=\log|F|-\frac12|z|^2$ has a tree of crests: a bar of
generation $j$ has length $\ell_0Q^j$, carries $Q^2/2$ perpendicular bars of generation $j-1$, and $U_F$ increases very slowly along all bars
towards the centre of the root. A thin neighbourhood of the tree is invariant under the ascending flow and contains one critical point $p$, so
that $\operatorname{area}(A(p))$ is at least a constant times the number $n_0$ of leaves. The probability that $f$ is close enough to $F$ is
at least $e^{-Cn_0}$, because the numbers of unit cells of generation $j$ form a geometric series that beats the growth of $|F|^2e^{-|z|^2}$.
The main point is a cheap junction. The function
\[
T(z)=\bigl(e^{nz^2/2}+e^{-nh}e^{-nz^2/2}\bigr)^{1/n}
\]
joins the crest $\{y=0\}$ of level $0$ to the crest $\{x=0\}$ of level $-h$ and disturbs the former only by $O(e^{-nh})$. It is analytic near the
cross $\{xy=0\}$, and $T(z)-e^{z^2/2}-e^{-h-z^2/2}$ can be approximated there by polynomials in $z^2$ with the weight $e^{|z|^2/8}$, since
polynomials are dense for the weight $e^{-c|X|}$ (Bernstein's problem). The ascending flow contracts towards the crests, so no fine tuning is
needed.
```
Bibliography to add: Z. Šidák, *Rectangular confidence regions for the means of multivariate normal distributions*, J. Amer. Statist. Assoc. 62 (1967), 626–633; P. Koosis, *The Logarithmic Integral I*, Cambridge Univ. Press, 1988.
[NSV] = F. Nazarov, M. Sodin, A. Volberg, Geom. Funct. Anal. 17 (2007) 887–935, arXiv:math/0510654v3.

## Errata after the audit (22 December 2026)

Status: verified, see `AUDIT.md`; the text above is unchanged. From the hostile audit; no estimate changes.

- **W1 (Section 5.3, definition of O(z)).** Add the case: (iv) z on one of the remaining end parts (ℓ_j−R_j < s ≤ ℓ_j on a bar that is not the root, ℓ_J−R_J < |s| ≤ ℓ_J on the root): O(z) = {B}. Lemma 4 holds with the same proof, because the last junction has distance ≥ R_j from these points. The case is needed for Lemma 13.
- **W2 (Section 5.3, convention).** The junction c counts as an element of the bar that carries it and of the ancestors of this bar, not of the children with foot c.
- **O1 (Section 12).** The weight is e^{|Re z²|/8} on the set |Im z²| ≤ 1/n, not e^{|z|²/8}; what is used is the density of polynomials on a strip (Lemma 2).
- **O2.** "Q large" means very large: λ < ϖ²/4 holds only from about log Q = 31 on. The constant C is absolute, but extremely large.
- Section 9 and Section 12 say that the lower bound e^{−Cm log m} was the best one before. On the same day the bound e^{−Cm} was also found, earlier and by another construction, in `../maxima-tail-exponential/`.
