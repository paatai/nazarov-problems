Curated by Paata Ivanisvili

# N121, second target: Steiner point, centroid and boundary centroid; the mean width without the preprint

Problem id: N121. Constructor A. Started 22 December 2026, 02:54 PT.

**Status: PROVED** (complete proofs below; not yet audited).
* **Theorem 1** settles the pair (Steiner point, boundary centroid) for the directional width in every dimension: the sharp constant is (2d−3)/(2d−2). It answers Problem 6.4 of the project's paper `centers-mean-width` ("the missing lemma") positively.
* **Theorem 2** is a complete proof of |⟨c(∂K)−c(K),u⟩| ≤ D_d w_K(u) in every dimension. The result is Theorem 1.1 of the unrefereed preprint arXiv:2611.11635. We wrote the proof before we read the text of the preprint; afterwards we found that the preprint takes the same route (Section 10). So nothing in Theorem 2 is new, but the statement is now checked twice, and the sharp constant D_d/γ_d for the mean width (Theorem 3) does not have to be called conditional.
* **Not proved:** |g−o| ≤ c_dR for all bodies if d ≥ 3. Section 8 reports what was tried and the numerical evidence for it.

## 1. Claims

> **Notation.** d ≥ 2, n = d−1; K ⊂ R^d a convex body (compact, convex, interior points); c(K) the centroid; c(∂K) the centroid of the (d−1)-dimensional surface measure of ∂K; s(K) = ∫∇h_K dσ the Steiner point (σ the rotation invariant probability measure on the unit sphere, h_K the support function); w_K(u) = h_K(u)+h_K(−u) the width in the direction of the unit vector u; w̄(K) = ∫w_K dσ the mean width; γ_d the mean width of a segment of length 1.
> **The constant D_d.** For an affine function ℓ ≥ 0 on [0,1], ℓ ≢ 0, let I_j(ℓ) = ∫_0^1 t^jℓ(t)^{d−2}dt, and D_d = max_ℓ ( I_2(ℓ)/I_1(ℓ) − I_1(ℓ)/I_0(ℓ) ).
>
> **Theorem 1.** For d ≥ 3, every K and every unit vector u: |⟨s(K)−c(∂K),u⟩| < ((2d−3)/(2d−2))·w_K(u). The constant is optimal for every d ≥ 3.
>
> **Theorem 1' (refined form).** Let d ≥ 2, let K have the projection [0,1] on the first axis, and let K_t = {y ∈ R^n: (t,y) ∈ K}. Let T ∈ [0,1] be the smallest number such that for every unit vector ω ∈ R^n the width t ↦ w_{K_t}(ω) is nonincreasing on [T,1]. Then ⟨s(K),e_1⟩ ≤ (1+T)/2 and ⟨c(∂K),e_1⟩ ≥ T/(2(d−1)). Moreover, if some width t ↦ w_{K_t}(ω) is nondecreasing on [0,1], then ⟨c(∂K),e_1⟩ ≥ 1/(2(d−1)).
>
> **Theorem 2.** For every d ≥ 2, every K and every unit vector u: |⟨c(∂K)−c(K),u⟩| ≤ D_d·w_K(u).
>
> **Theorem 3.** For every d ≥ 2 and every K: |c(∂K)−c(K)| ≤ D_d·diam K and |c(∂K)−c(K)| < (D_d/γ_d)·w̄(K). Both constants are optimal for every d ≥ 2.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T1, T1' | Steiner point and boundary centroid | [proved]; the half ⟨s,e_1⟩ ≤ (1+T)/2 and the optimality are known from the paper `centers-mean-width`, short proofs are repeated |
| T2 | width bound for the two centroids | [proved]; the statement for d ≥ 3 is Theorem 1.1 of arXiv:2611.11635 (unrefereed), for d = 2 Nazarov–Ryabogin–Yaskin 2025; same route as in the preprint, written without its text |
| T3 | diameter, mean width | [proved]; upper bounds from T2; the optimality is known (arXiv:2611.11635, Section 4; paper `centers-mean-width`, Proposition 7.3) |
| N | random tests of Lemma 2, of ⟨c(∂K),e_1⟩ ≥ 1/(2(d−1)) and of (6.1), d = 3 (`code_A/check_boundary_lemma.py`, `code_A/check_two_centroids.py`); no violation | [numerical], not used |
| C | \|g−o\| ≤ c_dR for all bodies, d ≥ 3 | conjecture, [numerical] support, Section 8 |

## 3. The common tool: Cauchy's formula and a shear

**Shadows.** Let K have the projection [0,1] on the first axis ("normalized"); write points as (t,y), t ∈ R the *height*, y ∈ R^n. Let P ⊂ R^n be the projection of K along e_1. For y ∈ P let h_1(y) ≤ h_2(y) be the smallest and the largest height of a point of K above y. h_1 is convex, h_2 is concave, 0 ≤ h_1 ≤ h_2 ≤ 1. Put L = h_2−h_1, m = (h_1+h_2)/2.

**Lemma 1.** Let q be an affine function of the height, q(t) = t−β.
(a) If ∫_P(h_1+h_2−2β)dy ≥ 0 holds for K and for all bodies {(t,y+ta): (t,y) ∈ K}, a ∈ R^n, then ⟨c(∂K),e_1⟩ ≥ β.
(b) ⟨c(∂K),e_1⟩ is an average (with a probability measure on R^n) of the numbers |P_a|^{-1}∫_{P_a}m_a dy, where P_a, m_a belong to the sheared bodies K^a = {(t,y+ta): (t,y) ∈ K}. The centroid height ⟨c(K^a),e_1⟩ = (∫_{P_a}L_am_a)/(∫_{P_a}L_a) does not depend on a.

*Proof.* For a unit vector θ let P_θK be the projection of K to θ^⊥, and for z ∈ P_θK let x^±(z) be the end points of the chord K∩(z+Rθ). For a bounded Borel function f on ∂K the area formula gives ∫_{∂K}f(x)|⟨ν(x),θ⟩|dS = ∫_{P_θK}(f(x^+)+f(x^−))dz. Integrate over θ; ∫|⟨ν,θ⟩|dσ(θ) = γ_d for every unit vector ν. So
(3.1)  γ_d∫_{∂K}f dS = ∫dσ(θ)∫_{P_θK}(f(x^+)+f(x^−))dz.
Let f be a function of the height only. Let θ_1 = ⟨θ,e_1⟩ ≠ 0 and θ' ∈ R^n the other coordinates. The shear S(t,y) = (t,y−tθ'/θ_1) maps θ to θ_1e_1 and keeps all heights. It maps chords parallel to θ to vertical chords, and it induces a linear bijection from θ^⊥ to R^n with a constant Jacobian J_θ > 0. So the inner integral in (3.1) is J_θ^{-1}∫_{P_a}(f(h_{1,a})+f(h_{2,a}))dy with a = −θ'/θ_1. With f = q this gives (a). With f = 1 and f = height we get (b); the weight of θ is |P_θK|/∫|P_θ'K|dσ(θ'). Finally ∫_{h_1}^{h_2}t dt = Lm, and a shear preserves volume and heights. ∎

## 4. Proof of Theorem 1' and Theorem 1

**Lemma 2 (one shadow, increasing width).** Let K be normalized, and let ω ∈ R^n be a unit vector such that w(t) = w_{K_t}(ω) is nondecreasing on [0,1]. Then ∫_P(h_1+h_2)dy ≥ |P|/n.

*Proof.* Let ϱ(t) = h_{K_t}(ω), which is concave, and λ(t) = −h_{K_t}(−ω) = ϱ(t)−w(t), which is convex. W := w(1) > 0.

*ϱ may be assumed nondecreasing.* If it is not, then by concavity ϱ is strictly decreasing on some interval [t_2,1]. There λ(t')−λ(t) = ϱ(t')−ϱ(t)−(w(t')−w(t)) < 0 for t < t'. So the convex function λ is decreasing near 1, hence on [0,1]. Replace ω by −ω; this replaces ϱ by −λ and keeps w.

Let m_0 = min λ = min_P⟨·,ω⟩ and κ = λ(1)−m_0 ≥ 0. Since ϱ is nondecreasing, max_P⟨·,ω⟩ = ϱ(1) = m_0+κ+W.

*(1) Lower heights.* If κ > 0, then ϱ(t) ≤ m_0+W+κt for all t ∈ [0,1]. Indeed let λ(t_0) = m_0; t_0 < 1. For t ≥ t_0 convexity gives λ(t) ≤ m_0+κ(t−t_0)/(1−t_0) ≤ m_0+κt, and ϱ = λ+w ≤ λ+W. For t < t_0, ϱ(t) ≤ ϱ(t_0) ≤ m_0+W. If y ∈ P and t = h_1(y), then y ∈ K_t, so ⟨y,ω⟩ ≤ ϱ(t). Hence
(4.1)  h_1(y) ≥ ξ(y) := (⟨y,ω⟩−m_0−W)/κ.
Let P_1 = {y ∈ P: ⟨y,ω⟩ ≤ m_0+W} and P_2 = {y ∈ P: ⟨y,ω⟩ ≥ m_0+W}. If κ > 0, then P_2 is an n-dimensional convex body on which ξ takes exactly the values in [0,1]. By the inequality of Minkowski and Radon the mean of ξ over P_2 is at least 1/(n+1). With h_1 ≥ 0 on P_1:
(4.2)  ∫_Ph_1 ≥ |P_2|/(n+1).
If κ = 0, then |P_2| = 0 and (4.2) is trivial.

*(2) A chord.* Choose a, a' ∈ K_1 with ⟨a,ω⟩ = ϱ(1), ⟨a',ω⟩ = λ(1), and c = a−a'; so ⟨c,ω⟩ = W and [a',a] ⊂ K_1. Let π: R^n → ω^⊥ be the linear projection along c, Z = π(P), and |Z| its (n−1)-dimensional volume (|Z| = 1 if n = 1). In the coordinates y = z+uc, z ∈ ω^⊥, u ∈ R, dy = W dz du. For z ∈ Z the fibre {u: z+uc ∈ P} is an interval of length p(z), and |P| = W∫_Zp dz. On P_1 the function ⟨·,ω⟩ varies by at most W, so the fibres of P_1 have length at most 1:
(4.3)  |P_1| ≤ W|Z|.

*(3) Upper heights.* The set {(t,y): y ∈ P, 0 ≤ t ≤ h_2(y)} is convex and contains {0}×P and {1}×[a',a]. So {h_2 ≥ t} ⊃ (1−t)P+t[a',a]. For t < 1 this set has the projection (1−t)Z+tπ(a) along c, and its fibre over (1−t)z+tπ(a) has the length (1−t)p(z)+t. So its volume is
 (1−t)^{n−1}W∫_Z((1−t)p(z)+t)dz = (1−t)^n|P|+t(1−t)^{n−1}W|Z|.
Integrate over t ∈ [0,1]; ∫_0^1t(1−t)^{n−1}dt = 1/(n(n+1)):
(4.4)  ∫_Ph_2 ≥ |P|/(n+1)+W|Z|/(n(n+1)).

*(4) Sum.* By (4.2), (4.4), (4.3) and n ≥ 1,
 ∫_P(h_1+h_2) ≥ |P|/(n+1)+(|P_1|+n|P_2|)/(n(n+1)) ≥ |P|/(n+1)+|P|/(n(n+1)) = |P|/n. ∎

**Proof of the last sentence of Theorem 1'.** A shear K ↦ K^a translates the sections and does not change their widths. So Lemma 2 holds for all K^a, and Lemma 1 (a) with β = 1/(2n) gives the claim. ∎

**Proof of ⟨c(∂K),e_1⟩ ≥ T/(2(d−1)).** Let T > 0; put β = T/(2n).
*There is a unit vector ω for which w_{K_t}(ω) is nondecreasing on [0,T].* The functions w_{K_t}(ω) are concave in t and continuous in (t,ω) on [0,1]×S^{n−1} (for t in the open interval by convexity, at the ends by compactness of K). By the minimality of T, for each j there is ω_j such that w_{K_t}(ω_j) is not nonincreasing on [T−1/j,1]. So the smallest maximizer of this concave function is larger than T−1/j, and the function is nondecreasing on [0,T−1/j]. Take a limit point ω of ω_j.
Let Q = K∩{x_1 ≤ T}. The body T^{-1}Q is normalized, and its section widths in the direction ω are nondecreasing on [0,1]. By the statement just proved, ∫_{∂Q}(x_1−β)dS ≥ 0.
If T < 1, then up to null sets ∂Q is ∂K∩{x_1 < T} together with {T}×K_T. The part of ∂K above the height T projects along e_1 onto a set that contains K_T, so its area is at least |K_T|. As T ≥ β,
 ∫_{∂K}(x_1−β)dS−∫_{∂Q}(x_1−β)dS ≥ (T−β)(area of ∂K∩{x_1 > T}−|K_T|) ≥ 0.
So ⟨c(∂K),e_1⟩ ≥ β. For T = 0 the claim is trivial. ∎

**Proof of ⟨s(K),e_1⟩ ≤ (1+T)/2.** For almost all θ the point x(θ) ∈ K with ⟨x(θ),θ⟩ = h_K(θ) is unique, and s(K) = ∫x(θ)dσ(θ). It is enough that x(θ)_1+x(−θ)_1 ≤ 1+T for almost all θ. Let θ = (cos ψ, ω sin ψ), sin ψ > 0; exchanging θ and −θ we may assume cos ψ ≥ 0. The height t^+ = x(θ)_1 is the unique maximizer of the concave function H^+(t) = t cos ψ+sin ψ·h_{K_t}(ω), and t^− = x(−θ)_1 that of H^−(t) = −t cos ψ+sin ψ·h_{K_t}(−ω). If t^− ≤ T we are done. Let t^− > T and T < t < t' < t^−. Then H^−(t') ≥ H^−(t), so sin ψ(h_{K_{t'}}(−ω)−h_{K_t}(−ω)) ≥ (t'−t)cos ψ. As w_{K_{t'}}(ω) ≤ w_{K_t}(ω), sin ψ(h_{K_{t'}}(ω)−h_{K_t}(ω)) ≤ −(t'−t)cos ψ, that is H^+(t') ≤ H^+(t). By concavity H^+ is nonincreasing on [T,1], so t^+ ≤ T, and t^++t^− ≤ T+1. ∎

**Proof of Theorem 1.** By a similarity and the reflection x_1 → 1−x_1 it is enough to show ⟨s(K)−c(∂K),e_1⟩ < (2d−3)/(2d−2) for normalized K. By Theorem 1' the left side is at most (1+T)/2−T/(2(d−1)) = 1/2+T(d−2)/(2(d−1)) ≤ (2d−3)/(2d−2). Equality would need T = 1 (as d ≥ 3) and ⟨s(K),e_1⟩ = 1. But x(θ)_1 ≤ 1, and x(θ)_1 → 0 as θ → −e_1, so ⟨s(K),e_1⟩ < 1.
*Optimality.* Write R^d = R×R^{d−2}×R and V_N = {(t,y,z): 0 ≤ t ≤ 1, |y| ≤ N(1−t), |z| ≤ N³+N²t}, N → ∞. For θ = (θ_1,θ_y,θ_z), h(θ) = max_t(tθ_1+N(1−t)|θ_y|+(N³+N²t)|θ_z|). If |θ_z| > (N+1)/N², the coefficient of t is positive and x(θ)_1 = 1. The measure of these θ tends to 1, so ⟨s(V_N),e_1⟩ → 1. Divide areas by the area of the base {t = 0}: the lateral part {|y| = N(1−t)} has the area √(1+N^{−2})(d−2)∫_0^1(1−t)^{d−3}(1+t/N)dt → 1 and the first moment → (d−2)∫_0^1t(1−t)^{d−3}dt = 1/(d−1); the two facets |z| = N³+N²t have the area √(1+N⁴)/((d−1)N³) → 0. So ⟨c(∂V_N),e_1⟩ → ½·(0+1/(d−1)), and the difference tends to (2d−3)/(2d−2). ∎

## 5. The needle inequality

Let ℓ ≥ 0 be affine on [0,1], ℓ ≢ 0, and ϱ = ℓ^{n−1}/∫_0^1ℓ^{n−1}, a probability density on [0,1] with n−1 = d−2. E, Var, Cov refer to ϱ. Let e = E s, ē = 1−e, V = Var(s) (s the coordinate). Write D = D_d. **Facts.**
(F1) V/e = I_2/I_1−I_1/I_0 ≤ D, and V/ē ≤ D by the reflection s → 1−s. The restriction of ϱ to a subinterval, rescaled to [0,1], is of the same form. D ≥ 1/6 (take ℓ = 1).
(F2) ϱ is log-concave. For a concave function h ≥ 0 on [0,1] the function G(t) = ϱ{h ≥ t} is log-concave on [0,max h] (Prékopa), nonincreasing, G(0) = 1.

**Lemma 3.** (a) If h: [0,1] → [0,1] is concave, then Var(h) ≤ E(h)/3. (b) V ≤ eē/2. (c) If u ≥ 0 is concave and A is affine with values in [0,1], then Cov(u,A) ≤ D·E u.

*Proof.* (a) Let y = E h = ∫_0^1G dt; 0 < y < 1 (the other cases are trivial). Choose λ > 0 with ∫_0^1e^{−λt}dt = y. The function log G(t)+λt is concave and 0 at t = 0, and ∫_0^1(G−e^{−λt}) = 0. So G−e^{−λt} is ≥ 0 on some [0,t_0] and ≤ 0 on [t_0,1], and ∫_0^1(t−t_0)(G−e^{−λt})dt ≤ 0. Hence E h² = 2∫_0^1tG ≤ 2∫_0^1te^{−λt}dt. With z = e^{−λ}, y = (1−z)/λ and 2∫_0^1te^{−λt}dt = 2(1−z−λz)/λ², the inequality 2∫te^{−λt}−y² ≤ y/3 is 3(1−z²) ≤ λ(1+5z), that is 6 sinh λ ≤ λ(e^λ+5). The difference of the right and the left side is
 Σ_{j≥1}λ^{2j}/(2j−1)! + Σ_{j≥1}λ^{2j+1}(2j−5)/(2j+1)! ≥ λ²−λ³/2+λ⁴/6−λ⁵/120+λ⁶/120 = λ²(1−λ/2+λ²/12)+λ⁴(1/12−λ/120+λ²/120) ≥ 0,
because both quadratic polynomials have negative discriminants.
(b) *V ≤ e².* With h = s, G is log-concave on [0,1]; extend it by 0. Compare with e^{−t/e} on [0,∞), which has the same integral e: as in (a), ∫tG ≤ ∫te^{−t/e} = e², so E s² ≤ 2e². By reflection V ≤ ē². *V ≤ 1/12.* Let ce^{κs} be the density on [0,1] with the mean e. log ϱ minus an affine function is concave, and the two densities have the same mass and mean; so (unless they agree) ϱ−ce^{κs} has the signs −,+,− on three consecutive intervals, separated by α_1 < α_2, and ∫(s−α_1)(s−α_2)(ϱ−ce^{κs})ds ≤ 0. So V is at most the variance of ce^{κs}, which is 1/κ²−1/(4sinh²(κ/2)) (1/12 for κ = 0). This is ≤ 1/12, because sinh²x ≤ x²/(1−x²/3) for 0 < x² < 3: the coefficients satisfy 2^{2j−1}/(2j)! ≤ 3^{−(j−1)}, by induction with 4/((2j+1)(2j+2)) ≤ 1/3. *Conclusion.* If e ≤ 1/3, then V ≤ e² ≤ eē/2; if ē ≤ 1/3, then V ≤ ē² ≤ eē/2; otherwise eē/2 ≥ 1/9 > 1/12 ≥ V.
(c) By the reflection s → 1−s let A = A(0)+cs, 0 ≤ c ≤ 1. A nonnegative concave function is a positive combination (integral) of the functions 1−s, s and the tents u_p(s) = min(s/p,(1−s)/(1−p)). For each of them s/u_p(s) is nondecreasing, so the mean of s with the weight u_pϱ is at most its mean with the weight sϱ, which is e+V/e. So Cov(u,s) = E(us)−e·E u ≤ (V/e)E u ≤ D·E u. ∎

**Lemma 4 (needle inequality).** Let h_1, h_2 be continuous on [0,1], h_1 convex, h_2 concave, 0 ≤ h_1 ≤ h_2 ≤ 1, L = h_2−h_1, m = (h_1+h_2)/2. Then Cov(L,m) ≤ D·E L.

*Proof.* Let A be the affine function with A(0) = h_2(0), A(1) = h_2(1). Then A ≤ h_2, and h_1 ≤ A since h_1 lies below its own chord. So u_1 = A−h_1 and u_2 = h_2−A are concave and ≥ 0. As L = u_1+u_2 and m = A+(u_2−u_1)/2,
 Cov(L,m) = Cov(u_1,A)+Cov(u_2,A)+½Var(u_2)−½Var(u_1).
By Lemma 3 (c), Cov(u_1,A) ≤ D·E u_1. It remains to show
(5.1)  Cov(u_2,A)+½Var(u_2) ≤ D·E u_2.
Put 𝒲(f) = ½Var(f)+D·E f, g = 1−h_2, g_A = 1−A. A direct computation shows that (5.1) is the same as 𝒲(g) ≤ 𝒲(g_A). The functional 𝒲 is convex. g is convex, 0 ≤ g ≤ 1, and g, g_A have the same boundary values k = 1−h_2(0), k' = 1−h_2(1).

*Reduction.* First we pass to a function with a zero. If k = 0 or k' = 0, put ĝ = g; it has a zero at an end point. If k, k' > 0, then g_A > 0 on [0,1]; let θ = min g/g_A ∈ [0,1]. If θ = 1, then g ≥ g_A, so g = g_A, and there is nothing to prove. If θ < 1, then ĝ = (g−θg_A)/(1−θ) is convex, ≥ 0, has the boundary values k, k' and a zero; by convexity 𝒲(g) ≤ θ𝒲(g_A)+(1−θ)𝒲(ĝ), so it is enough to treat ĝ. Let ĝ(s_0) = 0. On [0,s_0] ĝ is convex and nonincreasing from k to 0, so there ĝ(s) = k∫(1−s/σ)_+dν_1(σ) with a probability measure ν_1 on (0,s_0] (if s_0 = 0, then k = 0 and there is no such part); on [s_0,1], ĝ(s) = k'∫((s−σ)/(1−σ))_+dν_2(σ) with ν_2 on [s_0,1). So ĝ is an average (over ν_1⊗ν_2) of the functions kg_1+k'g_2,
 g_1 = (1−s/s_1)_+, g_2 = ((s−s_2)/(1−s_2))_+, 0 < s_1 ≤ s_2 < 1,
and by convexity it is enough to show F := 𝒲(g_A)−𝒲(kg_1+k'g_2) ≥ 0 for k, k' ∈ [0,1]. (If s_0 = 0 or s_0 = 1, then k = 0 or k' = 0, only one of the two functions occurs, and s_2 = 0 or s_1 = 1 is allowed; this case is covered by Φ_2(k') ≥ 0, Φ_1(k) ≥ 0 below.)

*The function F.* Let γ_i = E g_i, V_i = Var(g_i), Δ_1 = ē−γ_1, Δ_2 = e−γ_2. Since g_1 ≤ 1−s and g_2 ≤ s, Δ_i ≥ 0. Since g_1g_2 = 0, Cov(g_1,g_2) = −γ_1γ_2; and g_A = k(1−s)+k's. So
 F = Φ_1(k)+Φ_2(k')−kk'(V−γ_1γ_2), Φ_1(k) = ½k²(V−V_1)+kDΔ_1, Φ_2(k') = ½k'²(V−V_2)+k'DΔ_2.
*Φ_1(1) ≥ 0.* For 0 < ς ≤ 1 let g_ς = (1−s/ς)_+, w = ∂g_ς/∂ς = (s/ς²)1_{s<ς}. Then (d/dς)𝒲(g_ς) = Cov(g_ς,w)+D·E w = E w·(E_w g_ς−E g_ς+D), where E_w is the mean with the density proportional to wϱ. Let e_1, e_2 be the means of s/ς on [0,ς] with the weights ϱ and sϱ. Then E_wg_ς = 1−e_2, E g_ς ≤ 1−e_1, and e_2−e_1 ≤ D by (F1) for the needle [0,ς]. So the derivative is ≥ 0, 𝒲(g_1) ≤ 𝒲(1−s), and this is Φ_1(1) ≥ 0. By reflection Φ_2(1) ≥ 0.
If V ≥ V_1, then Φ_1(k) ≥ kDΔ_1. If V < V_1, then Φ_1 is concave, Φ_1(0) = 0, so Φ_1(k) ≥ kΦ_1(1). In both cases Φ_1(k) ≥ kμ_1 with μ_1 = min(Φ_1(1),DΔ_1) ≥ 0, and likewise Φ_2(k') ≥ k'μ_2. So F ≥ kμ_1+k'μ_2−kk'(V−γ_1γ_2). The right side is affine in k and in k', so its minimum over the square is attained at a corner. Hence F ≥ 0 follows from
(5.2)  μ_1+μ_2 ≥ V−γ_1γ_2.
*Case 1: μ_1 = DΔ_1, μ_2 = DΔ_2.* Put x_1 = γ_1/ē, x_2 = γ_2/e ∈ [0,1]. By (F1), DΔ_1+DΔ_2 ≥ V(1−x_1)+V(1−x_2). As eē−V = E s(1−s) ≥ 0, V−γ_1γ_2 ≤ V(1−x_1x_2). The difference is at least V(1−x_1)(1−x_2) ≥ 0.
*Case 2: μ_1 = Φ_1(1), μ_2 = Φ_2(1).* With h = 1−g_1−g_2, Φ_1(1)+Φ_2(1)−(V−γ_1γ_2) = D·E h−½Var(h). h is concave with values in [0,1]; by Lemma 3 (a) and D ≥ 1/6 this is ≥ 0.
*Case 3: μ_1 = Φ_1(1), μ_2 = DΔ_2.* Let f = V/e ≤ D. DΔ_2 ≥ f(e−γ_2) = V−fγ_2, so μ_1+μ_2−(V−γ_1γ_2) ≥ Φ_1(1)−γ_2(f−γ_1). If γ_1 ≥ f, this is ≥ 0. Let γ_1 < f. As γ_2 ≤ e and V_1 ≤ E g_1² ≤ γ_1, it is at least
 ½V−½γ_1+Dē−Dγ_1−V+eγ_1 = Dē−½V−γ_1(½+D−e).
If ½+D−e ≤ 0, this is ≥ Dē−½V ≥ 0 because V ≤ Dē. If ½+D−e > 0, replace γ_1 by f; with V = ef we get the lower bound D(ē−f)−½fē. By Lemma 3 (b), f ≤ ē/2; so with D ≥ f it is ≥ f(ē−f)−½fē = f(ē/2−f) ≥ 0.
*Case 4: μ_1 = DΔ_1, μ_2 = Φ_2(1)* follows from Case 3 by the reflection s → 1−s. ∎

## 6. Proof of Theorem 2

By approximation we may assume that K is a polytope (both centroids are continuous in the Hausdorff metric), and by a similarity that u = e_1 and K is normalized. By Lemma 1 (b), ⟨c(∂K)−c(K),e_1⟩ is an average of the numbers E_{P_a}m_a−⟨c(K^a),e_1⟩ (E_P the mean over P with the uniform measure). So it is enough to show for every normalized polytope
(6.1)  |E_P m−(∫_PLm)/(∫_PL)| ≤ D_d.
The reflection t → 1−t replaces m by 1−m and keeps L. So it is enough to show α−E_Pm ≤ D for α = (∫_PLm)/(∫_PL).
Suppose α−E_Pm > D. For small ε > 0 and α' = α−ε we have ∫_P(α'−D−m)dy > 0 and ∫_PL(m−α')dy = ε∫_PL > 0.
*Localization lemma* (L. Lovász, M. Simonovits, Random Structures Algorithms 4 (1993), 359–412, Lemma 2.5): if g_1, g_2 are lower semicontinuous Lebesgue integrable functions on R^n with ∫g_1 > 0 and ∫g_2 > 0, then there are points p, q and an affine function ℓ ≥ 0 on [0,1] such that ∫_0^1ℓ(s)^{n−1}g_i((1−s)p+sq)ds > 0 for i = 1, 2.
For a continuous function f on the compact set P the function f^+1_{int P}−f^−1_P is lower semicontinuous and equals f1_P almost everywhere. Apply the lemma to the functions made in this way from f_1 = α'−D−m and f_2 = L(m−α') (h_1, h_2 are continuous on P since K is a polytope). The segment [p,q] meets int P, since otherwise both integrals are ≤ 0; and p ≠ q, since f_1 and f_2 are not both positive at the same point. So [p,q]∩P is a nondegenerate segment whose relative interior lies in int P; on it the two functions are f_1, f_2, and off P they vanish. ℓ has at most one zero, at an end of [p,q]. Rescale [p,q]∩P to [0,1]. We get a needle ϱ ∝ ℓ^{n−1} on which h_1 is convex, h_2 concave, with values in [0,1], and E m < α'−D, E(Lm) > α'E L. Hence Cov(L,m) = E(Lm)−E L·E m > D·E L. This contradicts Lemma 4. (For n = 1 there is nothing to localize: P is an interval and ϱ = 1.) ∎

## 7. Proof of Theorem 3

If c(∂K) ≠ c(K), take u in the direction of the difference in Theorem 2 and use w_K(u) ≤ diam K. K contains a segment S of length diam K, w_K ≥ w_S, and w_K ≠ w_S on a set of positive measure because K has interior points; so w̄(K) > w̄(S) = γ_d·diam K. This gives the second bound (it is trivial if the two centroids agree).
*Optimality* (known; repeated for completeness). Let ℓ be a maximizer in the definition of D_d. For ε → 0 let K_ε = {(t,y,z) ∈ R×R^{d−2}×R: 0 ≤ t ≤ 1, |y| ≤ εℓ(t), |z| ≤ ε²t} (no y if d = 2). Its sections have the volume proportional to tℓ(t)^{d−2}, so ⟨c(K_ε),e_1⟩ = I_2/I_1. Divide surface areas by ε^{d−2}: the two facets |z| = ε²t have in the limit the area density proportional to ℓ(t)^{d−2}; the part |y| = εℓ(t) and the facet t = 1 have areas O(ε^{d−1}). So ⟨c(∂K_ε),e_1⟩ → I_1/I_0. K_ε converges to a segment of length 1, so diam K_ε → 1 and w̄(K_ε) → γ_d. ∎

## 8. The pair (centroid, circumcentre) for d ≥ 3: what was tried [not proved]

Let o = 0, R = 1, g = c(K), v = g/|g|, γ = |g|; p_j contact points, Σλ_jp_j = 0, λ_j > 0, Σλ_j = 1, N = Σλ_jp_j⊗p_j. N has trace 1 and maps the unit ball into conv{p_j} ⊂ K.
1. *Certificates.* If ψ ≥ 0 and Ψ are functions on the ball with |Ψ| ≤ ψ and div(ψx−NΨ) ≤ γ_0−⟨x,v⟩, then γ ≤ γ_0. For a single pair (ψ,Ψ) that works for all N the best γ_0 is a cone program. Numerically it is larger than c_d (by about 0.010 for d = 2, 0.007 for d = 3), so this method cannot give the sharp constant.
2. *Equal tilts.* Every N is a convex combination of matrices e⊗e with |e| = 1 and ⟨e,v⟩² = ⟨Nv,v⟩ =: τ² (rank-one decomposition of N with tr N(v⊗v−τ²I) = 0). So a certificate for each fixed τ suffices. Numerically its value is below c_d for τ ≥ 0.2 (d = 2) and τ ≥ 0.3 (d = 3), and for smaller τ the excess decreases when the mesh is refined (d = 2, τ = 0.1: .0043, .0033, .0019, .0009 on four meshes; the mesh error at τ = 0 is subtracted). This supports |g−o| ≤ c_dR for all bodies. We have no analytic certificate.
3. *Critical centres.* Projective maps of the ball move o inside conv{p_j}. If o is a point of conv{p_j} at which |g−o| (measured in the corresponding chart) is maximal, then (d+2)E⟨u,X⟩⟨v,X⟩ = (1+(d+1)γ²)⟨u,v⟩ for all u in the span of the contact points (X uniform in K). So the span is orthogonal to (1−γ²)v−(d+2)Σv, Σ the covariance matrix of K. For v orthogonal to the span the known theorem applies. The case v not orthogonal remains.

## 9. Match with the question

*The sources.* Problem A25 of Croft–Falconer–Guy, as quoted in Nazarov–Ryabogin–Yaskin (NRY25, §1), asks only for one pair: how far apart can c(Ω) and c(∂Ω) be "relative to some natural linear size of Ω". The concluding remarks of NRY25 mention "other pairs of distinguished points and other notions of linear size"; the only other pair that they name is the centroid and the circumcentre (diameter, circumradius; plane). The incentre and the Steiner point are not named there; they come from the restatement on the sheet and from the project.
*What is settled now.*
* The question of A25 itself, for the width, the diameter and the mean width, in every dimension, with a proof that is written out here and agrees with the one in arXiv:2611.11635 (Theorems 2, 3). The word "conditional" can be removed from the sheet.
* The Steiner point and the boundary centroid, directional width, every dimension (Theorem 1).
*Still open:* (1) |g−o| ≤ c_dR for all bodies, d ≥ 3; (2) the centroid and the circumcentre relative to the diameter for d ≥ 3 and to the mean width; (3) the boundary centroid with the incentre and with the circumcentre. For (3) numerical experiments (d = 2, 3) are compatible with the constant (d−1)/d for |⟨c(∂K)−i,u⟩|/w_K(u); this value is a lower bound (bodies of Theorem 1 of the target `centroid-circumcentre`).

## 10. Literature and novelty

* S. Myroshnychenko, D. Ryabogin, K. Tatarko, V. Yaskin, arXiv:2611.11635 (8 November 2026, unrefereed), Theorem 1.1: Theorem 2 and the diameter part of Theorem 3. We read the text on 22 December, after Sections 3–7 were written. Its proof has the same steps: the averaging over all chord directions (our Lemma 1 (b)), an inequality for one shadow (its Proposition 2.1, our (6.1)), the localization lemma, and a one-dimensional inequality for the functional V+2D·A (its Proposition 5.5, twice our 𝒲). We checked its Section 5: it is correct, and its last step (a quadratic polynomial in one parameter with three nonnegative coefficients, Lemma 5.3) is shorter than our four cases of (5.2). F. Nazarov, D. Ryabogin, V. Yaskin, Discrete Comput. Geom. 73 (2025), 1016–1036: d = 2. S. Myroshnychenko, K. Tatarko, V. Yaskin, Math. Ann. 390 (2024), 1155–1169: the constant D_d for the centroid of a projection. Our Lemma 3 (c) is the one-dimensional core of the last result.
* Lemma 2, the cut at the height T and Theorem 1' are not in these papers; they do not treat the Steiner point. The mean width does not occur in the preprint either.
* *Verdict:* Theorem 1 (constant for d ≥ 3): NEW AS FAR AS WE CAN TELL. Theorem 2: KNOWN (unrefereed preprint for d ≥ 3), the proof is not new either. Theorem 3, mean width, d ≥ 3: a corollary; it was conditional on the preprint, now it is not.

## 11. Where an auditor should attack

1. Lemma 1: the shear keeps heights, section widths and the uniform measure on the shadow; the weights in (b).
2. Lemma 2: (4.1) for t < t_0 and t ≥ t_0; (4.3); the fibres in (4.4); the use of Minkowski–Radon on P_2.
3. Existence of ω for T (limit argument) and the cut at the height T.
4. Lemma 4: the reduction to kg_1+k'g_2 (mixtures, boundary zeros), the four cases of (5.2), the signs in Case 3.
5. Section 6: lower semicontinuity and the segment [p,q]∩P.

## 12. Proposed sheet text (LaTeX)

```latex
\textbf{Steiner point and boundary centroid (every dimension).} For every convex body $K\subset\R^d$, $d\ge3$, and every unit vector $u$,
\[
|\langle s(K)-c(\partial K),u\rangle|<\tfrac{2d-3}{2d-2}\,w_K(u),
\]
and the constant is sharp (thin wedges); for $d=2$ the sharp constant is $\frac12$. \emph{Idea.} Let $K$ project onto $[0,1]$ along $u$ and suppose that the width of the sections
$K_t=K\cap\{\langle x,u\rangle=t\}$ in some direction is nondecreasing on $[0,1]$. By Cauchy's formula the surface measure is an average, over all directions $\theta$, of the end points of the chords
parallel to $\theta$, and a shear that keeps all heights makes $\theta$ parallel to $u$. So it is enough to see that the lowest height $h_1$ and the highest height $h_2$ over the shadow $P$ of $K$
satisfy $\int_P(h_1+h_2)\ge|P|/(d-1)$; this follows from a volume estimate for $(1-t)P+t[a',a]$ and from the inequality of Minkowski and Radon. Hence $\langle c(\partial K),u\rangle\ge\frac1{2(d-1)}$.

\textbf{Centroid and boundary centroid: diameter and mean width (every dimension).} $|c(\partial K)-c(K)|\le D_d\,\mathrm{diam}\,K$ and
$|c(\partial K)-c(K)|<\frac{D_d}{\gamma_d}\,\overline w(K)$, both sharp for every $d\ge2$. The first bound is \cite[Theorem~1.1]{MRTY26}. Averaging over all
directions of chords reduces the inequality to one shadow, and the localization lemma of Lov\'asz and Simonovits reduces it to an inequality on $[0,1]$; the project has checked this proof.
```

## Errata after the audit (22 December 2026, 06:02 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified (hostile audit `audit_hostile_A.md`, blind reconstruction `blind_reconstruction_A.md`). No statement was changed. R1–R4 are the numbers in `audit_hostile_A.md`, Section 5.

* **R1 (Section 6, citation).** In the printed text of Lovász and Simonovits (1993), Lemma 2.5, the functions are called "upper semi-continuous". This is a slip there. The corrected statement, with lower semicontinuous functions as it is used above, is Lemma 2.1 in R. Kannan, L. Lovász, M. Simonovits, *Isoperimetric problems for convex bodies and a localization lemma*, Discrete Comput. Geom. 13 (1995), 541–559; the corrigendum is in Section 2 of that paper. Cite this lemma. (The blind reconstruction, Lemma 5.2, has a complete proof of the simple form that is needed.)
* **R2–R4 (Section 12, proposed sheet text).** The sheet has another text: the credit to arXiv:2611.11635 says that the route is the same; the extremal bodies V_N are written out; the refined form with T is stated.
* **Remark 1.** Theorem 1' holds with the largest maximum points in place of the smallest ones: if some width t ↦ w_{K_t}(ω) is nondecreasing on [0,τ], 0 < τ ≤ 1, then ⟨c(∂K),e_1⟩ ≥ τ/(2(d−1)). (Cut at the height τ as in Section 4. The blind reconstruction, Proposition 2.1, proves this without the cut.)
* **Remark 2.** For d = 2 the constant (2d−3)/(2d−2) of Theorem 1 is 1/2, the known sharp constant in the plane, and the inequality is strict there as well (paper `centers-mean-width`, Theorem 1.2 (i)). So Theorem 1 is true for every d ≥ 2.
