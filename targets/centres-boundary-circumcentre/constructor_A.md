Curated by Paata Ivanisvili

# N121, d ≥ 3: boundary centroid and circumcentre relative to the circumradius and to the diameter (constructor A)

30 December 2026. **Status: PARTIAL.** Sections 1–4: complete proofs, own results, not audited. Section 5: numerical, no proof. The exact constants are not found; Section 5 explains why no closed formula like the equation for c_d can be expected.

## 0. Setting and claims

K ⊂ ℝ^d is a convex body, b = c(∂K) the centroid of its boundary (surface measure), g its centroid, o and R its circumcentre and circumradius. B_d := sup |b−o|/R, Δ_d := sup |b−o|/diam K. c_n is the sharp constant in |g−o| ≤ c_nR in ℝⁿ (formula (1.1)). So far on the sheet: c_{d−1} ≤ B_d ≤ 1−1/(2d) for d ≥ 3 (lower bound: thin cylinders).

**Theorem 1.** For every d ≥ 3: B_d > c_{d−1}, and B_d is attained by a convex body with interior points.
**Theorem 2.** For every d ≥ 3: c_{d−1} < B_d ≤ (d²−d+√(2d))/(d²+1) = 1−1/d+√2·d^{−3/2}+O(d^{−2}); so d(1−B_d) → 1 as d → ∞.
**Theorem 3.** (a) Δ_d = (1/√2)(1−4/d)+O(d^{−3/2}). (b) If |b−o| ≥ (1/√2)(1−(4+o(1))/d)diam K_d, then diam K_d = √2(1+(1+o(1))/d)R, and every set of contact points with o in its convex hull has at least (½−o(1))d points. (c) For d = 3, 4 Δ_d is attained and larger than the value ½c_{d−1} of thin cylinders.
**Theorem 4.** Structure of the extremal bodies for R (Section 4): finitely many low contact points, none of them superfluous; seen from below, K is the convex hull of at most d+1 contact points and of the part of K above the level of b.
**Numerical (Section 5).** B_3 ≈ 0.52747, B_4 ≈ 0.64306, B_5 ≈ 0.71627, B_6 ≈ 0.76554; the best bodies are the convex hull of a diameter of the ball and of a part of the sphere that is bounded by a cone and by two free curves.

So in contrast to the pair g, o (where for d ≥ 3 the constant c_d is not attained and only degenerating bodies are optimal) the extremal bodies for b, o are not degenerate in any dimension d ≥ 3; relative to R thin bodies are optimal only asymptotically, up to the order 1/d of 1−B_d.

## 1. The maximum exists and is larger than c_{d−1}

For n ≥ 2 let c_n be the sharp constant of the pair (centroid, circumcentre) relative to R in ℝⁿ: |g−o| ≤ c_nR for every convex body in ℝⁿ (n = 2: Dutkevich, Scott; n ≥ 3: sheet N121, Theorem "centroid and circumcentre" (a)). It is given by
(1.1) ∫_h^1(t−c_n)t^{n−2}√(1−t²)dt = hⁿ/((n−1)n(n+1)), h = (n+1)c_n/n < 1.
Put B_d := sup |b−o|/R over all convex bodies in ℝ^d.

**Theorem 1.** Let d ≥ 3. Then B_d > c_{d−1}, and B_d is attained: there is a convex body K ⊂ ℝ^d (with interior points) with |b−o| = B_dR.

So thin cylinders, which give c_{d−1}, are not optimal, and no sequence of bodies that degenerates to a lower-dimensional set is optimal. (For the pair g, o the constant c_d, d ≥ 3, is not attained and is approached only by degenerating bodies.)

*Proof of B_d > c_{d−1}.* Let n = d−1, λ = c_n, h = dλ/(d−1), a = √(1−h²), and let F be the convex hull of [−1,1]×{0} and {(x,r): x²+r² ≤ 1, r ≥ h}. For 0 < ε < π/2 let e ∈ ℝ^{d−1} be a unit vector and
K_ε := {(x,z) ∈ ℝ×ℝ^{d−1}: (x,|z|) ∈ F, ⟨z,e⟩ ≥ |z|cos ε}.
This is a convex body in the unit ball that contains the points (±1,0); so o(K_ε) = 0, R(K_ε) = 1. Write z = r(cos θ e+sin θ ω), ω ∈ S^{d−3} ⊂ e^⊥ (S⁰ = two points). The boundary of K_ε consists of the lateral part {θ = ε, (x,r) ∈ F} with the surface element (r sin ε)^{d−3}dx dr dω and of the part over the upper boundary arc ∂⁺F of F with the surface element r^{d−2}sin^{d−3}θ ds dθ dω (s = arc length of ∂⁺F). With y = ⟨z,e⟩ = r cos θ we get
|S^{d−3}|^{−1}∫_{∂K_ε}(y−λ)dS = sin^{d−3}ε ∫_F(r cos ε−λ)r^{d−3}dx dr+∫_0^ε sin^{d−3}θ ∫_{∂⁺F}(r cos θ−λ)r^{d−2}ds dθ.
By (1.1) ∫_F(r−λ)r^{d−3}dx dr = 0. (The part r ≥ h gives twice the left side of (1.1); for r ≤ h the width of F is 2−2(1−a)r/h, ∫_0^h(r−λ)r^{n−2}dr = −hⁿ/((n−1)n(n+1)) and ∫_0^h(r−λ)r^{n−1}dr = 0.) So the first term is O(ε^{d−1}), and the second one is (ε^{d−2}/(d−2))(A+O(ε²)) with A = ∫_{∂⁺F}(r−λ)r^{d−2}ds. On the two straight sides of ∂⁺F ds is a constant multiple of dr, and ∫_0^h(r−λ)r^{d−2}dr = h^{d−1}(h/d−λ/(d−1)) = 0. On the arc r ≥ h > λ. Hence A > 0, and for small ε the integral of y−λ over ∂K_ε is positive, i.e. ⟨b(K_ε),e⟩ > λ = c_{d−1}. ∎

*Proof that B_d is attained.* Let K_i be convex bodies with o(K_i) = 0, R(K_i) = 1 and |b(K_i)| → B_d. By Blaschke's theorem we may assume K_i → L in the Hausdorff metric; o and R are continuous, so o(L) = 0, R(L) = 1. If L has interior points, the surface measures of ∂K_i converge weakly to that of ∂L, b(K_i) → b(L), and L is the body we want. Otherwise let 1 ≤ m = dim L ≤ d−1, L ⊂ ℝ^m×{0}, k = d−m; write points as (ξ,ζ) ∈ ℝ^m×ℝ^k. Let σ_i be the normalized surface measure of ∂K_i; we may assume σ_i → σ weakly. The next lemma gives |∫ξdσ| ≤ c_{d−1} < B_d, a contradiction. ∎

**Lemma 1.1.** *σ has a density const·f^{k−1} on L with respect to the m-dimensional measure, where f ≥ 0 is concave on L, f ≢ 0 (f^0 = 1). Therefore |∫ξdσ| ≤ c_{d−1}R(L), and the same measure is the limit of the normalized volumes of convex bodies M_j ⊂ ℝ^{d−1} with M_j → L.*
*Proof.* Let L_i be the projection of K_i to ℝ^m, A_i(ξ) ⊂ ℝ^k the section of K_i over ξ, p_i(ξ) := H^{k−1}(∂A_i(ξ)) (= 2 if k = 1), and τ_i → 0 with K_i ⊂ {|ζ| ≤ τ_i}. Let a be a point in the relative interior of L; let a = 0 in this proof, B^m(0,3ρ) ⊂ L.
(i) *Slopes.* Let U be a compact subset of the relative interior of L and ρ′ := ½dist(U,∂L). If (ξ,ζ) ∈ ∂K_i, ξ ∈ U, and ν = (ν′,ν″) is an outer unit normal there, then K_i contains a point (ξ+ρ′ν′/|ν′|,ζ′) for large i, so ρ′|ν′| ≤ 2τ_i|ν″|. The Jacobian of the projection ∂K_i → ℝ^m is |ν″| = 1+o(1) uniformly over U. By the co-area formula H^{d−1}(∂K_i∩(U×ℝ^k)) = (1+o(1))∫_Up_i dξ.
(ii) *Profile.* For k ≥ 2, p_i^{1/(k−1)} is concave on L_i by the Brunn–Minkowski inequality for the surface area. We divide it by its maximum; a concave function on L_i with values in [0,1] and maximum 1 is ≥ c > 0 on B^m(0,ρ), c independent of i. For a subsequence the quotients converge locally uniformly in the relative interior of L to a concave function f, f > 0 on B^m(0,ρ).
(iii) *No mass at the boundary.* Let 0 < δ < 1, U_δ = (1−δ)L_i, choose a point c_i ∈ K_i over 0. Then c_i+(1−δ)(K_i−c_i) ⊂ E_i := K_i∩(U_δ×ℝ^k). By the monotonicity of the surface area
(1−δ)^{d−1}|∂K_i| ≤ |∂E_i| ≤ H^{d−1}(∂K_i∩(U_δ×ℝ^k))+∫_{∂U_δ}H^k(A_i(ξ))dH^{m−1}(ξ).
Here H^k(A_i(ξ)) ≤ τ_ip_i(ξ) ≤ τ_i max p_i, while H^{d−1}(∂K_i∩(U_δ×ℝ^k)) ≥ ∫_{B^m(0,ρ)}p_i ≥ c′max p_i, if δ ≤ 1/2. So σ_i(ℝ^d∖(U_δ×ℝ^k)) ≤ 1−(1−δ)^{d−1}(1+C τ_i)^{−1}.
(i)–(iii) give the density of σ. Let k ≥ 2, let f be extended to L as an upper semicontinuous function, and M_j := {(ξ,η) ∈ L×ℝ^{k−1}: |η| ≤ f(ξ)/j} ⊂ ℝ^{d−1}. This is a convex body with centroid (∫ξdσ,0), and M_j → L, so o(M_j) → o(L) and R(M_j) → R(L). For k = 1 let M_j = L. Apply |g−o| ≤ c_{d−1}R in ℝ^{d−1} (d−1 ≥ 2) to M_j and let j → ∞. ∎

## 2. An upper bound, and the asymptotics for the circumradius

Notation for the rest: K ⊂ ℝ^d is a convex body, o = 0, R = 1; ν is the outer unit normal, E is the mean with respect to the surface measure on ∂K, b = E x. There are *contact points* p_1,…,p_m ∈ K, |p_j| = 1, and λ_j > 0 with Σλ_j = 1, Σλ_jp_j = 0. As 0 ∈ K, ⟨x,ν⟩ ≥ 0 on ∂K; as p_j ∈ K, ⟨x−p_j,ν⟩ ≥ 0.

**Lemma 2.1.** Let p ∈ K, and let φ ≥ 0 be a Lipschitz function in a neighbourhood of K. Then
(2.1) E⟨∇φ,p−x⟩ ≤ (d−1)Eφ−E[⟨∇φ,ν⟩⟨x−p,ν⟩],
where for a merely Lipschitz φ the gradient has to exist almost everywhere on ∂K; for a finite maximum or product of smooth functions this is the case for almost every translate, which is enough. Moreover
(2.2) E⟨x,ν⟩ = d|K|/|∂K| ≤ E|x−b| ≤ (1−|b|²)^{1/2}.
*Proof.* Let K and φ be smooth, X = φ(x)(x−p). The tangential divergence of X on ∂K is (d−1)φ+⟨∇φ,x−p⟩−⟨∇φ,ν⟩⟨x−p,ν⟩, and its integral over ∂K is ∫Hφ⟨x−p,ν⟩dS ≥ 0 (H ≥ 0 the sum of the principal curvatures). This is (2.1). For general K approximate K by smooth convex bodies; the measures that dS induces on the pairs (x,ν) converge weakly. For (2.2): d|K| = ∫⟨x,ν⟩dS = ∫⟨x−b,ν⟩dS because ∫ν dS = 0; and E|x−b|² = E|x|²−|b|² ≤ 1−|b|². ∎

**Theorem 2.** For every d ≥ 3
c_{d−1} < B_d ≤ (d²−d+√(2d))/(d²+1) = 1−1/d+√2·d^{−3/2}+O(d^{−2}).
In particular d(1−B_d) → 1.
*Proof.* Let b = βv, |v| = 1, β ≥ 0, and use (2.1) with p = p_j and φ = 1−⟨x,v⟩ ≥ 0; ∇φ = −v. We get ⟨b−p_j,v⟩ ≤ (d−1)(1−β)+E[⟨v,ν⟩⟨x−p_j,ν⟩]. The mean over j with the weights λ_j gives
dβ ≤ d−1+E[⟨v,ν⟩⟨x,ν⟩] ≤ d−1+E⟨x,ν⟩ ≤ d−1+(1−β²)^{1/2}
by (2.2). For β ≥ (d−1)/d this means (d²+1)β²−2d(d−1)β+(d−1)²−1 ≤ 0, and the larger root of this polynomial is the number in the theorem (its discriminant is 4·2d). The lower bound is Theorem 1, and c_{d−1} = 1−(1+o(1))/d by sheet N121. ∎

*Remark.* Together with the bound 1−1/(2d) of the sheet, B_3 ≤ 5/6; for d ≥ 4 Theorem 2 is better. More precisely c_{d−1} = 1−1/d−(9/8)^{1/3}d^{−4/3}(1+o(1)); so 1−B_d lies between 1/d−√2d^{−3/2}(1+o(1)) and 1/d+(9/8)^{1/3}d^{−4/3}(1+o(1)).

## 3. The diameter: asymptotics

Let Δ_d := sup |b−o|/diam K over all convex bodies K ⊂ ℝ^d.

**Theorem 3.** (a) Δ_d = (1/√2)(1−4/d)+O(d^{−3/2}) as d → ∞.
(b) Let K_d ⊂ ℝ^d (infinitely many d) be convex bodies with |b−o| ≥ (1/√2)(1−(4+η_d)/d)·diam K_d, η_d → 0. Then diam K_d = √2(1+(1+o(1))/d)·R(K_d), and every set of contact points whose convex hull contains o has at least (½−o(1))d elements.
(c) For d = 3 and d = 4 the supremum Δ_d is attained, and it is larger than the supremum Δ′_{d−1} of |g−o|/diam in ℝ^{d−1}, the value of thin cylinders.

For g in place of b, (a) and (b) are known (`targets/centroid-circumcentre-diameter-large-d`, below: [LD]). The proof below is the proof of [LD] for the surface measure; the new points are the moment inequalities (Step 2) and the additional term in (2.1), which is small because of (2.2).

*Proof of (c).* Let K_i be a maximizing sequence with o = 0, R = 1 and limit L. If L has no interior points, Lemma 1.1 gives |∫ξdσ| ≤ Δ′_{d−1}diam L; so in this case Δ_d ≤ Δ′_{d−1}. For d−1 = 2, 3 it is known that Δ′_{d−1} = ½c_{d−1} (Eggleston; sheet N121). But the bodies K_ε of Section 1 have the diameter 2, so Δ_d ≥ ½⟨b(K_ε),e⟩ > ½c_{d−1}. Hence L has interior points, and Δ_d = |b(L)|/diam L. ∎

*Proof of (a), lower bound.* Thin cylinders M×[0,ε], M ⊂ ℝ^{d−1}, give Δ_d ≥ Δ′_{d−1}, and by [LD], Theorem 1(a), Δ′_{d−1} > (1/√2)(d−2)/(d+2) for d ≥ 4.

*Proof of (a), upper bound.* C denotes absolute constants that may change. Let o = 0, R = 1, D = diam K; E, p_j, λ_j as in Section 2. For x ∈ K put
u(x) = ½(1−|x|²) ≥ 0, x′ = x−b, δ = ½D²−1, τ = E u+½E|x′|²+½δ.
By Jung's theorem δ ≥ 1/d.
**Step 1.** |b|²+E|x′|² = E|x|² = 1−2E u, so |b|² = 1+δ−2τ and |b|/D ≤ (1/√2)(1−τ/(1+δ)). If τ > 4(1+δ)/d, we are done. Otherwise, for large d, δ ≤ 2τ gives δ ≤ 16/d, τ ≤ 8/d, so δ, E u, E|x′|² ≤ C/d, and it suffices to show
(3.1) τ ≥ 4/(d+1)−Cd^{−3/2}.
By (2.2) E⟨x,ν⟩ ≤ E|x′| ≤ Cd^{−1/2}.
**Step 2 (moments).** (i) E u² ≤ Cd^{−2}. (ii) For q = 4, 6 and every affine ℓ with Eℓ = 0: E ℓ^q ≤ C(E ℓ²)^{q/2}.
*Proof.* (i) Let K_t = {x ∈ K: u ≥ t} and T_1(t) = |∂K_t|/|∂K|. As u is concave, (1−s)K_t+sK_{t′} ⊂ K_{(1−s)t+st′}; by the Brunn–Minkowski inequality for the surface area and its monotonicity T_1 is log-concave, T_1(0) = 1. The surface measure of {u > t} is at most T_1(t). As ∂K_t ⊂ (∂K∩{u ≥ t})∪(K∩{u = t}), the co-area formula gives
m := ∫_0^∞T_1dt ≤ E u+|∂K|^{−1}∫_K|∇u|dx ≤ E u+|K|/|∂K| = E u+d^{−1}E⟨x,ν⟩ ≤ C/d.
log T_1(t)+t/m is concave and vanishes at 0, and ∫T_1 = ∫e^{−t/m}dt; so T_1−e^{−t/m} changes its sign at most once, from + to −, and E u² ≤ ∫2tT_1dt ≤ ∫2te^{−t/m}dt = 2m².
(ii) Let F(t) = |∂(K∩{ℓ ≥ t})|/|∂K| for min ℓ < t < max ℓ. As before F is log-concave; it is nonincreasing, continuous, F → 1 for t → min ℓ. A plane section has at most the area of the part of ∂K on either side; so σ(ℓ ≥ t) ≤ F(t) ≤ 2σ(ℓ ≥ t), σ the normalized surface measure. *Claim:* θ := F(0) ≥ 1/10. Otherwise F(−r) = ½ for some r > 0. Then E ℓ⁻ ≥ rσ(ℓ < −r) ≥ r(1−F(−r)) = r/2, while F(t) ≤ θ(2θ)^{t/r} for t > 0, so E ℓ⁺ ≤ θr/log(1/(2θ)) < r/10. This contradicts E ℓ⁺ = E ℓ⁻. Now let M = ∫_0^∞F dt ≤ 2E ℓ⁺ = E|ℓ|. As in (i), F/θ is compared with e^{−tθ/M}, and E(ℓ⁺)^q ≤ ∫qt^{q−1}F dt ≤ θq!(M/θ)^q ≤ C(E|ℓ|)^q. The same holds for −ℓ. ∎
**Step 3 (contact points).** Let N = Σλ_jp_j⊗p_j; tr N = 1. As |p_i−p_j| ≤ D, ⟨p_i,p_j⟩ ≥ −δ.
*N ≤ δ·Id:* let Nw = μw, μ > 0, w ≠ 0, β_j = ⟨p_j,w⟩. As Σλ_jβ_j = 0, μβ_i = Σ_jλ_jβ_j(⟨p_j,p_i⟩+δ), where the brackets are ≥ 0 and Σ_jλ_j(⟨p_j,p_i⟩+δ) = δ. For |β_i| maximal this gives μ ≤ δ.
Let c_j = ⟨b,p_j⟩, ℓ_j(x) = ⟨x′,p_j⟩; then Eℓ_j = 0, Σλ_jc_j = 0, Σλ_jℓ_j = 0. From |x−p_j|² ≤ 2(1+δ) we get ⟨x,p_j⟩ ≥ −u−δ on K, and c_j ≥ −C/d. So Σλ_jc_j⁺ = Σλ_jc_j⁻ ≤ C/d. Put ε = d^{−1/2}, J = {j: c_j ≤ ε}, Λ = Σ_Jλ_j; then 1−Λ ≤ Cd^{−1/2}. Let
a = Σ_Jλ_jℓ_j², s = √a, a* = Σ_{j∉J}λ_jℓ_j², e = Σ_Jλ_jℓ_j = −Σ_{j∉J}λ_jℓ_j.
Since a+a* = ⟨Nx′,x′⟩ ≤ δ|x′|² and a/(2δ)+δ/2 ≥ s,
(3.2) τ ≥ E u+E s+E a*/(2δ); E a, E a* ≤ Cd^{−2}; E e² ≤ (1−Λ)E a* ≤ Cd^{−1/2}E a*.
**Step 4 (main inequality).** Let A = 2/(d+1), H(s) = (2A−s)⁺/(s²+A²), h(x) = H(s(x)), W = Σ_Jλ_j(ℓ_j+A)² = a+2Ae+ΛA². For s ≥ 0
(3.3) H(s)(s²+A²) = (2A−s)⁺, AH ≤ 2, sH ≤ 1, (2/A)s²H ≤ 1, H′ ≤ 0, |H′(s)|(s²+A²) ≤ 3.
(With t = s/A ≤ 2: sH = t(2−t)/(1+t²) ≤ 1, 2t²(2−t) ≤ 1+t² because (t−1)²(2t+1) ≥ 0, and −H′(s)(s²+A²) = (1+4t−t²)/(1+t²) ∈ (0,3].)
Use (2.1) with p = p_j, φ_j = u·h·(ℓ_j+A)², j ∈ J, multiply by λ_j and add. (s and H are replaced by smooth functions in an approximation: (a+κ²)^{1/2}, κ → 0, and H smoothed at 2A for a value A near 2/(d+1) for which {s = 2A} has no surface measure.) We have ∇u = −x, ∇ℓ_j = p_j, ∇s = N_Jx′/s with N_J = Σ_Jλ_jp_j⊗p_j ≤ δ·Id, so |∇s| ≤ √δ; ⟨−x,p_j−x⟩ = 1−2u−c_j−ℓ_j, ⟨p_j,p_j−x⟩ = 1−c_j−ℓ_j, and ⟨∇s,p_j−x⟩ = β_j−s with |β_j| = |⟨N_Jx′,p_j−b⟩|/s ≤ 2√δ. So the left sides of (2.1) add up to the mean of
h[(1−2u)W−Σ_Jλ_j(c_j+ℓ_j)(ℓ_j+A)²]+2uhΣ_Jλ_j(ℓ_j+A)(1−c_j−ℓ_j)+uH′(s)Σ_Jλ_j(ℓ_j+A)²(β_j−s).
The part with −s is ≥ 0 and is omitted. Σ_Jλ_j(ℓ_j+A) = e+ΛA, and because (d+1)A = 2
(d+1)W−2(e+ΛA) = (d+1)a+2e, uh(d+1)a = u(2/A)s²H(s) ≤ u.
Hence
(3.4) E[hW] ≤ E u+2E[uh|e|]+R_1+R_2+R_3+𝓔, where
R_1 = E[hΣ_Jλ_j(c_j+ℓ_j)(ℓ_j+A)²], R_2 = 2E[uhΣ_Jλ_j(ℓ_j+A)(c_j+ℓ_j)], R_3 = 2√δE[u|H′(s)|W], 𝓔 = −Σ_Jλ_jE[⟨∇φ_j,ν⟩⟨x−p_j,ν⟩].
By (3.3) hW = (2A−s)⁺+2Ahe−(1−Λ)A²h, therefore
(3.5) 2A−s−4|e|−2A(1−Λ) ≤ hW ≤ 2A+4|e|, and
(3.6) E u+E s ≥ 2A−(2A(1−Λ)+4E|e|+2E[uh|e|]+R_1+R_2+R_3+𝓔).
**Step 5 (errors).** *The bracket in (3.6) is at most Cd^{−3/2}+C(E e²)^{1/2}.* We use dE[u|e|] ≤ d(E u²)^{1/2}(E e²)^{1/2} ≤ C(E e²)^{1/2} and h ≤ 2/A = d+1.
* 2A(1−Λ) ≤ Cd^{−3/2}, 2E[uh|e|] ≤ C(E e²)^{1/2}.
* R_1: since c_j ≤ ε on J, the terms with c_j give at most εE[hW] ≤ ε(2A+4E|e|). The rest is E[h(Σ_Jλ_jℓ_j³+2Aa+A²e)] with 2Aha ≤ A², A²h|e| ≤ 2A|e| and h|Σ_Jλ_jℓ_j³| ≤ hs(Σ_Jλ_jℓ_j⁴)^{1/2} ≤ (Σ_Jλ_jℓ_j⁴)^{1/2}; by Step 2(ii) Σ_Jλ_jEℓ_j⁴ ≤ C max_jEℓ_j²·Σλ_jEℓ_j² ≤ CE|x′|²·δE|x′|² ≤ Cd^{−3}.
* R_2: the sum is a+Ae+Σ_Jλ_jc_jℓ_j+AΣ_Jλ_jc_j; the last sum is −Σ_{j∉J}λ_jc_j ≤ 0; ha ≤ A/2, hA|e| ≤ 2|e|, h|Σ_Jλ_jc_jℓ_j| ≤ h⟨Nb,b⟩^{1/2}s ≤ √δ. So R_2 ≤ (A+2√δ)E u+4E[u|e|].
* R_3: |H′|W ≤ |H′|(a+A²)+2A|H′||e| ≤ 3+6|e|/A, so R_3 ≤ 6√δE u+C√δdE[u|e|].
* 𝓔 (new): ∇φ_j = −h(ℓ_j+A)²x+2uh(ℓ_j+A)p_j+uH′(s)(ℓ_j+A)²∇s, and 0 ≤ ⟨x−p_j,ν⟩ ≤ 2, 0 ≤ ⟨x,ν⟩. The first term contributes at most 2E[hW⟨x,ν⟩] ≤ 4AE⟨x,ν⟩+8E|e| ≤ Cd^{−3/2}+8E|e|. The second one contributes at most 4E[uhΣ_Jλ_j|ℓ_j+A||⟨p_j,ν⟩|] ≤ 4E[uhW^{1/2}⟨Nν,ν⟩^{1/2}] ≤ 4√δE[uhW^{1/2}], where (hW^{1/2})² = h·hW ≤ (2/A)(2A+4|e|), so hW^{1/2} ≤ 5+3|e|/A; this is at most C√δ(E u+dE[u|e|]). The third one is at most 2√δE[u|H′|W] = R_3. ∎
**Step 6.** By (3.2) C(E e²)^{1/2} ≤ C(d^{−1/2}E a*)^{1/2} ≤ E a*/(2δ)+Cδd^{−1/2} ≤ E a*/(2δ)+Cd^{−3/2}. So (3.2) and (3.6) give τ ≥ 2A−Cd^{−3/2}, which is (3.1). ∎

*Proof of (b).* Let R = 1. By Step 1 τ ≤ (4+o(1))/d. The difference of the two sides of a/(2δ)+δ/2 ≥ s is (s−δ)²/(2δ). So Step 6 gives E(s−δ)² = o(d^{−2}), E s = δ+o(1/d), E a = δ²+o(d^{−2}). By Minkowski's inequality and Step 2(ii) (E s⁶)^{1/3} = (E a³)^{1/3} ≤ Σ_Jλ_j(Eℓ_j⁶)^{1/3} ≤ CE a ≤ Cd^{−2}. Hence E(s−δ)⁴ ≤ (E(s−δ)²)^{1/2}(E(s−δ)⁶)^{1/2} = o(d^{−4}) and E(a−δ²)² = o(d^{−4}).
Now use (2.1) for φ_j = u(ℓ_j+δ)², j ∈ J, W_δ := Σ_Jλ_j(ℓ_j+δ)² = a+2δe+Λδ²:
E[(1−2u)W_δ]−E[Σ_Jλ_j(c_j+ℓ_j)(ℓ_j+δ)²]+2E[uΣ_Jλ_j(ℓ_j+δ)(1−c_j−ℓ_j)] ≤ (d−1)E[uW_δ]+𝓔_δ.
By (3.2) E e² = o(d^{−2}), and 1−Λ = o(1). So E W_δ = 2δ²+o(d^{−2}), and as in Step 5 the left side is at least 2δ²+2δE u−o(d^{−2}). On the right side (d−1)E[u|a−δ²|] ≤ d(E u²)^{1/2}(E(a−δ²)²)^{1/2} = o(d^{−2}), so (d−1)E[uW_δ] ≤ 2dδ²E u+o(d^{−2}); and as for 𝓔, 𝓔_δ ≤ 2E[W_δ⟨x,ν⟩]+4√δE[uW_δ^{1/2}] ≤ C(E W_δ²)^{1/2}(E⟨x,ν⟩)^{1/2}+C√δ(E u²)^{1/2}(E W_δ)^{1/2} = o(d^{−2}). With θ = dδ ∈ [1,C] and υ = dE u ≤ C we get θ²+θυ ≤ θ²υ+o(1), i.e. (θ−1)(υ−1) ≥ 1−o(1). On the other hand (θ+υ)/d = E s+E u+o(1/d) ≤ (4+o(1))/d, so (θ−1)+(υ−1) ≤ 2+o(1). As θ ≥ 1, both numbers are positive and tend to 1. So δ = (2+o(1))/d and diam K_d = (2+2δ)^{1/2} = √2(1+(1+o(1))/d). Finally tr N = 1 and N ≤ δ·Id for every choice of the p_j; so the number of the p_j is at least rank N ≥ 1/δ. ∎

## 4. What extremal bodies look like

In this section K is extremal for R: o = 0, R = 1, b = λv, |v| = 1, λ = B_d. Write y = ⟨x,v⟩, n_v = ⟨n,v⟩, S for the unit sphere, Z = K∩S (contact points), N_q for the cone of outer normals at q ∈ ∂K, F_n for the face of K with the outer normal n. A contact point p is called *superfluous* if there is a finite P ⊂ Z∖{p} with 0 ∈ conv P. For a convex body L let J(L) = ∫_{∂L}(y−λ)dS. If L ⊂ B(0,1) and 0 ∈ conv(L∩S), then o(L) = 0, R(L) = 1, so
(4.1) J(L) ≤ 0 = J(K).

**Theorem 4.** (a) Let Z₋ be the set of the contact points with y < (d−1)λ/(d+3). No point of Z₋ is superfluous. So Z₋ is contained in every finite P ⊂ Z with 0 ∈ conv P; it is not empty and has at most d+1 points.
(b) Let q be an exposed point of K with y < λ that is not a contact point or is a superfluous contact point. Then K is smooth at q (N_q is a ray), and every normal n ≠ 0 at q satisfies n_v > 0.
(c) If n_v < 0, then every extreme point of F_n below the level λ is a contact point that is not superfluous. So K and conv(P∪{x ∈ K: y ≥ λ}), P the finite set of the contact points that are not superfluous, have the same supporting hyperplanes with normals n, n_v < 0: seen from below, K is the convex hull of at most d+1 contact points and of its part above the level of b.

*Proof.* Let q be exposed by the unit vector n, F_n = {q}, y_q < λ, and let q be not a contact point or superfluous. For small t > 0 the body K_t = K∩{⟨x,n⟩ ≤ h_K(n)−t} satisfies the hypotheses of (4.1), because Q_t = K∩{⟨x,n⟩ ≥ h_K(n)−t} shrinks to q. Let β_t = K∩{⟨x,n⟩ = h_K(n)−t}, let Γ_t be the part of ∂K in Q_t, and w = y−λ. The divergence theorem for the field wn on Q_t gives ∫_{Γ_t}w⟨n,ν⟩dS−∫_{β_t}w = n_v|Q_t|. So by (4.1)
(4.2) 0 ≤ J(K)−J(K_t) = ∫_{Γ_t}w(1−⟨n,ν⟩)dS+n_v|Q_t|.
For small t w < 0 on Q_t. Hence n_v > 0.
*Smoothness.* Suppose dim N_q ≥ 2. The set of normals that expose q contains the relative interior of N_q. So we may choose n and a unit vector m ⊥ n such that n exposes q and n±κm ∈ N_q for some κ > 0. Then |⟨x−q,m⟩| ≤ t/κ for x ∈ Q_t. Let a_t be the (d−1)-dimensional measure of the projection of Q_t to m^⊥, and ℓ_t the (d−2)-dimensional measure of the projection of β_t to {m,n}^⊥. Then |Q_t| ≤ (2t/κ)a_t, |β_t| ≤ (2t/κ)ℓ_t, a_t ≥ tℓ_t/(d−1), so |β_t| ≤ C a_t. Lines parallel to m that meet the interior of Q_t meet Γ_t twice; so ∫_{Γ_t}|⟨m,ν⟩|dS ≥ 2a_t, while ∫_{Γ_t}⟨n,ν⟩dS = |β_t|. Therefore |Γ_t| ≥ (|β_t|²+4a_t²)^{1/2} and ∫_{Γ_t}(1−⟨n,ν⟩)dS = |Γ_t|−|β_t| ≥ c a_t with c > 0 independent of t. For small t the right side of (4.2) is at most −½(λ−y_q)c a_t+(2t/κ)a_t < 0, a contradiction. This proves (b).
(a) Let p ∈ Z be superfluous, y_p < λ. As K ⊂ B(0,1), n = p exposes p, and by (b) y_p > 0. Near p let ∂K be the graph of the depth u(z) = 1−⟨x,p⟩ over z ∈ p^⊥; u is convex, u(0) = 0, |z|² ≤ 2u. With Ω_t = {u < t} we have |Q_t| = ∫_{Ω_t}(t−u)dz, and for t → 0
∫_{Γ_t}(1−⟨p,ν⟩)dS = ∫_{Ω_t}((1+|∇u|²)^{1/2}−1)dz ≥ (1−o(1))·½∫_{Ω_t}|∇u|²dz
(by (b) K is smooth at p, so ∇u → 0). By convexity ⟨∇u,z⟩ ≥ u ≥ |z|²/2; hence |∇u|² ≥ ⟨∇u,z⟩²/|z|² ≥ ½⟨∇u,z⟩, and ∫_{Ω_t}⟨∇u,z⟩dz = (d−1)∫_{Ω_t}(t−u)dz, because the field (t−u)z vanishes on ∂Ω_t. So ∫_{Γ_t}(1−⟨p,ν⟩)dS ≥ (1−o(1))·¼(d−1)|Q_t|, and (4.2) gives y_p ≥ ¼(d−1)(λ−y_p), i.e. y_p ≥ (d−1)λ/(d+3). So the points of Z₋ are not superfluous. If 0 = Σμ_jp_j with p_j ∈ Z, μ_j > 0, then some p_j has y ≤ 0. By Carathéodory's theorem there is such a representation with at most d+1 points, and it contains Z₋.
(c) Let n_v < 0, let q be an extreme point of F_n with y_q < λ, and suppose that q is not a contact point or is superfluous. By Straszewicz's theorem there are exposed points q′ of F_n arbitrarily close to q. Let m expose q′ in F_n. As ε → 0, the faces F_{n+εm} converge to q′; and since almost all directions have a face that is a single point, there are unit vectors n_i → n/|n| and exposed points q_i of K with F_{n_i} = {q_i}, q_i → q. For large i n_i has a negative component along v, y < λ at q_i, and q_i is not a contact point or is superfluous (a finite P ⊂ Z∖{q} does not contain q_i for large i, or |q_i| < 1 if |q| < 1). This contradicts (b). The last sentence of (c) follows, since h_K(n) is the maximum of ⟨·,n⟩ over the extreme points of F_n. A contact point that is not superfluous is contained in every finite P as above; so there are at most d+1 of them. ∎

*Remark.* In the plane the bodies K_k of the paper `centres-planar-table` show that extreme points inside the disc below the level of b do occur (two arcs of catenaries, n_v > 0). In dimension d ≥ 3 the numerical extremal bodies of Section 5 have no extreme points in the open ball. We do not prove this.

## 5. The best bodies known (numerical)

**The class.** Let e ⊥ v be unit vectors, (x,r,θ) with x = ⟨·,e⟩, r = distance from the line ℝe, θ = angle between v and the component orthogonal to e; so y = r cos θ. Let 0 < α < π/2, ψ: [0,α] → (0,π/2), and let C be the part of the unit sphere {θ ≤ α, |x| ≤ cos ψ(θ)}. The body is K = conv({e,−e}∪C). Its boundary consists of C, of the lateral part {θ = α} (two half-planes for d = 3), and of two cones with the apices ±e over the curves γ_± = {θ ≤ α, x = ±cos ψ(θ)}. With ϱ = cot(ψ/2), t = 1−cos ψ, S(m,ψ) = ∫_ψ^{π/2}sin^m, we have (up to the factor 2|S^{d−3}|)
|∂K| = ∫_0^αsin^{d−3}θ[S(d−2,ψ)+f]dθ+sin^{d−3}α·[(sin ψ_α)^{d−2}/((d−2)(d−1))+S(d−3,ψ_α)/(d−1)],
f = (t^{d−1}/(d−1))ϱ^{d−3}(ϱ²+ϱ⁴+ϱ′²)^{1/2}, ψ_α = ψ(α),
and ⟨b,v⟩|∂K| is the same expression with S(d−1,ψ)cos θ, ((d−1)/d)f sin ψ cos θ, cos α(sin ψ_α)^{d−1}/((d−1)d), cos α S(d−2,ψ_α)/d in place of the four terms. (Checked against a triangulation.) So the best body of the class is given by a variational problem in one variable; the curve γ solves a nonlinear differential equation of the second order with free end points, and the angle α is a further unknown.

| d | c_{d−1} | best value in the class | α | height of γ in the middle, at the end | min(1−1/(2d), Theorem 2) |
|---|---|---|---|---|---|
| 3 | 0.42787 | 0.52747 | 0.5279 | 0.607, 0.746 | 0.83333 |
| 4 | 0.59708 | 0.64306 | 0.3261 | 0.750, 0.828 | 0.87226 |
| 5 | 0.68964 | 0.71627 | 0.2392 | 0.825, 0.874 | 0.89086 |
| 6 | 0.74812 | 0.76554 | 0.1900 | 0.870, 0.903 | 0.90444 |
| 8 | 0.81779 | 0.82695 | 0.1356 | 0.920, 0.935 | 0.92308 |
| 10 | 0.85776 | 0.86341 | 0.1058 | 0.947, 0.953 | 0.93537 |

**Tests.** For d = 3 and 4 the height of b was maximized over convex hulls of 300 to 800 points of the ball (gradient ascent, no symmetry assumed) that contain prescribed contact points. For two antipodal contact points at the height 0 the maximum found is 0.52700 (d = 3, 800 points) and 0.6401 (d = 4, 400 points), and the polytopes approximate the bodies above. All other contact sets gave less, d = 3: regular triangle 0.4208, (0,π±0.1) 0.5049, two points at the height −0.05 and one at the top 0.5037, antipodal pair tilted by 0.1 or 0.3: 0.5255, 0.5166; d = 4: regular triangle 0.530.
**Conjecture.** B_d is the maximum of the class, for every d ≥ 3. For d = 3 also Δ_3 = ½B_3.
**Why a cone at ±e, and no curved piece as in the plane.** On the cone over γ with the apex e move the body outwards by a function that is linear on every segment from e to γ, zero at e. If γ is stationary, the first variation of ∫(y−λ)dS on such a segment is balanced by the gain on the sphere, which is ≥ 0 if γ lies above the level λ of b. This implies that all concave bulges of the segments decrease the functional. In the plane the corresponding contact point lies below the level of b, and catenaries appear; for d ≥ 3 the lateral part of ∂K forces γ to lie above it (table).
