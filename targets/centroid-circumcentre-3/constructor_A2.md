Curated by Paata Ivanisvili

# N121, third target, part 2: centroid and circumcentre relative to the mean width

Problem id: N121. Constructor A. 22 December 2026. `constructor_A.md` (part 1) is unchanged. [T1] = `targets/centroid-circumcentre/` (Lemma B: `constructor_A.md`; Theorem 7: `constructor_A2.md`).

**Status: PROVED** (complete proofs below, not yet audited): the sharp constant for all convex bodies in all sufficiently large dimensions, and for bodies with diam K = 2R in every dimension d ≥ 4. **Open:** all convex bodies for 3 ≤ d < d_0, where d_0 is an absolute constant that is not estimated here.

## 1. Claims

Notation as in part 1: g centroid, B(o,R) smallest ball containing K, w̄ mean width, γ_d the mean width of a segment of length 1. Put

 **κ_d = (d−1)/(2(d+1)γ_d).**

> **Theorem 5.**
> (a) Let d ≥ 4 and let K ⊂ R^d be a convex body with diam K = 2R. Then |g−o| < κ_d·w̄(K).
> (b) There is an absolute constant d_0 such that |g−o| < κ_d·w̄(K) for **every** convex body K ⊂ R^d, d ≥ d_0.
> (c) For every d ≥ 2, κ_d cannot be replaced by a smaller constant, not even for bodies with diam K = 2R.
> (d) For d = 2 the inequality is false: there is a planar convex body with |g−o| > κ_2·w̄(K), κ_2 = π/12.
>
> **Proposition 6 (stability of the smallest mean width, dimension-free).** There is an absolute constant c_0 > 0 with the following property. Let K ⊂ R^d be compact and convex (any d ≥ 2), and let p_1,…,p_k ∈ K be unit vectors, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. Let v be a unit vector, 0 < ε ≤ 1, and x ∈ K, |x| ≤ 1, such that
>  ⟨x,v⟩ ≥ 1−ε/1000 and ⟨p_j,v⟩ ≥ −(1−ε) for all j.
> Then w̄(K) ≥ 2γ_d(1+c_0ε).

The extremal sequence for (b) and (c) consists of thin cones over small discs (needles), not of the bodies that are extremal for the circumradius. κ_3 = ½. Without x, w̄(K) ≥ 2γ_d is the inequality w̄(K) ≥ 2γ_dR(K) of Linhart (1977), with equality for segments only. Proposition 6 says that K cannot be close to equality if it reaches the height ≈ 1 in the direction v but only the depth 1−ε in the direction −v. The bound is linear in ε, and c_0 does not depend on d; both are needed for (b).

## 2. Two known inequalities

**(2.1)** *If p ∈ K and v is a unit vector, then (d+1)⟨g,v⟩ ≤ d·h_K(v)+⟨p,v⟩* ([T1], Lemma B; Minkowski, Radon).

**(2.2)** *Let W(K) = w̄(K)/(2γ_d). If R(K) = 1, then W(K) ≥ 1, and W(K) > 1 if K has interior points.* Proof: let o = 0, and let p_j ∈ K, |p_j| = 1, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. Let u be a unit vector, a_j = ⟨p_j,u⟩, A = Σλ_j|a_j|. As Σλ_ja_j = 0, Σλ_ja_j^+ = Σλ_ja_j^− = A/2. With Λ^± = Σ{λ_j: ±a_j > 0} we get max a_j ≥ A/(2Λ^+) and max(−a_j) ≥ A/(2Λ^−) (if A > 0), and Λ^++Λ^− ≤ 1; so

(2.3)  w_K(u) ≥ (A/2)(1/Λ^++1/Λ^−) ≥ 2A = 2Σλ_j|⟨p_j,u⟩|.

The mean over u gives w̄(K) ≥ 2γ_d. Now let K have interior points, and choose the p_j affinely independent (Carathéodory). If K ≠ T := conv{p_j}, then W(K) > W(T) ≥ 1, because the mean width is strictly increasing. If K = T, then T is a simplex with k = d+1 ≥ 3 vertices, and Σλ_jp_j = 0 is the only linear relation between the p_j up to a factor; so for each j there is an open set of vectors u with a_j > 0 > a_i for all i ≠ j. Equality in (2.3) requires Λ^+ = ½, so equality for almost all u would give λ_j = ½ for every j, which is impossible for k ≥ 3. ∎
(The inequality and the case of equality are due to Linhart, see Section 8.)

## 3. Proof of Theorem 5 (a), (c), (d)

**(a)** Let o = 0, R = 1, p, −p ∈ K with |p| = 1, g ≠ 0, v = g/|g|, t = h_K(v) ≤ 1; choose the sign of p such that s := ⟨p,v⟩ ≥ 0. So 0 ≤ s ≤ t. By (2.1) with the point −p

(3.1)  (d+1)|g| ≤ dt−s.

Let x ∈ K with ⟨x,v⟩ = t, and T = conv{p,−p,x}. For a planar convex set T ⊂ R^d the mean width is (γ_d/2)·per(T) (additivity over the edges; for a segment per is twice the length). Let p' = −p+2(t+s)v be the mirror image of −p in the hyperplane {⟨·,v⟩ = t}. Then |x+p| = |x−p'| and |x−p|+|x+p| ≥ |p−p'| = 2√(1+t²−s²). As d ≥ 3, K has interior points and T ⊂ K has none, so

(3.2)  W(K) > W(T) = ½+¼(|x−p|+|x+p|) ≥ Ω(t,s) := ½(1+√(1+t²−s²)).

*It is enough to show* that (d+1)|g|/(d−1) ≤ Ω(t,s), because then |g| < ((d−1)/(d+1))W(K) = κ_dw̄(K). Let
 F(t,s) = Ω(t,s)−(dt−s)/(d−1), 0 ≤ s ≤ t ≤ 1.
For fixed t, F is concave in s, and F(t,t) = 1−t ≥ 0.
* *d ≥ 6.* F(t,0) = ½+½√(1+t²)−dt/(d−1) ≥ ½+½√(1+t²)−(6/5)t. The right side is decreasing on [0,1] and equal to ½+√2/2−6/5 > 0.007 at t = 1. So F ≥ 0 for all s ∈ [0,t], and (3.1) gives the claim.
* *d = 4, 5.* By [T1], Theorem 7, |g| < c_d. Let c̄_4 = 0.6897 > c_4, c̄_5 = 0.7482 > c_5, c* = (d+1)c̄_d/(d−1) and q = (2c*−1)²−1; so Ω(t,s) ≥ c* if and only if t²−s² ≥ q. If t²−s² ≥ q, then (d+1)|g|/(d−1) < c* ≤ Ω. Let t²−s² < q. Then s lies in the interval [s_0,t], s_0 = √(max(0,t²−q)), and by concavity we only have to show F(t,s_0) ≥ 0.
 If t² ≤ q, then s_0 = 0 and F(t,0) is decreasing in t, so F(t,0) ≥ F(√q,0) = c*−d√q/(d−1). If t² > q, then F(t,s_0) = c*−(dt−√(t²−q))/(d−1), and dt−√(t²−q) is convex in t; so F(t,s_0) ≥ min{c*−d√q/(d−1), c*−(d−√(1−q))/(d−1)}.
 For d = 4: c* = 1.1495, q = 0.6874…, the two numbers are > 0.043 and > 0.002. For d = 5: c* = 1.1223, q = 0.5490…, they are > 0.19 and > 0.04. (Checked in ball arithmetic, with c_4 < c̄_4 and c_5 < c̄_5: `code_A2/check_steps.py`.) ∎

**(c)** For 0 < η < 1 let K_η = conv({e_1,−e_1} ∪ {(√(1−η²),z): z ∈ R^{d−1}, |z| ≤ η}). K_η lies in the unit ball and contains ±e_1, so o = 0, R = 1 and diam K_η = 2R. K_η is the union of a cone with the apex −e_1 and a cone with the apex e_1 over the same base, and the quotient of their volumes, (1−√(1−η²))/(1+√(1−η²)), tends to 0. So as η → 0 the first coordinate of g tends to −1+2d/(d+1) = (d−1)/(d+1), and w̄(K_η) → w̄([−e_1,e_1]) = 2γ_d. ∎

**(d)** Let K = conv([−1,1]×{0} ∪ {x²+y² ≤ 1, y ≥ 3/5}). K contains ±e_1, so o = 0, R = 1. Let a = arccos(3/5) < 0.9273. The area is (2+8/5)/2·(3/5)+(a−12/25) = 3/5+a; the integral of y is ∫_0^{3/5}2(1−y/3)y dy+(2/3)(4/5)³ = 0.312+0.34133… = 0.65333…; the perimeter is 2+2a+2√(0.4). As w̄ = per/π for d = 2,
 |g−o|/w̄(K) = π·0.65333…/((3/5+a)(2+2a+2√0.4)) > π/12, because (3/5+a)(2+2a+2√0.4) < 7.83 < 7.84 = 12·0.65333…. ∎

## 4. Proof of Proposition 6

**Gaussian form.** Let G be a standard Gaussian vector in R^d and let 𝗀 be a standard Gaussian variable. As |G| and G/|G| are independent, w̄(K)/γ_d = E w_K(G)/E|𝗀|. Let a_j = ⟨p_j,G⟩, A = Σλ_j|a_j| and w = w_K(G). E A = E|𝗀|, so we have to show E(w−2A) ≥ cε with an absolute constant c > 0. By (2.3), which is homogeneous in u,

(4.1)  w−2A ≥ 0.

So E(w−2A) may be replaced by the expectation over any event. Let X = ⟨x,G⟩. Then

(4.2)  w−2A ≥ ((|X|−A)^+)²/|X| (X ≠ 0).

Proof: by symmetry let X > A. With Λ = Λ^+ we have w ≥ max(X,A/(2Λ))+A/(2(1−Λ)). For Λ ≥ A/(2X) this is ≥ X+A/(2(1−A/(2X))); for Λ < A/(2X) < ½ it is ≥ A/(2Λ)+A/(2(1−Λ)), which is decreasing in Λ < ½, hence at least its value at Λ = A/(2X). In both cases w ≥ X+AX/(2X−A), and X+AX/(2X−A)−2A = 2(X−A)²/(2X−A) ≥ (X−A)²/X. (If Λ^+ or Λ^− is 0, then A = 0 and w ≥ X.)

**The direction of x.** Let x̂ = x/|x|, r_j = ⟨p_j,x̂⟩, ρ_j = √(1−r_j²), y = ⟨x̂,G⟩, δ = ε/1000. Then |x| ≥ 1−δ and

(4.3)  r_j ≥ −(1−ε/2) for all j.

Proof: write x̂ = v cos θ+f sin θ with a unit vector f ⊥ v and 0 ≤ θ < π/2; cos θ ≥ ⟨x,v⟩ ≥ 1−δ, so sin θ ≤ √(2δ). Let s_j = ⟨p_j,v⟩. If s_j ≥ 0, then r_j ≥ −sin θ > −½. If s_j = −a, then a ≤ 1−ε, the component of p_j orthogonal to v has the length √(1−a²) ≤ √(2(1−a)), and r_j ≥ −a−√(2δ)√(2(1−a)) ≥ −a−2√(1/1000)·(1−a) ≥ −1+0.93(1−a) ≥ −1+0.93ε, since ε ≤ 1−a.

As Σλ_jr_j = 0, (4.3) and r_j ≤ 1 give 0 ≤ Σλ_j(r_j+1−ε/2)(1−r_j) = 1−ε/2−Σλ_jr_j². So

(4.4)  m := Σλ_jρ_j² ≥ ε/2.

Write a_j = r_jy+b_j. The Gaussian vector (b_j) is independent of y, b_j has the variance ρ_j², and Σλ_jb_j = 0.

**Case 1: m ≥ 1/100.** For y ∈ [2,3], E[|a_j| | y] ≤ √(r_j²y²+ρ_j²) = √(y²−ρ_j²(y²−1)) ≤ y−ρ_j²(y²−1)/(2y). So E[X−A | y] ≥ (1−δ)y−y+m(y²−1)/(2y) ≥ −3/1000+(3/4)/100 > 0.004. By (4.2), X ≤ 3 and Jensen's inequality for t ↦ (t^+)²,
 E(w−2A) ≥ P(2 ≤ y ≤ 3)·⅓·(0.004)² ≥ c ≥ cε.

**Case 2: m < 1/100.** Let J_+ = {j: r_j > 0}, J_− = {j: r_j ≤ 0}, μ_± = Σ_{J_±}λ_j. Since Σλ_jr_j = 0 and Σλ_j|r_j| ≥ Σλ_jr_j² = 1−m, the sums Σ_{J_+}λ_jr_j and Σ_{J_−}λ_j|r_j| are equal and ≥ (1−m)/2. Hence (1−m)/2 ≤ μ_± ≤ (1+m)/2, and the averages r̄_± = μ_±^{−1}Σ_{J_±}λ_j|r_j| lie in [1−2m,1]. Let y > 0 and
 S_+ = μ_+^{−1}Σ_{J_+}λ_ja_j = r̄_+y+η_+, η_+ = μ_+^{−1}Σ_{J_+}λ_jb_j;
 S_− = μ_−^{−1}Σ_{J_−}λ_j(−a_j) = r̄_−y+η_−, η_− = −μ_−^{−1}Σ_{J_−}λ_jb_j;
 D_+ = μ_+^{−1}Σ_{J_+}λ_j|a_j−S_+|, D_− = μ_−^{−1}Σ_{J_−}λ_j|−a_j−S_−|;
 E_* = Σ_{J_+}λ_ja_j^−+Σ_{J_−}λ_ja_j^+ (the terms with the "wrong" sign).
From Σλ_ja_j = 0 we get N := μ_+S_+ = μ_−S_−, and A = 2N+2E_*. In particular N ≥ −E_*.
A maximum is at least the mean plus half of the mean absolute deviation, so max a_j ≥ S_++½D_+ and max(−a_j) ≥ S_−+½D_−. Therefore
 w−2A ≥ max(X−S_+,½D_+)+(S_++S_−−4N)+½D_−−4E_*.
Here S_++S_−−4N = N(1−4μ_+μ_−)/(μ_+μ_−), the factor of N is between 0 and 4m²/(1−m²) < 1, and N ≥ −E_*; so this term is ≥ −E_*. With max(α,β) ≥ ½α^++½β for β ≥ 0 we obtain

(4.5)  w−2A ≥ ½(X−S_+)^++¼D_++½D_−−5E_* (y > 0).

*Conditional expectations for a fixed y ∈ [10,11].* Let v_± be the variance of η_±. As μ_+η_+ = μ_−η_−, √v_− ≤ ((1+m)/(1−m))√v_+ ≤ 1.03√v_+.
 (i) X−S_+ = (|x|−r̄_+)y−η_+ ≥ −11δ−η_+. So ½E(X−S_+)^+ ≥ ½√(v_+/(2π))−5.5δ ≥ 0.199√v_+−5.5δ.
 (ii) For j ∈ J_± the variable ±a_j−S_± is Gaussian with the mean (|r_j|−r̄_±)y and some variance τ_j², and ±b_j−η_± has the same variance τ_j²; so ρ_j ≤ τ_j+√v_±. For a Gaussian variable Y with mean M and variance τ², E|Y| ≥ max(|M|,√(2/π)τ). The coefficients satisfy ¼μ_+^{−1} ≥ 0.495 and ½μ_−^{−1} ≥ 0.495.
 (iii) E E_* = Σλ_jρ_jΨ(|r_j|y/ρ_j), Ψ(z) = E(𝗀−z)^+ (terms with ρ_j = 0 are 0).
Hence the conditional expectation of the right side of (4.5) is at least

(4.6)  0.199√v_+−5.5δ+Σ_jλ_jq_j, q_j = 0.495·max((r̄_±−|r_j|)y, √(2/π)τ_j)−5ρ_jΨ(|r_j|y/ρ_j).

* *|r_j| ≤ 0.7.* As r̄_± ≥ 0.98 and Ψ is decreasing, q_j ≥ 0.495(9.8−10|r_j|)−5Ψ(10|r_j|). As a function of z = 10|r_j| ∈ [0,7] the right side has the derivative −0.495+5P(𝗀 > z), which changes its sign once, from + to −; so it is at least the minimum of its values at the end points, 4.851−5·0.3990 > 2.8 and 1.386−5Ψ(7) > 1.3. So q_j ≥ 1 ≥ ρ_j².
* *|r_j| > 0.7.* Then ρ_j² < 0.51 and Ψ(|r_j|y/ρ_j) ≤ ½e^{−24.5/ρ_j²} ≤ ρ_j/5000. So q_j ≥ 0.39τ_j−ρ_j²/1000.

For the indices of the second kind, ρ_j² ≤ ρ_j ≤ τ_j+1.03√v_+, so 0.199√v_++0.39Σλ_jτ_j ≥ 0.19Σλ_jρ_j² (sums over these j). Therefore (4.6) is at least

(4.7)  0.18·Σ_jλ_jρ_j²−5.5δ = 0.18m−5.5δ ≥ 0.09ε−0.0055ε ≥ 0.08ε.

So E(w−2A) ≥ P(10 ≤ y ≤ 11)·0.08ε. This proves Proposition 6. ∎

## 5. Proof of Theorem 5 (b)

Let o = 0, R = 1, g ≠ 0, v = g/|g|, t = h_K(v) ≤ 1, β = h_K(−v) ≤ 1. By (2.1), applied to a lowest point of K,
 (d+1)|g| ≤ dt−β.
If dt−β ≤ d−1, then |g| ≤ (d−1)/(d+1) < ((d−1)/(d+1))W(K) = κ_dw̄(K) by (2.2). Let dt−β > d−1 and ε := 1−β. Then d(1−t) < ε, in particular ε > 0 and t > 1−ε/d. Let d ≥ 1000. Take x ∈ K with ⟨x,v⟩ = t and points p_j ∈ K, |p_j| = 1, with 0 as a convex combination; ⟨p_j,v⟩ ≥ −β = −(1−ε). By Proposition 6, W(K) ≥ 1+c_0ε. On the other hand
 (d+1)|g|/(d−1) ≤ (dt−β)/(d−1) ≤ (d−β)/(d−1) = 1+ε/(d−1).
So for d ≥ d_0 := 2+max(1000,1/c_0), (d+1)|g|/(d−1) < W(K), which is the claim. ∎

## 6. What is open, and numerical evidence

* 3 ≤ d < d_0 for bodies without two antipodal contact points, and d = 3 for all bodies. *Numerically* the inequality seems to be true for every d ≥ 3: for d = 3 a maximisation of |g−o|/w̄(K) over polytopes (2 or 4 prescribed contact points, 3 to 7 further vertices) converged to needles and to the value ½ = κ_3 and never exceeded it. The constant d_0 that the proof gives is enormous, since the event 10 ≤ y ≤ 11 is rare; I did not try to improve it.
* d = 2: the sharp constant is larger than π/12 = 0.26180; the bodies that are extremal for the circumradius give 0.2629.
* *A sufficient inequality.* If for unit vectors p_j with Σλ_jp_j = 0 and every x with |x| ≤ 1
  w̄(conv{p_1,…,p_k,x}) ≥ Σλ_jw̄(conv{p_j,−p_j,x}),
 then (b) holds for every d ≥ 6: for −β ≤ s_j ≤ t the mean of √(1+t²−s_j²) is at least √(1+t²)−(β/t)(√(1+t²)−1), because Σλ_js_j² ≤ βt; the resulting lower bound for W(K)−(dt−β)/(d−1) is linear in β, equal to F(t,0) > 0 for β = 0 and to 1−t for β = t. Numerically this inequality holds (1500 random configurations, also nearly antipodal ones). It is not true separately on parallel hyperplanes in the Gaussian form.

## 7. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T5 (a) | diam K = 2R, d ≥ 4 | [proved; d = 4, 5 use Theorem 7 of [T1] and two numbers checked in ball arithmetic] |
| T5 (b), P6 | all K, d ≥ d_0; stability of the mean width | [proved], constants not explicit |
| T5 (c), (d) | optimality; d = 2 | [proved] |
| N | Section 6 | [numerical], not used |

## 8. Literature and novelty

* w̄(K) ≥ 2γ_dR(K), with equality only for segments: J. Linhart, *Kantenlängensumme, mittlere Breite und Umkugelradius konvexer Polytope*, Arch. Math. 29 (1977), 558–560 (not seen; quoted from the next paper). (2.3) is a short proof of the inequality.
* *Stability of Linhart's inequality is known in another form:* K. J. Böröczky and D. Hug, *A reverse Minkowski-type inequality*, Proc. Amer. Math. Soc. 148 (2020), 4907–4922, arXiv:1909.00782, Theorem 1.4 (ii): if the mean width of K is at most (1+ε)2γ_dR(K) up to normalisation, then K lies in a neighbourhood of size C(d)√ε·R(K) of a segment of length almost 2R(K). The constants there depend on the dimension, and the square root would give only a term of order ε² in place of ε in Proposition 6; so Proposition 6 does not follow from it.
* Searches on 22 December 2026 (part 1, Section 8, and 10:04 PT) gave nothing on the pair (centroid, circumcentre) and the mean width.
*Verdict:* Theorem 5: NEW AS FAR AS I CAN TELL. Proposition 6: new in this form as far as I can tell; a related stability theorem is known.

## 9. Match with the sheet

Sheet N121, "What remains open", item (2): "The sharp bounds for the centroid and the circumcentre … relative to the mean width." Answered for all sufficiently large dimensions, and for d ≥ 4 if diam K = 2R. Open for general bodies in the remaining dimensions.

## 10. Where an auditor should attack

1. (3.2): the mean width of a planar set in R^d, and the reflection argument.
2. (4.2), and (4.5): the identity A = 2N+2E_*, and the sign of S_++S_−−4N.
3. (4.6): that y is independent of (b_j), the variances τ_j, and the two cases |r_j| ≤ 0.7, |r_j| > 0.7.
4. (4.3): the constant 1/1000.
5. The strictness in (2.2) (only for the strict sign in (b)).

## Errata after the audit (22 December 2026, 11:50 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified (`AUDIT.md`). No statement was changed; the auditor required no fix. Remarks:

* Explicit constants: `blind_reconstruction_A2.md` proves Proposition 6 with c_0 = 1/6 and Theorem 5 (b) with d_0 = 7. Theorem 5 (b) with d_0 = 20 is also Theorem 11 of `../centroid-circumcentre-2/constructor_A_part5.md`; for 7 ≤ d ≤ 19 there is one proof and one check. By the example of the auditor (the triangle conv{p,−p,v}, p ⊥ v) c_0 cannot be larger than (√2−1)/2 = 0.2071….
* Section 7: part (a) for d = 4, 5 depends on Theorem 7 of [T1], whose proof contains a computation for 3 ≤ d ≤ 99.
* Section 6: open are now d = 3 for all bodies, 4 ≤ d ≤ 6 for bodies with diam K < 2R, and a second check for 7 ≤ d ≤ 19.
* **Note (12:32 PT).** Theorem 5 (b) is now verified for every d ≥ 4: `../centroid-circumcentre-2/AUDIT.md`, Part 6. Open are only d = 2 (the sharp constant) and d = 3.
