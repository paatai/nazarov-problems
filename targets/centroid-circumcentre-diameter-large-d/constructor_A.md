Curated by Paata Ivanisvili

# N121: the centroid and the circumcentre relative to the diameter in high dimensions

Problem id: N121 (item (2) of "What remains open": the diameter). Constructor A, target `centroid-circumcentre-diameter-large-d`. 22 December 2026, started 10:40 PT.

**Status.** Let G_d be the best constant in |g−o| ≤ G_d·diam K for convex bodies K ⊂ R^d.
* The conjecture of the task, G_d = c_d/2 for all large d, is **false for every d ≥ 5**. This is not new: it is Proposition 4 (iii) of `targets/centroid-circumcentre-3/constructor_A.md`. Here is a short proof by hand (Theorem 1 (a)).
* **PROVED:** the sharp asymptotics G_d = (1/√2)(1−4/d)+O(d^{−3/2}) (Theorem 1), and what bodies close to the extremal value look like: diam K ≈ √2·R, not 2R, and at least about d/2 contact points (Theorem 2). All proofs are by hand.
* **Not claimed:** the value of G_d for any fixed d ≥ 3. For d = 3, 4 the value c_d/2 is still possible.

## 1. Claims

> **Notation.** d ≥ 2; K ⊂ R^d a convex body (compact, convex, with interior points); g its centroid; B(o,R) the smallest ball that contains K. A *contact point* is a point of K on the sphere ∂B(o,R); o lies in the convex hull of the contact points. G_d = sup |g−o|/diam K over all convex bodies K ⊂ R^d. For d ≥ 2 let c_d ∈ (0,d/(d+1)) be the solution γ of
>  ∫_η^1(t−γ)t^{d−2}√(1−t²)dt = η^d/((d−1)d(d+1)), η = (d+1)γ/d
> (there is exactly one; left side minus right side is positive for smaller and negative for larger γ; sheet N121). c_dR is the sharp bound for |g−o| if K contains two antipodal contact points.
>
> **Theorem 1.** (a) Let d ≥ 3 and let k be an integer, 2 ≤ k ≤ d−1. Then
>  G_d > √((k−1)/(2(k+1)))·(d−k+1)/(d−k+2).
> In particular G_d > (1/√2)·(d−1)/(d+3) for every d ≥ 3, and G_d > (d−2)/(2(d−1)) > c_d/2 for every d ≥ 5.
> (b) There is an absolute constant C such that for every d ≥ 2 and every convex body K ⊂ R^d
>  |g−o| ≤ (1/√2)·(1 − 4/d + C·d^{−3/2})·diam K.
> Hence G_d = (1/√2)(1−4/d)+O(d^{−3/2}).
>
> **Theorem 2.** Let K_d ⊂ R^d be convex bodies, for infinitely many d, with |g−o| ≥ (1/√2)(1−(4+η_d)/d)·diam K_d and η_d → 0. Then, as d → ∞,
> (i) diam K_d = √2·(1+(1+o(1))/d)·R(K_d);
> (ii) every set of contact points of K_d whose convex hull contains o has at least (½−o(1))·d elements.

The bodies in (a) are explicit. For k ≈ d/2 they show that 4/d in (b) is optimal. In (b) no attempt was made to find C or the best error term.

## 2. Claim ledger

| # | Claim | Tag |
|---|---|---|
| T1 (a) | lower bounds; G_d > c_d/2 for d ≥ 5 | [proved] (the last statement was known, see above) |
| T1 (b) | upper bound with 4/d | [proved], C not explicit |
| T2 | structure of nearly extremal bodies | [proved] |
| N | `code_A/check_formulas.py`: formula (4.6) at random data, the inequality of Section 4 on the bodies of (a), table | [numerical], not used |
| O | G_d for fixed d ≥ 3 | open |

## 3. Proof of Theorem 1 (a)

**The bodies.** Let q_1,…,q_k be the vertices of a regular simplex P inscribed in the unit sphere of R^{k−1}; so Σq_j = 0 and ⟨q_i,q_j⟩ = −1/(k−1) for i ≠ j. Put n = d−k+1 ≥ 2, let e ∈ R^n be a unit vector, 0 < ε ≤ π/4, and

 K_ε = {(ξ,z) ∈ R^{k−1}×R^n: ξ ∈ P, |ξ|²+|z|² ≤ 1, ⟨z,e⟩ ≥ |z|cos ε}.

This is a convex body in the unit ball. It contains the unit vectors (q_j,0), whose mean is 0; so o = 0 and R = 1.

*Diameter.* If ξ = Σα_iq_i and ξ' = Σβ_jq_j are points of P, then ⟨ξ,ξ'⟩ = Σα_iβ_j⟨q_i,q_j⟩ ≥ −1/(k−1). If z, z' lie in the cone, their angle is at most 2ε ≤ π/2, so ⟨z,z'⟩ ≥ 0. Hence |x−x'|² ≤ 2−2⟨ξ,ξ'⟩ ≤ 2k/(k−1) for x, x' ∈ K_ε, with equality for x = (q_1,0), x' = (q_2,0). So diam K_ε = √(2k/(k−1)).

*Centroid.* For a random point of K_ε the variables |z| and z/|z| are independent (polar coordinates in R^n), so |g| ≥ ⟨g,(0,e)⟩ ≥ cos ε·E|z|. Let E_P be the mean over P and X = 1−|ξ|². Integration over |z| ∈ [0,X^{1/2}] with the weight |z|^{n−1} gives

(3.1) E|z| = (n/(n+1))·E_PX^{(n+1)/2}/E_PX^{n/2}.

By Jensen's inequality E_PX^{(n+1)/2} ≥ (E_PX^{n/2})^{(n+1)/n}, and (E_PX^{n/2})^{1/n} ≥ (E_PX)^{1/2} since n ≥ 2. The first inequality is strict, because X is not constant. So E|z| > (n/(n+1))(E_PX)^{1/2}.
For a random point ξ = Σβ_jq_j of P, Eβ_j² = 2/(k(k+1)) and Eβ_iβ_j = 1/(k(k+1)) (i ≠ j); so E_P|ξ|² = 2/(k+1)−1/(k+1) = 1/(k+1) and E_PX = k/(k+1). With ε → 0,

 G_d ≥ √((k−1)/(2k))·E|z| > √((k−1)/(2k))·√(k/(k+1))·n/(n+1),

which is the first claim.

**The choice k ≈ d/2.** *d odd, k = (d+1)/2:* the bound is (1/√2)·((d−1)/(d+3))^{1/2}·(d+1)/(d+3), and this is ≥ (1/√2)(d−1)/(d+3), because (d+1)² ≥ (d−1)(d+3). *d ≥ 4 even, k = d/2+1:* the bound is (1/√2)·(d/(d+4))^{1/2}·d/(d+2), and this is > (1/√2)(d−1)/(d+3), because d³(d+3)²−(d−1)²(d+4)(d+2)² = 4d³+16d²+12d−16 > 0.

**The choice k = 3.** It gives G_d > ½·(d−2)/(d−1) for d ≥ 4. It remains to show c_d < γ := (d−2)/(d−1) for d ≥ 5, that is, that for this γ the left side of the equation for c_d is smaller than the right side. Here η = 1−s with s = 2/(d(d−1)). Put t = 1−r. Then t−γ = 1/(d−1)−r > 0 for 0 ≤ r ≤ s, and √(1−t²) = √(2r)·√(1−r/2).
*d ≥ 6.* The left side is at most √2∫_0^s(1/(d−1)−r)√r dr = (√2 s^{3/2}/(d−1))·(2/3−4/(5d)). So it is enough that
 q_d := 4(2/3−4/(5d))·(d+1)/(d^{1/2}(d−1)^{3/2}) < (1−s)^d.
By Bernoulli's inequality (1−s)^d ≥ 1−2/(d−1) ≥ 3/5. And q_6 = (32/15)·7/(5√30) < 0.546, while for d ≥ 7 q_d ≤ (8/3)(d+1)/(d^{1/2}(d−1)^{3/2}), which decreases in d and is < 0.549 for d = 7.
*d = 5.* γ = 3/4, s = 1/10. Since (1−r)³ ≤ 1−3r+3r² and √(1−r/2) ≤ 1−r/4, the integrand is at most √2·√r·(1/4−(29/16)r+(67/16)r²). So the left side is at most √2(0.0052705−0.0022926+0.0003784) < 0.00475, and the right side is 0.9⁵/120 > 0.00492. ∎

## 4. Proof of Theorem 1 (b)

C denotes absolute constants, which may change from line to line; O(·) is meant with absolute constants. Let o = 0, R = 1, D = diam K, and let E be the mean over K. We use for x ∈ K

 u(x) = ½(1−|x|²) ≥ 0, x' = x−g, δ = ½D²−1, τ = E u+½E|x'|²+½δ.

By Jung's theorem D² ≥ 2(d+1)/d, so δ ≥ 1/d.

**Step 1: what has to be shown.** E|x|² = |g|²+E|x'|² and E|x|² = 1−2E u give |g|² = 1−2E u−E|x'|² = 1+δ−2τ. As D² = 2(1+δ),

(4.1) |g|²/D² = ½(1−2τ/(1+δ)), so |g|/D ≤ (1/√2)(1−τ/(1+δ)).

If τ > 4(1+δ)/d, we are done. So let τ ≤ 4(1+δ)/d, and let d be large (for small d choose C ≥ 4√d; then (b) says less than |g| < R ≤ D/√2, which is Jung's theorem). As δ ≤ 2τ, we get δ ≤ 16/d and τ ≤ 8/d. So **δ, E u, E|x'|² ≤ C/d**, and τ/(1+δ) ≥ τ−Cd^{−2}. Hence it is enough to prove

(4.2) τ ≥ 4/(d+2)−Cd^{−3/2}.

**Step 2: two moment inequalities.** (i) E u² ≤ 2(E u)². (ii) Eℓ⁴ ≤ C(Eℓ²)² for every affine function ℓ with Eℓ = 0.
*Proof.* Let f > 0 be a concave function on a convex body L, and T(t) the part of the volume of L on which f > t. By the Brunn–Minkowski inequality T is log-concave, and T(0) = 1. Let m be the mean of f; so ∫_0^∞T = m = ∫_0^∞e^{−t/m}dt. As log T(t)+t/m is concave and vanishes at 0, T−e^{−t/m} changes its sign at most once, from + to −. Therefore ∫t^{p−1}T dt ≤ ∫t^{p−1}e^{−t/m}dt for p ≥ 1, that is, the mean of f^p is at most Γ(p+1)m^p. (i) u is concave and positive almost everywhere on K. (ii) Apply this with p = 4 to ±ℓ on K_± = K∩{±ℓ > 0}. By Grünbaum's inequality both sets have at least the part 1/e of the volume of K, and the means of ℓ⁺ and ℓ⁻ over K are ½E|ℓ|. So the mean of ±ℓ over K_± is at most (e/2)E|ℓ|, and Eℓ⁴ ≤ 24(e/2)⁴(E|ℓ|)⁴. ∎

**Step 3: the contact points.** Choose contact points p_j and λ_j > 0 with Σλ_j = 1, Σλ_jp_j = 0. Let N = Σλ_jp_j⊗p_j, a symmetric matrix with trace 1. Since |p_i−p_j| ≤ D, ⟨p_i,p_j⟩ ≥ −δ for all i, j.
**Lemma.** N ≤ δ·Id.
*Proof.* Let μ > 0 be an eigenvalue, Nw = μw, w ≠ 0, and b_j = ⟨p_j,w⟩. As Σλ_jb_j = 0, μb_i = Σ_jλ_jb_j⟨p_j,p_i⟩ = Σ_jλ_jb_j(⟨p_j,p_i⟩+δ). The brackets are ≥ 0 and Σ_jλ_j(⟨p_j,p_i⟩+δ) = δ. Choose i such that |b_i| is maximal; it is not 0, because μw = Σλ_jb_jp_j ≠ 0. Then μ|b_i| ≤ δ|b_i|. ∎

Let c_j = ⟨g,p_j⟩ and ℓ_j(x) = ⟨x',p_j⟩; so ⟨x,p_j⟩ = c_j+ℓ_j, Eℓ_j = 0, Σλ_jc_j = 0 and Σλ_jℓ_j = 0. For x ∈ K, |x−p_j|² ≤ 2(1+δ) gives ⟨x,p_j⟩ ≥ −u(x)−δ; the mean is c_j ≥ −E u−δ ≥ −C/d. Hence Σλ_jc_j⁺ = Σλ_jc_j⁻ ≤ C/d. Put

 ε = d^{−1/2}, J = {j: c_j ≤ ε}, Λ = Σ_Jλ_j, 1−Λ ≤ ε^{−1}Σλ_jc_j⁺ ≤ Cd^{−1/2}.

Let a = Σ_Jλ_jℓ_j², b = √a, a* = Σ_{j∉J}λ_jℓ_j². By the Lemma a+a* = ⟨Nx',x'⟩ ≤ δ|x'|². Since a/(2δ)+δ/2 ≥ √a,

(4.3) τ ≥ E u+E b+E a*/(2δ), and E a, E a* ≤ δE|x'|² ≤ Cd^{−2}.

Let e = Σ_Jλ_jℓ_j = −Σ_{j∉J}λ_jℓ_j. Then e² ≤ (1−Λ)a*, so

(4.4) E e² ≤ Cd^{−1/2}·E a*.

**Step 4: the main inequality.** Let A = 2/(d+2), H(b) = (2A−b)⁺/(b²+A²) and h(x) = H(b(x)). For b ≥ 0

(4.5) H(b)(b²+A²) = (2A−b)⁺, AH ≤ 2, bH ≤ 1, (2/A)·b²H(b) ≤ 1, H' ≤ 0, |H'(b)|(b²+A²) ≤ 3.

(With β = b/A ≤ 2: bH ≤ 2β/(1+β²) ≤ 1; the fourth one is 2β²(2−β) ≤ 1+β², that is (β−1)²(2β+1) ≥ 0; and −H'(b)(b²+A²) = (1+4β−β²)/(1+β²) ∈ (0,3].)
For p ∈ K and a Lipschitz function φ ≥ 0 on K the vector field φ(x)(x−p) has a nonnegative flux through ∂K. Its divergence is dφ+⟨∇φ,x−p⟩. So E⟨∇φ,p−x⟩ ≤ d·Eφ. We use this for p = p_j and φ_j = u·h·(ℓ_j+A)², j ∈ J, multiply by λ_j and add. Let W = Σ_Jλ_j(ℓ_j+A)² = a+2Ae+ΛA².
The gradients are ∇u = −x, ∇ℓ_j = p_j, ∇b = N_Jx'/b with N_J = Σ_Jλ_jp_j⊗p_j (almost everywhere), and ⟨−x,p_j−x⟩ = 1−2u−c_j−ℓ_j, ⟨p_j,p_j−x⟩ = 1−c_j−ℓ_j, ⟨∇b,p_j−x⟩ = β_j−b with β_j = ⟨N_Jx',p_j−g⟩/b. By the Cauchy–Schwarz inequality for N_J ≤ N ≤ δ·Id, |β_j| ≤ √δ|p_j−g| ≤ 2√δ. So Σ_Jλ_j⟨∇φ_j,p_j−x⟩ is

(4.6) h[(1−2u)W−Σ_Jλ_j(c_j+ℓ_j)(ℓ_j+A)²]+2uhΣ_Jλ_j(ℓ_j+A)(1−c_j−ℓ_j)+uH'(b)Σ_Jλ_j(ℓ_j+A)²(β_j−b),

and its mean is ≤ d·E[uhW]. The part of the last term with −b is ≥ 0 and is omitted. Now Σ_Jλ_j(ℓ_j+A) = e+ΛA, and as (d+2)A = 2,

 (d+2)W−2(e+ΛA) = (d+2)a+2e, uh(d+2)a = u·(2/A)b²H(b) ≤ u.

So we obtain

(4.7) E[hW] ≤ E u+2E[uh|e|]+R_1+R_2+R_3,
 R_1 = E[hΣ_Jλ_j(c_j+ℓ_j)(ℓ_j+A)²], R_2 = 2E[uhΣ_Jλ_j(ℓ_j+A)(c_j+ℓ_j)], R_3 = 2√δ·E[u|H'(b)|W].

On the other side, by (4.5), hW = (2A−b)⁺+2Ahe−(1−Λ)A²h ≥ 2A−b−4|e|−2A(1−Λ). Hence

(4.8) E u+E b ≥ 2A−(2A(1−Λ)+4E|e|+2E[uh|e|]+R_1+R_2+R_3).

**Step 5: the errors.** *Claim:* the bracket in (4.8) is at most Cd^{−3/2}+C(E e²)^{1/2}.
* 2A(1−Λ) ≤ Cd^{−3/2}. By Step 2 (i), d·E[u|e|] ≤ d(E u²)^{1/2}(E e²)^{1/2} ≤ C(E e²)^{1/2}; and h ≤ 2/A ≤ Cd. So 2E[uh|e|] ≤ C(E e²)^{1/2}.
* *R_1.* As c_j ≤ ε on J, the terms with c_j give at most εE[hW] ≤ ε(2A+4E|e|). The other terms are h(m+2Aa+A²e) with m = Σ_Jλ_jℓ_j³. By (4.5) 2Aha ≤ A² and A²h|e| ≤ 2A|e|. By the Cauchy–Schwarz inequality h|m| ≤ hb(Σ_Jλ_jℓ_j⁴)^{1/2} ≤ (Σ_Jλ_jℓ_j⁴)^{1/2}. By Step 2 (ii), Σ_Jλ_jEℓ_j⁴ ≤ C·max_jEℓ_j²·Σ_Jλ_jEℓ_j² ≤ C·E|x'|²·δE|x'|² ≤ Cd^{−3}. So R_1 ≤ Cd^{−3/2}+CE|e|.
* *R_2.* The sum is a+Ae+Σ_Jλ_jc_jℓ_j+AΣ_Jλ_jc_j. The last sum is −Σ_{j∉J}λ_jc_j ≤ 0. Moreover ha ≤ A/2, hA|e| ≤ 2|e|, and h|Σ_Jλ_jc_jℓ_j| ≤ h⟨Ng,g⟩^{1/2}b ≤ √δ. So R_2 ≤ (A+2√δ)E u+4E[u|e|] ≤ Cd^{−3/2}+2E|e|.
* *R_3.* |H'|W ≤ |H'|(a+A²)+2A|H'||e| ≤ 3+6|e|/A. So R_3 ≤ 6√δE u+C√δ·d·E[u|e|] ≤ Cd^{−3/2}+C(E e²)^{1/2}. ∎

**Step 6: conclusion.** By (4.4), C(E e²)^{1/2} ≤ C(d^{−1/2}E a*)^{1/2} ≤ E a*/(2δ)+Cδd^{−1/2} ≤ E a*/(2δ)+Cd^{−3/2}. So (4.3) and (4.8) give τ ≥ E u+E b+E a*/(2δ) ≥ 2A−Cd^{−3/2}, which is (4.2). ∎

*Why this is sharp.* For the bodies of Section 3 with k ≈ d/2: c_j = 0, δ = 1/(k−1) ≈ A, and b ≈ A for most points. The functions φ_j vanish on the sphere (u = 0) and are very small on the facets {ℓ_j = −δ}; on the other facets {ℓ_i = −δ}, i ≠ j, and on the boundary of the cone the field x−p_j is tangential. So all fluxes are asymptotically zero. (This explains the choice of φ_j; it is not used.)

## 5. Proof of Theorem 2

Notation of Section 4, R = 1. By (4.1) and the hypothesis τ ≤ (4+η_d)(1+δ)/d; as in Step 1, δ, E u, E|x'|² ≤ C/d and τ ≤ (4+o(1))/d. All o(·) are for d → ∞.

**b is close to δ.** In (4.3) we used a/(2δ)+δ/2 ≥ b; the difference is (b−δ)²/(2δ). So Step 6 gives τ ≥ 2A−Cd^{−3/2}+E(b−δ)²/(2δ), hence E(b−δ)² = o(d^{−2}). Therefore E b = δ+o(1/d) and E a = E b² = δ²+o(d^{−2}).
*Higher moments.* b is a seminorm of x', and E b² ≤ Cd^{−2}. Let S = {b ≤ 2(E b²)^{1/2}}; it contains at least 3/4 of K. For t ≥ 1 the set K∖S contains (2/(t+1))(K∖tS)+((t−1)/(t+1))(K∩S) (otherwise, by the symmetry of the seminorm, a point outside tS would be in tS), so by the Brunn–Minkowski inequality the part of K outside tS is at most C·3^{−t/2}. Hence E b⁶ ≤ Cd^{−6}, and E(b−δ)⁴ ≤ (E(b−δ)²)^{1/2}(E(b−δ)⁶)^{1/2} = o(d^{−4}). So

(5.1) E(a−δ²)² ≤ (E(b−δ)⁴)^{1/2}(E(b+δ)⁴)^{1/2} = o(d^{−4}).

**A second relation.** Use the inequality of Step 4 for φ_j = u(ℓ_j+δ)², j ∈ J (that is, h = 1 and δ in place of A). With W_δ = a+2δe+Λδ² it says

 E[(1−2u)W_δ]−E[Σ_Jλ_j(c_j+ℓ_j)(ℓ_j+δ)²]+2E[uΣ_Jλ_j(ℓ_j+δ)(1−c_j−ℓ_j)] ≤ dE[uW_δ].

We have E e² = o(d^{−2}) by (4.4) and (4.3), 1−Λ = o(1), and as in Step 5: E[Σ_Jλ_jc_j(ℓ_j+δ)²] ≤ εE W_δ = o(d^{−2}), E|Σ_Jλ_jℓ_j³| ≤ (E b²)^{1/2}(Σ_Jλ_jEℓ_j⁴)^{1/2} = O(d^{−5/2}), and E[ua], E[u|Σ_Jλ_jc_jℓ_j|] ≤ C(d^{−3}+√δd^{−2}) = o(d^{−2}). So the left side is at least 2δ²+2δE u−o(d^{−2}). By (5.1) and Step 2 (i), dE[u|a−δ²|] ≤ d(E u²)^{1/2}(E(a−δ²)²)^{1/2} = o(d^{−2}), so the right side is at most 2dδ²E u+o(d^{−2}). Put θ = dδ ∈ [1,C] and υ = dE u ≤ C. We get θ²+θυ ≤ θ²υ+o(1), that is, after division by θ ≥ 1,

(5.2) (θ−1)(υ−1) ≥ 1−o(1).

On the other hand (θ+υ)/d = E b+E u+o(1/d) ≤ τ+o(1/d) ≤ (4+o(1))/d, so (θ−1)+(υ−1) ≤ 2+o(1). As θ ≥ 1, (5.2) shows that both numbers θ−1, υ−1 are positive; by the inequality between the arithmetic and the geometric mean both tend to 1. So δ = (2+o(1))/d.

(i) diam K_d = √(2(1+δ)) = √2(1+(1+o(1))/d). (ii) For any choice of the p_j the matrix N has trace 1 and N ≤ δ·Id; so its rank, and hence the number of the p_j, is at least 1/δ = (½−o(1))d. ∎

(It also follows that E|x|² = 1−(4+o(1))/d and E|x−g|² = (2+o(1))/d, as for the bodies of Section 3.)

## 6. Relation to the task and to the sheet

* The task asked for |g−o| ≤ (c_d/2)diam K for all d ≥ d_0 by stability of the case diam K = 2R. By Theorem 1 (a) this is false for every d ≥ 5, and by Theorem 2 nearly extremal bodies for large d are far from that case: diam K/R is √2(1+(1+o(1))/d), while Jung's theorem allows no value below √2(1+1/d)^{1/2}.
* Sheet N121, "What remains open", item (2), the diameter: the best constant is now known up to a relative error O(d^{−3/2}) as d → ∞. **Open:** G_d for each fixed d ≥ 3. For d = 3, 4 nothing here speaks against c_d/2. For d ≥ 5 the bodies of Section 3 are not optimal: the table in Section 6 of `centroid-circumcentre-3/constructor_A.md` has the numerical values 0.3924 for d = 5 and 0.4247 for d = 6 (bodies whose facets are inclined), while the bodies of Section 3 with the exact formula (3.1) give about 0.389 and 0.419 (numerically). A closed formula for all d is not to be expected.
* *The number of contact points.* If o is in the convex hull of k contact points, then diam K ≥ √(2k/(k−1))·R (in Step 3, Σ_jλ_j(⟨p_j,p_i⟩+δ) = δ gives λ_i(1+δ) ≤ δ for every i, so 1 ≤ kδ/(1+δ)). So |g−o| < √((k−1)/(2k))·diam K for such bodies, in every dimension, and by (3.1) the constant is optimal as d → ∞ for fixed k. For k = 2 it is ½ = lim c_d/2. This is why two antipodal contact points are good only in low dimensions.
* For every d ≥ 2 there is the simple bound G_d ≤ (1/√2)(d/(d+1))^{3/2}: |g−o| < (d/(d+1))R by the inequality of Minkowski and Radon with a contact point p, ⟨p−o,g−o⟩ ≤ 0, and Jung's theorem. It gives only 3/(2d) in place of 4/d.

Numbers (elementary bound of Theorem 1 (a), best k):

| d | 4 | 5 | 6 | 8 | 10 | 12 | 20 |
|---|---|---|---|---|---|---|---|
| c_d/2 | 0.3448 | 0.3741 | 0.3942 | 0.4201 | 0.4360 | 0.4467 | 0.4683 |
| Theorem 1 (a) | 0.3333 | 0.3750 | 0.4107 | 0.4618 | 0.4980 | 0.5248 | 0.5868 |

## 7. Literature and novelty

* Plane: Eggleston 1969 (diameter), Dutkevich 1976 and Scott 1989 (circumradius); see the sheet. The sweeps recorded on the sheet and in the three earlier targets found nothing for d ≥ 3.
* One more web search on 22 December 2026, 10:56 PT (centroid, circumcentre, diameter, higher dimension): only the planar papers and Jung's theorem.
* Within this project: G_d > c_d/2 for d ≥ 5 and G_d → 1/√2 are in `centroid-circumcentre-3/constructor_A.md`, Proposition 4 (proved there with ball arithmetic for 5 ≤ d ≤ 20, and without a rate).
* Tools: Jung's theorem; Grünbaum's inequality (a half-space through the centroid contains at least the part 1/e of the volume); the Brunn–Minkowski inequality. The inequality E⟨∇φ,p−x⟩ ≤ dEφ is the divergence theorem; with φ affine it is the inequality of Minkowski and Radon.
*Verdict:* Theorem 1 (b), the rate in (a), and Theorem 2: NEW AS FAR AS I CAN TELL (short search).
*Disclosure:* I read the sheet N121 and the constructor files A, A2 of `centroid-circumcentre-3`; no `audit_*` or `blind_*` file was opened. The scripts are evidence only.

## 8. Where an auditor should attack

1. Step 4: formula (4.6), the sign of the omitted term, and the algebra (d+2)W−2(e+ΛA) = (d+2)a+2e. (Checked at random data, `code_A/check_formulas.txt`, part (1).)
2. The Lemma N ≤ δ·Id, and that the diameter is used only through ⟨p_i,p_j⟩ ≥ −δ and ⟨x,p_j⟩ ≥ −u−δ.
3. Step 5: contact points with c_j > ε are dropped; the price is e, and it is paid by E a*/(2δ) in (4.3). R_1: the bound for Σλ_jℓ_j³.
4. Step 1: that all of δ, E u, E|x'|² may be assumed to be O(1/d).
5. Section 5: the two limits E(b−δ)² = o(d^{−2}) and (5.1), and the derivation of (5.2).
6. Section 3: independence of |z| and z/|z|, E_P|ξ|² = 1/(k+1), the two estimates of c_d.

## 9. Proposed sheet text (LaTeX)

```latex
\begin{theorem}[centroid and circumcentre, diameter, high dimensions]
Let $G_d$ be the best constant in $|g-o|\le G_d\diam K$ for all convex bodies $K\subset\R^d$. Then
\[
G_d=\frac1{\sqrt2}\Bigl(1-\frac4d\Bigr)+O(d^{-3/2})\qquad(d\to\infty),
\]
and $G_d>\frac1{\sqrt2}\frac{d-1}{d+3}$ for every $d\ge3$. For every $d\ge5$ one has $G_d>\frac{d-2}{2(d-1)}>\frac{c_d}2$. If $|g-o|/\diam K_d=\frac1{\sqrt2}(1-\frac{4+o(1)}d)$ for convex bodies
$K_d\subset\R^d$, then $\diam K_d=\sqrt2\,(1+\frac{1+o(1)}d)R$, and every set of contact points with $o$ in its convex hull has at least $(\frac12-o(1))d$ elements.
\end{theorem}
\noindent So for $d\ge5$ the constant for the diameter is not half of the constant $c_d$ for bodies with two antipodal contact points. \emph{Lower bound.} Let $P$ be a regular simplex with $k$ vertices inscribed in the unit
sphere of $\R^{k-1}$, and take the points $(\xi,z)\in P\times\R^{d-k+1}$ with $|\xi|^2+|z|^2\le1$ and $z$ in a thin cone about a fixed direction. Then $o=0$, $R=1$, $\diam K=\sqrt{2k/(k-1)}$ and
$|g|\to\frac{n}{n+1}\,\mathbb E_P(1-|\xi|^2)^{(n+1)/2}/\mathbb E_P(1-|\xi|^2)^{n/2}$, $n=d-k+1$; choose $k\approx d/2$.
\emph{Upper bound.} Let $o=0$, $R=1$, $(\diam K)^2=2(1+\delta)$, let $p_j$ be contact points with $\sum\lambda_jp_j=0$, $\sum\lambda_j=1$, and $u=\frac12(1-|x|^2)$. Then $|g|^2/(\diam K)^2=\frac12-\tau/(1+\delta)$ with
$\tau=\mathbb E(u+\frac12|x-g|^2)+\frac\delta2$ (means over $K$). Since $\ip{p_i}{p_j}\ge-\delta$, the matrix $N=\sum\lambda_jp_j\otimes p_j$ satisfies $N\le\delta\,\mathrm{Id}$; so with $b(x)^2=\sum\lambda_j\ip{x-g}{p_j}^2$ we get
$\tau\ge\mathbb E(u+b)$. Integrate the divergence of the fields $u\,H(b)(\ip{x-g}{p_j}+A)^2(x-p_j)$, $A=\frac2{d+2}$, $H(b)=(2A-b)^+/(b^2+A^2)$, over $K$ and add with the weights $\lambda_j$. The fluxes are nonnegative, and up to
$O(d^{-3/2})$ the result is $\mathbb E(u+b)\ge2A$.

% What remains open, item (2), new: the best constant relative to the diameter for each fixed d >= 3 (for d = 3, 4 the value c_d/2 is possible).
```

## Errata after the audit (22 December 2026, 12:32 PT; added when the result was recorded)

The text above is unchanged. The status is now: verified (`AUDIT.md`). No statement was changed.

* **F1 (required by the audit; Section 9 only).** The proof sketch for the sheet uses all contact points; in this form the argument does not work. Read: J is the set of the contact points with ⟨g,p_j⟩ ≤ d^{−1/2}; the others have total weight O(d^{−1/2}). Put b(x)² = Σ_{j∈J}λ_j⟨x−g,p_j⟩², and use the fields u·H(b)(⟨x−g,p_j⟩+A)²(x−p_j) for j ∈ J only. This gives E(u+b) ≥ 2A up to O(d^{−3/2}) and one term that is absorbed by the part of ½E|x−g|² that belongs to the contact points outside J. The proof in Section 4 does this and is not affected.
* **Corrections of the author.** `corrections_A.md` belongs to this file: six items on remarks and small terms in Sections 5 and 6; no statement of Section 1 and no step of a proof changes.
