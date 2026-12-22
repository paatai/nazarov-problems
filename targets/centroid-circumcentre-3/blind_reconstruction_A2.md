Curated by Paata Ivanisvili

# Blind reconstruction A2: stability of Linhart's inequality, centroid and circumcentre relative to the mean width (target `centroid-circumcentre-3`, problem N121), level 1

- Statements: `blind_statements_A2.md`, md5 302ffa306fe35e4eaa2022c7e5e62fbf, and `targets/centroid-circumcentre-2/blind_statements_A_part5.md`, md5 b7247f48c81c09736b93689d2650db53 (Theorem 11). No other file of the two folders was opened, no hints were used, and the sheet N121 was not read. Theorem 11 is treated in `targets/centroid-circumcentre-2/blind_reconstruction_A_part5.md`; its proof is in this file.
- First version: 10:24 PT, 22 December 2026 (all proofs).

## 1. Verdicts

| Claim | Verdict |
|---|---|
| Proposition 6 | VALID, own proof, with c_0 = 1/6 |
| Theorem 5 (a) | VALID, own proof. For d = 4 it uses the quoted bound c_4 < 0.6897; for d = 5 the quoted c_5 is not needed (Lemma 5) |
| Theorem 5 (b) | VALID, own proof, with d_0 = 7 |
| Theorem 5 (c) | VALID |
| Theorem 5 (d) | VALID, explicit example |

No statement needs a correction. Linhart's inequality is not used as a black box; it is reproved (Theorem A gives it).

*Route.* For a direction u let b = ⟨z,u⟩ and a_j = ⟨p_j,u⟩, where z ∈ K is a unit vector and the p_j ∈ K are unit vectors with Σλ_jp_j = 0. The width in the direction u is at least a sum Σλ_jf(b,a_j) with an explicit function f of two variables, the best possible one of this form that is sharp if the p_j are ±e. The mean of f over u is a function of the angle between z and p_j only, and it can be computed in closed form. This gives w̄(K) ≥ 2γ_d(1+0.17·Σλ_j(1−⟨p_j,z⟩²)) in every dimension. If z is close to the direction v of the centroid and no p_j is close to −v, the sum is at least the gap ε.

## 2. The key inequality

M(K) := w̄(K)/(2γ_d). M is additive under Minkowski addition and strictly monotone, and M([−e,e]) = 1 for unit vectors e. log⁺t = max(log t,0).

**Lemma 1.** Let f(b,a) = max(|b|,|a|)+|a|+sgn(b)·a·log⁺(|b|/|a|) (the last term is 0 if a = 0 or b = 0). Let λ_j > 0, Σλ_j = 1, a_j ∈ ℝ, Σλ_ja_j = 0, b ∈ ℝ. Then

max(b,max_ja_j)−min(b,min_ja_j) ≥ Σ_jλ_jf(b,a_j).

*Proof.* Both sides do not change under (b,a_j) ↦ (−b,−a_j). So let b ≥ 0. Denote the left side by 𝒲. As min_ja_j ≤ 0 ≤ max_ja_j, 𝒲 ≥ b = f(b,0), and 𝒲 ≥ max(b,α)+β whenever α > 0 and −β < 0 are among the a_j. *Claim:* for all α, β > 0

(2.1) βf(b,α)+αf(b,−β) ≤ (α+β)(max(b,α)+β).

Divide by αβ. The left side becomes f(b,α)/α+f(b,−β)/β. Here f(b,α)/α is 1+b/α+log(b/α) for α < b and 2 for α ≥ b, and f(b,−β)/β is 1+b/β−log(b/β) for β < b and 2 for β ≥ b. The right side becomes (1/α+1/β)(max(b,α)+β). We use 1+log t ≤ t.
- α, β < b: 2+b/α+b/β+log(β/α) ≤ 1+b/α+b/β+β/α.
- α, β ≥ b: 4 ≤ (α+β)²/(αβ).
- β < b ≤ α: the right side is 2+α/β+β/α ≥ 2+b/β+β/b, since t+1/t increases for t ≥ 1. The left side is 3+b/β−log(b/β), and 1+log(β/b) ≤ β/b.
- α < b ≤ β: the right side is 1+b/α+(β/α+b/β). The bracket increases in β ≥ b, because 1/α−b/β² ≥ 1/α−1/b > 0; so the right side is at least 2+2b/α. The left side is 3+b/α+log(b/α).

Let S = Σ_{a_i>0}λ_ia_i = Σ_{a_j<0}λ_j|a_j|. If S = 0, all a_j are 0. Otherwise

Σ_kλ_kf(b,a_k) = Σ_{a_i>0>a_j}(λ_iλ_j/S)(|a_j|f(b,a_i)+a_if(b,a_j))+Σ_{a_k=0}λ_kf(b,0) ≤ 𝒲·(Σ_{a_i>0>a_j}(λ_iλ_j/S)(|a_j|+a_i)+Σ_{a_k=0}λ_k) = 𝒲. ∎

**Lemma 2.** Let z, p be unit vectors with the angle χ ∈ [0,π], s = sin(χ/2), k = cos(χ/2). Then ∫f(⟨z,u⟩,⟨p,u⟩)dσ(u) = 2γ_dJ(χ), where

(2.2) J(χ) = ½(1+s+k+k²artanh s−s²artanh k), J(0) = J(π) = 1.

*Proof.* f is homogeneous of degree 1. The projection of u to a plane that contains z and p is rotation invariant, so for homogeneous F of degree 1 the mean of F(⟨z,u⟩,⟨p,u⟩) is A_d(1/2π)∫_0^{2π}F(cos(θ−χ),cos θ)dθ, with A_d depending only on d. F = |⟨p,u⟩| gives A_d = πγ_d/2. So J(χ) = ⅛∫_0^{2π}f(cos(θ−χ),cos θ)dθ. For χ ∈ {0,π}, f = 2|cos θ| and J = 1. Let 0 < χ < π, b = cos(θ−χ), a = cos θ.

As max(|a|,|b|) = ½(|a+b|+|a−b|) and |p±z| = 2k, 2s, the first two terms of f give ⅛(4·½(2k+2s)+4) = ½(1+s+k). The last term gives, by the symmetry θ ↦ θ+π, o(χ) = ¼∫_{b>0}a log⁺(b/|a|)dθ. b > a means θ ∈ (χ/2,χ/2+π) (mod 2π), b > −a means θ ∈ (χ/2−π/2,χ/2+π/2). So

4o = ∫_{χ/2}^{χ/2+π/2}cos θ[log cos(θ−χ)−log|cos θ|]dθ.

A primitive of cos θ log|cos θ| is (sin θ−1)log|cos θ|+log(1+sin θ)−sin θ (continuous at π/2). With φ = θ−χ, cos θ = cos χcos φ−sin χsin φ, a primitive of cos θ log cos φ is cos χ[(sin φ−1)log cos φ+log(1+sin φ)−sin φ]+sin χ[cos φ log cos φ−cos φ]. The end points are (sin θ,|cos θ|) = (s,k), (k,s) and (sin φ,cos φ) = (−s,k), (k,s). With cos χ = k²−s², sin χ = 2sk, 1 = k²+s² the terms without logarithms cancel: (k−s)[−(k+s)²+2sk+1] = 0. The coefficients of log s, log k, log(1+k), log(1−s), log(1+s) are 2s², −2s², −2s², −cos χ, 1. As log(1−s) = 2log k−log(1+s) and 1+cos χ = 2k², 1−cos χ = 2s²,

4o = 2s²log s−2s²log(1+k)−2(s²+cos χ)log k+2k²log(1+s) = 2k²log((1+s)/k)−2s²log((1+k)/s),

because s²+cos χ = k². As artanh s = log((1+s)/k) and artanh k = log((1+k)/s), this is (2.2). ∎

**Lemma 3.** J(χ) ≥ 1+0.17sin²χ for 0 ≤ χ ≤ π.

*Proof.* sin²χ = 4s²k². *Let χ ≤ π/2.* Then o(χ) ≥ 0: in ∫_{b>0}a log⁺(b/|a|)dθ compare θ and π−θ, cos θ > 0; a changes the sign, and b = cos χcos θ+sin χsin θ ≥ −cos χcos θ+sin χsin θ. So J−1 ≥ ½(s+k−1) = sk/(1+s+k) ≥ sk/(1+√2) ≥ 2s²k²/(1+√2) ≥ 0.68s²k², since sk ≤ ½.

*Let χ > π/2.* Then 0 ≤ k < 1/√2. We have k−s²artanh k = Σ_{i≥1}2k^{2i+1}/(4i²−1) ≥ ⅔k³+(2/15)k⁵ and s−1 = −k²/(1+s). So

2(J−1) ≥ k²[I(k)+D(k)+1.36(1−k²)], I(k) = ⅔k+(2/15)k³−1.36(1−k²), D(k) = log((1+s)/k)−1/(1+s), s = (1−k²)^{1/2}.

It is enough that I+D ≥ 0 on (0,1/√2), for 1.36k²s² = 2·0.17·4s²k². I increases and D decreases, so I+D ≥ I(l)+D(r) on [l,r]:

| [l,r] | I(l) | D(r) | | [l,r] | I(l) | D(r) |
|---|---|---|---|---|---|---|
| [0,.29] | −1.3600 | 1.3983 | | [.55,.58] | −.5598 | .5895 |
| [.29,.38] | −1.0490 | 1.1030 | | [.58,.61] | −.4898 | .5199 |
| [.38,.44] | −.9030 | .9349 | | [.61,.64] | −.4170 | .4509 |
| [.44,.48] | −.7920 | .8311 | | [.64,.67] | −.3413 | .3818 |
| [.48,.52] | −.7119 | .7320 | | [.67,.7072] | −.2627 | .2954 |
| [.52,.55] | −.6268 | .6601 | | | | |

All sums are at least 0.02. ∎

**Theorem A.** *Let K ⊂ ℝ^d be compact and convex, p_1,…,p_n ∈ K unit vectors, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. Let x ∈ K, 0 < |x| ≤ 1, z = x/|x|. Then*

(2.3) M(K) ≥ 1+0.17Σ_jλ_j(1−⟨p_j,z⟩²)−½(1−|x|).

*Proof.* Let first |x| = 1. For every unit vector u apply Lemma 1 with b = ⟨z,u⟩, a_j = ⟨p_j,u⟩; the left side is at most w_K(u). Integrate over u and use Lemmas 2 and 3. In general let K′ = conv(K ∪ {z}). For the support functions, h_{K′}(u) = max(h_K(u),⟨z,u⟩) ≤ h_K(u)+(1−|x|)max(⟨z,u⟩,0), since ⟨z,u⟩ = ⟨x,u⟩+(1−|x|)⟨z,u⟩. As w̄ = 2∫h dσ and ∫max(⟨z,u⟩,0)dσ = γ_d/2, M(K) ≥ M(K′)−½(1−|x|). ∎

With x = p_1 this contains Linhart's inequality M(K) ≥ 1 (for K with circumradius 1 and circumcentre 0 there are such p_j).

**Lemma 4.** *Let p_j, λ_j be as in Theorem A, v, z unit vectors, 0 ≤ ε ≤ 1, ⟨p_j,v⟩ ≥ −(1−ε) for all j, and cos β = ⟨z,v⟩. Then Σλ_j(1−⟨p_j,z⟩²) ≥ ε−sin²β.*

*Proof.* Let v = cos β·z−sin β·f with a unit vector f ⊥ z, and v* = cos β·z+sin β·f, a unit vector. (⟨p_j,v⟩+1−ε)(1−⟨p_j,v*⟩) ≥ 0. Multiply by λ_j and sum; the linear terms vanish: Σλ_j⟨p_j,v⟩⟨p_j,v*⟩ ≤ 1−ε. Here ⟨p_j,v⟩⟨p_j,v*⟩ = cos²β⟨p_j,z⟩²−sin²β⟨p_j,f⟩² ≥ cos²β⟨p_j,z⟩²−sin²β(1−⟨p_j,z⟩²) = ⟨p_j,z⟩²−sin²β. ∎

## 3. Proposition 6

Let x, v, p_j, ε be as in the proposition. |x| ≥ ⟨x,v⟩ ≥ 1−ε/1000 > 0. For z = x/|x|, cos β = ⟨x,v⟩/|x| ≥ 1−ε/1000, so sin²β ≤ 2(1−cos β) ≤ ε/500. By (2.3) and Lemma 4

M(K) ≥ 1+0.17(ε−ε/500)−ε/2000 ≥ 1+ε/6. ∎

(The proof does not use d. The number 1000 can be replaced by 7: then sin²β ≤ 2ε/7 and 1−|x| ≤ ε/7, and one gets 1+ε/20.)

## 4. Theorem 5 (b), with d_0 = 7

Let d ≥ 7. By scaling and translation R = 1, o = 0. We may assume g ≠ 0; let g = Gv, |v| = 1. There are unit vectors p_j ∈ K and λ_j > 0 with Σλ_j = 1, Σλ_jp_j = 0. Let min_j⟨p_j,v⟩ = −(1−ε); then 0 ≤ ε ≤ 1. Let x ∈ K with ⟨x,v⟩ = h = max_K⟨·,v⟩. By the inequality of Minkowski and Radon

(4.1) (d+1)G ≤ dh−(1−ε).

Suppose that G ≥ κ_dw̄(K) = ((d−1)/(d+1))M(K). Then (d−1)M(K) ≤ dh−1+ε. As M(K) ≥ 1, h ≥ 1−ε/d > 0. Let δ = 1−|x|, z = x/|x|, cos β = h/|x|, B = 1−cos β; so h = (1−δ)(1−B), δ ≥ 0, 0 ≤ B ≤ 1−h ≤ ε/d ≤ 1/d. By Theorem A, Lemma 4 and sin²β ≤ 2B

(d−1)[1+0.17(ε−2B)−½δ] ≤ d(1−δ)(1−B)−1+ε,

that is,

(0.17(d−1)−1)ε+(d−0.34(d−1))B+(d(1−B)−½(d−1))δ ≤ 0.

For d ≥ 7 the three coefficients are positive: 0.17·6 = 1.02, and d(1−B) ≥ d−1. So ε = B = δ = 0. Then some p_j is −v, x = v, h = 1, and (d−1)M(K) ≤ d−1. But K contains [−v,v] and has interior points, so M(K) > 1 by strict monotonicity. This contradiction proves G < κ_dw̄(K). ∎

## 5. Theorem 5 (a)

Let R = 1, o = 0. As diam K = 2, K contains ±e for a unit vector e (two points of the unit ball at distance 2 are antipodal). Let g = Gv ≠ 0, and choose the sign of e such that ⟨e,v⟩ = t ∈ [0,1]. Let x ∈ K with ⟨x,v⟩ = h = max_K⟨·,v⟩, so t ≤ h ≤ 1. By (4.1) for the point −e, (d+1)G ≤ dh−t.

*Mean width.* A planar convex set with perimeter ℓ has the mean width γ_dℓ/2 (additivity; true for segments with ℓ = 2·length). So M(K) ≥ M(conv{e,−e,x}) = ¼(2+|x−e|+|x+e|). Let 2A = |x−e|+|x+e| ≥ 2. x lies on the ellipsoid of revolution with foci ±e and semi-axes A, (A²−1)^{1/2}, on which max⟨·,v⟩ = (A²t²+(A²−1)(1−t²))^{1/2}. So A² ≥ S² := 1+h²−t², S ≥ 1, and

(5.1) M(K) ≥ ½(1+S).

Suppose that G ≥ κ_dw̄(K) = ((d−1)/(d+1))M(K). Then

(5.2) (d−1)(1+S) ≤ 2(dh−t).

The function F(h) = (d−1)(1+(1+h²−t²)^{1/2})−2(dh−t) decreases for h ∈ [t,1], since h/S ≤ 1. So F(1) ≤ 0: 

(5.3) (d−1)(1+(2−t²)^{1/2}) ≤ 2(d−t).

The left side minus the right side is a concave function of t ∈ [0,1]; it is 0 at t = 1.

*t = 1.* Then e = v, h = 1, (5.2) is an equality, so M(K) ≤ ((d+1)/(d−1))G ≤ 1. This is impossible, as in Section 4. So t < 1.

*d ≥ 6.* At t = 0 the difference in (5.3) is (√2−1)d−√2−1 ≥ 0.07 > 0. By concavity it is positive on [0,1), a contradiction.

*d = 4.* (5.3) reads 3(2−t²)^{1/2} ≤ 5−2t, that is (13t−7)(t−1) ≥ 0, so t ≤ 7/13. Put 𝖯(S,t) = 9(S+1)²+12t(S+1)−60t²−64(S²−1). By (5.2) h ≥ (3S+3+2t)/8 > 0, and S²−1+t² = h² gives 𝖯(S,t) ≤ 0. For S ≥ 1 and t ≤ 1, ∂𝖯/∂S = 18+12t−110S < 0. If S < 17/13, then 𝖯(S,t) > 𝖯(17/13,t) = 420/169+(360/13)t−60t² = 60(7/13−t)(t+1/13) ≥ 0, a contradiction. So S ≥ 17/13 and G ≥ (3/5)·½(1+S) ≥ 9/13 > 0.692. This contradicts G < 0.6897.

*d = 5.* (5.3) reads 2(2−t²)^{1/2} ≤ 3−t, that is (5t−1)(t−1) ≥ 0, so t ≤ 1/5. By (5.2) 10h ≥ 4S+4+2t, so 100(S²−1+t²) ≥ (4S+4+2t)², that is, 100(S²−1) ≥ 16(S+1)²+16t(S+1−6t) ≥ 16(S+1)². So 100(S−1) ≥ 16(S+1), S ≥ 29/21, and G ≥ (2/3)·½(1+S) ≥ 50/63. Let g′ be the orthogonal projection of g to e^⊥. Then |g′| = G(1−t²)^{1/2} ≥ (50/63)(24/25)^{1/2} > 0.7776. This contradicts the next lemma. ∎

**Lemma 5.** *Let d = 5, K ⊂ B(0,1), ±e ∈ K. Then the projection g′ of the centroid to e^⊥ satisfies |g′| < 0.777.*

*Proof.* Let K′ be the projection of K to e^⊥, L(q) the length of K ∩ (q+ℝe), q ∈ K′. L is concave on K′ (Brunn–Minkowski in dimension one), L(0) = 2, L(q) ≤ 2(1−|q|²)^{1/2}, and g′ = ∫_{K′}qL(q)dq/∫_{K′}L. So |g′| ≤ ∫|q|L/∫L. In polar coordinates in e^⊥ ≅ ℝ⁴ it is enough to show for c = 0.777 and every concave L on [0,ϱ], 0 < ϱ ≤ 1, with L(0) = 2, 0 ≤ L(r) ≤ 2(1−r²)^{1/2}:

∫_0^ϱL(r)r³(c−r)dr > 0.

This is clear for ϱ ≤ c. Let ϱ > c, y = L(c) and l(r) = 2−(2−y)r/c. By concavity L ≥ l on [0,c] and L ≤ l on [c,ϱ]. So

∫_0^cL r³(c−r)dr ≥ ∫_0^cl(r)r³(c−r)dr = (1+y)c⁵/30 > 0.00944(1+y).

For r ≥ c, L(r) ≤ l(r) ≤ yr/c, so ∫_c^ϱL r³(r−c)dr ≤ (y/c)∫_c^1r⁴(r−c)dr ≤ (y/c)∫_c^1r³(r−c)dr = (y/c)[(1−c⁵)/5−c(1−c⁴)/4] < 0.02563y. For y ≤ 0.58 this is less than 0.00944(1+y). On the other hand, with sin θ_c = c,

∫_c^ϱL r³(r−c)dr ≤ 2∫_c^1(1−r²)^{1/2}(r⁴−cr³)dr = 2(0.05571…−c·0.06338…) < 0.01295,

because ∫_c^1r³(1−r²)^{1/2}dr = (1−c²)^{3/2}/3−(1−c²)^{5/2}/5 and ∫_c^1r⁴(1−r²)^{1/2}dr = [θ/16−sin 4θ/64−sin³2θ/48]_{θ_c}^{π/2}. This is less than 0.00944(1+y) for y ≥ 0.38. ∎

## 6. Theorem 5 (c) and (d)

**(c)** Let e be a unit vector, 0 < η < 1, s = (1−η²)^{1/2}, and let K_η be the convex hull of ±e and the (d−1)-dimensional disc D = {se+y: y ⊥ e, |y| ≤ η}. K_η lies in B(0,1) and contains ±e, so R = 1, o = 0, diam K_η = 2, and K_η has interior points. K_η is the union of two cones with the common base D and the vertices −e, e. The centroid of a cone has the distance d/(d+1) times the height from the vertex, so g = g_0e with

g_0 = ½(1+s)(−1+d(1+s)/(d+1))+½(1−s)(1−d(1−s)/(d+1)) → (d−1)/(d+1) (η → 0).

K_η lies in the η-neighbourhood of [−e,e], so 2γ_d ≤ w̄(K_η) ≤ 2γ_d+2η. Hence |g−o|/w̄(K_η) → (d−1)/(2(d+1)γ_d) = κ_d. ∎

**(d)** Let K ⊂ ℝ² be the convex hull of (±1,0) and the arc {(cos θ,sin θ): π/4 ≤ θ ≤ 3π/4}. As above R = 1, o = 0, diam K = 2. K consists of the sector of the arc (area π/4, first moment ∫∫y = ⅓∫_{π/4}^{3π/4}sin θdθ = √2/3) and two triangles with the vertices 0, (±1,0), (±√2/2,√2/2) (each of area √2/4 and with the centroid at the height √2/6). So

|g| = (√2/3+1/6)/(π/4+√2/2) = 2(1+2√2)/(3(π+2√2)) = 0.42751….

The perimeter is 2+4sin(π/8)+π/2 = 5.10153…. In the plane w̄ = perimeter/π, and κ_2 = π/12, so κ_2w̄(K) = 0.42512… < |g|. ∎

## 7. Tests

`code_blind_A2/check_mean_width.py` (output in `check_mean_width.txt`; evidence only): Lemma 1 on 20000 random data; (2.2) against numerical integration (error 4·10⁻¹²); the table of Lemma 3; Theorem A on 400 random configurations in dimensions 2 to 8; Lemma 4 on 20000 samples; the examples in (c), (d). The largest possible constant in Lemma 3 is 0.1884….

*Special cases.* p = ±e, |x| = 1, χ the angle between x and e: ½(J(χ)+J(π−χ)) = ½(1+s+k) is exactly M(conv{e,−e,x}); so the inequality M(K) ≥ Σλ_jJ(χ_j) is sharp for all these triangles. For ε = 0 Proposition 6 is Linhart's inequality. For a regular simplex and z = p_1 the bound is not sharp.

## 8. Literature

Searched after the proofs were written down (11:00 to 11:05 PT; Crossref, arXiv, web). No text of this repository was seen.

- *Linhart's inequality* M(K) ≥ R(K), with equality only for segments: J. Linhart, *Kantenlängensumme, mittlere Breite und Umkugelradius konvexer Polytope*, Arch. Math. (Basel) 29 (1977), 558–560 (bibliographic data checked, paper not read).
- *Stability of Linhart's inequality is known with constants that depend on the dimension*, and this must be cited next to Proposition 6: K. J. Böröczky, D. Hug, *A reverse Minkowski-type inequality*, Proc. Amer. Math. Soc. 148 (2020), 4907–4922, Theorem 1.4 (ii) (read in arXiv:1909.00782v2). In our notation: if M(K) ≤ (1+ε/2)R(K) and ε ≤ ε_0(d), then K contains a segment S of length (2−γ_1(d)ε²)R(K) and lies in the γ_2(d)ε^{1/2}R(K)-neighbourhood of S. Proposition 6 with c_0 = c_0(d) follows from this theorem: apply it to conv{p_1,…,p_k,x}, which has the circumradius 1. If its M is 1+ε′ with small ε′, then x and all p_j make angles O(√ε′) with ±e for one unit vector e, and some p_j lies on the side opposite to x; so the angle between p_j and −v is at most O(√ε′)+(ε/500)^{1/2}, and ⟨p_j,v⟩ ≥ −(1−ε) gives ε ≤ C(d)ε′. *The new point of Proposition 6 is that c_0 does not depend on d*, and Theorem 5 (b) needs exactly this.
- *The plane.* The sharp bound |g−o| ≤ 0.42787…·R is due to Yu. G. Dutkevich, Mat. Zametki 19 (1976), 161–164, and P. R. Scott, Quart. J. Math. Oxford (2) 40 (1989), 111–117 (abstracts and secondary sources read only); an earlier sharp bound in terms of the diameter is due to H. G. Eggleston, Compositio Math. 21 (1969), 125–136. The example in (d) has |g−o| = 0.42751…·R, close to their extremal value.
- I found no result on |g−o| in terms of the mean width, and no sharp bound for |g−o|/R in dimensions d ≥ 3.

## 9. More than the statements

`targets/centroid-circumcentre-2/IDEA_mean_width.md` (own work after this reconstruction, not audited) extends Theorem 5 (b) to all d ≥ 4, with a computer check of explicit inequalities for d = 4, 5, 6, and improves the bound |g−o| < √((d−1)/(d+1))R for all convex bodies. d = 3 stays open there.
