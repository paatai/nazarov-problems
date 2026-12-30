Curated by Paata Ivanisvili

# Two centres and the mean width in higher dimensions: the centroid for d = 3 and the boundary centroid for d ≥ 12

29 December 2026.

**What is proved.** Theorem A: for every convex body in ℝ³ the distance from the centroid to the centre of the smallest containing ball is less than one half of the mean width, and ½ is best possible. Theorem B: the analogous sharp inequality for the centroid of the boundary, for all dimensions d ≥ 12. **What is not proved.** Nothing is claimed about the boundary centroid in the dimensions 4 ≤ d ≤ 11; for d = 3 the inequality of Theorem B is false (Section 2.9).

**Status.** Own result; Theorem A is computer assisted. All sections with proofs (1, 2 and 4–11) were derived again from this text by a reader who had not worked on it, and by hand by a second person (except the formulas (5.9), (5.11), (5.12) and the weights ω_i in 10.2, which serve only the programs); the programs were read line by line and run again by the reader named first (29 December 2026). Shorter versions of both proofs had been derived again before by hostile readers; Section 4 (the bound 3/5) is new in this text. Not audited.

## 0. Conventions, theorems, quoted facts, order of choices

**0.1. Conventions.** ⟨·,·⟩ and |·| are the scalar product and the norm of ℝ^d, B^d is the closed unit ball, S^{d−1} its boundary, σ the rotation invariant *probability* measure on S^{d−1}, ω_m the volume of B^m, H^m the m-dimensional Hausdorff measure. s⁺ = max(s,0), s⁻ = max(−s,0), log⁺s = max(log s,0). A *convex body* is a compact convex set with interior points. For a compact convex set K ≠ ∅ let

h_K(u) = max_{x∈K}⟨x,u⟩, w̄(K) = 2∫h_K dσ (mean width: the mean of h_K(u)+h_K(−u)).

γ_d = ∫|u_1|dσ(u) = Γ(d/2)/(√π·Γ((d+1)/2)) is the mean width of a segment of length 1 in ℝ^d; γ_3 = ½. We put

M(K) = w̄(K)/(2γ_d), so M([−e,e]) = 1 for |e| = 1, and **for d = 3 M(K) = w̄(K)**.

If K ⊂ L, then h_K ≤ h_L and w̄(K) ≤ w̄(L); if K ≠ L, the continuous functions h_K, h_L differ on a non-empty open set, and w̄(K) < w̄(L). w̄ is invariant under translations and homogeneous of degree 1.

c(K) = |K|^{−1}∫_K x dx is the centroid of a convex body K, c(∂K) = H^{d−1}(∂K)^{−1}∫_{∂K}x dH^{d−1}(x) the centroid of its boundary, o(K) the centre and R(K) the radius of the smallest ball that contains K (Lemma 1.1). For a compact convex L ⊂ ℝ^m, |L| is the volume and |∂L| the surface area H^{m−1}(∂L) if L has interior points; if L has dimension m−1, |∂L| means 2H^{m−1}(L), and |∂L| = 0 if the dimension is smaller. (This is the continuous extension of the surface area.) For a planar convex set |∂L| is the perimeter, twice the length for a segment.

**0.2. Theorems.**

> **Theorem A.** For every convex body K ⊂ ℝ³: |c(K)−o(K)| < ½·w̄(K). The constant ½ cannot be replaced by a smaller one.
>
> **Theorem B.** Let d ≥ 12. For every convex body K ⊂ ℝ^d: |c(∂K)−o(K)| < ((d−2)/(2dγ_d))·w̄(K). The constant cannot be replaced by a smaller one.

In both cases the inequality is strict, so there are no cases of equality; the constants are the limits for thin cones (Theorem A: Section 11; Theorem B: Section 2.8). Sets without interior points are excluded: they have no centroid in the sense above. (Segments would give 0 on the left.) In terms of M the inequalities are |c(K)−o(K)| < ½M(K) and |c(∂K)−o(K)| < (1−2/d)M(K).

**0.3. Quoted facts.** Only the following classical facts are used without proof. Here A_0, A_1, L ⊂ ℝ^m are compact and convex, 0 ≤ s ≤ 1, A_s = (1−s)A_0+sA_1.
- **(F1)** Brunn–Minkowski: |A_s|^{1/m} ≥ (1−s)|A_0|^{1/m}+s|A_1|^{1/m}.
- **(F2)** The same for the surface area, m ≥ 2: |∂A_s|^{1/(m−1)} ≥ (1−s)|∂A_0|^{1/(m−1)}+s|∂A_1|^{1/(m−1)}.
- **(F3)** Isoperimetric inequality, m ≥ 2: with r(L) := (|∂L|/(mω_m))^{1/(m−1)} (the radius of the ball with the surface area of L) one has |L| ≤ ω_m r(L)^m, that is m|L| ≤ |∂L|·r(L).
- **(F4)** r(L) ≤ ½w̄(L), m ≥ 2, w̄ formed in ℝ^m. (Among all sets with a given mean width the ball has the largest surface area.)

Source: R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd edition, Cambridge University Press 2014: Section 7.1 for (F1); Section 7.4 (the general Brunn–Minkowski theorem and the inequalities between the quermassintegrals that follow from it) for (F2)–(F4). With the quermassintegrals W_i of ℝ^m one has |L| = W_0, |∂L| = mW_1, w̄(L) = 2W_{m−1}/ω_m, and (F3), (F4) are the cases (i,j) = (0,1), (1,m−1) of (W_i/ω_m)^{1/(m−i)} ≤ (W_j/ω_m)^{1/(m−j)}, i < j.
- **(F5)** The divergence theorem and the coarea formula for the (Lipschitz) boundary of a convex body. The outer unit normal exists at H^{d−1}-almost every boundary point.
- **(F6)** L ⊂ L′ implies |∂L| ≤ |∂L′|. (The nearest point map onto L does not increase distances and maps ∂L′ onto ∂L.)

(F2)–(F4) are needed for Theorem B only, (F1) with m = 2 for Theorem A. Besides these facts we use Carathéodory's theorem (in Lemma 1.1, where it gives that the convex hull of a compact set is compact, and in Section 6, in the plane) and the separation of convex sets by hyperplanes (Lemma 1.1, Section 2.1, Section 4). Everything else is proved below.

**0.4. Order of choices.** *Theorem B* (Section 2): the body K, normalized to R(K) = 1, o(K) = 0; the direction u of −c(∂K); contact points p_j with weights λ_j (Lemma 1.1); the numbers a, h, W, β, ε; the height T of the section with the largest surface area and ϱ_m; at the end the height s_0 := ϱ_m. All constants depend only on d.

*Theorem A* (Sections 3–10): the body K, normalized to R(K) = 1, o(K) = 0; v and G > 0 with c(K) = Gv; contact points p_j with weights λ_j; from them three contact points p_1, p_2, p_3, the axis e and the numbers S, C, η, x_1, x_2, ρ_1, ρ_2, ξ (Section 6); then the sections orthogonal to e, the numbers s_1, s_2 and the concave function φ (Section 7); then a number t, which depends only on K and the choices made so far (Section 7), and its normalized form t⁰. *After this* two numbers γ_L, γ_R ∈ (0,1] are chosen; they depend only on (S,G,t⁰) (Section 10, statement (B)). The end terms are estimated for *all* admissible γ_L, γ_R (statement (C)), so the choice in (B) can be made without looking at the ends.

## 1. Common tools

**Lemma 1.1 (contact points).** *Let K ⊂ ℝ^d be compact and convex with more than one point. There is exactly one ball of smallest radius that contains K. If its radius is 1 and its centre is 0, then there are finitely many points p_1, …, p_N ∈ K with |p_j| = 1 and numbers λ_j > 0 with Σλ_j = 1, Σλ_jp_j = 0. Conversely, if K ⊂ B^d and there are such p_j, λ_j, then B^d is the smallest ball containing K.*

*Proof.* A smallest ball exists by compactness. If two balls with the centres x ≠ y and the same radius r contain K, then |z−(x+y)/2|² = ½|z−x|²+½|z−y|²−¼|x−y|² < r² for z ∈ K, so a smaller ball contains K. Let now the smallest ball be B^d and T = K∩S^{d−1}, a compact set. Suppose that 0 is not in the compact set conv T (this includes T = ∅). Then there are a unit vector v and δ > 0 with ⟨p,v⟩ ≥ 2δ for all p ∈ T. The compact set {x ∈ K: ⟨x,v⟩ ≤ δ} does not meet T, so |x| ≤ 1−δ′ on it with some δ′ > 0, and |x−sv| < 1 there for 0 < s < δ′. For the other points of K, |x−sv|² ≤ 1−2sδ+s² < 1 if 0 < s < 2δ. So for small s > 0 the compact set K lies in the open unit ball around sv and therefore in a smaller ball, a contradiction. Hence 0 ∈ conv T, and 0 is a convex combination of finitely many points of T; omit the weights 0. *Converse:* for every y ∈ ℝ^d, max_j|p_j−y|² ≥ Σλ_j|p_j−y|² = 1+|y|², so a ball with the centre y ≠ 0 that contains K has a radius > 1. ∎

**Lemma 1.2 (averaging).** *Let L be a convex body in ℝ^m, m ≥ 1, g its centroid and p ∈ L. Then p+((m+1)/m)(g−p) ∈ L. (So (3g−p)/2 ∈ L for m = 2 and (4g−p)/3 ∈ L for m = 3.) For every linear function ℓ this gives ℓ(g) ≤ (m/(m+1))·max_Lℓ+(1/(m+1))·ℓ(p).* More precisely: *if x is uniformly distributed in L, then x = p+s(y−p) with a random point y ∈ ∂L and a random number s ∈ (0,1], which are independent; s has the density ms^{m−1}, and Ey = p+((m+1)/m)(g−p).*

*Proof.* Use polar coordinates around p: x = p+rθ, |θ| = 1, 0 < r ≤ r(θ), where r(θ) = max{r ≥ 0: p+rθ ∈ L}; the density is proportional to r^{m−1}dr dθ on this set (directions with r(θ) = 0 carry no mass). Put s = r/r(θ), y = p+r(θ)θ. In the variables (s,θ) the density is proportional to s^{m−1}·r(θ)^m. So s and θ (hence s and y) are independent, and s has the density ms^{m−1}, Es = m/(m+1). Therefore g−p = E(x−p) = (m/(m+1))·E(y−p). As y ∈ L and L is convex and closed, Ey ∈ L. The statement on ℓ follows from ℓ(Ey) ≤ max_Lℓ. ∎

**1.3. The stability form of Linhart's inequality.** The inequality M(K) ≥ R(K) (J. Linhart) says that among the bodies with a given circumradius the segment has the smallest mean width. We need, and prove, a stronger form: Lemma 1.6. It is used in Section 2 and, in the form M(K) > R(K), in Section 5.

**Lemma 1.3.** *Let f(b,a) = max(|b|,|a|)+|a|+sgn(b)·a·log⁺(|b|/|a|) for real a, b; the last term is 0 if a = 0 or b = 0. Let λ_j > 0, Σλ_j = 1, a_j ∈ ℝ, Σλ_ja_j = 0, b ∈ ℝ. Then*

max(b,max_ja_j)−min(b,min_ja_j) ≥ Σ_jλ_jf(b,a_j).

*Proof.* Both sides are unchanged if all of b, a_j change their signs. So let b ≥ 0. Let 𝒲 be the left side. As min a_j ≤ 0 ≤ max a_j, we have 𝒲 ≥ b = f(b,0), and 𝒲 ≥ max(b,α)+β if α > 0 and −β < 0 are among the numbers a_j. *Claim:* for all α, β > 0

(1.1) βf(b,α)+αf(b,−β) ≤ (α+β)(max(b,α)+β).

Divide by αβ. On the left we get f(b,α)/α+f(b,−β)/β, where f(b,α)/α is 1+b/α+log(b/α) for α < b and 2 for α ≥ b, and f(b,−β)/β is 1+b/β−log(b/β) for β < b and 2 for β ≥ b. On the right we get ϱ := (1/α+1/β)(max(b,α)+β). Recall 1+log t ≤ t for t > 0.
- α, β < b: the left side is 2+b/α+b/β+log(β/α) ≤ 1+b/α+b/β+β/α = ϱ.
- α, β ≥ b: the left side is 4 ≤ (α+β)²/(αβ) = ϱ.
- β < b ≤ α: ϱ = 2+α/β+β/α ≥ 2+b/β+β/b, since t+1/t increases for t ≥ 1 and α/β ≥ b/β > 1. The left side is 3+b/β+log(β/b) ≤ 2+b/β+β/b.
- α < b ≤ β: ϱ = 1+b/α+β/α+b/β. For β ≥ b the derivative with respect to β is 1/α−b/β² ≥ 1/α−1/b > 0, so ϱ ≥ 2+2b/α (the value at β = b). The left side is 3+b/α+log(b/α) ≤ 2+2b/α.

This proves (1.1). Let s = Σ_{a_i>0}λ_ia_i = Σ_{a_j<0}λ_j|a_j|. If s = 0, all a_j are 0 and the assertion is b ≤ 𝒲. If s > 0, then, by the definition of s,

Σ_kλ_kf(b,a_k) = Σ_{a_i>0>a_j}(λ_iλ_j/s)(|a_j|f(b,a_i)+a_if(b,a_j))+Σ_{a_k=0}λ_kf(b,0) ≤ 𝒲·[Σ_{a_i>0>a_j}(λ_iλ_j/s)(|a_j|+a_i)+Σ_{a_k=0}λ_k] = 𝒲. ∎

**Lemma 1.4.** *Let z, p ∈ S^{d−1}, d ≥ 2, with the angle χ ∈ [0,π], s = sin(χ/2), k = cos(χ/2). Then ∫f(⟨z,u⟩,⟨p,u⟩)dσ(u) = 2γ_dJ(χ), where J(0) = J(π) = 1 and, for 0 < χ < π,*

(1.2) J(χ) = ½(1+s+k+k²·artanh s−s²·artanh k).

*Proof.* The projection of u to a plane that contains z and p is r(cos θ, sin θ), where θ is uniformly distributed and independent of r ≥ 0. Choose coordinates in the plane with p = (1,0), z = (cos χ, sin χ). As f is homogeneous of degree 1, the integral is E(r)·(1/2π)∫_0^{2π}f(cos(θ−χ),cos θ)dθ. The same formula for the function |⟨p,u⟩| gives γ_d = E(r)·(1/2π)·4, so E(r) = πγ_d/2 and

J(χ) = ⅛∫_0^{2π}f(cos(θ−χ),cos θ)dθ.

For χ ∈ {0,π}, f = 2|cos θ| and J = 1. Let 0 < χ < π, b = cos(θ−χ), a = cos θ. *First two terms of f.* max(|a|,|b|) = ½(|a+b|+|a−b|), a±b is the scalar product of (cos θ, sin θ) with p±z, |p+z| = 2k, |p−z| = 2s, and ∫_0^{2π}|⟨q,(cos θ,sin θ)⟩|dθ = 4|q|. So these terms contribute ⅛(½·4(2k+2s)+4) = ½(1+s+k). *Last term.* It does not change under θ ↦ θ+π, so it contributes

o(χ) := ¼∫_{b>0}a·log⁺(b/|a|)dθ.

The integrand is not 0 only for b > |a|. b−a = 2s·cos(θ−χ/2−π/2) is positive for θ ∈ (χ/2,χ/2+π), b+a = 2k·cos(θ−χ/2) for θ ∈ (χ/2−π/2,χ/2+π/2). Hence

4o(χ) = ∫_{χ/2}^{χ/2+π/2}cos θ[log cos(θ−χ)−log|cos θ|]dθ.

A primitive of cos θ·log|cos θ| is A(θ) = (sin θ−1)log|cos θ|+log(1+sin θ)−sin θ (differentiate and use (1−sin θ)/cos θ = cos θ/(1+sin θ)); it is continuous at θ = π/2. With ψ = θ−χ, cos θ = cos χ cos ψ−sin χ sin ψ, a primitive of cos θ·log cos ψ is

cos χ[(sin ψ−1)log cos ψ+log(1+sin ψ)−sin ψ]+sin χ[cos ψ log cos ψ−cos ψ].

At the lower limit (sin θ,|cos θ|) = (s,k), (sin ψ,cos ψ) = (−s,k), at the upper limit both pairs are (k,s). Insert this and use cos χ = k²−s², sin χ = 2sk, k²+s² = 1. The terms without logarithms are −cos χ(k+s)+sin χ(k−s)+(k−s) = (k−s)[−(k+s)²+2sk+1] = 0. The coefficients of the logarithms are:
 log s: (k−1)(cos χ−1)+s·sin χ = 2s²; log k: (1+s)cos χ−k·sin χ+(s−1) = −2s²;
 log(1+k): cos χ−1 = −2s²; log(1−s): −cos χ; log(1+s): 1.

As log(1−s) = 2log k−log(1+s), 1+cos χ = 2k² and s²+cos χ = k², this gives

4o(χ) = 2s²log s−2s²log(1+k)−2(s²+cos χ)log k+2k²log(1+s) = 2k²log((1+s)/k)−2s²log((1+k)/s).

Finally artanh s = ½log((1+s)²/(1−s²)) = log((1+s)/k) and artanh k = log((1+k)/s). ∎

**Lemma 1.5.** *J(χ) ≥ 1+0.17·sin²χ for 0 ≤ χ ≤ π.*

*Proof.* For χ ∈ {0,π} both sides are 1. sin²χ = 4s²k². *Let 0 < χ ≤ π/2.* Then o(χ) ≥ 0: in o(χ) = ¼∫a·log⁺(b⁺/|a|)dθ compare the angles θ ∈ (−π/2,π/2) and π−θ. Under θ ↦ π−θ the number a = cos θ > 0 changes its sign, and b = cos χ cos θ+sin χ sin θ becomes −cos χ cos θ+sin χ sin θ, which is not larger. So the two contributions have a sum ≥ 0. Hence, with (s+k)²−1 = 2sk and sk = ½sin χ ≤ ½,

J−1 ≥ ½(s+k−1) = sk/(1+s+k) ≥ sk/(1+√2) ≥ 2s²k²/(1+√2) ≥ 0.82s²k² ≥ 0.17·4s²k².

*Let π/2 < χ < π.* Then 0 < k < 1/√2. From artanh k = Σ_{i≥0}k^{2i+1}/(2i+1) and s² = 1−k² we get k−s²artanh k = Σ_{i≥1}2k^{2i+1}/(4i²−1) ≥ ⅔k³+(2/15)k⁵. Also s−1 = −k²/(1+s) and k²artanh s = k²log((1+s)/k). So

2(J−1) ≥ k²[I(k)+D(k)]+1.36·k²(1−k²), I(k) := ⅔k+(2/15)k³−1.36(1−k²), D(k) := log((1+s)/k)−1/(1+s), s = √(1−k²).

As 1.36k²(1−k²) = 2·0.17·sin²χ, it is enough that I+D ≥ 0 on (0,1/√2). I increases; D decreases, because s decreases with k. So I+D ≥ I(l)+D(r) on an interval [l,r] (on (0,r] with l = 0). The values, rounded to four decimals:

| [l,r] | I(l) | D(r) | | [l,r] | I(l) | D(r) |
|---|---|---|---|---|---|---|
| (0,.29] | −1.3600 | 1.3983 | | [.55,.58] | −.5598 | .5895 |
| [.29,.38] | −1.0490 | 1.1030 | | [.58,.61] | −.4898 | .5199 |
| [.38,.44] | −.9030 | .9349 | | [.61,.64] | −.4170 | .4509 |
| [.44,.48] | −.7920 | .8311 | | [.64,.67] | −.3413 | .3818 |
| [.48,.52] | −.7119 | .7320 | | [.67,.7072] | −.2627 | .2954 |
| [.52,.55] | −.6268 | .6601 | | | | |

All sums are ≥ 0.02. ∎

**Lemma 1.6 (stability).** *Let K ⊂ ℝ^d, d ≥ 2, be compact and convex, p_1, …, p_N ∈ K unit vectors, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. Let x ∈ K, 0 < |x| ≤ 1, z = x/|x|. Then*

(1.3) M(K) ≥ 1+0.17·Σ_jλ_j(1−⟨p_j,z⟩²)−½(1−|x|).

*In particular M(K) ≥ 1, and M(K) > 1 if K has interior points.*

*Proof.* Let first |x| = 1. For a unit vector u apply Lemma 1.3 with b = ⟨z,u⟩, a_j = ⟨p_j,u⟩. The left side there is ≤ h_K(u)+h_K(−u), because z, p_j ∈ K. Integrate over u and use Lemmas 1.4 and 1.5; if χ_j is the angle between z and p_j, then sin²χ_j = 1−⟨p_j,z⟩². This gives w̄(K) ≥ 2γ_dΣλ_jJ(χ_j) ≥ 2γ_d(1+0.17Σλ_j(1−⟨p_j,z⟩²)). In general let K′ = conv(K∪{z}). As ⟨z,u⟩ = ⟨x,u⟩+(1−|x|)⟨z,u⟩, we have h_{K′}(u) = max(h_K(u),⟨z,u⟩) ≤ h_K(u)+(1−|x|)⟨z,u⟩⁺, and ∫⟨z,u⟩⁺dσ = γ_d/2. So M(K) ≥ M(K′)−½(1−|x|), and the first case applies to K′. For the last statement take x = p_1: M(K) ≥ 1, and M(K) = 1 forces ⟨p_j,p_1⟩ = ±1 for all j. As Σλ_jp_j = 0, both signs occur, so [−p_1,p_1] ⊂ K. If K has interior points, K ≠ [−p_1,p_1] and M(K) > M([−p_1,p_1]) = 1. ∎

**Lemma 1.7.** *Let p_j, λ_j be as in Lemma 1.6, v, z unit vectors, 0 ≤ ε ≤ 1, ⟨p_j,v⟩ ≥ −(1−ε) for all j, and cos ω = ⟨z,v⟩. Then Σλ_j(1−⟨p_j,z⟩²) ≥ ε−sin²ω.*

*Proof.* Write v = cos ω·z−sin ω·f with a unit vector f ⊥ z, and put v* = cos ω·z+sin ω·f, a unit vector. Then (⟨p_j,v⟩+1−ε)(1−⟨p_j,v*⟩) ≥ 0. Multiply by λ_j and add; the linear terms vanish, and we get Σλ_j⟨p_j,v⟩⟨p_j,v*⟩ ≤ 1−ε. Here, as ⟨p_j,z⟩²+⟨p_j,f⟩² ≤ 1,

⟨p_j,v⟩⟨p_j,v*⟩ = cos²ω⟨p_j,z⟩²−sin²ω⟨p_j,f⟩² ≥ cos²ω⟨p_j,z⟩²−sin²ω(1−⟨p_j,z⟩²) = ⟨p_j,z⟩²−sin²ω. ∎

## 2. Proof of Theorem B (d ≥ 12)

**2.1. Set-up.** Let K ⊂ ℝ^d be a convex body. Up to (2.9) only d ≥ 8 is used; d ≥ 12 is needed for the condition ϑ > 1 after (2.9) and for the numbers in 2.7. By translation and scaling let o(K) = 0, R(K) = 1. Put n = d−1, M = M(K), c = c(∂K). We have to show |c| < (1−2/d)M. **Suppose |c| ≥ (1−2/d)M.** As M > 1 (Lemma 1.6), c ≠ 0. Let u = −c/|c|, so

(2.1) ⟨c,u⟩ ≤ −(1−2/d)M.

Fix p_j, λ_j as in Lemma 1.1. Write x_u = ⟨x,u⟩ and x = x_u·u+x′ with x′ ∈ u^⊥, which we identify with ℝⁿ. Let

a = −min_Kx_u, h = max_Kx_u, W = a+h, β = 1−a, ε = 1−max_j⟨p_j,u⟩.

As K ⊂ B^d and Σλ_j⟨p_j,u⟩ = 0, all of a, h, β, ε lie in [0,1]; h ≥ 1−ε, so W ≥ 2−β−ε; W > 0 since K has interior points. For 0 ≤ y ≤ W let

K_y = {x ∈ K: x_u = −a+y}, K^y = {x ∈ K: x_u ≥ −a+y},

v(y) = |K_y| and p(y) = |∂K_y|, both formed in the hyperplane (≅ ℝⁿ), b̄(y) = ½w̄(K_y), the mean width also formed in ℝⁿ, S = |∂K|, Q = |K|/S.

If 0 < y < W, then K_y has interior points relative to its hyperplane H_y, and ∂K∩H_y is the relative boundary of K_y: if a point x ∈ ∂K were in the relative interior of K_y, a supporting hyperplane of K at x would contain K_y, so it would be H_y, but K has points on both sides of H_y. In particular ∂K∩H_y has H^n-measure 0, and

(2.2) |∂K^y| = H^n({x ∈ ∂K: x_u > −a+y})+v(y) for 0 < y < W.

**2.2. Stability.** *We have*

(2.3) M−1+β ≥ 0.17ε.

*Proof.* If a = 0, then β = 1 and M ≥ 1. Let a > 0, let x ∈ K with x_u = −a, v = −u, so ⟨x,v⟩ = a and 0 < |x| ≤ 1. Put z = x/|x|, δ = 1−|x|, cos ω = ⟨z,v⟩, B = 1−cos ω. Then a = (1−δ)(1−B) with 0 ≤ δ, B < 1, and sin²ω = 2B−B² ≤ 2B. As ⟨p_j,v⟩ = −⟨p_j,u⟩ ≥ −(1−ε), Lemmas 1.6 and 1.7 give M−1 ≥ 0.17(ε−2B)−½δ. Finally 0.34B+½δ ≤ ½(δ+B) ≤ 1−√((1−δ)(1−B)) = 1−√a ≤ 1−a = β, by the inequality between the arithmetic and the geometric mean. ∎

**2.3. No section is large.** *Let k = (√π/2)·Γ((n+1)/2)/Γ(n/2). For all y ∈ [0,W]*

(2.4) k·b̄(y) ≤ M−1+½(ε+β+y).

*Proof.* Let G be a standard Gaussian vector in ℝ^d. As h_K is homogeneous of degree 1 and |G|, G/|G| are independent, E h_K(G) = E|G|·w̄(K)/2; for K = [−e,e] this is √(2/π) = E|G|·γ_d. So M = √(π/2)·E h_K(G). Write G = tu+G′; t is a standard normal number, and G′ is a standard Gaussian vector in u^⊥ ≅ ℝⁿ, independent of t. If t > 0, use the contact point p_j with ⟨p_j,u⟩ = 1−ε: h_K(G) ≥ (1−ε)t+⟨p_j′,G′⟩. If t < 0, use K_y: h_K(G) ≥ (−a+y)t+h_{K_y′}(G′), where K_y′ is the projection of K_y to u^⊥. Now E t⁺ = E t⁻ = 1/√(2π), E⟨p_j′,G′⟩ = 0 and E h_{K_y′}(G′) = E|G′|·b̄(y). So

M ≥ √(π/2)·[(1−ε)/√(2π)+(a−y)/√(2π)+½E|G′|·b̄(y)] = ½(2−ε−β−y)+√(π/8)·E|G′|·b̄(y).

As E|G′| = √2·Γ((n+1)/2)/Γ(n/2), the last factor is k·b̄(y). ∎

**2.4. A lower bound for the centroid of the boundary.** *For every s_0 ∈ (0,W) let f = (|∂K^{s_0}|/S)^{1/n} ∈ (0,1] and*

D(s_0) = (1/d)[s_0(1+f+…+f^{n−1})−W(1−f^n)].

*Then D(s_0) ≥ 0 and*

(2.5) ⟨c,u⟩ ≥ −a+W/d−Q+D(s_0).

*Proof.* By (2.2), S·(⟨c,u⟩+a) = ∫_{∂K}(x_u+a)dH^n = ∫_0^W H^n({x ∈ ∂K: x_u+a > y})dy = ∫_0^W(|∂K^y|−v(y))dy = ∫_0^W|∂K^y|dy−|K|. For y_0, y_1 ∈ [0,W], 0 ≤ s ≤ 1 and y = (1−s)y_0+sy_1 convexity gives K^y ⊃ (1−s)K^{y_0}+sK^{y_1}; so by (F6) and (F2) (with m = d) the function N(y) = |∂K^y|^{1/n} is concave on [0,W]. N(0) = S^{1/n}, N(s_0) = S^{1/n}f, N(W) ≥ 0, and f ≤ 1 by (F6). So N ≥ S^{1/n}g, where g is the piecewise linear function through (0,1), (s_0,f), (W,0). With ∫_0^{s_0}g^n = s_0(1+f+…+f^n)/d and ∫_{s_0}^Wg^n = (W−s_0)f^n/d we get

⟨c,u⟩+a+Q ≥ ∫_0^Wg^n = (1/d)[s_0(1+f+…+f^{n−1})+Wf^n] = W/d+D(s_0).

Moreover f ≥ 1−s_0/W, since N is concave and N(W) ≥ 0; hence W(1−f^n) = W(1−f)(1+f+…+f^{n−1}) ≤ s_0(1+f+…+f^{n−1}), and D(s_0) ≥ 0. ∎

*Consequence.* Let m = M−1+β; then m ≥ β ≥ 0. From (2.1), (2.5), a = 1−β and W ≥ 2−β−ε

(1−2/d)M ≤ a−W/d+Q−D(s_0) ≤ 1−2/d−β(1−1/d)+ε/d+Q−D(s_0).

So (1−2/d)(M−1)+(1−1/d)β+D(s_0) ≤ ε/d+Q. The left side is at least (1−2/d)m+D(s_0), and ε ≤ m/0.17 by (2.3). Hence

(2.6) A_d·m+D(s_0) ≤ Q for every s_0 ∈ (0,W), A_d := 1−(2+1/0.17)/d ≥ 1−7.8824/d > 0 (d ≥ 8).

In particular m ≤ Q/A_d. **It remains to find an s_0 with D(s_0) > Q; this contradicts (2.6).**

**2.5. The largest section.** Let ϱ(y) = (p(y)/(nω_n))^{1/(n−1)}, 0 ≤ y ≤ W. As K_{(1−s)y_0+sy_1} ⊃ (1−s)K_{y_0}+sK_{y_1}, ϱ is concave by (F6) and (F2) (with m = n). ϱ is upper semicontinuous, because K is compact: if y_i → y, every limit of the sets K_{y_i} is contained in K_y, and the surface area is continuous and monotone on compact convex sets. So the maximum

ϱ_m := max ϱ = ϱ(T) > 0

is attained at some T ∈ [0,W]. (F3) and (F4) in ℝⁿ say

(2.7) n·v(y) ≤ p(y)ϱ(y), ϱ(y) ≤ b̄(y).

The coarea formula for the function x_u on ∂K, whose tangential gradient has length ≤ 1, gives S ≥ ∫_0^Wp(y)dy. So

(2.8) Q = ∫_0^Wv dy/S ≤ (ϱ_m/n)·∫_0^Wp dy/S ≤ ϱ_m/n.

Next, by (2.3) and β ≤ m, M−1+½(ε+β) = m+½ε−½β ≤ m(1+1/0.34). With (2.7), (2.4), m ≤ Q/A_d and (2.8)

(2.9) k·ϱ(y) ≤ (1+1/0.34)Q/A_d+½y ≤ e_0ϱ_m+½y, e_0 := (1+1/0.34)/(nA_d) (= 3.94118…/(nA_d)).

Assume from now on that k > e_0 and ϑ := 2(k−e_0) > 1; this is so for d ≥ 12, see 2.7. For y = T (2.9) gives ϑϱ_m ≤ T ≤ W, so

(2.10) ϱ_m ≤ T/ϑ, ϱ_m ≤ W/ϑ < W, and ϱ(ϱ_mx) ≤ ϱ_mξ(x) for 0 ≤ x ≤ 1, ξ(x) := (e_0+x/2)/k.

**2.6. The loss of surface area near the bottom.** Choose x⁰ ∈ K_0, x¹ ∈ K_W and put A = |x¹−x⁰|/W, so x¹−x⁰ = W(u+α) with α ∈ u^⊥, A = √(1+|α|²). As K ⊂ B^d, |x¹−x⁰| ≤ 2 ≤ W+ε+β. And ε+β ≤ (1+1/0.17)m ≤ (1+1/0.17)ϱ_m/(nA_d) ≤ 1.7463·e_0ϱ_m ≤ 1.7463·e_0W/ϑ by (2.3), (2.6), (2.8), (2.10). So

(2.11) A ≤ 1+1.7463·e_0/ϑ.

*For 0 < s_0 < W*

(2.12) S−|∂K^{s_0}| ≤ ∫_0^{s_0}[A·p(z)+2n·v(z)/(W−z)]dz.

*Proof.* At almost every point x ∈ ∂K with 0 < x_u+a < W let ν = ν_uu+ν′ be the outer unit normal. ν′ ≠ 0, because no supporting hyperplane at such a point is orthogonal to u (see 2.1). Put τ = −ν_u/|ν′|, ω = ν′/|ν′|. So |ν′| = (1+τ²)^{−1/2}, ν_u = −τ(1+τ²)^{−1/2}, and ω is the outer unit normal of K_z at x in H_z, z = x_u+a. The tangential gradient of x_u on ∂K has length |ν′|. By the coarea formula, for a bounded or nonnegative Borel function q,

∫_{∂K∩{0<x_u+a<s_0}}q dH^n = ∫_0^{s_0}∫_{∂K_z}q√(1+τ²)dH^{n−1}dz.

With q = 1 and (2.2): S−|∂K^{s_0}| = v(0)−v(s_0)+∫_0^{s_0}∫_{∂K_z}√(1+τ²). With q = ν_u and the divergence theorem for the constant field u on {x ∈ K: 0 ≤ x_u+a ≤ s_0}: 0 = −v(0)+v(s_0)−∫_0^{s_0}∫_{∂K_z}τ. Add the two equations:

(2.13) S−|∂K^{s_0}| = ∫_0^{s_0}∫_{∂K_z}(√(1+τ²)−τ)dH^{n−1}dz.

Let q_z = x⁰+(z/W)(x¹−x⁰) ∈ K_z. For x ∈ ∂K_z with the normal ν we have ⟨x¹−x,ν⟩ ≤ 0, and x¹−x = (W−z)(u+α)−(x−q_z), where x−q_z ∈ u^⊥. Divide by |ν′|: −(W−z)τ+(W−z)⟨α,ω⟩−r ≤ 0 with r := ⟨x−q_z,ω⟩ ≥ 0 (q_z ∈ K_z, and ω is an outer normal of K_z at x). So τ−⟨α,ω⟩ ≥ −r/(W−z). The derivative of τ ↦ √(1+τ²)−τ lies in (−2,0); therefore

√(1+τ²)−τ ≤ √(1+⟨α,ω⟩²)−⟨α,ω⟩+2r/(W−z) ≤ A−⟨α,ω⟩+2r/(W−z).

By the divergence theorem in H_z, ∫_{∂K_z}ω dH^{n−1} = 0 and ∫_{∂K_z}r dH^{n−1} = n·v(z). So (2.13) gives (2.12). ∎

**2.7. End of the proof.** Take s_0 = ϱ_m; by (2.10) 0 < ϱ_m < W. For z = ϱ_mx, 0 ≤ x ≤ 1, (2.10) and (2.7) give p(z) = p(T)(ϱ(z)/ϱ_m)^{n−1} ≤ p(T)ξ(x)^{n−1}, n·v(z) ≤ p(z)ϱ(z) ≤ p(T)ξ(x)^{n−1}ϱ_mξ(1), and W−z ≥ W−ϱ_m ≥ (ϑ−1)ϱ_m. So by (2.12)

S−|∂K^{ϱ_m}| ≤ p(T)·ϱ_m·(A+2ξ(1)/(ϑ−1))·∫_0^1ξ^{n−1}dx.

On the other hand, by (2.2) and the coarea formula |∂K^{ϱ_m}| ≥ ∫_{ϱ_m}^Wp(z)dz = p(T)∫_{ϱ_m}^W(ϱ(z)/ϱ_m)^{n−1}dz. By concavity ϱ(z) ≥ ϱ_mz/T for z ≤ T and ϱ(z) ≥ ϱ_m(W−z)/(W−T) for z ≥ T; and T ≥ ϑϱ_m. So the last integral is at least (T/n)(1−(ϱ_m/T)^n)+(W−T)/n ≥ (W/n)(1−ϑ^{−n}). Together

(2.14) 1−f^n = (S−|∂K^{ϱ_m}|)/S ≤ (S−|∂K^{ϱ_m}|)/|∂K^{ϱ_m}| ≤ ϱ_mY/W, Y := n(A+2ξ(1)/(ϑ−1))·∫_0^1ξ^{n−1}dx/(1−ϑ^{−n}).

For 1 ≤ i ≤ n−1, f^i ≥ f^n ≥ 1−ϱ_mY/W ≥ 1−Y/ϑ. Hence

(2.15) d·D(ϱ_m) ≥ ϱ_m[1+(n−1)(1−Y/ϑ)]−ϱ_mY = ϱ_m·[n−Y(1+(n−1)/ϑ)].

**If the bracket is larger than d/n, then D(ϱ_m) > ϱ_m/n ≥ Q by (2.8), and this contradicts (2.6).** So it remains to insert numbers.

*d = 12* (n = 11). k = (√π/2)·Γ(6)/Γ(5.5) = 2.03174…, A_d = 0.34313…, e_0 = 1.04415…, ϑ = 1.97518…, ξ(0) = 0.51392…, ξ(1) = 0.76001…, and by (2.11) A ≤ 1.9232. As ξ′ = 1/(2k), ∫_0^1ξ^{10}dx = (2k/11)(ξ(1)^{11}−ξ(0)^{11}) ≤ 0.01782. So Y ≤ 11·(1.9232+1.5588)·0.01782/(1−0.0006) ≤ 0.684, and the bracket is ≥ 11−0.684·6.0629 ≥ 6.85 > 12/11.

*d ≥ 13.* We use monotonicity in d. k = √(π/8)·E|G′| increases with n. nA_d = (d−1)(1−7.8823…/d) is a product of two positive increasing factors, so e_0 decreases, ϑ increases, and ξ(1), 1+1.7463e_0/ϑ, 2ξ(1)/(ϑ−1) decrease. For d = 13: k = 2.12609…, e_0 = 0.83429…, ϑ = 2.58361…, ξ(1) = 0.62757…, A ≤ 1.5640. For all d ≥ 13 therefore k > e_0, ϑ ≥ 2.583, ξ(1) ≤ 0.6276, A ≤ 1.564, 2ξ(1)/(ϑ−1) ≤ 0.7930 and

n∫_0^1ξ^{n−1}dx ≤ 2kξ(1)^n = (2e_0+1)ξ(1)^{n−1} ≤ 2.6686·0.6276^{11} ≤ 0.0160.

So Y ≤ (1.564+0.793)·0.0160/(1−2.583^{−12}) ≤ 0.04, and the bracket is ≥ n−0.04·n = 0.96n ≥ 11 > 13/12 ≥ d/n (because 1+(n−1)/ϑ ≤ n). **This proves the inequality of Theorem B.** ∎

*Where d ≥ 12 is used.* Only here: the bracket has to be larger than d/n. For d = 11 the numbers are ϑ = 1.084…, Y ≈ 140, and the bracket is negative; for d ≤ 10 even the condition k > e_0 fails. So the proof does not work for d ≤ 11. We do not know whether the inequality is true for 4 ≤ d ≤ 11.

**2.8. The constant of Theorem B is best possible.** Let d ≥ 3 and let K_η be the cone with the apex u, |u| = 1, over the ball of radius η < 1 with the centre 0 in u^⊥. The ball around (1−η²)u/2 with the radius (1+η²)/2 has the apex and the relative boundary of the base on its boundary, and its centre is in their convex hull; so it is the smallest ball (Lemma 1.1), and o(K_η) → u/2 for η → 0. The lateral surface has the area ω_nη^{n−1}√(1+η²), and its centroid has the height ∫_0^1s(1−s)^{n−1}ds/∫_0^1(1−s)^{n−1}ds = 1/(n+1) = 1/d; the base has the area ω_nη^n, which is smaller by a factor O(η). So c(∂K_η) → u/d. As h_{K_η} → h_{[0,u]} uniformly, w̄(K_η) → γ_d. The quotient |c(∂K_η)−o(K_η)|/w̄(K_η) tends to (½−1/d)/γ_d = (d−2)/(2dγ_d). ∎

**2.9. Remark: for d = 3 the inequality of Theorem B is false.** Here the constant is 1/3 and M = w̄. Let K be the cone over a disc of radius η with the height 2. As in 2.8, o(K) has the height (4−η²)/4 = 1+O(η²). The lateral area is πη√(4+η²), its centroid has the height 2/3, and the base has the area πη². So c(∂K) has the height (2/3)·√(4+η²)/(√(4+η²)+η) = (2/3)(1−η/2)+O(η²), and |c(∂K)−o(K)| = (1+η)/3+O(η²). With s = u_3 uniformly distributed in [−1,1], h_K(u) = max(2s, η√(1−s²)), so w̄(K) = 2∫h_K dσ = ∫_{−1}^1max(2s,η√(1−s²))ds = 1+πη/4+O(η²). As π/4 < 1, |c(∂K)−o(K)| > w̄(K)/3 for all sufficiently small η > 0. (The two centres are measured from the centre of the base.)

## 3. Theorem A: plan of the proof

From here on d = 3, M(K) = w̄(K). Let K ⊂ ℝ³ be a convex body, normalized to o(K) = 0, R(K) = 1, and write g = c(K). If g = 0, there is nothing to prove. Let g = Gv with G > 0, |v| = 1, and M = w̄(K). **We suppose that M ≤ 2G and derive a contradiction.** The steps:
- Section 4: G ≤ 3/5, hence M ≤ 6/5.
- Section 5: G > 0.56, and every contact point p satisfies ⟨p,v⟩ ≥ −t_G with an explicit number t_G ≤ 0.5543.
- Section 6: we choose three contact points and an axis e with ⟨e,v⟩ = S, C = √(1−S²) > 0; e is almost the direction of a diameter of the ball if K is close to extremal.
- Section 7: for the sections K_s orthogonal to e let φ(s) be the largest coordinate in the direction f, where v = Se+Cf. The concave function φ has to be large in the mean, because the centroid is at Gv.
- Section 8: 4M is bounded from below by the length of the graph of φ and by terms that come from the contact points.
- Section 9: the two bounds are combined by a duality for √(1+φ′²). The result is 4M−8G ≥ A+F, where A depends on three numbers only (as if K had the antipodal contact points ±e), and F contains the ends of the axis.
- Section 10: A > 0.0201 and F−(a cost that compensates an adjustment of G) > −0.02, by two programs. So 4M > 8G, a contradiction.

A family of bodies with M/(2G) → 1 exists (Section 11). For them S → 1; so the inequality is tight only near S = 1, G = ½. This corner is excluded in Section 5 by the bound G > 0.56, which gives S ≤ 0.72.

## 4. An upper bound for the centroid: |c(K)−o(K)| ≤ (3/5)R(K) for d = 3

**Proposition 4.1.** *For every convex body K ⊂ ℝ³: |c(K)−o(K)| ≤ (3/5)·R(K).*

The letters of this section are used only here. Let o(K) = 0, R(K) = 1, let v be a unit vector, x_v = ⟨x,v⟩, x′ = x−x_vv. We show

Ψ(K) := ∫_K(x_v−3/5)dx ≤ 0.

This means ⟨c(K),v⟩ ≤ 3/5; with v in the direction of c(K) we get the proposition. If K contains a point y with y_v ≤ −3/5, then by Lemma 1.2 (m = 3) ⟨c(K),v⟩ ≤ ¾·max_Kx_v+¼·y_v ≤ ¾−3/20 = 3/5, and we are done. **From now on let y_v > −3/5 for all y ∈ K.** Let P ⊂ K be a finite set of unit vectors with 0 ∈ conv P (Lemma 1.1).

**4.1. A decomposition of the body.** Consider the symmetric bilinear form

𝓑(x,y) = ⟨x′,y′⟩−x_vy_v = ⟨x,y⟩−2x_vy_v

and the open convex cone 𝒦 = {y: |y′| < −y_v}, with the closure 𝒦̄ = {y: |y′| ≤ −y_v}. 𝓑 is nondegenerate. We use three facts.
 (a) If z ∈ 𝒦̄ and x ∈ −𝒦̄, then 𝓑(z,x) = ⟨z′,x′⟩+|z_v||x_v| ≥ 0 (Cauchy–Schwarz inequality).
 (b) If |x| = 1 and x_v ≥ 4/5, then |x′| ≤ 3/5 < x_v, so x ∈ −𝒦.
 (c) Let w ∈ 𝒦̄∖{0} and L = {y: 𝓑(w,y) = 0}. For y ∈ L, |w_v||y_v| = |⟨w′,y′⟩| ≤ |w′||y′| ≤ |w_v||y′|, so |y_v| ≤ |y′| and 𝓑(y,y) ≥ 0. If 𝓑(w,w) < 0, that is |w′| < |w_v|, then 𝓑(y,y) > 0 for y ∈ L∖{0} (if y′ ≠ 0, the last inequality is strict; if y′ = 0, then w_vy_v = 0 and y = 0). If 𝓑(w,w) = 0, then 𝓑(y,y) = 0 holds for y ∈ L only if |⟨w′,y′⟩| = |w′||y′|, so y′ = rw′ with r ∈ ℝ, w_vy_v = r|w′|² = rw_v², y = rw.

**Lemma 4.2.** *There are distinct points p_1, …, p_m ∈ P and closed convex cones C_1, …, C_m with apex 0 and ∪C_j = ℝ³ such that C_i∩C_j is a null set for i ≠ j and*
 (i) *p_j ∈ C_j;*
 (ii) *if x ∈ C_j, |x| = 1 and x_v ≥ 4/5, then 𝓑(p_j,x) ≥ 0.*

*Proof.* If some p ∈ P is in 𝒦̄, take m = 1, p_1 = p, C_1 = ℝ³; (ii) follows from (a), (b). So let P∩𝒦̄ = ∅.

*A construction.* Suppose that we have distinct p_1, …, p_m ∈ P, m ≥ 2, weights λ_j > 0 with Σλ_j = 1, the point z = Σλ_jp_j ∈ 𝒦̄, and a linear subspace L such that 𝓑(z,·) = 0 on L, 𝓑(y,y) ≥ 0 for y ∈ L, a_j := p_j−z ∈ L and 𝓑(a_j,a_j) > 0. Put n_j = a_j/𝓑(a_j,a_j)^{1/2} and C_j = {x: 𝓑(n_j,x) ≥ 𝓑(n_i,x) for all i}. These closed convex cones cover ℝ³. As m ≥ 2, |z| < 1, and a ray from z meets the sphere only once; so the n_j are distinct, and C_i∩C_j lies in the plane 𝓑(n_i−n_j,·) = 0.
 (i): 𝓑(n_i,p_j) = 𝓑(n_i,a_j) ≤ 𝓑(a_j,a_j)^{1/2} = 𝓑(n_j,p_j), because n_i ∈ L, 𝓑(n_i,z) = 0, and the Cauchy–Schwarz inequality holds for 𝓑 on L.
 (ii): Σ_iλ_i𝓑(a_i,a_i)^{1/2}𝓑(n_i,x) = 𝓑(Σλ_ia_i,x) = 0, so max_i𝓑(n_i,x) ≥ 0. For x ∈ C_j the maximum is 𝓑(n_j,x), so 𝓑(a_j,x) ≥ 0. By (a), (b) also 𝓑(z,x) ≥ 0. The sum is 𝓑(p_j,x) ≥ 0.

*Case A: conv P∩𝒦 ≠ ∅.* Let z be a point of the compact set conv P∩𝒦̄ at which −𝓑(z,z) = z_v²−|z′|² is largest. This number is > 0, so z ∈ 𝒦. For y ∈ conv P and small t > 0 the point z+t(y−z) is in conv P∩𝒦; comparing the values for t → 0 we get 𝓑(z,y−z) ≥ 0. Write z = Σλ_jp_j with distinct p_j ∈ P, λ_j > 0, Σλ_j = 1. Then Σλ_j𝓑(z,p_j−z) = 0 with nonnegative terms, so 𝓑(z,a_j) = 0 for all j. As z ∉ P, m ≥ 2 and a_j ≠ 0. By (c) the construction applies with L = {y: 𝓑(z,y) = 0}.

*Case B: conv P∩𝒦 = ∅.* These two convex sets can be separated by a linear function; the separating constant is 0, because 0 is in conv P and in 𝒦̄. So there is w ≠ 0 with 𝓑(w,·) ≤ 0 on 𝒦 and 𝓑(w,·) ≥ 0 on conv P. The points −v+te, e ⊥ v, |e| = 1, 0 ≤ t < 1, are in 𝒦, and 𝓑(w,−v+te) = w_v+t⟨w′,e⟩. So |w′| ≤ −w_v, that is w ∈ 𝒦̄∖{0}. Write 0 = Σλ_jp_j with distinct p_j ∈ P, λ_j > 0, Σλ_j = 1. Then Σλ_j𝓑(w,p_j) = 0 with nonnegative terms, so all p_j are in L := {y: 𝓑(w,y) = 0}. If 𝓑(w,w) < 0, the construction applies with z = 0, by (c) (m ≥ 2 since p_1 ≠ 0). Let 𝓑(w,w) = 0; then w ∈ L. No p_j is a positive multiple of w, because P∩𝒦̄ = ∅. If no p_j is in ℝw, take z = 0; by (c) 𝓑(p_j,p_j) > 0. Otherwise one of them, say p_1, is −w/|w|. Omit it and take p_2, …, p_m with the weights λ_j/(1−λ_1). Now z = −λ_1p_1/(1−λ_1) is a positive multiple of w, so z ∈ 𝒦̄, 𝓑(z,·) = 0 on L, a_j = p_j−z ∈ L, and 𝓑(a_j,a_j) = 𝓑(p_j,p_j) > 0 by (c), since p_j ∉ ℝw for j ≥ 2. At least two points remain, because m = 2 would give p_2 = z ∈ 𝒦̄. ∎

The sets K_j = K∩C_j are convex and compact and contain 0 and p_j, and Ψ(K) = Σ_jΨ(K_j). So it is enough to show Ψ(K_j) ≤ 0 for each j.

**4.2. One piece.** Fix j and write p = p_j, s = p_v. Then s > −3/5. If s ≥ 4/5, then (i) and (ii) with x = p would give 0 ≤ 𝓑(p,p) = 1−2s² < 0. So −3/5 < s < 4/5. Write x = ξp+yθ with y ≥ 0, θ ⊥ p, |θ| = 1; then dx = y dξ dy dθ. Put τ = ⟨θ,v⟩, τ_1 = √(1−s²), so |τ| ≤ τ_1, and x_v = ℓ(ξ,y) := sξ+τy. For fixed θ let N be the set of all (ξ,y), y ≥ 0, with ξp+yθ ∈ K_j. It is a compact convex subset of D_+ = {ξ²+y² ≤ 1, y ≥ 0} and contains [0,1]×{0}. Ψ(K_j) is the integral over θ of

Ψ(N) = ∫_N(ℓ−3/5)y dξ dy. **We show Ψ(N) ≤ 0 for every θ.**

As 𝓑(p,x) = ξ−2sx_v, (ii) (applied to x/|x|) says: for z = (ξ,y) ∈ N

(4.1) ℓ(z) ≥ (4/5)|z| > 0 ⟹ ξ ≥ 2sℓ(z).

Use polar coordinates (ξ,y) = r(cos φ, sin φ), 0 ≤ φ ≤ π, ℓ(φ) := s cos φ+τ sin φ, and let r(φ) ≤ 1 be the radial function of N. Integration over r gives

(4.2) Ψ(N) = ¼∫_0^π sin φ·r(φ)³·(r(φ)ℓ(φ)−4/5)dφ.

*Step 1: a cut.* Let Φ be the set of the directions φ ∈ (0,π) of points of N. It is empty or an interval with the lower end 0. If ℓ ≤ 4/5 on Φ, then Ψ(N) ≤ 0 by (4.2). So let ℓ(φ) > 4/5 for some φ ∈ Φ. As |s| < 4/5, this implies τ > 0; and since ℓ(0), ℓ(π) = ±s < 4/5, the set {φ ∈ [0,π]: ℓ(φ) ≥ 4/5} is an interval [φ_−,φ_+] ⊂ (0,π). Let β_1 = min(sup Φ,φ_+) and let N_1 be the set of the points of N with a direction in [0,β_1], together with 0. N_1 is convex, and Ψ(N) ≤ Ψ(N_1), because only directions with ℓ < 4/5 were removed. For φ ∈ Φ∩[φ_−,φ_+], (4.1) gives cos φ ≥ 2sℓ(φ), that is (1−2s²)cos φ ≥ 2sτ sin φ; by continuity this holds for φ = β_1. Moreover 1−2s² > 0: for s ≤ 0 because s² < 9/25; for s > 0 because cos β_1 ≥ 2sℓ(β_1) > 0 and (1−2s²)cos β_1 ≥ 2sτ sin β_1 > 0. So with k_s = 2s/(1−2s²) the rays φ = β_1 and φ = 0 lie in the half-plane {ξ ≥ k_sτy}. Hence N_1 ⊂ {ξ ≥ k_sτy}.

*Step 2: it suffices to treat τ = τ_1.* Let N_2 be the image of N_1 under (ξ,y) ↦ (ξ,(τ/τ_1)y). It is a convex subset of D_+, contains [0,1]×{0} and lies in {ξ ≥ k_sτ_1y}. With ℓ_1(ξ,y) = sξ+τ_1y and Ψ_1(·) = ∫(ℓ_1−3/5)y dξ dy we have Ψ_1(N_2) = (τ/τ_1)²Ψ(N_1). So we have to show Ψ_1(N_2) ≤ 0. Put

δ = arcsin s, φ_0 = arccos s = π/2−δ, a_0 = arccos(4/5) = arcsin(3/5), β_max = π/2−2δ = φ_0−δ.

Then ℓ_1(φ) = cos(φ−φ_0) in polar coordinates, and k_sτ_1 = 2 sin δ cos δ/(1−2 sin²δ) = tan 2δ = cot β_max with |2δ| < π/2 (as 1−2s² > 0). So all points of N_2 have directions ≤ β_max ∈ (0,π).

*We have s < 3/5.* Take φ ∈ Φ with φ ≤ β_1 and ℓ(φ) > 4/5 (the φ from Step 1 is one). The point (cos φ,(τ/τ_1)sin φ) has a modulus ≤ 1, lies in {ξ ≥ k_sτ_1y}, and ℓ_1 = ℓ(φ) > 4/5 there. So its direction φ′ satisfies φ′ ≤ β_max and cos(φ′−φ_0) > 4/5. Hence φ_0−a_0 < φ_0−δ, δ < a_0, s < 3/5. Together with s > −3/5: **|s| < 3/5, |δ| < a_0.**

*Step 3: comparison.* Let N_+ = N_2∩{ℓ_1 ≥ 3/5}. If N_+ has no interior points, then Ψ_1(N_2) ≤ 0. So let N_+ have interior points, and let e = (1,0). As ℓ_1(0) = 0 < 3/5 and ℓ_1(e) = s < 3/5, N_+ does not meet N_2∩{y = 0} = [0,1]×{0}. Let β be the largest direction of a point of N_+, attained at z_1, and let ψ be the largest angle at e between the vectors −e and z−e, z ∈ N_+, attained at z_2. Then 0 < β ≤ β_max and 0 < ψ < π/2 (a point of D_+ with y > 0 has ξ < 1). Let T be the closed convex set of all points with y ≥ 0, direction ≤ β and angle at e at most ψ (0 and e included), and N_3 = T∩D_+. So N_+ ⊂ N_3. ℓ_1 is linear; on the ray from 0 through z_1 it increases from 0 and reaches 3/5 at a point z_1′ ∈ [0,z_1]; on the ray from e through z_2 it increases from s and reaches 3/5 at a point z_2′ ∈ [e,z_2]. *Claim:*

T∩{ℓ_1 ≤ 3/5} = conv{0,e,z_2′,z_1′} ⊂ N_2.

*Proof of the claim.* T is bounded by [0,e] and the two rays (from 0 through z_1, from e through z_2). If the rays meet in a point A, then T is the triangle 0, e, A; z_1 ∈ [0,A], so ℓ_1(A) ≥ ℓ_1(z_1) ≥ 3/5. If they do not meet, 0 and e are the only extreme points of T, and the directions in which T is unbounded are nonnegative combinations of the directions of the two rays, along which ℓ_1 increases. In both cases T∩{ℓ_1 ≤ 3/5} is compact, and each of its extreme points is an extreme point of T with ℓ_1 ≤ 3/5 or a point of ∂T with ℓ_1 = 3/5. On [0,e] we have ℓ_1 < 3/5, and on each ray ℓ_1 = 3/5 at one point only. So all extreme points are among 0, e, z_1′, z_2′. These four points are in N_2, since 0, e, z_1, z_2 ∈ N_2. ∎

So ℓ_1 > 3/5 on N_3∖N_2, and ℓ_1 < 3/5 on N_2∖N_3 (because N_+ ⊂ N_3). Therefore

(4.3) Ψ_1(N_2) ≤ Ψ_1(N_3).

*Step 4: the value of N_3.* For a triangle Δ with the vertices 0, e, A, where A has the height A_y > 0,

(4.4) 24·Ψ_1(Δ) = A_y²·[2ℓ_1(A)+s−12/5].

(At the height λA_y the section of Δ has the length 1−λ, and the mean of ℓ_1 over it is λℓ_1(A)+½(1−λ)s. Integrate A_y²·λ(1−λ)·(this mean−3/5) over λ ∈ [0,1].) The ray from e that belongs to the angle ψ meets the unit circle in the direction χ := π−2ψ ∈ (0,π), because (1−cos χ, sin χ) has the direction π/2−χ/2. If χ < β, then N_3 is the union of the triangle with the vertices 0, e, (cos χ, sin χ) and of the sector χ ≤ φ ≤ β of the unit disc. So by (4.4) and (4.2) 24·Ψ_1(N_3) = W(β,χ), where for 0 < χ ≤ β

(4.5) W(β,χ) = 6∫_χ^β sin φ(ℓ_1(φ)−4/5)dφ+sin²χ·[2ℓ_1(χ)+s−12/5].

If χ ≥ β, then N_3 is a triangle with a third vertex A = r(cos β, sin β), 0 < r ≤ 1. In this case Ψ_1(N_3) ≤ 0 if W(β,β) ≤ 0: the bracket in (4.4) is 2rℓ_1(β)+s−12/5; it is negative if ℓ_1(β) ≤ 0, and for ℓ_1(β) > 0 it is largest for r = 1. So it remains to show **W(β,χ) ≤ 0 for 0 < χ ≤ β ≤ β_max.** Let a_s ∈ (0,π/2) be defined by cos a_s = 4/5−s/3; this number is in (3/5,1).

(1) *W(β_max,χ) ≤ 0 for 0 < χ ≤ β_max.* Let G(χ) = W(β_max,χ). From ℓ_1(χ) = s cos χ+τ_1 sin χ we get sin χ·ℓ_1′(χ) = cos χ·ℓ_1(χ)−s, and with this

G′(χ) = 6 sin χ(1−cos χ)[4/5−s/3−ℓ_1(χ)] = 6 sin χ(1−cos χ)[cos a_s−cos(χ−φ_0)].

As s < 3/5, cos φ_0 = s < 4/5−s/3 = cos a_s, so χ_* := φ_0−a_s > 0. So G increases on (0,χ_*], decreases on [χ_*,φ_0+a_s] and increases afterwards (as long as χ ≤ π).
Moreover δ < a_s, that is χ_* < β_max: for s > 0 we have cos a_s < 4/5 and so a_s > a_0 > δ, for s ≤ 0 we have δ ≤ 0 < a_s. So G ≤ max(G(χ_*),G(β_max)) on (0,β_max], and G(β_max) matters only if β_max > φ_0+a_s. In this case a_s < −δ < a_0, so cos a_s > 4/5, s < 0, and the bracket in G(β_max) is ≤ 2+s−12/5 < 0. Finally 2ℓ_1(χ_*)+s−12/5 = 2cos a_s+s−12/5 = −cos a_s, and the substitution φ = φ_0−ω, sin φ = cos(ω+δ), φ_0−β_max = δ, gives G(χ_*) = 𝓔(s),

(4.6) 𝓔(s) := 6∫_δ^{a_s}cos(ω+δ)(cos ω−4/5)dω−cos²(a_s+δ)cos a_s.

With cos(ω+δ)cos ω = ½[cos(2ω+δ)+cos δ] this is an elementary function, and

(4.7) 𝓔(s) = 3(a_s−δ)cos δ+(3/2)[sin(2a_s+δ)−sin 3δ]−(24/5)[sin(a_s+δ)−sin 2δ]−cos²(a_s+δ)cos a_s < 0 for −3/5 ≤ s ≤ 3/5.

> **Use of Program 1** (`code/partA_radius.py`): statement (4.7), δ = arcsin s, cos a_s = 4/5−s/3. (Proved: 𝓔(s) < −0.012. Values: 𝓔(−3/5) = −0.3196, 𝓔(0) = −0.0215, 𝓔(3/5) = −0.0149.)

(2) *W(β,β) ≤ 0 for 0 < β ≤ β_max.* If ℓ_1(β) ≤ 4/5, the bracket is ≤ s−4/5 < 0. If ℓ_1(β) > 4/5, then β > φ_0−a_0, and β_max = φ_0−δ < φ_0+a_0; so ℓ_1 ≥ 4/5 on [β,β_max], and W(β,β) ≤ W(β_max,β) ≤ 0 by (1).

(3) *W(β,χ) ≤ 0 for 0 < χ ≤ β ≤ β_max.* As a function of β ∈ [χ,β_max], W decreases for β < φ_0−a_0 and increases for β > φ_0−a_0, since β_max < φ_0+a_0. So W(β,χ) ≤ max(W(χ,χ),W(β_max,χ)) ≤ 0 by (2) and (1).

By (2), (3) Ψ_1(N_3) ≤ 0. With (4.3) and Steps 1, 2 we get Ψ(N) ≤ 0. This proves Proposition 4.1. ∎

## 5. Small values of G, and the heights of the contact points

Let ρ = 2G; so M ≤ ρ by our assumption. By Lemma 1.6 M > 1, hence **ρ > 1**. Fix p_j, λ_j as in Lemma 1.1 and put

τ_j = ⟨p_j,v⟩, t_K = −min_jτ_j.

As Σλ_jτ_j = 0, we have 0 ≤ t_K ≤ 1.

(The numbers (5.7)–(5.12) are those of the comments in Program 2. In the text they appear in the order (5.8), (5.7), (5.10), (5.9), (5.12), (5.11).)

**5.1. An inequality between G and t_K.**

**Lemma 5.1.** *16G²+2(1+3t_K)G ≤ 8.* (This does not use the assumption M ≤ 2G.)

*Proof.* Let x be uniformly distributed in K and p ∈ K. By Lemma 1.2 x−p = s(y−p), where s and y ∈ ∂K are independent, E s² = ∫_0^1s²·3s²ds = 3/5 and E(y−p) = (4/3)(g−p). So for every vector w

E⟨x−p,w⟩² = (3/5)E⟨y−p,w⟩² ≥ (3/5)⟨E(y−p),w⟩² = (16/15)⟨g−p,w⟩².

As E⟨x−p,w⟩² = E⟨x−g,w⟩²+⟨g−p,w⟩², this gives

(5.1) 15·E⟨x−g,w⟩² ≥ ⟨g−p,w⟩² for all p ∈ K, w ∈ ℝ³.

Now let p = p_j with τ_j = −t_K. As |y| ≤ 1 = |p|, E|y−p|² ≤ 2−2⟨Ey,p⟩ = −2⟨E(y−p),p⟩ = (8/3)(1−⟨g,p⟩) = (8/3)(1+Gt_K). So E|x−g|² = (3/5)E|y−p|²−|g−p|² ≤ (8/5)(1+Gt_K)−(1+G²+2Gt_K), that is

(5.2) 15·E|x−g|² ≤ 9−15G²−6Gt_K.

For p_j ≠ v let w_j = (p_j−v)/√(1−τ_j); for p_j = v let w_j = 0. Write p_j = τ_jv+r_j with r_j ⊥ v, |r_j|² = 1−τ_j². Since Σλ_jτ_j = 0 and Σλ_jr_j = 0,

Σ_jλ_jw_j⊗w_j = v⊗v+Σ_{p_j≠v}(λ_j/(1−τ_j))r_j⊗r_j ≤ I (as quadratic forms);

in fact the last sum acts on v^⊥, is positive semidefinite and has the trace Σ_{p_j≠v}λ_j(1+τ_j) ≤ 1. Moreover ⟨g−p_j,p_j−v⟩ = −(1+G)(1−τ_j), so ⟨g−p_j,w_j⟩² = (1+G)²(1−τ_j) for all j. By (5.1) with p = p_j, w = w_j

15·E|x−g|² ≥ Σ_jλ_j·15·E⟨x−g,w_j⟩² ≥ Σ_jλ_j⟨g−p_j,w_j⟩² = (1+G)²Σλ_j(1−τ_j) = (1+G)².

Together with (5.2) this gives 1+2G+G² ≤ 9−15G²−6Gt_K, that is

(5.3) 16G²+2(1+3t_K)G ≤ 8. ∎

*Reformulations.* In terms of ρ the lemma says ρ²+yρ ≤ 2 with y = ¼(1+3t_K) = 1−¾(1−t_K), that is

(5.4) ρ ≤ f(1−t_K), f(ε) := ½(√(8+y²)−y), y = 1−¾ε, 0 ≤ ε ≤ 1.

As a function of y, ½(√(8+y²)−y) is decreasing and convex, so f is increasing and convex in ε; f(0) = 1. The inverse function is ε_3(ρ) = (4/3)(1−2/ρ+ρ), and it increases, too. So

τ_j ≥ −t_K ≥ −1+ε_3(ρ) for all j.

Solved for t_K, respectively for G, the lemma says

(5.5) t_K ≤ t_G := ⅓·[(8−16G²)/(2G)−1],

(5.6) G ≤ G_*(t_K), G_*(t) := (√((1+3t)²+128)−1−3t)/16.

t_G decreases in G, G_* decreases in t, t_G is the inverse function of G_*, and |G_*′(t)| = (3/16)(1−(1+3t)/√((1+3t)²+128)) ≤ (3/16)(1−1/√129) < 0.1711 for t ≥ 0.

**5.2. A lower bound for the mean width.** Put b = 4G/3 = 2ρ/3 and, for α, β ≥ 0, W(α,β) = max(α,b+β/3)+β.

**Lemma 5.2.** *Let ϕ: ℝ → ℝ be continuous, |ϕ(m)| ≤ const·(1+m²)^{3/4}, ϕ(0) ≤ b, and*

(Φ) βϕ(α)+αϕ(−β) ≤ (α+β)W(α,β) for all α, β > 0.

*Then M ≥ Σ_jλ_jJ_ϕ(τ_j), where J_ϕ(τ) = ¼∫_{−π/2}^{π/2}ϕ(τ+√(1−τ²)tan θ)cos θ dθ for |τ| ≤ 1. For |τ| < 1*

J_ϕ(τ) = 1+¼(1−τ²)∫_ℝ(ϕ(m)−2|m|)(1−2mτ+m²)^{−3/2}dm.

*Proof.* The growth condition makes the integrand O(|cos θ|^{−1/2}), so the integrals converge. By Lemma 1.2 the points q_j = (4g−p_j)/3 = bv−p_j/3 are in K. Let u be a unit vector with ⟨v,u⟩ > 0, and let m_j = ⟨p_j,u⟩/⟨v,u⟩, α = max_jm_j, β = −min_jm_j. As Σλ_jm_j = 0, α, β ≥ 0. The points p_j and the point q_j with m_j = −β show h_K(u) ≥ ⟨v,u⟩max(α,b+β/3), and the point p_j with m_j = −β shows h_K(−u) ≥ ⟨v,u⟩β. So h_K(u)+h_K(−u) ≥ ⟨v,u⟩W(α,β). *Claim: W(α,β) ≥ Σλ_jϕ(m_j).* Let Λ = Σ_{m_j>0}λ_jm_j = Σ_{m_j<0}λ_j|m_j|. If Λ = 0, then all m_j = 0, and the claim is b ≥ ϕ(0). If Λ > 0, then

Σ_jλ_jϕ(m_j) = Σ_{m_i>0>m_j}(λ_iλ_j/Λ)(|m_j|ϕ(m_i)+m_iϕ(m_j))+Σ_{m_k=0}λ_kϕ(0).

W is nondecreasing in α and in β, and W ≥ b ≥ ϕ(0). So by (Φ) the right side is at most W(α,β)·[Σ_{m_i>0>m_j}(λ_iλ_j/Λ)(m_i+|m_j|)+Σ_{m_k=0}λ_k] = W(α,β). This proves the claim. Integrate over the half-sphere:

M = 2∫h_Kdσ = 2∫_{⟨v,u⟩>0}(h_K(u)+h_K(−u))dσ(u) ≥ 2Σ_jλ_j∫_{⟨v,u⟩>0}⟨v,u⟩ϕ(⟨p_j,u⟩/⟨v,u⟩)dσ(u).

If p_j ≠ ±v, choose coordinates in the plane of v and p_j with v = (1,0), p_j = (τ_j,√(1−τ_j²)). As in the proof of Lemma 1.4 the mean of a function F of the projection of u to this plane that is homogeneous of degree 1 is (πγ_3/2)(1/2π)∫_0^{2π}F(cos θ,sin θ)dθ = ⅛∫_0^{2π}F(cos θ,sin θ)dθ. So the last integral is ⅛∫_{−π/2}^{π/2}cos θ·ϕ(τ_j+√(1−τ_j²)tan θ)dθ = ½J_ϕ(τ_j). If p_j = ±v, it is ϕ(±1)·∫⟨v,u⟩⁺dσ = ¼ϕ(±1) = ½J_ϕ(±1). This proves the first statement. For the second one substitute m = τ+√(1−τ²)tan θ: 1−2mτ+m² = (1−τ²)/cos²θ and cos θ dθ = (1−τ²)(1−2mτ+m²)^{−3/2}dm; and for ϕ(m) = 2|m| the first formula gives ½∫_{−π/2}^{π/2}|τcos θ+√(1−τ²)sin θ|dθ = 1. ∎

As Σλ_jτ_j = 0, Lemma 5.2 gives M > ρ, a contradiction, as soon as there are a function ϕ as in the lemma and a number c_0 with J_ϕ(τ_j) ≥ ρ+c_0τ_j for all j and strict inequality for one j.

**5.3. The range 1 < ρ ≤ f(1/100) = 1.0025….** For α, β ≥ 0 let κ_β = b+β/3 and

ϕ_1(α) = 2α+(b−α)⁺, ϕ_1(−β) = 2β+(κ_β−β)²/κ_β if β ≤ ρ, ϕ_1(−β) = 2β if β ≥ ρ.

Note that κ_β−β = (2/3)(ρ−β). So ϕ_1 is continuous, and ϕ_1(0) = b.

*ϕ_1 satisfies (Φ).* Put ψ(m) = ϕ_1(m)−2|m| and κ = κ_β. As W(α,β) = α+β+(κ−α)⁺, (Φ) is equivalent to βψ(α)+αψ(−β) ≤ (α−β)²+(α+β)(κ−α)⁺. *Let β ≤ ρ;* then κ ≥ β. If α ≥ κ, then α ≥ b and ψ(α) = 0, and α(κ−β)²/κ ≤ (α−β)², because (x−β)²/x increases for x ≥ β. If α < κ, then

(α−β)²+(α+β)(κ−α)−α(κ−β)²/κ = β(κ−α)(1+β/κ) ≥ β(κ−α) ≥ β(b−α)⁺ = βψ(α).

*Let β > ρ.* Then ψ(−β) = 0, and (α+β)(κ−α)⁺ ≥ β(b−α)⁺ = βψ(α).

*The criterion.* By Lemma 5.2, for |τ| < 1, J_{ϕ_1}(τ) = 1+(1−τ²)A(τ;ρ) with

A(τ;ρ) = ¼∫_0^b(b−m)(1−2mτ+m²)^{−3/2}dm+¼∫_0^ρ[4(ρ−β)²/(3(2ρ+β))]·(1+2βτ+β²)^{−3/2}dβ,

since (κ_β−β)²/κ_β = (4/9)(ρ−β)²/((2ρ+β)/3). A increases with ρ (b = 2ρ/3 increases, and (x−β)²/x increases in x = κ_β ≥ β), and A is convex in τ, because x^{−3/2} is convex and 1−2mτ+m² is affine in τ. Let A_1(τ) = A(τ;1); so A(τ;ρ) ≥ A_1(τ). Moreover J_{ϕ_1}(1) = ½ϕ_1(1) ≥ 1. If τ_j = −1 for some j, then t_K = 1 and (5.4) gives ρ ≤ f(0) = 1, which is excluded; so τ_j > −1 for all j. *Suppose that (1+τ_j)A_1(τ_j) > ρ−1 for all j with τ_j < 1.* Then J_{ϕ_1}(τ_j) > 1+(1−τ_j)(ρ−1) = ρ+(1−ρ)τ_j if τ_j < 1, and J_{ϕ_1}(τ_j) ≥ 1 = ρ+(1−ρ)τ_j if τ_j = 1; and not all τ_j are 1. So M > ρ, a contradiction.

Let ρ ≤ f(1/100). By (5.4) also ρ ≤ f(1−t_K), and 1−t_K ≤ 1+τ_j; so ρ ≤ f(min(1+τ_j,1/100)) for all j. Hence it is enough to know

(5.8) (1+τ)A_1(τ) > f(min(1+τ,1/100))−1 for −1 < τ < 1.

Let R_0 = f(1/100)−1 (= 0.002504…). (5.8) follows from six numbers in four ranges; we use that A_1 is convex.
 – −1 < τ ≤ −.99: if A_1′(−.99) < 0, then A_1(τ) ≥ A_1(−.99); and f(1+τ)−1 ≤ 100(1+τ)R_0, because f is convex and f(0) = 1. So A_1(−.99) > 100R_0 is enough.
 – −.99 ≤ τ ≤ −.98: replace A_1 by its tangent at −.99. As A_1′(−.99) < 0, (1+τ)·(tangent) is a concave function of τ, so it is enough to compare at the two ends: .01·A_1(−.99) > R_0 and .02·(A_1(−.99)+.01·A_1′(−.99)) > R_0.
 – −.98 ≤ τ ≤ −.9: if A_1′(−.9) < 0, then A_1(τ) ≥ A_1(−.9), and .02·A_1(−.9) > R_0 is enough.
 – −.9 ≤ τ < 1: by the tangent at −.1, A_1(τ) ≥ A_1(−.1)−1.1·|A_1′(−.1)|, and .1·(A_1(−.1)−1.1·|A_1′(−.1)|) > R_0 is enough.

> **Use of Program 2, Part 1** (`code/partA_small.py`): the inequalities in these four lines. (Values: A_1(−.99) = 0.268, A_1′(−.99) = −5.2, 100R_0 = 0.2504, A_1(−.9) = 0.158, A_1′(−.9) = −0.42, A_1(−.1) = 0.0951, A_1′(−.1) = −0.0037.)

So ρ > f(1/100).

**5.4. The range f(1/100) ≤ ρ ≤ 1.1205.** Let σ_− = 9/10, σ_+ = 5/4, s_0 = 19/20, k = 4/3, α_2 = b/(1−σ_+/3) = 12b/7. As ρ > 1, b > 2/3, and therefore

(5.7) s_0 < b/(1−σ_−/3) = b/0.7 and s_0 < α_2.

(*The first inequality is only just true: b/0.7 > 0.9523… > 0.95 = s_0. Program 2 tests it on every interval.*) Put

w_1(α,β) = (1/α+1/β)(b+kβ), w_2(α,β) = (1/α+1/β)(α+β) = 2+α/β+β/α, w = max(w_1,w_2).

Since W(α,β) = max(α+β,b+kβ), (Φ) divided by αβ says ϕ(α)/α+ϕ(−β)/β ≤ w(α,β). We have w = w_1 in the *first region* α ≤ b+β/3 and w = w_2 in the *second region* α ≥ b+β/3. Define ϕ_2(0) = b, ϕ_2(α) = αg_+(α), ϕ_2(−β) = βg_−(β) for α, β > 0, where g_+, g_− are the continuous functions with g_+(s_0) = 2, g_−(β) = w_1(s_0,β)−2 for σ_−s_0 ≤ β ≤ σ_+s_0, and

g_+′(α) = −b/α²−kσ_−/α (α < s_0), −b/α²−kσ_+/α (s_0 < α < α_2), −(σ_+−1/σ_+)/α (α > α_2);
g_−′(β) = −b/β²+kσ_−/β (β < σ_−s_0), −b/β²+kσ_+/β (σ_+s_0 < β < σ_+α_2), (σ_+−1/σ_+)/β (β > σ_+α_2).

ϕ_2 is continuous at 0, because αg_+(α) → b and βg_−(β) → b, and it satisfies the growth condition of Lemma 5.2.

**Lemma 5.3.** *ϕ_2 satisfies (Φ).*

*Proof.* We have to show g_+(α)+g_−(β) ≤ w(α,β) for α, β > 0. Let B(α) = σ_−α for α < s_0 and B(α) = σ_+α for α > s_0. By (5.7) the points (α,B(α)) are in the first region for α < α_2 (for α < s_0 this means α(1−σ_−/3) ≤ b, for α > s_0 it means α(1−σ_+/3) ≤ b) and in the second one for α > α_2. We compute

∂_αw_1 = −(b+kβ)/α², ∂_αw_2 = 1/β−β/α², ∂_βw_1 = k/α−b/β², ∂_βw_2 = 1/α−α/β².

So g_+′(α) = ∂_αw_i(α,B(α)) with i = 1 for α < α_2 and i = 2 for α > α_2. *For every β > 0 there is a number α_β with g_+(α_β)+g_−(β) = w(α_β,β):* if σ_−s_0 ≤ β ≤ σ_+s_0, take α_β = s_0; then (s_0,β) is in the first region by (5.7), and g_+(s_0)+g_−(β) = w_1(s_0,β). For the other β let α_β be the solution of B(α_β) = β, that is β/σ_− or β/σ_+. For β = σ_±s_0 the equation holds, and for the other β (outside of the point σ_+α_2) the derivative of w(α_β,β)−g_+(α_β) is ∂_βw_i(α_β,β) = g_−′(β); so it holds for all β.

It remains to show g_+(α)−g_+(α_β) ≤ w(α,β)−w(α_β,β). Note that ∂_αw_1 and ∂_αw_2 decrease in β.
 *Let α > α_β and α_β < x < α.* Then B(x) ≥ β. If (x,β) is in the first region, so is (x,B(x)), and g_+′(x) = ∂_αw_1(x,B(x)) ≤ ∂_αw_1(x,β). If (x,β) is in the interior of the second region, then either g_+′(x) = ∂_αw_2(x,B(x)) ≤ ∂_αw_2(x,β), or g_+′(x) = −(b+kB(x))/x² ≤ −β/x² < ∂_αw_2(x,β). So g_+′(x) ≤ ∂_αw(x,β) for almost all x; integrate from α_β to α.
 *Let α < α_β and α < x < α_β.* Then B(x) ≤ β. If (x,B(x)) is in the first region, so is (x,β), and g_+′(x) ≥ ∂_αw_1(x,β). If (x,B(x)) is in the second region, then g_+′(x) = 1/B(x)−B(x)/x² is ≥ ∂_αw_2(x,β) and > −β/x² ≥ ∂_αw_1(x,β). So g_+′(x) ≥ ∂_αw(x,β) for almost all x; integrate from α to α_β. ∎

By Lemma 5.2, the bound τ_j ≥ −1+ε_3(ρ) and Σλ_jτ_j = 0 it is enough to find for every ρ of this range a number c_0 = c_0(ρ) with

(5.10) J_{ϕ_2}(τ) > ρ+c_0τ for −1+ε_3(ρ) ≤ τ ≤ 1.

*Formulas for the program.* Integration of g_±′ shows that ϕ_2(m) = a_0+a_1m+a_2m log|m|+a_3m² on seven intervals. With b_1 = σ_−s_0, b_2 = σ_+s_0, b_3 = σ_+α_2, Λ_0 = σ_+−1/σ_+ = 9/20, G_3 := g_−(b_3) = w_1(s_0,b_2)−2+b(1/b_3−1/b_2)+kσ_+log(b_3/b_2) and G_2 := g_+(α_2) = 2−b(1/s_0−1/α_2)−kσ_+log(α_2/s_0) the coefficients are

(5.9)

| m in | a_0 | a_1 | a_2 | a_3 |
|---|---|---|---|---|
| (−∞,−b_3] | 0 | −(G_3−Λ_0log b_3) | −Λ_0 | 0 |
| [−b_3,−b_2] | b | −(w_1(s_0,b_2)−2−b/b_2−kσ_+log b_2) | −kσ_+ | 0 |
| [−b_2,−b_1] | b | −(b/s_0+k−2) | 0 | k/s_0 |
| [−b_1,0] | b | −(w_1(s_0,b_1)−2−b/b_1−kσ_−log b_1) | −kσ_− | 0 |
| [0,s_0] | b | 2−b/s_0+kσ_−log s_0 | −kσ_− | 0 |
| [s_0,α_2] | b | 2−b/s_0+kσ_+log s_0 | −kσ_+ | 0 |
| [α_2,∞) | 0 | G_2+Λ_0log α_2 | −Λ_0 | 0 |

(For m = −β < 0 the function is βg_−(β).) With τ = cos x, 0 ≤ x ≤ π, the argument of ϕ_2 in J_{ϕ_2} is m = cos(θ−x)/cos θ, so 4J_{ϕ_2}(cos x) is the integral of a_0cos θ+a_1cos(θ−x)+a_2cos(θ−x)log|cos(θ−x)/cos θ|+a_3cos²(θ−x)/cos θ over the corresponding intervals of θ. With X = sin θ, Y = sin(θ−x) and L(z) = ½[(1+z)log(1+z)−(1−z)log(1−z)]−z, L′(z) = ½log(1−z²), the four primitives are

(5.12) X; Y; L(Y)−cos x·L(X)−sin x·(cos θ−cos θ·log cos θ); cos²x·X−2 sin x cos x cos θ+sin²x·(artanh X−X).

*Lipschitz constants.* Let j_1 = max|a_1+a_2+2a_3m| and j_2 = max|a_2| over the seven intervals. Then

(5.11) |∂_xJ_{ϕ_2}(cos x)| ≤ (π/4)j_1+(π/2)log 2·j_2, |∂_bJ_{ϕ_2}| ≤ ½[1+1/s_0+(1/b)(σ_+/3+1/σ_+)].

*Proof.* ∂_xm = sin(θ−x)/cos θ, so ∂_x(ϕ_2(m)cos θ) = ϕ_2′(m)sin(θ−x) with ϕ_2′(m) = a_1+a_2+2a_3m+a_2log|m|. The first part contributes at most ¼·π·j_1. For the second part use |log|m|| ≤ |log|cos(θ−x)||+|log cos θ| and ∫_{−π/2}^{π/2}|log|cos(θ−x)||dθ = ∫_{−π/2}^{π/2}|log cos θ|dθ = π log 2; it contributes at most ¼·2π log 2·j_2. For the second inequality we show |∂_bϕ_2(m)| ≤ 1+c_1|m| with c_1 = 1/s_0+(1/b)(σ_+/3+1/σ_+); then |∂_bJ| ≤ ¼∫(cos θ+c_1|cos(θ−x)|)dθ = ½(1+c_1). From (5.9), with α_2 = 12b/7, b_3 = σ_+α_2 (so b/α_2 and b/b_3 are constants):
 – 0 < m ≤ α_2: ∂_bϕ_2 = 1−m/s_0;
 – m ≥ α_2: ∂_bϕ_2 = m·[−1/s_0+(Λ_0−kσ_+)/b], and Λ_0−kσ_+ = −(σ_+/3+1/σ_+);
 – m = −β, 0 < β ≤ b_3: ∂_bϕ_2 = 1+β/s_0 (on the first of the three intervals because ∂_b[w_1(s_0,b_1)−b/b_1] = 1/s_0, in the same way with b_2 on the third one);
 – m = −β, β ≥ b_3: ∂_bϕ_2 = β·[1/s_0+(kσ_+−Λ_0)/b].
For fixed θ the function ϕ_2(m)cos θ is absolutely continuous in x and in b; so by Fubini's theorem the bounds for the derivatives are also bounds for the difference quotients of J_{ϕ_2}. ∎

*What the program does.* The range of ρ is divided into 32 intervals [r,r_1] with the midpoint ρ_0. For each of them c_0 is a fixed number, x runs through the points x_i = (2i+1)h, 0 ≤ i < N, h = x_m/(2N), where x_m ≥ arccos(−1+ε_3(r)), and the program proves

J_{ϕ_2}(cos x_i)|_{ρ=ρ_0}−ρ_0−c_0cos x_i−(L_x+|c_0|)h−(1+⅔L_b)·½(r_1−r) > 0,

where L_x, L_b are the constants (5.11), uniform for the interval. As db/dρ = ⅔, this implies (5.10) for all ρ ∈ [r,r_1]: every x ∈ [0,x_m] has a distance ≤ h from some x_i, and arccos(−1+ε_3(ρ)) ≤ x_m, because ε_3 increases.

> **Use of Program 2, Part 2** (`code/partA_small.py`): for every ρ with f(1/100) ≤ ρ ≤ 1.1205 there is a c_0 with (5.10); on every interval of ρ the conditions (5.7) hold. (Smallest margin after all corrections: 0.00014.)

So the assumption 1 < ρ ≤ 1.1205 leads to M > ρ, a contradiction. **Therefore ρ > 1.1205, G > 0.5602 > 0.56.** With Proposition 4.1:

(5.13) 0.56 < G ≤ 3/5, M ≤ 6/5, and ⟨p_j,v⟩ ≥ −t_K ≥ −t_G for all j, t_G ≤ t_{0.56} < 0.5543.

(t_{0.56} = ⅓[(8−5.0176)/1.12−1] = 0.55428….)

## 6. Three contact points and the axis

The conventions of Section 0 stay valid. The letters of Sections 1, 2, 4 and 5 are used again from here on with a new meaning, except K, G, v, M, p_j, τ_j, t_K, t_G and G_*.

Let p_j be the contact points of Section 5. The set conv{p_j} contains 0. Let −av, a ≥ 0, be the last point of the ray {−rv: r ≥ 0} in conv{p_j}. The number −a = ⟨−av,v⟩ is a mean of the numbers τ_j ≥ −t_K; so by (5.13)

a ≤ t_K ≤ t_G < 0.5543.

*Three points.* If conv{p_j} has interior points, then −av is a boundary point and lies in a face of dimension ≤ 2; otherwise conv{p_j} lies in a plane. In both cases −av is, by Carathéodory's theorem in the plane, in the convex hull of three of the points p_j; some of the three may coincide. We call them p_1, p_2, p_3, **where |p_1−p_2| is the smallest of the three distances.** Let −av = μ_1p_1+μ_2p_2+μ_3p_3 with μ_i ≥ 0, Σμ_i = 1. As a < 1, −av is not a unit vector; so μ_3 < 1. Let q = (μ_1p_1+μ_2p_2)/(μ_1+μ_2) ∈ [p_1,p_2]. Then −av ∈ [p_3,q], and q ≠ p_3 (otherwise −av = p_3). Put

e = (q−p_3)/|q−p_3|, S = ⟨e,v⟩, C = √(1−S²).

*The points p_1, p_2 are on the positive side:* ⟨p_1,e⟩ ≥ 0, ⟨p_2,e⟩ ≥ 0, hence ⟨q,e⟩ ≥ 0. In fact |p_1−p_2| ≤ |p_2−p_3| means ⟨p_2,p_1−p_3⟩ ≥ 0, and ⟨p_2,p_2−p_3⟩ = 1−⟨p_2,p_3⟩ ≥ 0; as q is a convex combination of p_1 and p_2, ⟨p_2,q−p_3⟩ ≥ 0. Exchange 1 and 2 for the other inequality.

*A constraint on the perimeter.* A compact convex set F in a plane of ℝ³ has the mean width w̄(F) = |∂F|/4: for a polygon with the edge vectors a_i, h_F(u)+h_F(−u) = ½Σ|⟨a_i,u⟩|, so w̄(F) = ½γ_3Σ|a_i|; the general case follows by approximation. As conv{p_1,p_2,p_3} ⊂ K, the sum of the three distances is ≤ 4w̄(K) ≤ 8G ≤ 4.8.

*C > 0.* Suppose C = 0. Then e = ±v, and the line through p_3 and q, which contains −av, is ℝv. Since |p_3| = 1 and q = p_3+|q−p_3|e is in the unit ball, p_3 = −e. If S = 1, then ⟨p_3,v⟩ = −1 < −t_G, against (5.13). If S = −1, then q = νe with ν ≥ 0, and −ν = ⟨q,v⟩ ≥ −t_G (q is a convex combination of contact points). So |q| ≤ t_G < 0.5543; in particular p_1 ≠ p_2 (otherwise |q| = 1), and the chord through q that contains p_1 and p_2 has the length |p_1−p_2| ≥ 2√(1−0.5543²) > 1.66. As this is the smallest distance, the sum of the distances is > 4.98, a contradiction.

*Coordinates.* Let f = (v−Se)/C, a unit vector orthogonal to e, so **v = Se+Cf**. We use coordinates (x,y,z) with respect to e, f, ±e×f; the sign is chosen below. The point −av is (−aS,−aC,0). With

η := aC ∈ [0,1), χ := √(1−η²)

the line through p_3 and q is {y = −η, z = 0}. p_3 is one of its two points on the sphere, and q is in the unit ball in the direction +e from p_3. So p_3 = (−χ,−η,0) and q = (ν,−η,0) with 0 ≤ ν ≤ χ. As q ∈ [p_1,p_2], the (y,z)-components of p_1−q and p_2−q are −ρ_1ω and ρ_2ω with a unit vector ω of the (y,z)-plane and ρ_1, ρ_2 ≥ 0. We may exchange the names p_1 and p_2 and choose the sign of the z-axis; so we may assume ω = (cos ξ,−sin ξ), 0 ≤ ξ ≤ π/2. Hence

(6.1) p_1 = (x_1,−η−ρ_1cos ξ,ρ_1sin ξ), p_2 = (x_2,−η+ρ_2cos ξ,−ρ_2sin ξ), p_3 = (−χ,−η,0), q = (ν,−η,0), 0 ≤ ξ ≤ π/2,

where x_1 = √(1−η²−2ηρ_1cos ξ−ρ_1²) and x_2 = √(1−η²+2ηρ_2cos ξ−ρ_2²) (|p_i| = 1 and x_i ≥ 0), and ν = (ρ_2x_1+ρ_1x_2)/(ρ_1+ρ_2) if ρ_1+ρ_2 > 0. If ρ_1 = ρ_2 = 0, then x_1 = x_2 = χ, p_1 = p_2 = q and ν = χ. Put σ := max(ν,x_1), X := max(x_1,x_2) (in integrals over the sphere dσ is still the measure of 0.1); so 0 ≤ σ ≤ X ≤ 1.

*The constraints* that will be used (t_G from (5.5), 0.56 < G ≤ 3/5):
- (6.2) 0 ≤ η ≤ t_G, and C ≥ η/t_G, C > 0. (η = aC and a ≤ t_G.)
- (6.3) |p_1−p_2| ≤ |p_1−p_3| and |p_1−p_2| ≤ |p_2−p_3|.
- (6.4) |p_1−p_2|+|p_2−p_3|+|p_3−p_1| ≤ 8G.
- (6.5) χS+ηC ≤ t_G if S ≥ 0, and |S|σ+ηC ≤ t_G if S < 0.

For (6.5) note that p_1, p_3 and q have heights ≥ −t_G: ⟨p_3,v⟩ = −χS−ηC; and for S < 0, ⟨q,v⟩ = −|S|ν−ηC and ⟨p_1,v⟩ = −|S|x_1−C(η+ρ_1cos ξ) ≤ −|S|x_1−Cη.

## 7. The centroid

For s ∈ ℝ let K_s = {(y,z): (s,y,z) ∈ K}. The set of all s with K_s ≠ ∅ is an interval I = [−s_1,s_2]. As p_1, p_2, p_3 ∈ K ⊂ B³,

χ ≤ s_1 ≤ 1, X ≤ s_2 ≤ 1.

Let φ(s) = max{y: (y,z) ∈ K_s} for s ∈ I. φ is concave because K is convex, and continuous on I (a concave function is lower semicontinuous at the ends of the interval, and φ is upper semicontinuous because K is compact). Put

r(s) = 0 for −χ ≤ s ≤ σ, r(s) = ((s−σ)/(s_2−σ))·(φ(s_2)+η)⁺ for σ < s ≤ s_2, r(s) = ((−χ−s)/(s_1−χ))·(φ(−s_1)+η)⁺ for −s_1 ≤ s < −χ.

*For every s ∈ I the section K_s contains a point with y ≤ −η+r(s).* For −χ ≤ s ≤ ν take a point of [p_3,q], for ν ≤ s ≤ x_1 (if ν < x_1) a point of [q,p_1]; there y ≤ −η by (6.1). In particular there is such a point for s = σ. For σ < s ≤ s_2 take the segment from this point to any point of K with x = s_2; the latter has y ≤ φ(s_2), and the point of the segment with x = s has y ≤ −η+((s−σ)/(s_2−σ))(φ(s_2)+η). On the left use p_3 and a point of K with x = −s_1.

For s in the interior of I, K_s has interior points. Let ȳ(s) be the y-coordinate of its centroid. By Lemma 1.2 with m = 2, ȳ(s) ≤ ⅔φ(s)+⅓(−η+r(s)). As v = Se+Cf and C > 0,

(7.1) G = ⟨c(K),v⟩ = |K|^{−1}∫_I|K_s|(Ss+Cȳ(s))ds ≤ |K|^{−1}∫_I|K_s|T(s)ds+(C/3)|K|^{−1}∫_I|K_s|r(s)ds, T(s) := Ss+⅔Cφ(s)−⅓Cη.

*The second integral.* h(s) := |K_s|^{1/2} is concave on I by (F1) with m = 2, since K_{(1−λ)s+λs′} ⊃ (1−λ)K_s+λK_{s′}. h is upper semicontinuous (K is compact), so it has a maximum on I, at s*, say. By concavity h(s) ≥ h(s*)·(s+s_1)/(s*+s_1) for s < s* and h(s) ≥ h(s*)·(s_2−s)/(s_2−s*) for s > s*, so |K| = ∫_Ih² ≥ h(s*)²|I|/3. So |K_s| ≤ 3|K|/|I| for all s, and

(C/3)|K|^{−1}∫_I|K_s|r ds ≤ (C/|I|)∫_Ir ds = (C/(2|I|))·[(s_2−σ)(φ(s_2)+η)⁺+(s_1−χ)(φ(−s_1)+η)⁺].

*The first integral: comparison with tents.* For t ∈ I let Δ_t: I → [0,1] be affine on [−s_1,t] and on [t,s_2] with Δ_t(t) = 1 and Δ_t = 0 at −s_1 and s_2 (for t = −s_1 or t = s_2 there is only one piece, with the value 0 at the other end), and w_t := (3/|I|)Δ_t². So ∫_Iw_t = 1.

**Lemma 7.1.** *There is t ∈ I with |K|^{−1}∫_I|K_s|T(s)ds ≤ ∫_ITw_tds.*

*Proof.* T is concave and continuous, because C > 0. Let λ be the left side; so ∫_I(T−λ)h² = 0. If T ≤ λ on I, then T = λ on I, since h > 0 inside of I; every t will do. Otherwise {T > λ} is an interval with the ends α < β, and (α,β) ≠ (−s_1,s_2), because h > 0 inside of I. *First case: −s_1 < α, β < s_2.* Let L_1 be the affine function with L_1(−s_1) = 0, L_1(α) = h(α), and L_2 the one with L_2(s_2) = 0, L_2(β) = h(β). As h ≥ 0 is concave, h ≥ L_1 on [−s_1,α] and h ≤ L_1 on [α,s_2]; h ≥ L_2 on [β,s_2] and h ≤ L_2 on [−s_1,β]. L_1 increases and L_2 decreases, so D := min(L_1,L_2) is on I a positive multiple of Δ_t, where t is the point with L_1(t) = L_2(t). We have 0 ≤ h ≤ D on (α,β) and h ≥ D ≥ 0 on the rest of I. So (T−λ)(D²−h²) ≥ 0 on I, and ∫_I(T−λ)D² ≥ ∫_I(T−λ)h² = 0. This is the assertion. *Second case: α = −s_1 or β = s_2,* say α = −s_1. Then β < s_2, and D := L_2 has the same properties; it is a multiple of Δ_t with t = −s_1. For the other end take D := L_1 and t = s_2. ∎

*The first moment.* m_t := ∫_Isw_t(s)ds = t/2+(s_2−s_1)/4. (The two parts of w_t have the masses (t+s_1)/|I|, (s_2−t)/|I| and the centres −s_1+¾(t+s_1), s_2−¾(s_2−t).)

Insert this in (7.1) and multiply by 3/(2C) > 0. **There is t ∈ I with**

(7.2) ∫_Iφw_tds ≥ (3/(2C))(G−Sm_t)+½η−(3/(4|I|))·[(s_2−σ)(φ(s_2)+η)⁺+(s_1−χ)(φ(−s_1)+η)⁺].

## 8. The mean width

4M = 8∫_{S²}h_Kdσ. Up to a null set the sphere consists of the three sets

Σ_1 = {u_y > 0}, Σ_2 = {u_x > 0 > u_y}, Σ_3 = {u_x < 0, u_y < 0}.

**8.1. Σ_1.** Let F ⊂ ℝ² be the projection of K to the plane z = 0; so φ(s) = max{y: (s,y) ∈ F}. Let K* be the reflection of K in this plane. As Σ_1 is symmetric, ∫_{Σ_1}h_K = ∫_{Σ_1}½(h_K+h_{K*}). If (x,y,z) ∈ K, then (x,y,0) ∈ ½(K+K*); so ½(h_K+h_{K*})(u) ≥ h_F(u_x,u_y). With u = (cos β cos ϑ,cos β sin ϑ,sin β), |β| < π/2, 0 < ϑ < π, dσ = (1/4π)cos β dβ dϑ and ∫_{−π/2}^{π/2}cos²β dβ = π/2 we get

8∫_{Σ_1}h_Kdσ ≥ ∫_0^πh_F(cos ϑ,sin ϑ)dϑ.

*The last integral is at least φ(s_2)+φ(−s_1)+∫_I√(1+φ′²)ds.* Take points −s_1 = r_0 < r_1 < … < r_N = s_2, P_i = (r_i,φ(r_i)) ∈ F, and let ϑ_i ∈ (0,π) be the direction of the upper normal of the segment P_{i−1}P_i. As φ is concave, π =: ϑ_0 > ϑ_1 ≥ … ≥ ϑ_N > ϑ_{N+1} := 0. With h_F ≥ ⟨P_i,·⟩ on [ϑ_{i+1},ϑ_i] and n(ϑ) = (sin ϑ,−cos ϑ), whose derivative is (cos ϑ,sin ϑ),

∫_0^πh_F ≥ Σ_{i=0}^N⟨P_i,n(ϑ_i)−n(ϑ_{i+1})⟩ = ⟨P_0,n(π)⟩−⟨P_N,n(0)⟩+Σ_{i=1}^N⟨P_i−P_{i−1},n(ϑ_i)⟩ = φ(−s_1)+φ(s_2)+Σ_{i=1}^N|P_i−P_{i−1}|,

because n(ϑ_i) is the unit vector orthogonal to the normal with a positive x-component, that is the direction of P_i−P_{i−1}. For finer and finer partitions the last sum tends to the length of the graph of φ, which is ∫_I√(1+φ′²)ds (φ is continuous and concave on I, hence absolutely continuous). So

(8.1) 8∫_{Σ_1}h_Kdσ ≥ φ(s_2)+φ(−s_1)+∫_I√(1+φ′²)ds.

**8.2. Σ_2 and Σ_3.** For a point p we have 8∫_{Σ_2}⟨p,u⟩dσ = p_x−p_y and 8∫_{Σ_3}⟨p,u⟩dσ = −p_x−p_y, because ∫_{Σ_2}u_xdσ = ½∫u_x⁺dσ = ⅛, in the same way for the other components, and ∫u_zdσ = 0 on both sets. Apply this on Σ_3 to p_3 and to a point of K with x = −s_1, y = φ(−s_1), and on Σ_2 to p_1 and to a point of K with x = s_2, y = φ(s_2):

(8.2) 8∫_{Σ_3}h_Kdσ ≥ max(χ+η,s_1−φ(−s_1)), 8∫_{Σ_2}h_Kdσ ≥ max(Γ,s_2−φ(s_2)), Γ := max(Γ_1,Γ_2),

(8.3) Γ_1 = x_1+η+ρ_1cos ξ, Γ_2 = η+½[ρ_1(1+cos ξ)+ρ_2(1−cos ξ)]+(1−ξ/π)x_1+(ξ/π)x_2.

*The number Γ_2.* On Σ_2 write u = (cos α,−sin α cos ω,sin α sin ω), 0 < α < π/2, |ω| < π/2; dσ = (1/4π)sin α dα dω. By (6.1)

⟨p_1,u⟩ = x_1cos α+η sin α cos ω+ρ_1sin α cos(ω−ξ), ⟨p_2,u⟩ = x_2cos α+η sin α cos ω−ρ_2sin α cos(ω−ξ).

Use h_K ≥ ⟨p_1,·⟩ for ω > ξ−π/2 and h_K ≥ ⟨p_2,·⟩ for ω < ξ−π/2. We have ∫_0^{π/2}sin α cos α dα = ½, ∫_0^{π/2}sin²α dα = π/4, ∫_{ξ−π/2}^{π/2}cos(ω−ξ)dω = 1+cos ξ and ∫_{−π/2}^{ξ−π/2}cos(ω−ξ)dω = −(1−cos ξ). So 8∫_{Σ_2}h_Kdσ is at least

(2/π)·{½[(π−ξ)x_1+ξx_2]+(π/4)[2η+ρ_1(1+cos ξ)+ρ_2(1−cos ξ)]} = Γ_2.

**8.3. Duality.** Let γ_L, γ_R ∈ (0,1], κ := γ_L+γ_R, let t be the point of (7.2), and

g(s) := γ_L−κ∫_{−s_1}^sw_t, s ∈ I.

(From here on g denotes this function, as in Program 3; it depends on t, γ_L, γ_R. The centroid is written Gv.) g decreases from γ_L to −γ_R, so |g| ≤ 1, and √(1+φ′²) ≥ √(1−g²)+gφ′ by the Cauchy–Schwarz inequality. As ∫_Igφ′ = g(s_2)φ(s_2)−g(−s_1)φ(−s_1)−∫_Ig′φ,

(8.4) ∫_I√(1+φ′²)ds ≥ ∫_I√(1−g²)ds+κ∫_Iφw_tds−γ_Rφ(s_2)−γ_Lφ(−s_1).

Add (8.1), (8.2), (8.4) and insert (7.2). With

μ_R := 3κ(s_2−σ)/(4|I|) ≥ 0, μ_L := 3κ(s_1−χ)/(4|I|) ≥ 0,

T_R := (1−γ_R)φ(s_2)−μ_R(φ(s_2)+η)⁺+max(Γ,s_2−φ(s_2)),

T_L := (1−γ_L)φ(−s_1)−μ_L(φ(−s_1)+η)⁺+max(χ+η,s_1−φ(−s_1))

the result is

(8.5) 4M ≥ ∫_I√(1−g²)ds+(3κ/(2C))(G−Sm_t)+½κη+T_R+T_L.

## 9. The ends, and the reduction to the interval [−1,1]

**9.1. The unknown end values φ(s_2), φ(−s_1) are eliminated.**

(9.1) T_R ≥ γ_RΓ+(1−γ_R)s_2−μ_Rη−μ_R(1−Γ)⁺−(γ_R+μ_R−1)⁺√(1−s_2²),

(9.2) T_L ≥ γ_L(χ+η)+(1−γ_L)s_1−μ_Lη−(γ_L+μ_L−1)⁺√(1−s_1²).

*Proof of (9.1).* Write y = φ(s_2) and θ = γ_R+μ_R. As K ⊂ B³, y ≤ √(1−s_2²).
 – *y ≤ −η.* The term with μ_R in T_R is 0, and max(Γ,s_2−y) ≥ γ_RΓ+(1−γ_R)(s_2−y). So T_R ≥ γ_RΓ+(1−γ_R)s_2, and the other terms on the right side of (9.1) are ≤ 0.
 – *y > −η and θ ≤ 1.* Use max(Γ,s_2−y) ≥ θΓ+(1−θ)(s_2−y). All terms with y cancel: T_R ≥ θΓ+(1−θ)s_2−μ_Rη = γ_RΓ+(1−γ_R)s_2−μ_Rη+μ_R(Γ−s_2), and Γ−s_2 ≥ Γ−1 ≥ −(1−Γ)⁺.
 – *y > −η and θ > 1.* Use max(Γ,s_2−y) ≥ Γ: T_R ≥ Γ−μ_Rη−(θ−1)y ≥ Γ−μ_Rη−(θ−1)√(1−s_2²). Moreover Γ = γ_RΓ+(1−γ_R)s_2+(1−γ_R)(Γ−s_2) ≥ γ_RΓ+(1−γ_R)s_2−μ_R(1−Γ)⁺, because 0 ≤ 1−γ_R < μ_R and Γ−s_2 ≥ −(1−Γ)⁺.

*Proof of (9.2).* The same three cases with s_1, φ(−s_1), γ_L, μ_L and χ+η in place of s_2, φ(s_2), γ_R, μ_R and Γ. Here (1−(χ+η))⁺ = 0, since (χ+η)² = 1+2χη ≥ 1. ∎

**9.2. Transformation to [−1,1].** Let d_1 = 1−s_1, d_2 = 1−s_2 (both in [0,1]); |I| = 2−d_1−d_2. Let t⁰ ∈ [−1,1] be the image of t under the increasing affine map of I onto [−1,1], and τ⁰ = (1+t⁰)/2; so t = −s_1+|I|τ⁰. For t′ ∈ [−1,1] let V_{t′}(s) = ∫_{−1}^s(3/2)(tent)², where the tent is affine on [−1,t′] and [t′,1] with the values 0, 1, 0 at −1, t′, 1. Define for |S| < 1, C = √(1−S²)

(9.3) A(S,G,t′;γ_L,γ_R) := 2+∫_{−1}^1√(1−g_0²)ds+(3κ/(2C))(G−½St′)−8G, g_0 := γ_L−κV_{t′}.

Then ∫_I√(1−g²)ds = (|I|/2)j with j = ∫_{−1}^1√(1−g_0²)ds, t′ = t⁰, and as j ≤ 2, (|I|/2)j ≥ j−d_1−d_2. Moreover t = t⁰+d_1(1−τ⁰)−d_2τ⁰, so m_t = ½t+¼(d_1−d_2) gives

m_t−½t⁰ = d_1(¾−½τ⁰)−d_2(¼+½τ⁰), and both brackets are in [¼,¾].

So −(3κ/(2C))S(m_t−½t⁰) ≥ −(9κ/8)(S⁺/C)d_1−(9κ/8)(S⁻/C)d_2. In (9.1), (9.2) write γ_RΓ+(1−γ_R)s_2 = 1+γ_R(Γ−1)−(1−γ_R)d_2 and γ_L(χ+η)+(1−γ_L)s_1 = 1+γ_L(χ+η−1)−(1−γ_L)d_1. Then (8.5) becomes

(9.4) 4M−8G ≥ A(S,G,t⁰;γ_L,γ_R)+F,

(9.5) F := γ_L(χ+η−1)+γ_R(Γ−1)+½κη−d_1B_L−d_2B_R−(μ_L+μ_R)η−μ_R(1−Γ)⁺−(γ_L+μ_L−1)⁺√(1−s_1²)−(γ_R+μ_R−1)⁺√(1−s_2²),

B_L := 2−γ_L+(9κ/8)S⁺/C, B_R := 2−γ_R+(9κ/8)S⁻/C.

This holds for all γ_L, γ_R ∈ (0,1]; t⁰ does not depend on them.

**9.3. The constraints on S.** We need the consequence of (6.2), (6.5) in the following form.

**Lemma 9.1.** *Let 0 ≤ θ < π/2, r ≥ 0, η ≥ 0, 0 < t_0 < 1, r·sin θ+η·cos θ ≤ t_0 and cos θ ≥ η/t_0. Let R_0 = √(r²+η²) > t_0 and let β ∈ [0,π/2] be the angle with cos β = r/R_0, sin β = η/R_0. Then θ ≤ arcsin(t_0/R_0)−β.*

*Proof.* The assumption is R_0sin(θ+β) ≤ t_0, 0 ≤ θ+β < π. With ε = arcsin(t_0/R_0) ∈ (0,π/2) this means θ+β ≤ ε or θ+β ≥ π−ε. In the second case cos θ ≤ cos(π−ε−β) = sin ε sin β−cos ε cos β ≤ sin ε sin β = t_0η/R_0². If η > 0, this is < η/t_0, a contradiction. If η = 0, then β = 0 and cos θ ≤ −cos ε < 0, a contradiction. ∎

*S ≥ 0.* Take r = χ, so R_0 = 1 > t_G: arcsin S+arcsin η ≤ arcsin t_G. In particular S ≤ t_G, and by (5.6) (G_* is the decreasing inverse function of t_G) **G ≤ G_*(S).**

*S < 0.* By (6.5) |S|σ ≤ t_G, so G ≤ G_*(|S|σ).

**9.4. Adjustment of G.** Let G° := min(G,G_*(|S|)). If G° < G, then S < 0, and by (5.6) G−G° ≤ G_*(|S|σ)−G_*(|S|) ≤ 0.1711·|S|(1−σ). A is an affine function of G with the slope 3κ/(2C)−8 ≥ 1.5κ−8. So in all cases

(9.6) 4M−8G ≥ A(S,G°,t⁰;γ_L,γ_R)+F−(8−1.5κ)·0.1711·S⁻(1−σ), min(0.56,G_*(|S|)) ≤ G° ≤ min(3/5,G_*(|S|)).

## 10. The main term and the end terms; end of the proof of Theorem A

**10.1. Two statements.** Let γ_min(S) = 0.7 for |S| ≤ ½ and γ_min(S) = 0.6 for |S| > ½.

> **(B)** For all S′ ∈ [0,0.72], t′ ∈ [−1,1] and all G′ with min(0.56,G_*(S′)) ≤ G′ ≤ min(3/5,G_*(S′)) there are γ, γ′ ∈ [γ_min(S′),1] with A(S′,G′,t′;γ,γ′) > 0.0201.
>
> **(C)** Let η, ρ_1, ρ_2 ≥ 0, 0 ≤ ξ ≤ π/2, −1 < S < 1 and 0.56 ≤ G ≤ 3/5 satisfy the constraints (6.2)–(6.5), where C, χ, x_1, x_2, ν, σ, X are given by the formulas of Section 6 (the radicands in x_1, x_2 are ≥ 0). Then |S| ≤ 0.72, and F−(8−1.5κ)·0.1711·S⁻(1−σ) > −0.02 for all s_1 ∈ [χ,1], s_2 ∈ [X,1] and all γ_L, γ_R ∈ [γ_min(S),1].

*End of the proof.* The numbers of our body K satisfy the assumptions of (C); so |S| ≤ 0.72. If S ≥ 0, apply (B) with S′ = S, G′ = G°, t′ = t⁰ (the range of G° is given in (9.6)) and put γ_L = γ, γ_R = γ′. If S < 0, apply (B) with S′ = |S|, G′ = G°, t′ = −t⁰ and put γ_L = γ′, γ_R = γ. In the second case V_{t⁰}(s) = 1−V_{−t⁰}(−s), so γ_L−κV_{t⁰}(s) = −(γ_R−κV_{−t⁰}(−s)), and St⁰ = |S|(−t⁰); hence A(S,G°,t⁰;γ_L,γ_R) = A(|S|,G°,−t⁰;γ,γ′). So in both cases A(S,G°,t⁰;γ_L,γ_R) > 0.0201 with γ_L, γ_R ∈ [γ_min(S),1]. For these γ_L, γ_R (9.6) and (C) give

4M−8G > 0.0201−0.02 > 0,

which contradicts the assumption M ≤ 2G. **So |c(K)−o(K)| < ½·w̄(K) for every convex body K ⊂ ℝ³.** ∎

It remains to prove (B) and (C).

**10.2. Proof of (B).** On [−1,t′] put s = −1+(1+t′)x; then V_{t′}(s) = ½(1+t′)x³. On [t′,1] put s = 1−(1−t′)x; then 1−V_{t′}(s) = ½(1−t′)x³ and g_0 = γ_L−κV_{t′} = −(γ_R−½κ(1−t′)x³). So with q(a,c) := ∫_0^1√(1−(a−cx³)²)dx

(10.1) ∫_{−1}^1√(1−g_0²)ds = (1+t′)·q(γ_L,½κ(1+t′))+(1−t′)·q(γ_R,½κ(1−t′)).

*A lower bound for q.* Between two neighbouring nodes x = i/32, (i+1)/32 the number a−cx³ is an affine function of x³, and g ↦ √(1−g²) is concave on [−1,1]. So the integrand is at least the interpolation of its two values at the nodes that is linear in x³. Integration gives q(a,c) ≥ Σ_{i=0}^{32}ω_i√(1−(a−c(i/32)³)²), where ω_i ≥ 0 are the integrals of the hat functions in the variable x³.

*The program* covers {0 ≤ S′ ≤ 0.72, 0.53 ≤ G′ ≤ 0.6, −1 ≤ t′ ≤ 1} by boxes; note G_*(0.72) = 0.5366… > 0.53. A box is left out only if G′ > min(3/5,G_*(S′)) or G′ < min(0.56,G_*(S′)) for all its points. On every other box it proves A > 0.0201 for all its points with one pair γ, γ′ ∈ [γ_min,1], or it divides the box. A box contains points with S′ ≤ ½ and uses γ_min = 0.6 only if its lower end is S′ = ½, and S′ = ½ is also covered by a box with γ_min = 0.7.

> **Use of Program 3** (`code/partA_main.cpp`): statement (B).

**10.3. Proof of (C).** The statement contains ten free numbers. We first remove s_1, s_2, γ_L, γ_R, S and G by hand.

*(a) Only the corners of the square of (γ_L,γ_R).* For fixed other numbers κ, B_L, B_R, μ_L, μ_R are affine functions of (γ_L,γ_R), the products γ_L(χ+η−1), γ_R(Γ−1) and the cost are affine, and −(γ_L+μ_L−1)⁺, −(γ_R+μ_R−1)⁺ are concave. So F−(cost) is concave in (γ_L,γ_R), and its minimum over [γ_min,1]² is attained at a corner.

*(b) Only the largest |S|.* For a fixed sign of S the numbers S⁺/C, S⁻/C and S⁻ do not decrease with |S|, and they enter with the coefficients −(9κ/8)d_1, −(9κ/8)d_2 and −(8−1.5κ)·0.1711·(1−σ), which are ≤ 0. So |S| may be replaced by an upper bound; if this bound is larger than ½, we use γ_min = 0.6, and [0.6,1]² contains [0.7,1]². The upper bounds come from Lemma 9.1. Let η_0 ≤ η, r_0 ≤ σ, t_0 ≥ t_G.
 – S ≥ 0: arcsin S ≤ arcsin t_0−arcsin η_0.
 – S < 0: C ≥ η_0/t_0, so |S| ≤ √(1−(η_0/t_0)²). Moreover |S|r_0+η_0C ≤ t_0; so if R_0 := √(r_0²+η_0²) > t_0, then arcsin|S| ≤ arcsin(t_0/R_0)−arctan(η_0/r_0).
 
*(c) The left end.* Let q̃ := 3κ/(4(χ+X)). As |I| = s_1+s_2 ≥ χ+X, μ_L ≤ q̃(s_1−χ). Also (γ_L+μ_L−1)⁺ ≤ μ_L and √(1−s_1²) ≤ √(1−χ²) = η. So the terms of F that contain s_1 satisfy

d_1B_L+μ_Lη+(γ_L+μ_L−1)⁺√(1−s_1²) ≤ (1−s_1)B_L+(s_1−χ)·2q̃η ≤ (1−χ)·max(B_L,2q̃η).

*(d) The right end.* Let Λ := q̃(η+√(1−X²)). As μ_R ≤ q̃(s_2−σ), (γ_R+μ_R−1)⁺ ≤ μ_R and √(1−s_2²) ≤ √(1−X²),

d_2B_R+μ_Rη+(γ_R+μ_R−1)⁺√(1−s_2²) ≤ (1−s_2)B_R+(s_2−σ)Λ = (1−s_2)B_R+(s_2−X)Λ+(X−σ)Λ ≤ (1−X)·max(B_R,Λ)+(X−σ)Λ.

*The root may be dropped, that is Λ := q̃η, if γ_R = γ_min and σ ≥ 0.6.* In fact |I| ≥ χ+s_2, and (s_2−σ)/(χ+s_2) increases with s_2 ≤ 1; so μ_R ≤ (3κ/4)(1−σ)/(χ+1) ≤ (3(1+γ_min)/4)·0.4/(1+χ), and χ ≥ √(1−0.5543²) > 0.832. This is ≤ 0.279 < 0.3 = 1−γ_R for γ_min = 0.7 and ≤ 0.263 < 0.4 = 1−γ_R for γ_min = 0.6. So (γ_R+μ_R−1)⁺ = 0.

*(e) Smaller numbers instead of the maxima σ, X, Γ.* Let r ∈ {ν,x_1}, X′ ∈ {x_1,x_2}, Γ′ ∈ {Γ_1,Γ_2}; so r ≤ σ, X′ ≤ X, Γ′ ≤ Γ. Put

(10.2) q̃ := 3κ/(4(χ+X′)), Λ := q̃(η+√(1−X′²)), or Λ := q̃η if γ_R = γ_min and r ≥ 0.6.

These numbers are at least as large as those in (c), (d). So (c) holds with them, and in (d) (1−s_2)B_R+(s_2−σ)Λ ≤ (1−s_2)B_R+(s_2−r)Λ = (1−s_2)B_R+(s_2−X′)Λ+(X′−r)Λ ≤ (1−X′)max(B_R,Λ)+(X′−r)Λ, because X′ ≤ X ≤ s_2 ≤ 1. (The number X′−r may be negative. The last estimate is also true for every number larger than Λ.) Finally μ_R(1−Γ)⁺ ≤ q̃(1−r)(1−Γ′)⁺, γ_R(Γ−1) ≥ γ_R(Γ′−1) and 1−σ ≤ 1−r. The result: for every choice of r, X′, Γ′

(10.3) F−(8−1.5κ)·0.1711·S⁻(1−σ) ≥ γ_L(χ+η−1)−(1−χ)·max(B_L,2q̃η)+γ_R(Γ′−1)−(1−X′)·max(B_R,Λ)−(X′−r)Λ+½κη−(8−1.5κ)·0.1711·S⁻(1−r)−q̃(1−r)(1−Γ′)⁺.

*(f) The region.* The four remaining variables are η, ρ_1, ρ_2, ξ. By (6.2) 0 ≤ η ≤ t_G < 0.5545. From x_1² ≥ 0 we get ρ_1² ≤ 1−η²−2ηρ_1cos ξ ≤ 1, and from x_2² ≥ 0 (ρ_2−ηcos ξ)² ≤ 1−η²sin²ξ ≤ 1, so ρ_2 ≤ 1+η < 1.75. So the boxes 0 ≤ η ≤ 0.5545, 0 ≤ ρ_1 ≤ 1, 0 ≤ ρ_2 ≤ 1.75, 0 ≤ ξ ≤ π/2 contain all configurations.

*(g) Boxes that are left out.* For a box Z the program computes intervals that contain x_1², x_2² and the three distances for all points of Z. It leaves out Z (function `test`, lines SKIP 1–6) only if one of the following holds; in each case Z contains no configuration that satisfies the constraints:
 1. x_1² < 0 or x_2² < 0 on Z;
 2. η > t_{0.56} on Z (t_G ≤ t_{0.56}, because t_G decreases in G);
 3. the sum of the three distances is > 8·(3/5) on Z (6.4);
 4. |p_1−p_2| > |p_1−p_3| on Z, or |p_1−p_2| > |p_2−p_3| on Z (6.3);
 5. one eighth of the smallest possible sum of the distances is > 3/5 (6.4);
 6. η > t_{G_l} on Z, where G_l is the maximum of 0.56 and one eighth of the smallest possible sum of the distances; by (6.4) G ≥ G_l, so t_G ≤ t_{G_l}.

*(h) The other boxes.* Take η_0 = min_Zη, r_0 = a lower bound of r on Z, t_0 = t_{G_l}, and the upper bounds of |S| from (b), separately for S ≥ 0 and S < 0. If the bound is > 0.72, nothing is accepted. The bound depends on r; so in the same box γ_min may be 0.7 at one corner and 0.6 at another one. This does no harm, because the corner (1,1) is always one of the four points at which the inequality is proved, and F−(cost) is concave by (a): if |S| ≤ ½, then the corners (0.7,0.7), (1,0.7), (0.7,1) lie on the segments from (g,g), (1,g), (g,1), g ∈ {0.6,0.7}, to (1,1), so the inequality holds on [0.7,1]²; if |S| > ½, every bound is > ½, and γ_min = 0.6 at all corners. For each sign of S and each of the four corners (γ_L,γ_R) one choice of (r,X′,Γ′) has to be found for which the right side of (10.3) is > −0.02 on Z for both values in each of the two maxima. (For √(1−X′²), (1−Γ′)⁺ and |S| one upper bound for the whole box is used; so the function that is estimated is differentiable where x_1², x_2², ρ_1+ρ_2 > 0.) The lower bound on Z is the better one of two: the interval value, and, if x_1², x_2² > 0 on Z, the mean value form (value at the centre plus Σ(interval of ∂_i)·(half width)). If this does not succeed, Z is divided into two halves. The program stops with success only if all boxes are left out or accepted. So for every configuration in (C) both |S| ≤ 0.72 and the inequality are proved.

> **Use of Program 4** (`code/partA_ends.cpp`): statement (C), in the form: for every (η,ρ_1,ρ_2,ξ), S and G that satisfy (6.2)–(6.5) with 0.56 ≤ G ≤ 3/5 we have |S| ≤ 0.72, and for each of the four corners (g,g), (1,g), (g,1), (1,1) there are a number g ∈ {0.6,0.7}, with g = 0.6 if |S| > ½, and a choice of r, X′, Γ′ for which the right side of (10.3), with S replaced by an upper bound of |S| as in (b), is > −0.02. By (h) this implies (C).

(The value 0 is attained by F at the antipodal configurations η = ρ_1 = 0, x_1 = 1; so −0.02 cannot be replaced by a positive number. A numerical minimization gave no smaller value than 0.)

## 11. Theorem A: the constant ½ is best possible

Let K_ε be the cone with the apex u, |u| = 1, over the disc of radius ε < 1 with the centre 0 in u^⊥ ⊂ ℝ³. As in Section 2.8, o(K_ε) = ½(1−ε²)u. The centroid of a cone over a planar base has the height ∫_0^1s(1−s)²ds/∫_0^1(1−s)²ds = ¼, so c(K_ε) = ¼u and |c(K_ε)−o(K_ε)| → ¼ for ε → 0. As h_{K_ε} → h_{[0,u]} uniformly, w̄(K_ε) → w̄([0,u]) = γ_3 = ½. So |c(K_ε)−o(K_ε)|/w̄(K_ε) → ½, and no constant smaller than ½ is possible in Theorem A. By the strict inequality ½ is not attained. ∎

## 12. Programs

All programs are in `code/`. They are used only for Theorem A, and only for the four statements marked "Use of Program" above.

| | file | what it proves | compile and run | processor time |
|---|---|---|---|---|
| 1 | `partA_radius.py` | (4.7), one variable | `python3 partA_radius.py` | 1 s |
| 2 | `partA_small.py` | the four lines after (5.8); for all ρ ∈ [f(1/100),1.1205] the conditions (5.7) and the existence of c_0 with (5.10) | `python3 -u partA_small.py` | 11 s |
| 3 | `partA_main.cpp` | statement (B) | `g++ -O2 -frounding-math -ffp-contract=off partA_main.cpp -o main3 && ./main3` | 0.1 s |
| 4 | `partA_ends.cpp` | statement (C), by (10.3) | `g++ -O2 -frounding-math -ffp-contract=off partA_ends.cpp -o ends && ./ends` | 3 min 23 s |

Last lines of the output (runs of 29 December 2026 with the files in `code/`):
 1. `E(s) < -1/500 for -3/5 <= s <= 3/5: PROVED, 6000 pieces, largest upper bound -0.0126`
 2. `ALL PROVED: Part 1 and Part 2 (1.002504 <= rho <= 1.12050, 32 intervals, smallest margin 0.00014)`
 3. `(B), A > 0.0201 for 0 <= S <= .72 and G <= .6: PROVED, 5091 boxes, 0 failures, 0 undefined values`
 4. `(C), F - cost > -0.020 for .56 <= G <= .6, 0 <= eta <= .5545: PROVED, 218082 boxes, 0 failures, 0 undefined values`

*Arithmetic.* Programs 1 and 2 use ball arithmetic (Python 3.12, package python-flint 0.9.0): each number is a midpoint with a radius that contains all rounding errors, and a comparison is true only if it holds for all points of the balls. Programs 3 and 4 use intervals of double numbers (g++ 13.3): the ends are computed with rounding to the nearest number and then moved outwards by one unit in the last place, which is safe for +, −, ·, / and √ (IEEE 754). For sin, cos, tan, arcsin, arctan of the C library an error below 10^{−15} is assumed; only Program 4 uses them.

**Special values and hypotheses.** All four programs were read with the question whether a case can be accepted without proof. This is the complete list of the places where a value is cut off, a case is left out, or a hypothesis is needed.

| place | what happens | why it is harmless, or how it is tested |
|---|---|---|
| 1, loop | the last piece of the range | the range ends at an upper bound of arccos(3/5); no arccos or arcsin is evaluated near ±1 |
| 1, 2: undefined values | a comparison with an undefined value is false | the program stops with "NOT PROVED"; every condition goes through `if not …: exit` or `need(…)` |
| 2, `piece` | (5.7) and ε_3(ρ) > 0 are hypotheses of the method | tested with `need` at the lower end of every interval of ρ; all three quantities increase with ρ |
| 2, `slope` | c_0 comes from a floating point search | no hypothesis on c_0 is needed; (5.10) is tested with this c_0 |
| 2, loops | ranges of x and ρ | [2ih,2(i+1)h], i < N, cover [0,x_m]; the intervals of ρ have common ends; first and last end are tested. Needed is only ρ ≤ 1.12 |
| 3, `inv`, `Sq` | formulas are valid for positive intervals only | a flag is set otherwise, and the last line would say "NOT PROVED" |
| 3, `low` | 0 is returned if the enclosure of g reaches ±1 | the true g is in [−1,1], so 0 is a lower bound of √(1−g²) |
| 3, `l.a<0`, `r.a<0` | the lower ends of 1+t′ and 1−t′ are cut at 0 | the true numbers are ≥ 0 |
| 3, SKIP | boxes without a G′ of the range | 10.2; the margin 10^{−12} covers the rounding errors of G_* |
| 3, search | γ, γ′ come from a floating point search | γ_min ≤ γ, γ′ ≤ 1 is tested again before the rigorous test |
| 3, `main` | ranges | 0.02·36 ≥ 0.72, 0.02·25 = ½ and 0.53 < G_*(0.72) are tested; G′ runs to 0.6000000000000001 > 3/5 |
| 3, 4: undefined values | false in `v.a>TARGET`, `lo>-DEL` | not accepted; in addition counted (last line: 0) |
| 4, `inv` | (−∞,∞) for intervals that are not positive | leads to the bound −∞, never accepted. 0·∞ = 0 is right, because ∞ stands for arbitrarily large real numbers |
| 4, `Sq`, `sqr`, z ≥ 0, cos, sin | negative radicands, squares and variables are cut at 0, cos and sin at ±1 | the true values satisfy these bounds for every configuration; if x_1² or x_2² is negative on the whole box, it is left out (SKIP 1) |
| 4, SKIP 1–6 | boxes without configurations | 10.3 (g), one reason for each line |
| 4, largest \|S\| | `S=top` if R_0 ≤ t_0; `an<0` is replaced by 0; `min(an,1.5)`; t_0/R_0 is cut at 1, a radicand at 0 | `top` = √(1−(η_0/t_0)²) is always a valid bound; an < 0 means that no S ≠ 0 of this sign exists; if an > 1.5, the bound is either `top` or ≥ sin 1.5 > 0.72, and then nothing is accepted; the two cuts concern rounding only, since t_0 < R_0 in this branch and η_0 ≤ t_0 after SKIP 6 |
| 4, `continue` (three lines) | a branch r, X′, Γ′ is not used, or the bound for \|S\| is > 0.72 | nothing is accepted by these lines; if no branch succeeds, the box is divided |
| 4, γ_min | 0.6 if the bound for \|S\| is > ½; the bound, and so γ_min, may be different for the four corners | [0.6,1]² ⊃ [0.7,1]², see 10.3 (b); different values at different corners are harmless by concavity, see 10.3 (h) |
| 4, `root=0` | the root in Λ is dropped | only if γ_R = γ_min and r ≥ 0.6; proof in 10.3 (d) |
| 4, mean value form | needs differentiability on the box | used only if x_1², x_2² > 0 on the box, and r = ν only if ρ_1+ρ_2 > 0 on the box |
| 4, `main` | ranges, subdivision | the first boxes overlap by 10^{−14} (η, ξ) or have exact common faces (ρ_1, ρ_2); every box is enlarged by 10^{−13} (at most 61 divisions, rounding errors < 10^{−14}); t_{0.56} < 0.5545 is tested |
| 2, 3, 4: decimal constants | 0.7, 0.6, 0.02, 0.0201, 0.56, 1.1205 become the nearest double numbers | they are the same in Programs 3 and 4; the errors (< 10^{−15}) are covered by 0.0201−0.02 = 10^{−4} and by G > 0.5602 |
| 3, 4: depth of the subdivision | the program gives up a box | it is counted as a failure, the last line would say "NOT PROVED" |

## 13. For the auditor

The places where an error would be most likely:
1. **Section 9.1 and 10.3 (d), (e)** (the ends). The unknown numbers φ(s_2), φ(−s_1) are eliminated in three cases; then s_2 is eliminated, the root is dropped under a condition, and σ, X are replaced by smaller numbers although X′−r can be negative. Program 4 depends on every sign here.
2. **Section 7** (one t for the mean). The comparison with tents is applied to the concave function T only; the function r is not concave and is treated separately with |K_s| ≤ 3|K|/|I|. The lowest point of K_s is estimated by a point of the triangle, not by a point of the axis.
3. **Order of the choices.** t, and so t⁰, depends only on K; γ_L, γ_R are chosen after t⁰. (B) and (C) are proved separately, and their margins 0.0201 and 0.02 are added in 10.1; this is allowed because (C) holds for all γ_L, γ_R of the square. The adjustment G → G° costs the last term in (9.6).
4. **Section 5.4.** The condition (5.7) is satisfied with a small margin only (0.95 < 0.9523…), and the margin of Program 2 is 0.00014. The table (5.9) and the Lipschitz constants (5.11) should be checked by a second computation of J_{ϕ_2}.
5. **Section 4.** Lemma 4.2, Case B with 𝓑(w,w) = 0, and the claim in Step 3.
6. **Theorem B:** the stability (2.3), which rests on Lemmas 1.3–1.7 (closed form of J and its table), and (2.12), where the sign of the normal and the direction of the monotonicity of √(1+τ²)−τ matter.
