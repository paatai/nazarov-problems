Curated by Paata Ivanisvili

# Blind reconstruction: N121, higher dimensions (statements S1 to S4)

Start time: Tue Dec 29 11:13:11 PM PST 2026

Read: the blind statement files, sheet N121 (problem.tex). Not opened: centres-table-complete, centres-all-dimensions, other n121* reports, sweep_2026_12_29_older.

## Status and verdicts

| statement | verdict | state |
|---|---|---|
| S1 (d = 3, s and c(bd K), constant 1/3) | PROVED | Section 6 (covering in three parameters) |
| S2 (d >= 6, s and c(bd K)) | PROVED | Section 1 |
| S3 (d = 3, c(K) and o) | PROVED | Section 3 (finite covering; uses the sheet's theorem on |g-o| < c_3 R) |
| S4 (d >= 12, c(bd K) and o) | PROVED | Section 2 |
| added: d = 5, s and c(bd K), constant 4/5 | PROVED | Section 4 (two-parameter covering, large margin) |
| added: d = 4, s and c(bd K), constant 3pi/16 | PROVED | Section 4 (two-parameter covering) |
| added: Statement 3 (Steiner point and incentre, 3 <= d <= 7, both constants) | PROVED | Section 5 (no computer) |

## 1. S2 (d >= 6): proof

**1.0 Notation.** n = d−1, α = √(2/π) = E|t| for a standard normal t; G = te+G', G' standard Gaussian in e^⊥ = R^n; E_n = E|G'|. For a convex body K and a unit vector e let 0 and b be the smallest and the largest height x_e = ⟨x,e⟩ on K; the origin is a point of K of height 0, and (b,y_0) is a point of K of height b. A(x) ⊂ R^n is the section at the height x, a(x) its volume, P(x) the (n−1)-dimensional measure of its boundary, ω(x) half of its mean width, c_n = |S^{n−1}|, q(x) = (P(x)/c_n)^{1/(n−1)}. Known facts: (F1) q is concave on [0,b] (Brunn–Minkowski inequality for quermassintegrals); (F2) (d−1)a ≤ qP (isoperimetric inequality); (F3) q ≤ ω (Aleksandrov–Fenchel) [Schneider, Convex Bodies, 2nd ed., Sections 7.2, 7.4].

**1.1 Gaussian form.** E|G|·∫f dσ = E f(G) for f homogeneous of degree 1. So w̄(K)/γ_d = 2E h_K(G)/α, and s(K) = E[h_K(G)G] (integrate h_K(θ)θ, E|G|² = d). For τ ≥ 0 let
 J_+(τ) = E sup_{x∈K}[⟨x',G'⟩ − τ(b−x_e)], J_−(τ) = E sup_{x∈K}[⟨x',G'⟩ − τx_e].
They are convex, nonincreasing and ≥ 0 (take the point of height b, resp. 0). With H(t) = E_{G'}h_K(te+G') we have H(τ) = bτ+J_+(τ), H(−τ) = J_−(τ). Hence
 E h_K(G) = ½(αb + E[J_+(|t|)+J_−(|t|)]), ⟨s(K),e⟩ = E[tH(t)] = b/2 + ½E[|t|(J_+(|t|)−J_−(|t|))].
Let κ = (d−2)/(2dα). Then
 (1) ((d−2)/(2dγ_d))·w̄(K) + ⟨s(K),e⟩ = ((d−1)/d)b + 𝒢, 𝒢 = E[J_+(|t|)(κ+½|t|) + J_−(|t|)(κ−½|t|)].
If c(∂K) ≠ s(K), let e be the direction of c(∂K)−s(K). **S2 is equivalent to c_e := ⟨c(∂K),e⟩ < ((d−1)/d)b + 𝒢** (heights as in 1.0).

**1.2 Lower bounds for 𝒢.** Let d ≥ 6. Then κ−α/2 = ((d−2)/d − 2/π)/(2α) > 0 (this is where d ≥ 6 is used). J_−(|t|) and κ−½|t| are nonincreasing in |t|, so by Chebyshev's inequality E[J_−(κ−½|t|)] ≥ (κ−α/2)E J_− ≥ 0.
(a) For 0 ≤ β ≤ b: J_+(τ) ≥ (E h_{A(β)}(G') − τ(b−β))_+ = (E_nω(β) − τ(b−β))_+. With (F3): 𝒢 ≥ g(E_nq(β), b−β), g(X,u) = E[(X−|t|u)_+(κ+½|t|)]. Moreover g(X,u) ≥ ΘX − ((d−1)/d)u, Θ = κ+α/2, because κα+½ = (d−1)/d.
(b) Let ℓ = (b²+|y_0|²)^{1/2}. The two points of heights 0 and b give J_±(τ) ≥ J⁰(τ) := E(|y_0|g−τb)_+ (g standard normal) and αb+2E J⁰(|t|) = αℓ. So 𝒢 ≥ (2κ−α/2)E J⁰ = ((d−2)/(2d)−1/(2π))(ℓ−b).
(c) 𝒢 > 0, since K has interior points.

**1.3 First bound for c_e (all d ≥ 3).** Let b = 1 from now on (scaling), q_m = max q. Then
 (2) c_e ≤ (d−1)/d + |K|/|∂K| ≤ (d−1)/d + q_m/(d−1).
*Proof.* For 0 < β < 1 let K_β = K∩{x_e ≤ β} and V(β) the area of ∂K∩{x_e < β}. K_β ⊃ βK (origin = lowest point), so V(β)+a(β) = |∂K_β| ≥ β^{d−1}|∂K|, and ∫_{∂K}(1−x_e)dS = ∫_0^1V dβ ≥ |∂K|/d − |K|. By (F2) (d−1)|K| = (d−1)∫a ≤ q_m∫P, and ∫P = ∫_{∂K}|ν'|dS ≤ |∂K| (coarea formula; ν = (ν_e,ν') is the outer normal). ∎
So S2 holds for K if 𝒢 > q_m/(d−1). **From now on assume 𝒢 ≤ q_m/(d−1).** I show c_e ≤ (d−1)/d; with 𝒢 > 0 this proves S2.

**1.4 The sections.** Let N = ∫_{∂K}(1−d(1−x_e))dS; c_e ≤ (d−1)/d means N ≤ 0. Put x_1 = 1−1/d. The weight 1−d(1−x_e) is ≤ 0 for x_e ≤ x_1 and in [0,1] above x_1. As |ν'|dS = dP dx,
 N ≤ ∫_0^1(1−d(1−x))P(x)dx + Err, Err = ∫_{∂K∩{x_e>x_1}}(1−d(1−x_e))(1−|ν'|)dS.
*Claim:* Err ≤ (2e_d−1)a(x_1) + (ℓ−1)·max P/(2d), e_d = (1−1/d)^{−(d−1)}, ℓ = (1+|y_0|²)^{1/2}.
*Proof.* Where ν' ≠ 0 put n̂ = ν'/|ν'|, s = −ν_e/|ν'|, s* = s−⟨y_0,n̂⟩. Then (1−|ν'|)dS = ((1+s²)^{1/2}−1)dP dx and (1+s²)^{1/2} ≤ ℓ+|s*|. The term ℓ−1 gives at most (ℓ−1)max P·∫_{x_1}^1(1−d(1−x))dx = (ℓ−1)max P/(2d). For the rest shear K: K* = {(x,x'−xy_0)}. It has the sections A*(x) = A(x)−xy_0, which contain 0 for all x, and s* is the slope of ∂K* (its normal is proportional to (ν_e+⟨ν',y_0⟩,ν')). Let Ω be the projection of K*∩{x_e ≥ x_1} to R^n. The part of ∂K* above x_1 with ν*_e > 0, including the top face, projects injectively (up to null sets) into Ω; the part with ν*_e < 0 projects injectively into Ω∖A*(x_1). So a(1)+∫_{x_1}^1∫|s*|dPdx ≤ 2|Ω|−a(x_1). Since 0 ∈ A*(0), convexity gives (x_1/x)A*(x) ⊂ A*(x_1) for x ≥ x_1, hence Ω ⊂ x_1^{−1}A*(x_1) and |Ω| ≤ e_da(x_1). ∎
With (F2) and max P = c_nq_m^{d−2}:
 (3) Err ≤ c_nq_m^{d−1}·μ, μ = (2e_d−1)/(d−1) + (ℓ−1)/(2dq_m).
By 1.2(b) and 𝒢 ≤ q_m/(d−1): (ℓ−1)/(2dq_m) ≤ 1/((d−1)(d−2−d/π)). So μ ≤ μ_d := (2e_d−1)/(d−1)+1/((d−1)(d−2−d/π)).

**1.5 The gain of the sections.** Let F = ∫_0^1(d(1−x)−1)q^{d−2}dx; so N ≤ −c_nF+Err. Let q(x_m) = q_m, δ = 1−x_m, L = ∫_{x_m}^1(1−(q/q_m)^{d−2})dx. *Claim:*
 (4) F ≥ q_m^{d−2}·L·(1−(d−1)L/(2(d−2))), and L ≤ (d−2)/(d−1).
*Proof.* Let w(x) = d(1−x)−1. (i) On [0,x_m] write q^{d−2} = (x/x_m)^{d−2}r(x); r is nonincreasing (q concave, q(0) ≥ 0) and r(x_m) = q_m^{d−2}. If x_m ≤ x_1, w ≥ 0 there; if x_m > x_1, w changes its sign from + to − at x_1. In both cases ∫_0^{x_m}wq^{d−2} ≥ r(min(x_1,x_m))∫_0^{x_m}w(x/x_m)^{d−2}dx ≥ q_m^{d−2}x_m(1−x_m), since the last integral is x_m−x_m² ≥ 0. (For x_m ≤ x_1 use r ≥ r(x_m).) (ii) On [x_m,1] both w and q are nonincreasing, so by Chebyshev ∫_{x_m}^1wq^{d−2} ≥ (1/δ)∫_{x_m}^1w·∫_{x_m}^1q^{d−2} = (dδ/2−1)q_m^{d−2}(δ−L). Sum: F/q_m^{d−2} ≥ Ψ(δ) := L+((d−2)/2)δ²−(d/2)δL. (iii) q ≥ q_m(1−x)/δ on [x_m,1] gives δ−L ≥ δ/(d−1), i.e. δ ≥ δ_* := L(d−1)/(d−2). Ψ' = (d−2)δ−dL/2 ≥ 0 for δ ≥ δ_*, and Ψ(δ_*) = L−((d−1)/(2(d−2)))L². ∎ (δ = 0 gives L = 0; trivial.)
The right side of (4) is increasing in L on [0,(d−2)/(d−1)], and the last factor is ≥ ½.

**1.6 The top is thin.** By 1.2(a) with β = 1−u and 𝒢 ≤ q_m/(d−1): ΘE_nq(1−u)−((d−1)/d)u ≤ q_m/(d−1) for 0 ≤ u ≤ 1. Let C = ΘE_n, y_0' = 1/((d−1)C), u_1 = (d/(d−1))C(1−y_0')q_m. Then q(1−u)/q_m ≤ y_0'+(1−y_0')u/u_1 for u ≤ min(u_1,1), which is < 1 for u < u_1. So u_1 ≤ 1 (else q < q_m everywhere), x_m ≤ 1−u_1, and
 (5) L ≥ ∫_0^{u_1}(1−(y_0'+(1−y_0')u/u_1)^{d−2})du ≥ u_1(1−1/((d−1)(1−y_0'))) = Λ_dq_m, Λ_d = (dC/(d−1))(1−y_0'−1/(d−1)).

**1.7 Conclusion.** By (3), (4), (5) and max P = c_nq_m^{d−2}: N < 0 if
 (6) Λ_d(1−(d−1)Λ_dq_m/(2(d−2))) > μ_d.
*d ≥ 7.* Λ_dq_m ≤ L ≤ (d−2)/(d−1), so the bracket is ≥ ½ and Λ_d > 2μ_d suffices. Λ_d = (1−(d−1)^{−2})C − d/(d−1)² increases with d, because C = ΘE_n does (Θ = α/2+(d−2)/(2dα), and E_n increases with n). μ_d < μ̄_d := (2e−1)/(d−1)+1/((d−1)(d−2−d/π)), and μ̄_d decreases. Λ_7 = 1.7396… > 1.60 > 2μ̄_7 = 1.5991… .
*d = 6.* Λ_6 = 1.4282…, μ_6 = 0.8910…, κ = 0.41777…, E_5 = 2.12769… . First q_m < 0.3: as δ ≤ 1, 1.2(a) gives 𝒢 ≥ g(E_5q_m,δ) ≥ g(E_5q_m,1), and g(X,1)/X is nondecreasing (g(·,1) is convex, g(0,1) = 0). For X = 0.3E_5 = 0.6383… we have g(X,1) ≥ κE(X−|t|)_+ = κ[X(2Φ(X)−1)−2(φ(0)−φ(X))] > 0.065 > 0.3/5. So q_m ≥ 0.3 would give 𝒢 > q_m/5, against the assumption. For q_m < 0.3 the left side of (6) is ≥ 1.4282(1−0.625·1.4282·0.3) > 1.04 > μ_6. (The left side of (4) increases in L, so L ≥ Λ_6q_m may be inserted.) ∎

**1.8 The constant is best possible.** K_ε = conv({0}∪{(1,y): |y| ≤ ε}), ε → 0: w̄(K_ε) → γ_d, s(K_ε) → ½e (Steiner point is continuous), and c(∂K_ε) → ((d−1)/d)e, because the area element at the height x is proportional to x^{d−2} and the base has relative area O(ε). So the quotient tends to ((d−1)/d−½)/γ_d = (d−2)/(2dγ_d).

**Verdict S2: PROVED** (no computer; the two numerical comparisons in 1.7 are elementary).

## 2. S4 (d >= 12): proof

**2.0 Setting.** o = 0, R = 1; there are contact points p_j ∈ K, |p_j| = 1, and λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. Let c(∂K) ≠ 0, e its direction, h = h_K(e), k = h_K(−e), b = h+k; 0 ≤ h,k ≤ 1. Notation of Section 1 (heights are now measured from the lowest point). D := E[J_+(|t|)+J_−(|t|)] = E w_K(G)−αb > 0, w_K the width. Since w̄/γ_d = E w_K(G)/α, S4 reads c_e−k < ((d−2)/(2d))(b+D/α), that is
 (7) (c_e−((d−1)/d)b) + (h−k)/2 < κD, κ = (d−2)/(2dα).

**2.1 Lemma C (every dimension).** E w_K(G) ≥ α(h+k)+c_*(h−k), c_* = 1.0465, for every unit vector e with h > k.

*Step 1.* For X > 0 let f(X,Y) = max(X,|Y|)+|Y|+Y·ln⁺(X/|Y|). If a_j are real numbers with Σλ_ja_j = 0, then Σλ_jf(X,a_j) ≤ max(X,max a_j)−min a_j. *Proof.* A mean-zero distribution is a mixture of δ_0 and of two-point mean-zero distributions {a,−m}, a,m > 0, with the weights m/(a+m), a/(a+m); the right side is monotone in a and m, and f(X,0) = X. Let X = 1. We need f(1,a)/a+f(1,−m)/m ≤ (1/a+1/m)(max(1,a)+m). a,m ≤ 1: this is 1+ln(m/a) ≤ m/a. a,m ≥ 1: 4 ≤ 2+a/m+m/a. a ≥ 1 ≥ m: 1/m+1+ln m ≤ a/m+m/a; the right side increases in a, and for a = 1 this is 1+ln m ≤ m. m ≥ 1 ≥ a: 2−ln a ≤ m/a+1/m; the right side increases in m, and for m = 1 this is 1+ln(1/a) ≤ 1/a. ∎

*Step 2.* Let z be a unit vector and K' = conv(K∪{z}). Apply Step 1 to X = |⟨z,G⟩| and a_j = sgn⟨z,G⟩·⟨p_j,G⟩: E w_{K'}(G) ≥ Σλ_jΦ(⟨p_j,z⟩), where for standard normal X,Y with correlation τ
 Φ(τ) = E[max(|X|,|Y|)+|Y|] + Ψ(τ), Ψ(τ) = E[sgn(X)Y ln⁺(|X|/|Y|)].
Write τ = 1−2v² = 2v̄²−1 with v,v̄ ≥ 0, v²+v̄² = 1. Then E max(|X|,|Y|) = ½E(|X+Y|+|X−Y|) = α(v+v̄). The joint density of (X,Y) in the variables X, u = Y/X gives, with s² = 1−τ²,
 Ψ(τ) = (s²/√(2π))∫_0^1u ln(1/u)[(1−2τu+u²)^{−3/2}−(1+2τu+u²)^{−3/2}]du = α[v̄²ln((1+v)/v̄)−v²ln((1+v̄)/v)]
(integrate by parts; (τu−1)/(s²(1−2τu+u²)^{1/2}) is a primitive of u(1−2τu+u²)^{−3/2}). So Ψ is odd and Ψ(τ) ≥ 0 for τ ≥ 0.

*Step 3.* Φ(τ) ≥ α(2+m(1−τ²)) on [−1,1], m = 0.3611. *Proof.* Φ(τ) ≥ Φ(−|τ|) by Step 2. Let |τ| = cos 2β, 0 ≤ β ≤ π/4, s = sin β, c = cos β. Then Φ(−|τ|)/α = 1+s+c−c²artanh s+s²ln((1+c)/s). From artanh s ≤ s+s³/(3c²) we get c²artanh s ≤ s−⅔s³, so Φ(−|τ|)/α−2 ≥ s²(ln((1+c)/s)+⅔s−1/(1+c)). As 1−τ² = 4s²c², it is enough that T(β) = ln((1+c)/s)+⅔s−1/(1+c)−4mc² > 0. T' = −1/s+⅔c−s/(1+c)²+4m sin 2β. On (0,½]: sT' ≤ −1+0.4795(⅔+1.4444·0.8415) < 0, so T ≥ T(½) = 0.0397… . On [½,π/4]: T'' = c/s²−⅔s−c/(1+c)²−2s²/(1+c)³+8m cos 2β ≥ 1.41−0.48−0.25−0.21 > 0, T(0.62) = 0.0176…, 0 < T'(0.62) < 0.012; so T ≥ 0.0176−0.012·0.12 > 0. ∎

*Step 4.* Let k_z = max_j(−⟨p_j,z⟩) ∈ [0,1]. As Σλ_j⟨p_j,z⟩ = 0 and (⟨p_j,z⟩+k_z)(1−⟨p_j,z⟩) ≥ 0, we have Σλ_j⟨p_j,z⟩² ≤ k_z. Steps 2, 3 give E w_{K'}(G) ≥ α(1+k_z)+c_1(1−k_z), c_1 = α(1+m) = 1.0860… .

*Step 5 (from z to e).* Let h > k, x ∈ K, ⟨x,e⟩ = h, ϱ = |x| ≤ 1, z = x/ϱ, ⟨z,e⟩ = cos θ, h = ϱcos θ, k = cos ϑ (θ,ϑ ∈ [0,π/2]). Since h_K ≥ 0, h_{K'}(G) ≤ h_K(G)+(1−ϱ)⟨z,G⟩₊, so E w_K ≥ E w_{K'}−(1−ϱ)α. It remains to show
 E w_{K'} ≥ (1−ϱ)α+(α+c_*)ϱcos θ−(c_*−α)cos ϑ.
The right side is affine in ϱ. For ϱ = 0 it is ≤ α, while the left side is ≥ 2α. Let ϱ = 1. If θ ≥ ϑ, the right side is ≤ 2αcos ϑ ≤ 2α. If χ := ϑ−θ > 0: every p_j has an angle ≥ ϑ with −e, hence ≥ χ with −z, and k_z ≤ cos χ. With c_1 > α and Step 4 the difference of the two sides is at least
 (α+c_*)(1−cos θ)+(c_1−c_*)(1−cos χ)−(c_*−α)(cos χ−cos(χ+θ)).
Let S = sin(θ/2), Q = sin(χ/2). Then cos χ−cos(χ+θ) = 2S·sin(χ+θ/2) ≤ 2S(2Q+S), and the expression is ≥ 2[2αS²+(c_1−c_*)Q²−2(c_*−α)SQ] ≥ 0, because (c_*−α)² < 0.0619 < 0.0630 < 2α(c_1−c_*). ∎

**2.2 End of the proof.** Let d ≥ 12 and η = 0.085. κ = (d−2)/(2dα) increases with d and κ ≥ 0.52221, so κ(1−η)c_* > ½, and Lemma C gives κ(1−η)D ≥ ½(h−k) if h > k.

*Case A: κηD ≥ q_m/(d−1).* By 1.3 (scaled by b) c_e−((d−1)/d)b ≤ |K|/|∂K| < q_m/(d−1); the last inequality is strict since ∫P dx = ∫|ν'|dS < |∂K|. Adding the two estimates gives (7) (if h ≤ k, the first one is enough).

*Case B: κηD < q_m/(d−1).* I show c_e < ((d−1)/d)b; then (7) follows from ½(h−k) ≤ κ(1−η)D < κD, or from h ≤ k and D > 0. Scale b to 1. The arguments of 1.4–1.6 apply with D in place of 𝒢: for every β, D ≥ E J_+(|t|) ≥ E_nq(β)−α(1−β), and D ≥ 2E J⁰(|t|) = α(ℓ−1) by 1.2(b). Hence with y = 1/((d−1)κηE_n), u_1 = (E_n/α)(1−y)q_m:
 q(1−u)/q_m ≤ y+(1−y)u/u_1, L ≥ Λ'q_m, Λ' = (E_n/α)(1−y−1/(d−1)), Err ≤ c_nq_m^{d−1}μ', μ' = (2e_d−1)/(d−1)+1/(2d(d−1)κηα).
By (4) (with L ≤ (d−2)/(d−1)) N < 0 follows from ½Λ' > μ'. Λ' increases with d and μ' < (2e−1)/(d−1)+1/(2d(d−1)κηα), which decreases. For d = 12: E_11 = 3.2422…, y = 0.6317…, Λ' = 1.127…, and ½Λ' > 0.563 > 0.511 > (2e−1)/11+0.107. ∎

**2.3 The constant is best possible.** K_ε = conv({e,−e}∪{(1−ε²)^{1/2}e+y: y ⊥ e, |y| ≤ ε}): o = 0, R = 1, w̄ → 2γ_d, and c(∂K_ε) → (2(d−1)/d−1)e = ((d−2)/d)e (the part near e has relative area O(ε), the rest is a thin cone with apex −e).

**Verdict S4: PROVED** for all d ≥ 12 (no computer).

## 3. S3 (d = 3): proof

**3.0 Setting.** o = 0, R = 1; contact points p_j ∈ K, |p_j| = 1, weights λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0. g = c(K) ≠ 0, r = |g|, v = g/r; the height of x is ⟨x,v⟩. For d = 3 we have E|G| = 2α, so M := w̄(K) = E h_K(G)/α, for every choice of the origin; a planar convex set F ⊂ R³ has w̄(F) = ¼per(F). Suppose that S3 is false: **M ≤ 2r**.
(a) *r > ½.* For real numbers a_j with Σλ_ja_j = 0 we have max a_j − min a_j ≥ 2Σλ_j|a_j|; as ∫|⟨p,θ⟩|dσ = ½, w̄(conv{p_j}) ≥ 1, and M > 1, because K has interior points.
(b) *r < c_3 < 0.5971* (Theorem "centroid and circumcentre", part (a), of sheet N121, d = 3).
(c) *t := −min_j⟨p_j,v⟩ satisfies 16r²+2(1+3t)r ≤ 8*, i.e. t ≤ t(r) := (4−8r²−r)/(3r). (This is (e:gt) of the sheet. Proof: let A = d(d+2)Cov for the uniform distribution on K. Polar coordinates about p ∈ K and Jensen's inequality give ⟨Aw,w⟩ ≥ ⟨p−g,w⟩². If |p| = 1, then a ray p+ρϑ leaves K at R(ϑ) ≤ −2⟨p,ϑ⟩, and this gives tr A ≤ d²−d(d+2)r²+2d⟨g,p⟩. The vectors w_j = (p_j−v)/(1−⟨p_j,v⟩)^{1/2}, p_j ≠ v, satisfy Σλ_jw_j⊗w_j ≤ I and ⟨p_j−g,w_j⟩² = (1+r)²(1−⟨p_j,v⟩). So (1+r)² ≤ Σλ_j⟨Aw_j,w_j⟩ ≤ tr A; take p with ⟨p,v⟩ = −t.)
Note 1−t(r) = (4/3)(2r−1)(1+1/r).

**3.1 Planar lemma.** Let F ⊂ {(ξ,η): η ≥ 0} be convex and compact with interior points, let F ∩ {η = 0} contain a segment of length 2ℓ > 0, and ∫_Fη² ≥ y∫_Fη, y > 0. If (u_k,q_k) is one of the pairs (0.6, 1.855), (0.8, 1.83), (1.05, 1.80), (1.5, 1.76), (2, 1.70), (3.4, 1.6), (∞, 4/3) and y ≤ u_kℓ, then
 (P) ¼per(F) ≥ ½ℓ+½(ℓ²+q_k²y²)^{1/2}.
*Proof.* Scale to y = 1. Steiner symmetrization with respect to the η-axis gives F = {|ξ| ≤ k(η), 0 ≤ η ≤ H}, k concave, k(0) ≥ ℓ; the perimeter does not increase. As k(η)/η is nonincreasing, Chebyshev's inequality gives ∫η²k ≤ ¾H∫ηk; so H ≥ e_1 := 4/3. ½per(F) = k(0)+k(H)+∫_0^H(1+k'²)^{1/2}dη.
(i) Let k_1 be the linear interpolation of k on [0,e_1]. Then ∫_0^{e_1}η(η−1)(k−k_1)dη = ∫Ψ d(k−k_1)' ≤ 0 with Ψ = (η/12)(4/3−η)²(2/3+η) ≥ 0, Ψ'' = η(η−1), Ψ(0) = Ψ(e_1) = 0. Moreover ∫_0^{e_1}η(η−1)dη = −8/81 and ∫_0^{e_1}η²(η−1)dη = 0. So ∫_Fη(η−1) ≥ 0 implies ∫_{e_1}^Hη(η−1)k dη ≥ (8/81)k(0).
(ii) Let 𝖦(h) = ∫_{e_1}^hη(η−1)dη, g = 8/(81𝖦(H)), 0 ≤ θ ≤ π/2 and σ(η) = cos θ+(1−cos θ)𝖦(η)/𝖦(H) on [e_1,H]. From (1+k'²)^{1/2} ≥ (1−σ²)^{1/2}−σk', σ(H) = 1, partial integration and (i): k(H)+∫_{e_1}^H(1+k'²)^{1/2} ≥ k(e_1)cos θ+(1−cos θ)g k(0)+∫_{e_1}^H(1−σ²)^{1/2}dη, and (1−σ²)^{1/2} ≥ sin θ·(1−𝖦(η)/𝖦(H))^{1/2}. On [0,e_1] the length is at least e_1sin θ+(k(0)−k(e_1))cos θ. Let I = I(H) = ∫_{e_1}^H(1−𝖦(η)/𝖦(H))^{1/2}dη, E = e_1+I. Together, for all θ,
 ½per(F) ≥ ℓ(1+g)+ℓ(1−g)cos θ+E sin θ.
(iii) If g ≤ 1, the best θ gives ½per(F) ≥ ℓ(1+g)+(ℓ²(1−g)²+E²)^{1/2}; this is ≥ ℓ+(ℓ²+q²)^{1/2} if and only if E² ≥ q²(1−λg), λ = 2/(1+(1+q²/ℓ²)^{1/2}). If g ≥ 1, take θ = π/2: ½per(F) ≥ 2ℓ+E ≥ ℓ+(ℓ²+q²)^{1/2} if 16/9+(8/3)ℓ ≥ q²; this holds for all pairs with ℓ ≥ 1/u_k. For q = 4/3 both cases are clear, since E ≥ 4/3. Now g(H) = 1 for H = 3/2, and g decreases. As 𝖦 is convex, I ≥ (2/3)(H−e_1), so E ≥ q for H ≥ 2.2. For 3/2 ≤ H ≤ 2.2 I(H) increases (𝖦(e_1+sh)/𝖦(e_1+h) decreases in h, because 𝖦(e_1+h) is a cubic polynomial in h with positive coefficients), so the inequality E(H)² ≥ q²(1−λg(H)), λ = λ(1/ℓ = u_k), follows from its values on a grid, with E taken at the left and g at the right end of each cell. File `s3_planar_table.py` (7000 cells, lower Riemann sums for I): the difference is ≥ 0.0074 for all pairs. With interval arithmetic (outward rounding, `iv.h`, `s3_iv.cpp`, 3500 cells): ≥ 0.0072. ∎

**3.2 The chord.** Let −av, a ≥ 0, be the last point of {−sv: s ≥ 0} in T = conv{p_j}. By Carathéodory's theorem in a face of T, o' := −av is a convex combination of at most three affinely independent contact points. One point: then −v is a contact point, t = 1, and r ≤ ½ by (c), a contradiction. *Three points:* let Δ be their triangle (o' is an interior point of it relative to its plane), C ≤ π/3 its smallest angle, P_C the vertex with this angle, P_A,P_B the other two. The line L through P_C and o' meets [P_A,P_B] in q and the unit sphere in P_C and q*. Let e = (P_C−o')/|P_C−o'|, D = |q−q*|, γ ∈ [0,π/2) with sin γ = dist(0,L), and β ∈ [0,π/2] with sin β = |⟨e,v⟩|. Then |P_C−q*| = 2cos γ and sin γ = a cos β; in particular β+γ ≤ π/2. *Two points* P_C,P_A: the same with q = q* = P_A, D = 0, C = 0.
The lower end of the chord [q*,P_C] has the height −sin(β+γ). P_C and q belong to T and have heights ≥ −t(r). So −sin(β+γ)+D sin β ≥ −t(r) (without the term with D if P_C is the lower end), and as sin β ≤ sin(β+γ):
 (H) sin(β+γ) ≤ 𝖳 := min{1, t(r)/(1−D)}  (D ≤ ½ by 3.3).

**3.3 The triangle.** Let R_Δ ≤ 1 be the radius of the circle through P_A,P_B,P_C; it contains q*. Let x = ∠q*P_CP_A, z = ∠q*P_CP_B, x+z = C. As the angles at P_A and P_B in the triangles P_Cq*P_A and P_Cq*P_B have the sum π, there is ε with ∠P_Cq*P_A = π/2−x−ε, ∠P_Cq*P_B = π/2−z+ε and cos γ = R_Δcos ε, so |ε| ≤ γ. The law of sines: |P_CP_A| = 2R_Δcos(x+ε), |P_CP_B| = 2R_Δcos(z−ε), |P_AP_B| = 2R_Δsin C, |P_Aq*| = 2R_Δsin x, |P_Bq*| = 2R_Δsin z. The angles of Δ at P_A,P_B are π/2−(z−ε), π/2−(x+ε). Put φ = |(x−z)/2+ε|. Then {|x+ε|,|z−ε|} has the maximum C/2+φ, and since C is the smallest angle and |x−z| ≤ C:
 (8) C/2+φ ≤ π/2−C, φ ≤ C/2+γ.
*(B3)* M ≥ w̄(Δ) = ¼per(Δ) = ½R_Δ(sin C+2cos(C/2)cos φ) ≥ ½cos γ·(sin C+2cos(C/2)cos φ).
*The number μ := D/|q−P_C|.* D|q−P_C| = |q−P_A||q−P_B|, and the law of sines in P_CP_Aq, P_CP_Bq gives
 μ = sin x sin z/(cos(x+ε)cos(z−ε)) = (cos(x−z)−cos C)/(cos C+cos 2φ) ≤ μ̄ := (cos 2(φ−γ)₊−cos C)/(cos C+cos 2φ),
because |x−z| ≥ 2(φ−γ). Also μ ≤ sin²(C/2)/sin²C ≤ 1/3, as cos(x+ε), cos(z−ε) are the sines of the angles at P_B, P_A. Finally |q−P_C| = 2cos γ/(1+μ), D = 2cos γ·μ/(1+μ) ≤ ½.

**3.4 The sections.** For unit vectors ω ⊥ e let K_ω = {(ξ,η): η ≥ 0, o'+ξe+ηω ∈ K}. Cylindrical coordinates about L: ∫_K(x−o')dx = ∫dω∫_{K_ω}(ξe+ηω)η dξdη. The part of g−o' = (r+a)v that is orthogonal to e has the length Y_0 := (r+a)cos β = r cos β+sin γ. Hence there is an ω such that F := K_ω has interior points and ∫_Fη² ≥ Y_0∫_Fη. By (H), β ≤ β_0−γ with β_0 = arcsin 𝖳 (if sin γ > 𝖳, this is a contradiction), so
 Y_0 ≥ Y_1 := r cos(β_0−γ)+sin γ = r(cos γ(1−𝖳²)^{1/2}+𝖳 sin γ)+sin γ.
F ∩ {η = 0} contains the segment [q,P_C] of length 2cos γ/(1+μ). So M ≥ w̄(F) = ¼per(F) and (P) give a lower bound for M:
*(B2)* (P) with 2ℓ = 2cos γ/(1+μ), y = Y_1.

**3.5 The third contact point pays for the full chord.** Let F' = conv(F∪{q*}). *Claim:* M ≥ w̄(F')−γ³/24.
*Proof.* Take o' as origin. Let X̃ = −⟨e,G⟩, Y = ⟨ω,G⟩, B = |q*−o'|X̃, A = max(⟨P_A−o',G⟩,⟨P_B−o',G⟩). Then h_K ≥ max(A,h_F), h_{F'} = max(h_F,B). If X̃ ≤ 0, then B ≤ 0 ≤ h_F and h_{F'} = h_F. If X̃ > 0, then h_K−h_{F'} ≥ max(A,h_F)−max(h_F,B), and this is ≥ −(B−A)₊, and also ≥ (A−B)₊−(B−A)₊−(h_F−B)₊. Use the second bound for Y < 0 and the first one for Y ≥ 0:
 α(M−w̄(F')) ≥ E[(A−B)₊; X̃>0, Y<0] − E[(B−A)₊; X̃>0] − E[(h_F−B)₊; X̃>0, Y<0].
*Third term.* F lies in the half disc {η ≥ 0} of the section of the unit ball by the plane of L and ω. This disc has the chord [q*,P_C]; its radius is R' = cos γ/cos ε', where tan ε' = κ/cos γ and κ ≤ sin γ is the distance from L to its centre in the direction ω. If κ ≤ 0, then h_F ≤ B for X̃>0, Y<0. If κ > 0, write (X̃,Y) = ϱ(cos ζ,−sin ζ); then h_F−B ≤ R'ϱ(1−cos(ε'−ζ)) for ζ < ε' and ≤ 0 for ζ ≥ ε'. As Eϱ = (π/2)^{1/2}, Eϱ/(2πα) = ¼ and 0 ≤ ε' ≤ γ, the third term is ≤ (α/4)R'(ε'−sin ε') ≤ (α/4)(γ−sin γ) ≤ αγ³/24.
*First and second term.* Let u ⊥ e be the unit vector in the plane of Δ on the side of P_A, Z = ⟨u,G⟩ and (X̃,Z) = R(cos ψ,sin ψ). By 3.3 P_A−q* = 2R_Δsin x·(sin θ_A e+cos θ_A u), P_B−q* = 2R_Δsin z·(sin θ_B e−cos θ_B u) with θ_A = x+ε, θ_B = z−ε. Hence
 A−B = 2R_ΔR·max{sin x sin(ψ−θ_A), −sin z sin(ψ+θ_B)}.
For the second term only −θ_B < ψ < θ_A matters; with ψ = −θ_B+s the integral is ∫_0^C min{sin x sin(C−s), sin z sin s}ds = sin x+sin z−sin C (the two functions are equal at s = x). So the second term is ≤ (α/4)·2R_Δ(sin x+sin z−sin C).
For the first term let m' = min(x,z), m = max(x,z), θ_m = C/2+φ = max(|θ_A|,|θ_B|) ≤ π/2−C by (8). For ζ,s ≥ 0 and |θ| ≤ θ_m: ζcos θ−s sin θ ≥ ζcos θ_m−s sin θ_m. So on X̃ > 0 we have (A−B)₊ ≥ Q₊, Q := 2R_Δsin m'·(|Z|cos θ_m−X̃ sin θ_m), for Z > 0 (use P_A) and for Z < 0 (use P_B). Given X̃ and |Z|, the event Y < 0 has probability ½, because (X̃,Y) and (X̃,−Y) have the same law if Z and ⟨n,G⟩ (n normal to Δ) change their signs together. So the first term is ≥ ½E[Q₊; X̃>0] = (α/4)·2R_Δsin m'·(1−sin θ_m).
As sin θ_m ≤ cos C, the first minus the second term is at least (α/2)R_Δ times
 sin C−sin m−sin m'cos C = sin m'(cos m−cos C)−sin m(1−cos m') = 2sin²(m'/2)·(2cos(m'/2)sin((C+m)/2)−sin m) ≥ 0,
since m ≤ (C+m)/2 ≤ π/3 and 2cos(m'/2) ≥ 1. ∎

**3.6 The centroid of F'.** *Claim:* ∫_{F'}η² ≥ y'∫_{F'}η with y' := Y_0/(1+0.3516μ).
*Proof.* Let H = max_Fη, Q = (ξ_Q,η_Q) ∈ F the contact point of the upper tangent from q* to F. F'∖F lies in the triangle τ = (q*,q,Q): a ray from q* that meets F' enters τ and leaves it through [q,Q] ⊂ F, and after that it stays in F up to its last point in F'. The width of τ at the height η is D(1−η/η_Q) ≤ D(1−η/H). So ∫_{F'∖F}η(η−y') ≥ −D∫_0^{y'}η(y'−η)(1−η/H)dη = −D(y'³/6−y'⁴/(12H)). F contains a triangle with base |q−P_C| and height H, so ∫_Fη(η−y') ≥ (Y_0−y')∫_Fη ≥ (Y_0−y')|q−P_C|H²/6. With s = y'/H ≤ ¾ (3.1) the sum is ≥ 0 if Y_0−y' ≥ μy's²(1−s/2), and s²(1−s/2) ≤ 0.3516. ∎
F' has the base [q*,P_C] of length 2cos γ. By 3.5, 3.6 and (P):
*(B1)* M ≥ m−γ³/24, m = right side of (P) with ℓ = cos γ, y = Y_1/(1+0.3516μ).

**3.7 The end.** All three lower bounds decrease when μ is replaced by μ̄' := min(μ̄,1/3) (also inside 𝖳). So M ≤ 2r is refuted by the
*Finite statement.* For ½ < r ≤ 0.5971, 0 ≤ γ < π/2, 0 ≤ C ≤ π/3, 0 ≤ φ ≤ min{C/2+γ,(π−3C)/2}: sin γ > 𝖳 or max(B1,B2,B3) > 2r.
*Proof.* Let c = cos γ, s = sin γ, ν = 2r−1.
(α) *c ≤ 0.42.* D ≤ c/2, so s ≤ 𝖳 gives 1−t(r) ≤ 1−s(1−c/2) ≤ 1−s+c/2, and 1−t(r) ≥ 3.565ν by 3.0(c). In (B2) ℓ ≥ ¾c; use q = 4/3 and Y_0 ≥ (1+r)s (β+γ ≤ π/2): M ≥ ⅜c+s+νs/3. So M−2r ≥ ⅜c−(1−s)−0.71ν ≥ ⅜c−(1−s)−0.2(1−s+c/2) = 0.275c−1.2(1−s) ≥ c(0.275−0.64c) > 0, as 1−s = c²/(1+s) and s > 0.9.
(β) *r ≤ 0.505, γ ≤ 0.1, C ≤ 0.1.* Suppose M ≤ 1+ν. (B3) and φ ≤ C/2+γ give sin C ≤ (2+2ν)/c−cos γ−cos(C+γ), hence C ≤ 2.36ν+2.4γ² ≤ 0.048; μ̄ ≤ 0.2542C², D ≤ 2μ̄ ≤ 0.057ν+0.058γ². As 1−t(r) ≥ 3.973ν, 1−𝖳 ≥ 3.9ν−0.058γ². Y_1 decreases in 𝖳, so Y_1² ≥ r²c²(1−𝖳²)+s²(1+r𝖳)² ≥ 1.89ν+2.15γ², also after division by (1+0.3516μ̄)². With q = 1.855, W = q²y² ≥ 6.5ν+7.39γ² (use this value; it is < 0.14): B1 ≥ c+0.2411W−γ³/24 ≥ 1−γ²/2+1.56ν+1.77γ² > 1+ν, a contradiction.
(γ) *The rest* (c ≥ 0.42, outside the set in (β)): file `s3_cover.py`. The set is covered by 82088 boxes; on each box the bounds B1, B2, B3 are evaluated at the unfavourable corners (they are monotone in each of the quantities c, s, 𝖳, μ̄', r, C, φ), and max(B1,B2,B3)−2r > 10^{−7} or sin γ > 𝖳+10^{−7} holds; the rounding errors are below 10^{−12}. The same covering with interval arithmetic (outward rounding): `s3_iv.cpp`, 82088 boxes, no exception. ∎

**3.8 The constant ½ is best possible.** K_ε = conv({e,−e}∪{(1−ε²)^{1/2}e+y: y ⊥ e, |y| ≤ ε}): o = 0, w̄ → 1, and K_ε is a thin cone with apex −e up to a part of relative volume O(ε), so |c(K_ε)| → 2·¾−1 = ½.

**Verdict S3: PROVED** (level 1). It uses the sheet's theorem |g−o| < c_3R, the elementary finite table in 3.1 and the covering in 3.7.

## 4. d = 5 and d = 4: |s−c(∂K)| < ((d−2)/(2dγ_d))w̄ (constants 4/5 and 3π/16)

**4.0 Notation.** As in Section 1 with b = 1, n = d−1, S = |∂K|, N = ∫_{∂K}(1−d(1−x_e))dS, w(x) = d(1−x)−1, x_1 = 1−1/d. The claim is D := (d−1)/d+𝒢−c_e > 0, and D = 𝒢−N/(dS). Let ϖ = α/2−κ; ϖ = 0.022948… for d = 5 and 0.085614… for d = 4 (for d ≥ 6 it is negative). So the part of 𝒢 with J_− can be negative; this is the new difficulty.

**4.1 First bound for N (all d ≥ 3).** *Claim:*
 (9) N ≤ −∫_0^1wP dx+d∫_{x_1}^1(2y^{−n}−1)a(y)dy+(ℓ−1)d∫_{x_1}^1(x−x_1)P dx.
*Proof.* N = ∫(1−d(1−x_e))|ν'|dS+∫(1−d(1−x_e))(1−|ν'|)dS. The first integral is −∫wP. In the second one the part x_e < x_1 is ≤ 0, and for x_e > x_1 the weight is d∫_{x_1}^{x_e}dy; so it is ≤ d∫_{x_1}^1T(y)dy with T(y) = ∫_{∂K∩{x_e>y}}(1−|ν'|)dS. The argument of 1.4 with y instead of x_1 gives T(y) ≤ (ℓ−1)∫_y^1P dx+2|Ω_y|−a(y) and |Ω_y| ≤ y^{−n}a(y). ∎

**4.2 Second bound (averaging, all d ≥ 3).** Inequality (2) holds in every direction θ: c_θ+h(−θ) ≤ ((d−1)/d)(h(θ)+h(−θ))+|K|/S, c_θ = ⟨c(∂K),θ⟩, h = h_K. Multiply by θ_e⁺ and integrate over the sphere. As ∫θ_e⁺θ dσ = e/(2d) and ∫θ_e⁺dσ = γ_d/2,
 c_e ≤ 2∫θ_e⁺((d−1)h(θ)−h(−θ))dσ+dγ_d|K|/S = (1/d)E[|t|((d−1)H(|t|)−H(−|t|))]+dγ_d|K|/S.
With H(τ) = τ+J_+(τ), H(−τ) = J_−(τ) and (1) this is
 (10) D ≥ ((d−2)/(2d))E[(J_+(|t|)+J_−(|t|))(1/α−|t|)]−dγ_d|K|/S.
(No assumption on K; the term with J_− is favourable, because J_− and 1/α−|t| decrease and E(1/α−|t|) = 1/α−α > 0.)

**4.3 Combination.** Let c_A = (d−2)/(2d²γ_d), π_0 = ϖ/(c_A(1/α−α)); π_0 = 0.31492… (d = 5), 1.27653… (d = 4). Add D = 𝒢−N/(dS) and (10) multiplied by π_0/(dγ_d):
 (1+π_0/(dγ_d))D ≥ X+E[J_−(|t|)W_−(|t|)]−N/(dS)−π_0|K|/S,
 X := E[J_+(|t|)W_+(|t|)], W_± = κ±½|t|+π_0c_A(1/α−|t|).
W_− is decreasing with mean 0, so E[J_−W_−] ≥ 0. W_+ = A_0+A_1|t| with A_0 = κ+π_0c_A/α, A_1 = ½−π_0c_A: (0.43914…, 0.44961…) for d = 5 and (0.54893…, 0.31201…) for d = 4. Use S ≥ ∫P dx = c_n∫q^{n−1}, (F2) and (9). With c(x) = (2x^{−n}−1)1_{x>x_1}:
 (11) (dS/c_n)(1+π_0/(dγ_d))D ≥ ∫_0^1q^{n−1}{dX+w−(d/n)(c+π_0)q}dx−(ℓ−1)d∫_{x_1}^1(x−x_1)q^{n−1}dx.

**4.4 The tilt.** By 1.2(b) X ≥ A_0E J⁰(|t|) = ½A_0α(ℓ−1). Let τ_d = n∫_{x_1}^1(x−x_1)x^{n−1}dx (0.06553…, 0.07910…) and λ = 1−2τ_d/(αA_0) (0.62592…, 0.63879…). Write X = λX+(1−λ)X in (11). Then (1−λ)X ≥ τ_d(ℓ−1), and ∫_0^1q^{n−1}(τ_d−(x−x_1)⁺)dx ≥ 0: the bracket changes its sign once from + to −, (q/x)^{n−1} is nonincreasing (q is concave, q(0) ≥ 0), and ∫_0^1x^{n−1}(τ_d−(x−x_1)⁺)dx = 0. So D > 0 follows from
 (12) 𝓣 := ∫_0^1q^{n−1}{λdX+w−(d/n)(c+π_0)q}dx > 0.

**4.5 Two parameters.** Let ϱ = q(x_1)/x_1 > 0. Since q is concave and ≥ 0,
 ϱx ≤ q(x) ≤ ϱ(d−1)(1−x) for x ≤ x_1, ϱ(d−1)(1−x) ≤ q(x) ≤ ϱx for x ≥ x_1.
Moreover, for 0 < u ≤ 1 the top point (1,y_0) and the section A(1−u) give J_+(τ) ≥ E max{h_{A(1−u)}(G')−τu, ⟨y_0,G'⟩} = E(h_{A(1−u)−y_0}(G')−τu)₊. For fixed |G'| the mean of h_{A(1−u)−y_0}(G') over the directions is |G'|ω(1−u) ≥ |G'|q(1−u); Jensen's inequality gives
 (13) X ≥ uΓ(q(1−u)/u), Γ(s) = E[(s|G'|−|t|)₊(A_0+A_1|t|)].
Γ is convex, increasing, Γ(0) = 0, Γ(s) ≤ A_∞s with A_∞ = (A_0+A_1α)E_n (1.5000 and 1.2733). In polar coordinates of the (|t|,|G'|)-plane Γ is an explicit elementary function: with p = arctan s and k = 1/∫_0^{π/2}cos^{n−1},
 Γ(s) = k∫_0^p(s cos ψ−sin ψ)(A_0E_d+A_1d sin ψ)cos^{n−1}ψ dψ.
Let χ = X/ϱ, q̂ = q/ϱ. Then q̂(1−u) ≤ V(u) := (u/ϱ)Γ^{−1}(χϱ/u). V increases in u and χ and decreases in ϱ, since Γ(s)/s increases. As ∫_0^1wx^{n−1}dx = 0,
 𝓣/ϱ^n = ∫_0^1[q̂^{n−1}(λdχ−(d/n)(c+π_0)q̂)+(q̂^{n−1}−x^{n−1})w/ϱ]dx.
In the second term both factors are ≥ 0 on [0,x_1] and ≤ 0 on [x_1,1]. For fixed x the integrand is a function z^{n−1}(k_1−k_2z)+const of z = q̂(x), k_2 > 0; on an interval its minimum is attained at an end point. So 𝓣/ϱ^n ≥ T̂(ϱ,χ) := the integral of the minimum over z ∈ [x, min{(d−1)(1−x),V(1−x)}] (x ≤ x_1), z ∈ [(d−1)(1−x), min{x,V(1−x)}] (x ≥ x_1). If one of these intervals is empty, then (ϱ,χ) does not occur.

**4.6 Finite statement.** *For d = 4 and d = 5: T̂(ϱ,χ) > 0 for all ϱ > 0, χ ≥ 0 for which the intervals are not empty.*
*Verification.* If χ ≥ (d−1)A_∞, then V(u) ≥ χ/A_∞ ≥ d−1 for all u, so V is not active and T̂ increases with χ. So χ ∈ [0,(d−1)A_∞] is enough. File `s2_d45_cover.py`: cells in ϱ (geometric, [0.002,100], and the two end cells (0,0.002] and [100,∞)) and in χ. On each cell a lower Riemann sum for T̂ is computed with all monotone quantities at the unfavourable end (V at the largest χ and u and the smallest ϱ; w/ϱ, χ in the first bracket, c, x at the bad ends). For ϱ → 0 the top layer is written in the variable u/ϱ, in which V does not depend on ϱ; for ϱ → ∞ the terms with 1/ϱ are ≥ 0 and are omitted. Cells are bisected in χ until the lower bound exceeds 10^{−7} or an interval is empty. Result: d = 5: 402 ϱ-cells, 68340 cells, no exception, T̂ > 0.33; d = 4: 1502 ϱ-cells, 261788 cells, no exception. This was run twice: in double precision (rounding errors < 10^{−11}) and, as a second program, with interval arithmetic with outward rounding (`iv.h`, `s2_d45_iv.cpp`, `s2_d45_iv.out`); the numbers of cells are the same. ∎

So D > 0, and with b arbitrary by scaling this proves the inequality for d = 4 and d = 5. For d ≥ 6 see Section 1 (there π_0 = 0 is possible).

**4.7 Best possible.** The bodies K_ε of 1.8 work for every d ≥ 3: the quotient tends to ((d−1)/d−½)/γ_d = (d−2)/(2dγ_d); this is 4/5 for d = 5 and 3π/16 for d = 4.

**Verdict: d = 5 PROVED, d = 4 PROVED** (level 1, own proof; last step a covering in two parameters; for d = 5 the margin is large). Together with Section 1: the inequality with the constant (d−2)/(2dγ_d) holds for all d ≥ 4.

## 5. Statement 3 (Steiner point s and incentre i, 3 ≤ d ≤ 7): proof without a computer

**5.0 Notation.** For m ≥ 2 let dμ = dμ_m = c_m sin^{m−2}t dt on [0,π] (law of the angle between a random and a fixed unit vector of R^m); ∫cos²t dμ = 1/m. B(p,ϱ) is a ball. s(K) = E[h_K(G)G] does not depend on the dimension of the space. B(i,r) is a largest ball in K.

**5.1 Lemma A.** (a) *Let K ⊂ R^m, B(i,r) ⊂ K ⊂ B(o,1). Then |s(K)−i| ≤ E_m−r, with < if r > 0.* (b) *Let K ⊂ R^m, B(i,r) ⊂ K, diam K ≤ 1. Then |s(K)−i| ≤ E'_m−r, with < if r > 0.*
*Proof.* (a) Let i = 0, u a unit vector. The mean K̄ of all rotated copies of K about Ru (Minkowski mean) is a body of revolution with the same ⟨s,u⟩; it contains B(0,r) and lies in B(bu,1), b = ⟨o,u⟩ ≤ |o| ≤ 1−r. In the meridian half plane (X along u, Y ≥ 0) let g(t) be its support function in the direction (cos t,sin t), P(t) = (X(t),Y(t)) the contact point and Y_1 = g(π/2) = max Y ∈ [r,1]. Since s = ∫∇h dσ, ⟨s,u⟩ = ∫_0^πX(t)dμ. From X = g cos t−g'sin t, partial integration gives
 (14) ∫_0^{π/2}X dμ = m∫_0^{π/2}g cos t dμ−c_mY_1, ∫_{π/2}^πX dμ = m∫_{π/2}^πg cos t dμ+c_mY_1.
Let a = arcsin Y_1 and P_a = (b+cos a,sin a). For t < π/2 cos t > 0 and g(t) is at most the support function of the ball B(bu,1) cut by Y ≤ Y_1. For t > π/2 cos t < 0 and g(t) ≥ max(r, ⟨P_a,(cos t,sin t)⟩), because K̄ contains B(0,r) and a point (X_1,Y_1) with X_1 ≤ b+cos a. Both comparison bodies have the same value Y_1 at t = π/2. With (14) for K̄ and for them,
 ⟨s,u⟩ ≤ Φ(r,b,a) := m∫_0^πg_a(t)cos t dμ, g_a = b cos t+1 (t ≤ a), ⟨P_a,(cos t,sin t)⟩ (a ≤ t ≤ τ), r (t ≥ τ),
where τ ∈ [π/2,π] is the angle at which the last two expressions are equal. Φ increases with b, since ∂g_a/∂b = cos t for t < τ. So take b = 1−r. For fixed a the derivative of Φ(ϱ,1−ϱ,a) in ϱ ∈ [0,r] is −m(∫_0^τcos²t dμ+∫_τ^π|cos t|dμ) ≤ −m∫_0^πcos²t dμ = −1, with < for τ < π. For ϱ = 0 we have τ = (π+a)/2, and Φ(0,1,a) is the expression in the definition of E_m (use X instead of g again). This proves (a).
(b) If x ∈ K, then −rx/|x| ∈ K, so |x|+r ≤ 1 and K ⊂ B(0,1−r) (i = 0). K̄ has diameter ≤ 1, hence Y_1 ≤ ½. The same argument with the ball B(0,1−r) cut by Y ≤ Y_1 and the corner (X_c,Y_1), X_c = ((1−r)²−Y_1²)^{1/2}, gives ⟨s,u⟩ ≤ Φ'(r,Y_1). For fixed Y_1 and ϱ ∈ [0,r] we have ∂X_c/∂ϱ = −1/cos a ≤ −1 (sin a = Y_1/(1−ϱ)), so ∂g/∂ϱ is −1 for t < a, −cos t/cos a for a < t < τ, 1 for t > τ, and again ∂Φ'/∂ϱ ≤ −1. For ϱ = 0: sin a = Y_1 ≤ ½, a ≤ π/6, τ = a+π/2, and Φ'(0,Y_1) ≤ E'_m. ∎

**5.2 Lemma B (slab).** *Let K ⊂ R^d, B(i,r) ⊂ K, let w be the minimal width of K, n its direction, K' the projection of K to n^⊥ (origin i) and M' = max{⟨s(K'),u'⟩: u' ⊥ n, |u'| = 1}. If u = cos η u'+sin η n, 0 ≤ η ≤ π/2, then*
 ⟨s(K)−i,u⟩ ≤ cos η M'+(w/2π)(cos η−(π/2−η)sin η)+(w−r)sin η.
*Proof.* Let −z_1 ≤ ⟨x,n⟩ ≤ z_2 on K with z_1+z_2 = w; z_1,z_2 ≥ r. Write G = G'+gn and fix G',|g|. Put h' = h_{K'}(G'), p = h_K(G'+|g|n)−h', q = h_K(G'−|g|n)−h'. Then p ≤ z_2|g|, q ≤ z_1|g|, and p+q ≥ 0 by convexity. The mean of h_K(G)⟨G,u⟩ over the two signs of g is h'C+½[p(C+S)+q(C−S)], C = cos η⟨G',u'⟩, S = sin η|g|. If C ≥ S, the second term is ≤ ½|g|(wC+(z_2−z_1)S) = z_2|g|S+½w|g|(C−S). If C < S, then C−S < 0 and q ≥ −p give ≤ pS ≤ z_2|g|S. So E[h_K(G)⟨G,u⟩] ≤ cos η⟨s(K'),u'⟩+z_2sin η+½wE[|g|(C−S)₊], and in polar coordinates of the plane of (⟨G',u'⟩,g) the last mean is (2/π)∫_0^{π/2−η}sin ψ cos(ψ+η)dψ = (1/π)(cos η−(π/2−η)sin η). Finally z_2 = w−z_1 ≤ w−r. ∎

**5.3 The proof for the circumradius.** Let R = 1, u the direction of s−i. We may choose the sign of n so that u = cos η u'+sin η n with η ∈ [0,π/2].
*Large r.* By Lemma A(a) with m = d: |s−i| < E_d−r ≤ E_{d−1} if r ≥ E_d−E_{d−1}.
*Small r.* K' contains the (d−1)-ball B(i,r) and lies in a unit ball, so M' ≤ E_{d−1}−r by Lemma A(a) with m = d−1. By Steinhagen's theorem w ≤ c_dr, c_d = 2√d for odd d, 2(d+1)/√(d+2) for even d [P. Steinhagen, Abh. Math. Sem. Hamburg 1 (1922), 15–26]. The right side of Lemma B increases with w. With ϑ_d = 1−c_d/(2π) and η sin η ≤ (π/2)sin²η ≤ π(1−cos η),
 |s−i| ≤ (E_{d−1}−ϑ_dr)cos η+((¾c_d−1)r+(c_dr/2π)η)sin η ≤ c_dr/2+[(E_{d−1}−ϑ_dr−c_dr/2)²+(¾c_d−1)²r²]^{1/2},
and this is < E_{d−1} if
 (15) r < r_d := 2E_{d−1}ϑ_d/((¾c_d−1)²+ϑ_d²+ϑ_dc_d)
(then also c_dr/2 < E_{d−1}). So the theorem holds if E_d−E_{d−1} < r_d.

**5.4 The proof for the diameter.** The same with E'_m instead of E_m, Lemma A(b), diam K' ≤ diam K = 1: it is enough that E'_d−E'_{d−1} < r'_d := 2E'_{d−1}ϑ_d/((¾c_d−1)²+ϑ_d²+ϑ_dc_d).

| d | c_d | ϑ_d | E_{d−1} | E_d−E_{d−1} | r_d | E'_{d−1} | E'_d−E'_{d−1} | r'_d |
|---|---|---|---|---|---|---|---|---|
| 3 | 3.4641 | 0.4487 | 1.1153 | 0.0864 | 0.232 | 0.5922 | 0.0618 | 0.123 |
| 4 | 4.0825 | 0.3503 | 1.2017 | 0.0682 | 0.145 | 0.6540 | 0.0443 | 0.0789 |
| 5 | 4.4721 | 0.2882 | 1.2699 | 0.0555 | 0.105 | 0.6983 | 0.0330 | 0.0582 |
| 6 | 4.9497 | 0.2122 | 1.3254 | 0.0463 | 0.0665 | 0.7313 | 0.0254 | 0.0367 |
| 7 | 5.2915 | 0.1578 | 1.3717 | 0.0393 | 0.0447 | 0.7567 | 0.0203 | 0.0246 |

(E_7 = 1.4110, E'_7 = 0.7770. For d = 8 the condition fails, so this proof ends exactly at d = 7.) So both inequalities hold for 3 ≤ d ≤ 7. ∎

**5.5 The constants are best possible.** Let m = d−1, e a unit vector of R^m, a the maximum point in the definition of E_m, K_0 = conv({−e}∪{x ∈ B(0,1): ⟨x,e⟩ ≥ cos a}); then R(K_0) = 1 and |s(K_0)+e| = E_m by the computation in 5.1. Let K_{ε,δ} = {(x,z): x ∈ K_0, |z| ≤ ε(1−δ⟨x+e,e⟩)}, 0 < δ < ½. For fixed δ and ε → 0 the centres of all largest balls tend to −e: near −e there are balls of radius ε(1−O(ε)), and a ball with centre x has radius ≤ ε(1−δ⟨x+e,e⟩)(1+o(1)). Hence |s−i|/R → E_m. For the diameter take K_0 = conv({0}∪{x ∈ B(0,1): ∠(x,e) ≤ a}), a ≤ π/6, with diam K_0 = 1, and the thickness ε(1−δ⟨x,e⟩).

**Verdict Statement 3: PROVED** for 3 ≤ d ≤ 7, both constants (level 1, own proof; no computer except for the values of the constants).

## 6. S1 (d = 3): |s−c(∂K)| < w̄/3

**6.0 What is new.** Notation of Sections 1 and 4 with d = 3, b = 1: 𝒢 = w̄/3+s_e−2/3 (heights from the lowest point 0), D = 2/3+𝒢−c_e; the claim is D > 0. The method of Section 4 is too weak for d = 3 (there π_0 = 3.75…). But now the sections A(x) are planar, P(x) = 2πω(x), and ω is linear in the section; and (9) can be used in a sharper form. Let ω_n(x) = h_{A(x)}(n), n ∈ S¹; "avg" is the mean over n; ω = avg ω_n. ω_n is concave in x, ω_n(0) ≥ 0, ω_n(1) ≥ ⟨y_0,n⟩, where (1,y_0) is a highest point. Let y_0 = ηe_1, n_1 = ⟨n,e_1⟩, ℓ = (1+η²)^{1/2}.

**6.1 𝒢 in terms of ω_n.** Let Θ' = ½+π/12, ϖ' = ½−π/12 and for σ ≥ 0
 Γ_±(σ) = ∫_0^{σ/√(1+σ²)}(3v/2±1/3)(σ√(1−v²)−v)dv, Γ(z) = Γ_+(−z) (z ≤ 0), Γ(z) = −Γ_−(z) (z ≥ 0). Then
 (16) 𝒢 = avg{Θ'ω_n(1)−ϖ'ω_n(0)+∫_0^1Γ(ω_n'(x))dx}.
*Proof.* For a concave function φ on [0,1] sup_x(φ(x)−τ(1−x)) = φ(1)+∫(−φ'−τ)₊dx and sup_x(φ(x)−τx) = φ(0)+∫(φ'−τ)₊dx. Insert φ = |G'|ω_n (G' = |G'|n) in 𝒢 = E[J_+(κ+½|t|)+J_−(κ−½|t|)], κ = 1/(6α), and use polar coordinates in the (|t|,|G'|)-plane, |t| = Rv, |G'| = R√(1−v²). ∎ (Checked numerically for random tilted polytopes.)
*Facts used* (u = σ/√(1+σ²)): Γ_+' = ½(1−(1−u²)^{3/2})+(u√(1−u²)+arcsin u)/6 increases from 0 to Θ', Γ_+*(r) := sup_σ(rσ−Γ_+(σ)) = u³/2+u²/6 at r = Γ_+'(σ); 0 ≤ Γ_−'(σ) ≤ ϖ' for σ ≥ 0.832, Γ_−(σ) ≤ ϖ'(σ−σ_1)₊ with σ_1 = 0.832; −Γ_−' ≤ κ_0 = 0.0369 (maximum at u = 2/9); Γ'' = (3u/2+1/3)(1−u²)² for z < 0 and −(3u/2−1/3)(1−u²)² for z > 0, so Γ'' ≤ G_2 := 0.6619.

**6.2 The sharper inequality.** If 𝒢 ≥ 1/3, then D > 0, since c_e < 1. Let γ := 𝒢 < 1/3 and x_γ = 2/3+γ. N−3S𝒢 = ∫_{∂K}(3x_e−2−3γ)dS has a positive weight only for x_e > x_γ. As in 4.1:
 N−3S𝒢 ≤ ∫_0^1(3x−2−3γ)P dx+3∫_{x_γ}^1T(y)dy, T(y) ≤ 2π∫_y^1L_xdx+(2y^{−2}−1)a(y), L_x = (1/2π)∫((1+η²n_1²)^{1/2}−1)dP_x(n),
where P_x is the perimeter measure of A(x) (here (1+(s*+⟨y_0,n⟩)²)^{1/2} ≤ |s*|+(1+⟨y_0,n⟩²)^{1/2} is used for each n separately). So **D > 0 follows from**
 (18) V := ∫_0^1(2−3x+3γ)ω dx−(3/2)∫_{x_γ}^1(2x^{−2}−1)(a(x)/π)dx−3∫_{x_γ}^1(x−x_γ)L_xdx > 0.
*Range of the parameters.* 𝒢 > w̄/3−2/3, so w̄ < 3. K contains a segment of length ℓ and conv(0∪A(2/3)), so ℓ/2 < 3 and (π/3)ϱ < 3 with ϱ := ω(2/3)/(2/3): η < 5.92, ϱ < 2.865. Also 𝒢 ≥ E[(M−|t|)₊(κ+½|t|)]−(α/2−κ)M ≥ −0.073, M = E h_{K'}(G'), K' the projection of K to R² (J_− ≤ M, J_+(τ) ≥ (M−τ)₊).

**6.3 Decomposition.** Let A_1 = A(2/3)/(2/3), s_n = h_{A_1}(n), avg s_n = ϱ. Since 0 ∈ A(0): A(x) ⊂ xA_1 for x ≥ 2/3; in particular y_0 ∈ A_1. So f_n := s_n−ηn_1 ≥ 0, avg f_n = ϱ, and f_n ≤ πϱ (A_1−y_0 contains a segment of length f_n from 0, whose half mean width is f_n/π). Write
 ω_n(x) = s_nx+e_n(x) (x ≤ 2/3), ω_n(x) = s_nx−l_n(x) (x ≥ 2/3);
e_n is concave, e_n(0) ≥ 0, e_n(2/3) = 0, so e_n ≥ 0; l_n(2/3) = 0 and v_n := l_n' ≥ 0. Further ω(x) ≤ ϱx for x ≥ 2/3 and ω(x) ≤ 2ϱ(1−x) for x ≤ 2/3.
*Areas.* a(x)/π ≤ ω(x)² (isoperimetric). For x ≥ 2/3 this is ≤ ϱxω(x), and also a(x) ≤ x²|A_1|. In Fourier coefficients |A_1|/π = ϱ²−½Σ_k(k²−1)c_k² ≤ ϱ²−3avg(h_n−ϱ)² = 4ϱ²−3avg h_n², where h_n = ½(s_n+s_{−n}) = ½(f_n+f_{−n}) has only even harmonics. So for 0 ≤ θ ≤ 1, x ≥ 2/3: a(x)/π ≤ (1−θ)ϱx(ϱx−avg l_n(x))+θx²(4ϱ²−3avg h_n²).
*Tilt.* t ↦ (1+η²t)^{1/2}−1 is concave; its tangent at t = τ gives (1+η²n_1²)^{1/2}−1 ≤ A+Bn_1² with q = (1+τη²)^{1/2}, B = η²/(2q), A = q−1−Bτ, also for all smaller η. As ∫n_1²dP_x = ∫ω_n(x)(2−3n_1²)dn, we get L_x ≤ avg ω_n(x)(A+B(2−3n_1²)); for x < 2/3 use L_x ≤ (ℓ−1)ω(x).

**6.4 The dual bound.** Let m > 0, ξ ≥ 0 and C ∈ R be fixed. Add to V the terms m(𝒢−γ) = 0, −ξavg(ω_n(1)−ηn_1) ≤ 0 and C(avg f_n−ϱ) = 0; use (16) and 6.3. With C_2 = ∫_{x_γ}^1(2−x²)dx (γ ≥ 0; for γ < 0 with the lower limit 2/3), D_2 = 4∫_{x_γ}^{2/3}(2x^{−2}−1)(1−x)²dx (γ < 0, else 0), I_2 = ∫(x−x_γ)x dx over [max(x_γ,2/3),1], T_n = 6(ℓ−1)∫_{x_γ}^{2/3}(x−x_γ)(1−x)dx (γ < 0, else 0), b = (9/2)θC_2:
 (19) V ≥ (3/2)γϱ−(3/2)[(1+3θ)C_2+D_2]ϱ²−3Aϱ I_2−T_nϱ−mγ−Cϱ+avg{O_n(f_n)+Ch_n+bh_n²}, h_n = ½(f_n+f_{−n}),
 O_n(f) = m[Θ's−∫_{2/3}^1S(r_n(x),s)dx+(2/3)Γ(s)]+ψ_m(s)−ξf−3BI_2f(2−3n_1²), s = ηn_1+f,
where S(r,s) = sup_{v≥0}(rv−Γ(s−v)), r_n(x) = Θ'−(ξ+ℬ_n(x))/m,
 ℬ_n(x) = ∫_x^1{3(z−x_γ)+3(z−x_γ)₊(A+B(2−3n_1²))+(3/2)(1−θ)ϱ(2/z−z)1_{z>max(x_γ,2/3)}}dz (partial integration of the terms with l_n),
ψ_m(s) = inf_e{∫_0^{2/3}(2−3x+3γ)e dx−mϖ'e(0)−m∫_0^{2/3}(Γ(s)−Γ(s+e'))dx} over all concave e ≥ 0 with e(2/3) = 0. Here ξ is chosen so that ξ+ℬ_n ≥ 0 (then r_n ≤ Θ' and S < ∞); if 1+A−B > 0, ℬ_n is concave on [2/3,1] and ℬ_n(1) = 0, so ξ ≥ −min_nℬ_n(2/3) is enough.
Consequently V ≥ W := (first line of (19) without the mean) + avg_n min{½O_n(f)+½O_{−n}(f')+C(f+f')/2+b(f+f')²/4: 0 ≤ f,f' ≤ πϱ}.

**6.5 Bounds for S and ψ.** (S1) r ≤ −κ_0: S(r,s) = −Γ(s), because Γ' ≤ κ_0. (S2) −κ_0 ≤ r ≤ Θ': S(r,s) ≤ r₊s+Γ_+*(r₊)+ϖ'(s−σ_1)₊ (write z = s−v; for z ≤ 0 use −Γ(z) = −Γ_+(|z|), for z ≥ 0 use Γ_−(z) ≤ ϖ'(s−σ_1)₊).
(ψ) Let e have its maximum e* at x_e = (2/3)ζ. Then ∫_0^{2/3}(2−3x)e dx ≥ (2/9)(2−ζ)e* (tent function), and 3γ∫e ≥ γ̃e*, γ̃ = γ for γ ≥ 0, γ̃ = 2γ for γ < 0. On [0,x_e] Γ(s)−Γ(s+e') ≤ κ_s e', κ_s = ϖ' for s ≥ 0 and κ_s = max(ϖ',Γ_+'(|s|)) for s < 0; on [x_e,2/3] Jensen's inequality for the convex minorant of g_s(h) = Γ(s−h)−Γ(s), h ≥ 0, applies. Hence
 ψ_m(s) ≥ −m max_{0≤ζ<1}(2/3)(1−ζ)g_s*(κ_s−((2/9)(2−ζ)+γ̃)/m), g_s*(r) = sup_{h≥0}(rh−g_s(h));
 g_s*(r) = 0 for r ≤ −κ_0; for s ≥ 0, r > −κ_0: g_s*(r) ≤ r₊s−Γ_−(s)+max{Γ_+*(r₊), Γ_−(s)−r₊s, 0}; for s < 0: g_s*(r) = Γ_+*(r)−r|s|+Γ_+(|s|) if r ≥ Γ_+'(|s|), and 0 otherwise.

**6.6 Vertices are enough.** Take a box [ϱ',ϱ'']×[η',η'']×[γ',γ''] (γ'' ≤ 0 or γ' ≥ 0) and fixed multipliers m, ξ, θ, C. In (19) use A, B for η'' and x_{γ'} instead of x_γ in all terms with (x−x_γ)₊(A+B…), T_n (upper bounds of the tilt loss), 1_{z>max(x_{γ''},2/3)} in the last term of ℬ_n (a smaller gain), and the range 0 ≤ f ≤ πϱ''. For given data (f_n,v_n,e_n) of K the right side of (19), before the infimum is taken, is a function ℰ(ϱ,η,γ) with:
• ℰ is concave in γ: C_2 and D_2 are convex in γ, and the factor of −(3/2)C_2 is (1+3θ)ϱ²−3θavg h_n² ≥ 0, since avg h_n² ≤ (4/3)ϱ² by |A_1| ≥ 0; all other terms are affine in γ.
• ℰ is concave in ϱ (quadratic with a negative leading term, if the data are kept fixed).
• In η only s = ±ηn_1+f_n depends on η; as Γ'' ≤ G_2, the second derivative is ≤ ½G_2m.
(Order: first γ at the true ϱ, then ϱ, then η.) So V ≥ min over the 8 vertices of (inf over all data at the vertex) − G_2m(η''−η')²/16. In the same way the infimum over the data for a direction n is, as a function of y = |n_1|, semiconcave: its second derivative is ≤ c_y = G_2mη²+18B I_2πϱ''; so linear interpolation between nodes y_j is a lower bound up to c_y(Δy)²/8. In f, f' the same holds with the constants G_2m/2+b/2 for each variable (grid width δ: error (G_2m+b)δ²/8).

**6.7 Thin bodies, ϱ ≤ 0.002 (by hand).** Then ω ≤ 2ϱ, and 0 ≤ ω_n(x)−xηn_1 ≤ πω(x) ≤ 2πϱ. Suppose D ≤ 0.
(i) ℓ−1 ≥ 0.42. K contains the segment σ_0 = [0,(1,y_0)], w̄(σ_0)/3+s_e(σ_0)−2/3 = (ℓ−1)/6, and 0 ≤ h_K−h_{σ_0} ≤ 2πϱ|G'|; so 𝒢 ≥ (ℓ−1)/6−2πϱE[t⁻|G'|] = (ℓ−1)/6−πϱ. By 6.2 with γ replaced by 0, N ≤ 2π(0.6482ϱ²+0.14815(ℓ−1)ϱ) (∫(2−3x)ω ≥ 0 since ω is concave and ≥ 0), and 3S ≥ 6π∫ω ≥ 2πϱ. Hence D ≥ (ℓ−1)(1/6−0.14815)−(π+0.6482)ϱ ≥ 0.00777−0.00759 > 0.
(ii) ℓ−1 ≤ 0.42, i.e. η ≤ 1.0085. As in (i) 𝒢 ≤ N/(3S) gives −0.0063 ≤ γ ≤ 0.0635. Take m = (3/2)ϱ; then the terms with γϱ cancel. From (18), 6.3 (L_x ≤ (ℓ−1)ω, a ≤ πω²), (16):
 V ≥ m𝒢+∫_0^{2/3}(2−3x+3γ)ē dx+∫_{2/3}^1(3x−2−3γ)l̄ dx−0.6682ϱ²−0.1535(ℓ−1)ϱ
(ē, l̄ = means of e_n, l_n; the small additions are for γ < 0). *e_n:* gain ≥ 0.2 max e_n, loss in m𝒢 ≤ 0.8m max e_n ≤ 0.0024 max e_n. *l_n:* ∫_x^1(3z−2−3γ)dz ≥ 0.8095u−1.5u² ≥ 0, u = 1−x. So (S1), (S2) apply with r = Θ'−∫_x^1(…)/m; r ≥ −κ_0 only for u ≤ 1.489ϱ, and there the integral is ≥ 0.805u. With Q = ∫_0^{Θ'}Γ_+*(r)dr = 3π/128+1/18+π/288 = 0.140095 the loss of the top layer is ≤ (m²/0.805)(½Θ'²ϱ+Q) ≤ 0.3933ϱ². *Tilt:* avg Γ(ηn_1) = (ℓ−1)/6 (this is (16) for σ_0), and Γ(ηn_1+f_n) ≥ Γ(ηn_1)−f_nΓ_+'(η+πϱ) ≥ Γ(ηn_1)−0.662(η+0.0063)f_n; also (s_n−σ_1)₊ ≤ 0.183, and it is 0 for η ≤ 0.825. Since mΘ'ϱ = 1.1427ϱ²,
 V/ϱ² ≥ 1.1427−0.3933−0.6682+0.0957(ℓ−1)/ϱ−0.993(η+0.0063)−0.098·1_{η>0.825},
and ℓ−1 ≥ 0.413η², 1/ϱ ≥ 500: V/ϱ² ≥ 0.0749+19.7η²−0.993η−0.098·1_{η>0.825} > 0. So V > 0, a contradiction. ∎

**6.8 Finite statement.** *For every (ϱ,η,γ) ∈ [0.002,2.87]×[0,5.93]×[−0.073,1/3] with γ ≥ max{(π/3)ϱ,ℓ/2}/3−2/3 there are multipliers m > 0, ξ ≥ 0, θ ∈ [0,1], τ, C for which the lower bound W of 6.4–6.6 is > 0.*
*Verification.* File `s1_cover.cpp`. The set is covered by boxes; for each box the program chooses multipliers at the centre (heuristically) and evaluates the lower bound at the 8 vertices with the upper estimates (S1), (S2), (ψ) (ζ in 12 steps, monotone), 41 nodes for y = |n_1|, a grid of 73×73 points for (f,f'), and subtracts the error terms of 6.6. The integrals over x are bounded by the trapezoidal rule (upper bound: r_n is convex in x because 1+A−B > 0 is checked; r₊ and Γ_+*(r₊) are convex) or the midpoint rule (lower bound of ∫r₊ for s < 0); Γ_+* is interpolated linearly in r (upper bound). A box is accepted if all 8 values are positive, otherwise it is bisected. In the final version the 8 values of an accepted box are computed with interval arithmetic with outward rounding (`iv.h`; condition: lower end > 0), including the check ξ+ℬ_n(2/3) ≥ 0; double precision is used only to choose the multipliers. **Result** (`s1_cover.out`, one core, 15 minutes): 15 ranges of ϱ, 14963 boxes accepted, 924 boxes impossible because of γ > w̄/3−2/3, no failure. (An earlier complete run in double precision only accepted the same number of boxes.)
*Independent test of (19) and the program:* for 343 random polytopes and 1029 random choices of the multipliers the exact V was always larger than the computed lower bound (smallest difference 0.13·1.5ϱ²).

**6.9 Best possible.** The bodies K_ε of 1.8 (4.7) for d = 3: |s−c(∂K_ε)|/w̄(K_ε) → (2/3−1/2)/(1/2) = 1/3.

**Verdict S1: PROVED** (level 1, own proof; last step a covering in three parameters).

## 7. Final table

| statement | verdict | level | last step |
|---|---|---|---|
| S1: d = 3, |s−c(∂K)| < w̄/3, sharp | PROVED | 1 | covering in (ϱ,η,γ), interval arithmetic, `s1_cover.cpp` |
| S2: d ≥ 6, |s−c(∂K)| < ((d−2)/(2dγ_d))w̄, sharp | PROVED | 1 | no computer |
| S3: d = 3, |c(K)−o| < ½w̄, sharp | PROVED | 1 | one-variable table and covering in (r,γ,C,φ), interval arithmetic, `s3_iv.cpp`; uses |g−o| < c_3R (sheet N121) |
| S4: d ≥ 12, |c(∂K)−o| < ((d−2)/(2dγ_d))w̄, sharp | PROVED | 1 | no computer |
| added: d = 5 (constant 4/5); with S2 all d ≥ 5 | PROVED | 1 | covering in (ϱ,χ), interval arithmetic, `s2_d45_iv.cpp` |
| added: d = 4 (constant 3π/16) | PROVED | 1 | the same program |
| added: s and incentre, 3 ≤ d ≤ 7, E_{d−1}R and E'_{d−1}diam | PROVED | 1 | no computer |

So |s−c(∂K)| < ((d−2)/(2dγ_d))w̄ holds, with the best constant, for all d ≥ 3.

*Where the work was stuck and what helped.* S1, d = 4, 5: the negative part of 𝒢 (Steiner point pulled down by a wide bottom); solved by averaging the inequality (2) over all directions (d = 4, 5) and by the sharper form (18) with a dual bound (d = 3). S3: contact points that are not antipodal; solved by a face of the contact polytope and the gain of the third contact point (3.5). No level 2 hints were used. Files not opened: centres-table-complete, centres-all-dimensions, other n121* reports, sweep_2026_12_29_older.
*Points an auditor should check first:* 3.5 (sign bookkeeping in the coupling), 4.2–4.3, 6.3 (area inequality and tilt loss), 6.6 (concavity in ϱ, γ for fixed data).

End time: Wed Dec 30 03:44:46 AM PST 2026
