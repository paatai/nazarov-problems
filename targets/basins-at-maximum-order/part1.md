Curated by Paata Ivanisvili

# N067(b): the order of −log P⁰{M ≥ m} is m. The factor log m can be removed

Target `basins-at-maximum-order`. Constructor A. Started Tuesday 22 December 2026, 03:52 PT; this version @@TIME@@ PT.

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

