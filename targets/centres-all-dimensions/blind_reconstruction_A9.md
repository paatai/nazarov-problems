Curated by Paata Ivanisvili

# Blind reconstruction: N121, A9 (Statements 8 and 9)

Start time: Wed Dec 30 06:06:41 AM PST 2026
Input read: blind_inputs/n121_A9_blind_statements.md (md5 b03839b3). Not opened: n121_*_audit*, targets/centres-*, integration/n121*, blind_inputs/n121_A9_level2.md.
Own earlier reports used: [H] = n121_higher_blind_reconstruction.md, [T] = n121_T67_BO2_blind_reconstruction.md.

| statement | verdict | level |
|---|---|---|
| 8: A_2 < A_3 < …, attained, neighbourhood of the point o+R(s−o)/|s−o| | PROVED | 1 |
| 8: mean width and diameter for d ≥ 3 | PROVED | 1 |
| 9: d ≥ 12 | PROVED in [H], Section 2 | 1 |
| 9: d = 10, 11 | PROVED in [T], Section 5 | 1 |
| 9: d = 8, 9 (new: Lemma 2.2 with interval arithmetic for (P), (N1), (N2)) | PROVED | 1 |

## 1. Statement 8

**1.0 Notation.** S = S^{d−1}, σ the invariant probability measure on S, S_j = ∫_0^{π/2}sin^jψ dψ; S_jS_{j−1} = π/(2j). γ_d = ∫|θ_e|dσ = 1/((d−1)S_{d−2}). M(K) = W(K)/(2γ_d); M = 1 for a segment of length 2. Let 𝒦_d be the class of all compact convex sets K ⊂ R^d with o(K) = 0, R(K) = 1 (interior points are not required): K ⊂ B(0,1) and 0 ∈ conv(K∩S).

*Facts.* (a) 𝒦_d is compact in the Hausdorff metric: write 0 = Σ_{j≤d+1}λ_jp_j with p_j ∈ K∩S and pass to a subsequence. s and M are continuous. For K ∈ 𝒦_d the bodies conv(K∪εB) ∈ 𝒦_d have interior points and tend to K. So the suprema over convex bodies are maxima over 𝒦_d.
(b) s and M do not depend on the dimension of the space: with a standard Gaussian vector G, s(K) = E[h_K(G)G] and M(K) = E h_K(G)/E|t|, t a standard normal variable, and h_K(G) depends only on the projection of G to the linear span of K. So A_d ≤ A_{d+1}, and the same for the suprema Q_d of |s−o|/M (R = 1).
(c) M ≥ 1 on 𝒦_d: if Σλ_ja_j = 0, then max a_j−min a_j ≥ 2Σλ_j|a_j| (check it for two-point distributions; every mean-zero distribution is a mixture of these and of δ_0). With a_j = ⟨p_j,G⟩: E[h_K(G)+h_K(−G)] ≥ 2E|t|. Hence Q_d ≤ A_d, Q_2 ≤ A_2 = 1/π.

**1.1 Main lemma.** *Let 0 ≤ q < 2/π, let K ∈ 𝒦_d maximise |s(K)|−qM(K) over 𝒦_d, s(K) ≠ 0, e = s(K)/|s(K)|. Then K contains all x ∈ S with angle φ = ∠(x,e) satisfying*
 (1) cos φ−dS_d sin φ > πq/2.
*Proof.* Let x ∈ S∖K satisfy (1) and K_x = conv(K∪{x}) ∈ 𝒦_d. Put f(g) = ⟨x,g⟩−h_K(g), a concave function, positively homogeneous of degree 1. As h_{K_x} = h_K+f⁺,
 (⟨s(K_x),e⟩−qM(K_x))−(|s(K)|−qM(K)) = I := ∫_Sf⁺(θ)(d⟨θ,e⟩−c)dσ(θ), c = q/γ_d.
I show I > 0; this contradicts the maximality. Write θ = cos ψ x+sin ψ v, v ⊥ x a unit vector, ψ ∈ [0,π]; dσ = const·sin^{d−2}ψ dψ dv. Fix v and write f(ψ).
(i) f(0) = 1−h_K(x) > 0, since K ⊂ B(0,1) and x ∉ K. If f(ψ) > 0, then ⟨x,θ⟩ > h_K(θ) ≥ 0, so ψ < π/2.
(ii) Let 0 < ψ' < ψ < π/2, f(ψ) > 0. Then θ(ψ') = (sin(ψ−ψ')/sin ψ)x+(sin ψ'/sin ψ)θ(ψ), and concavity and homogeneity give f(ψ') ≥ (sin ψ'/sin ψ)f(ψ). So {f > 0} = [0,ψ_2) with ψ_2 ≤ π/2, and f(ψ) = r(ψ)sin ψ on (0,ψ_2) with a nonincreasing r > 0.
(iii) u(ψ) = d⟨θ,e⟩−c = d(cos ψcos φ+sin ψ⟨v,e⟩)−c, |⟨v,e⟩| ≤ sin φ. By (1) and c = πq/(2S_{d−1}) (from S_{d−1}S_{d−2} = π/(2(d−1))) we have
 ∫_0^{π/2}u(ψ)sin^{d−1}ψ dψ ≥ cos φ−dS_dsin φ−cS_{d−1} > 0.
Moreover u(0) = dcos φ−c > 0, because dS_{d−1} ≥ d∫_0^{π/2}sin^{d−1}ψcos ψ dψ = 1 and cos φ > cS_{d−1}. If ⟨v,e⟩ ≥ 0, u is concave on [0,π/2]; if ⟨v,e⟩ < 0, u is decreasing there. So there is ψ_0 ∈ (0,π/2] with u ≥ 0 on [0,ψ_0] and u ≤ 0 on [ψ_0,π/2], and u > 0 near 0.
(iv) If ψ_2 ≤ ψ_0, then ∫_0^{ψ_2}f u sin^{d−2}ψ dψ > 0. If ψ_2 > ψ_0, then, since r is nonincreasing and u changes its sign once from + to −,
 ∫_0^{ψ_2}f u sin^{d−2} = ∫_0^{ψ_2}r u sin^{d−1} ≥ r(ψ_0)∫_0^{ψ_2}u sin^{d−1} ≥ r(ψ_0)∫_0^{π/2}u sin^{d−1} > 0.
Integrate over v. ∎

**1.2 The numbers A_d.** By (a) there is K ∈ 𝒦_d with |s(K)| = A_d, and A_d ≥ A_2 = 1/π > 0. The lemma with q = 0 says: *every compact convex K with |s−o| = A_dR contains all points x of the sphere |x−o| = R with tan∠(x−o,s−o) < 1/(dS_d)*; this is a neighbourhood of o+R(s−o)/|s−o| in the sphere.
*Strict monotonicity.* By (b) A_{d+1} ≥ A_d. Suppose A_{d+1} = A_d, and let K ∈ 𝒦_d have |s(K)| = A_d. Regard K as a subset of R^{d+1}. It lies in 𝒦_{d+1} and |s(K)| = A_{d+1}; so K contains a neighbourhood of s/|s| in the sphere S^d. But K lies in a hyperplane, a contradiction. ∎

**1.3 Mean width, d ≥ 3.** Let Q_d = max_{𝒦_d}|s|/M. By (b) Q_d ≥ Q_2, by (c) Q_2 ≤ 1/π < 2/π, and Q_2 > 0. Suppose Q_d = Q_2 =: q for some d ≥ 3. Let K ∈ 𝒦_2 have |s(K)| = qM(K), and regard K as a subset of R^d. For all K' ∈ 𝒦_d |s(K')|−qM(K') ≤ 0, with equality for K; so K satisfies the assumptions of the lemma in R^d and contains a neighbourhood of s/|s| in S^{d−1}. This is impossible for a planar set, since d ≥ 3. So Q_d > Q_2. (The form of the best planar body is not needed.) ∎

**1.4 Diameter, d ≥ 3.** diam K ≤ 2R. So sup|s−o|/diam ≥ A_d/2 > A_2/2 = 1/(2π) by 1.2. ∎

**Verdict Statement 8: PROVED** (no computer; of the permitted facts only A_2 = 1/π is used).

## 2. A mean width lemma with height-dependent duality functions (all dimensions)

**2.0 Setting.** α = √(2/π) = E|t|, G a standard Gaussian vector in R^d, w_K the width function. p_j ∈ S^{d−1}, λ_j > 0, Σλ_j = 1, Σλ_jp_j = 0; z ∈ S^{d−1}, 0 < ϱ ≤ 1; 0 < m ≤ 1 and τ_j := ⟨p_j,z⟩ ≥ −m for all j. Parameters p ≥ 0, κ ≥ ½(√(1+p)−1)², η ≥ 1 with
 (2) p ≤ (2−κ)m, (p−κ)²/4 ≤ κ+p(η−1).
Then for all r ≥ 0
 (3) pr ≤ r²+2κ(1+r), (4) p(r−(η−1))₊ ≤ r²+κ(1+r)
((3): the discriminant condition is p ≤ 2κ+2√(2κ), i.e. √(1+p) ≤ 1+√(2κ); (4): the second part of (2)).

**2.1 Pointwise inequality.** For a ≠ 0, τ ∈ [−m,1] let H(a) = (p/m)(|a|−η)₊, f_τ(a) = F(a)−τH(a),
 F(a) = 1+|a|−a ln|a| for |a| ≤ 1, F(a) = (2−κ)|a| for |a| > 1.
 **(5)** *If a_j ≠ 0, τ_j ∈ [−m,1], Σλ_ja_j = Σλ_jτ_j = 0, then Σλ_jf_{τ_j}(a_j) ≤ max(1,max a_j)−min a_j.*
*Proof.* Let M = max(1,max a_j), μ = −min a_j > 0. For δ ≥ 0 let Θ_δ(a) = max_{τ∈[−m,1]}τ(δ−H(a)) = max{δ−H(a),m(H(a)−δ)}. It is enough to find β, δ with
 (6) F(a)+Θ_δ(a) ≤ M+μ−βa for all a ∈ [−μ,M], a ≠ 0,
since Σλ_jf_{τ_j}(a_j) = Σλ_j(F(a_j)+τ_j(δ−H(a_j))) ≤ M+μ. Note: on (0,1] F is increasing, F ≤ 2 and F(−a) ≤ F(a); F(−x) = 1+x+x ln x is convex on (0,1]; F+mH is a convex function of |a| ≥ 1. (At |a| = 1 I use the larger value 2.)
*Case 1: min(M,μ) ≤ 1.* δ = 0, Θ_0 = p(|a|−η)₊.
(1a) M = 1, μ ≤ 1, β = ln μ. a ∈ (0,1]: (6) is 1+ln(μ/a) ≤ μ/a. a = −x: (6) is x−μ ≤ x ln(μ/x), true for x ≤ μ.
(1b) M = 1, μ > 1, β = μ−1. a ∈ (0,1]: (6) is a(μ−ln a) ≤ μ; the left side increases, equality at a = 1. a = −x, x ≤ 1: clear. 1 ≤ x ≤ μ: the left side of (6) is convex in x, the right side affine; x = 1: 2 ≤ 2μ; x = μ: (2−κ)μ+p(μ−η)₊ ≤ 1+μ² is (4) with r = μ−1.
(1c) M > 1, μ ≤ 1, β = ln μ−(M−1)/μ ≤ 0. a ∈ (0,1]: (6) is a(1+β)−a ln a ≤ M−1+μ; the left side is ≤ e^β ≤ μ. a = −x, 0 < x ≤ μ: convex against affine; x → 0: 1 ≤ M+μ; x = μ: equality. 1 ≤ a ≤ M: convex against affine; a = 1: 2 ≤ M+μ−ln μ+(M−1)/μ; a = M: p(M−η)₊ ≤ g(μ) := μ−M+κM+M(M−1)/μ−M ln μ; g' < 0 on (0,1], so g(μ) ≥ g(1) = (M−1)²+κM, and (4) applies.
*Case 2: M > 1, μ > 1.* First let M ≥ μ. Let δ = H(μ); by (2) δ ≤ 2(μ−η)₊ ≤ 2(μ−1). Let
 L_1 = 1−M/μ−κ, L_2 = 2+δ−M−μ, β = max(L_1,L_2) ≤ 0, U = [μ−M+κM−p((M−η)₊−(μ−η)₊)]/M.
β ≤ U: L_1 ≤ U means p((M−η)₊−(μ−η)₊) ≤ (M−μ)²/μ+2κM, which follows from (3) with r = (M−μ)/μ. L_2 ≤ U means p((M−η)₊−(μ−η)₊) ≤ μ−M+κM+M(M+μ−2−δ). If μ ≤ η, then δ = 0 and the right side is (M−1)²+κM+(μ−1)(M+1); use (4). If μ > η, the right side is ≥ μ−M+κM+M(M−2−μ+2η); this and p(M−μ) are affine in μ ∈ [η,M]; at μ = η the inequality follows from (4), at μ = M it is 0 ≤ κM+2M(η−1).
Check of (6): 0 < a ≤ 1: F+δ ≤ 2+δ ≤ 2μ ≤ M+μ−βa. 1 ≤ a ≤ μ: F+δ−H ≤ 2μ, because δ−H(a) ≤ 2(μ−a). μ ≤ a ≤ M: convex against affine, a = μ is done, a = M is β ≤ U. a = −x, 0 < x ≤ 1: convex against affine; x → 0: 1+δ ≤ 2μ; x = 1: β ≥ L_2. a = −x, 1 ≤ x ≤ μ: (2−κ)x+δ−H(x)−βx is piecewise affine with slopes ≥ 2−κ−p/m−β ≥ 0, so x = μ is the worst point, and there (6) is β ≥ L_1.
If M < μ, exchange the roles (a → −a, M ↔ μ, δ = H(M), β = −max(L_1,L_2) ≥ 0 with M, μ exchanged). The only difference is the interval a ∈ (0,1]: 1+a−a ln a+δ+βa increases in a, so a = 1 is the worst point, 2+δ+β ≤ M+μ. ∎

**2.2 Lemma.** *With the assumptions of 2.0 let K' = conv({p_j}∪{ϱz}). Then E w_{K'}(G) ≥ αΣλ_jΨ(τ_j) ≥ α·min_{−m≤τ≤1}(Ψ(τ)+cτ) for every real c, where, with R_± = (1±2ϱτ+ϱ²)^{1/2}, y_0 = ϱη,*
 Ψ(τ) = 1+½(R_++R_−)+O(τ)−κE_2(τ)−(p/m)τh(τ),
 h(τ) = ½[(1+2y_0τ+y_0²)^{1/2}+(1−2y_0τ+y_0²)^{1/2}]−y_0, E_2(τ) = ½[(1+ϱτ)/R_++(1−ϱτ)/R_−],
 O(τ) = ½ln[(1−ϱτ+R_−)/(1+ϱτ+R_+)]+½τ ln[(ϱ+τ+R_+)/(R_−+τ−ϱ)].
*Proof.* Let X = ϱ|⟨z,G⟩|, a_j = sgn⟨z,G⟩·⟨p_j,G⟩/X. Then w_{K'}(G) ≥ X(max(1,max a_j)−min a_j) ≥ Σλ_jXf_{τ_j}(a_j) by (5), and Σλ_jτ_j = 0. It remains to compute E Xf_τ(sgn(ζ)Y/X) for standard normal ζ, Y with correlation τ, X = ϱ|ζ|:
Xf_τ = max(X,|Y|)+|Y|+sgn(ζ)Y ln⁺(X/|Y|)−κ|Y|1_{|Y|>X}−(p/m)τ(|Y|−y_0|ζ|)₊.
(a) E max(ϱ|ζ|,|Y|) = ½E(|Y+ϱζ|+|Y−ϱζ|) = ½α(R_++R_−), E|Y| = α. (b) (|Y|−y_0|ζ|)₊ = max(|Y|,y_0|ζ|)−y_0|ζ| has the mean αh(τ). (c) g(ϱ) := E(|Y|−ϱ|ζ|)₊ = α(½(R_++R_−)−ϱ), and E[|Y|;|Y| > ϱ|ζ|] = g−ϱg' = αE_2. (d) Let v(ϱ) = E[sgn(ζ)Y ln⁺(ϱ|ζ|/|Y|)]. Y/ζ has, with the weight |ζ|, the density ½α(1−τ²)(1−2τy+y²)^{−3/2}, and (τy−1)(1−2τy+y²)^{−1/2} is a primitive of y(1−τ²)(1−2τy+y²)^{−3/2}. So ϱv'(ϱ) = E[sgn(ζ)Y;|Y| < ϱ|ζ|] = ½α[(1+ϱτ)/R_+−(1−ϱτ)/R_−]. Integration from 0 to ϱ (primitives −ln((1+τr+R_+(r))/r) of 1/(rR_+(r)) and ln(r+τ+R_+(r)) of 1/R_+(r)) and (ϱ−τ+R_−)/(1−τ) = (1+τ)/(R_−+τ−ϱ) give v = αO(τ). (If ϱ = 1 and τ = ±1, then |Y| = X; there the term with κ is absent, and the formula with its limit value is still a lower bound.) ∎

*Remark.* For an antipodal pair with heights ±m the mean width is α(1+½(R_+(m)+R_−(m))); with p ≈ 1.5m the lemma loses only about κE_2 ≈ 0.7·p²/8.

**2.3 Two special values.** Let ϱ = 1. For p = κ = 0 Ψ =: Ψ_0 is the function Φ/α of [H], Section 2; there (Step 3)
 Ψ_0(τ) ≥ 2+0.3611(1−τ²), and Ψ_0(−|τ|) ≥ 2+s²(ln((1+c̄)/s)+⅔s−1/(1+c̄)) for |τ| = 1−2s², c̄ = (1−s²)^{1/2}, s² ≤ ½.
Let γ = 1.53 and ρ_γ(m) = (2(1+γ²)−2(γ²−1)m)^{1/2}; ρ_γ is decreasing and concave, ρ_γ(1) = 2.
**(9)** *If all τ_j ≥ −m, 0.55 ≤ m ≤ 1, then E w_{conv({p_j}∪{z})}(G) ≥ αρ_γ(m).*
*Proof for m ≥ 0.988.* Let c = ρ_γ(m)−2 ≤ ½(γ²−1)(1−m) ≤ 0.0081. I show Ψ_0(τ)−2 ≥ c(1−τ) on [−m,1]; then the lemma with this c gives 2+c. For τ ≥ −0.9: Ψ_0−2 ≥ 0.3611·0.1(1−τ) ≥ c(1−τ). For −m ≤ τ ≤ −0.9, |τ| = 1−2s², 1−m ≤ 2s² ≤ 0.1: Ψ_0−2 ≥ q(s) := s²(ln(1.9746/s)−0.5065), and c(1−τ) ≤ 2c ≤ 1.341(1−m). If s ≤ 0.08, then q(s) ≥ 2.699s² ≥ 1.341·2s² ≥ 2c. If s ≥ 0.08, then q(s) ≥ q(0.08) > 0.0172 > 1.341·0.012 ≥ 2c (q increases for s² ≤ 0.05).
*Proof for 0.55 ≤ m ≤ 0.988:* program (N2), see 3.3. ∎

## 3. Statement 9

For d ≥ 12 see [H], Section 2, for d = 10, 11 see [T], Section 5. The constant is best possible for every d ≥ 3 by [H] 2.3 (thin double cones K_ε → [−e,e]). It remains to treat **d = 8 and d = 9**.

**3.1 Setting and three bounds for |c|.** o = 0, R = 1, c = c(∂K) ≠ 0, e = c/|c|, h = h_K(e), k = h_K(−e); p_j ∈ K, |p_j| = 1, Σλ_jp_j = 0. ω := E w_K(G)/α = W/γ_d; ω ≥ 2 by 1.0(c). κ_d = (d−2)/(2dα), D = E w_K(G)−α(h+k) > 0, e_0 = d|K|/|∂K|, γ = 1.53. To show: |c| < ((d−2)/(2d))ω = κ_dE w_K(G).
 (A1) |c| ≤ ((d−1)/d)h−k/d+e_0/d. This is [H] (2).
 (A2) |c|² ≤ (d−1)/(d+1)+2e_0/(d+1)−e_0². Proof: [T] Section 1. With x random on ∂K and V = E|x−c|²: |c|² = E|x|²−V, (d+1)E|x|² ≤ d−1+2E⟨x,ν⟩² ≤ d−1+2E⟨x,ν⟩, E⟨x,ν⟩ = e_0, and e_0 = E⟨x−c,ν⟩ ≤ V^{1/2}.
 (A3) |c| < ((d−1)/d)h−k/d+r_dD, r_d = κ_d−1/(2γα). Proof: this is statement (B) of [T], 5.2 and 5.3, for d = 8, 9 with γ = 1.53 in place of 1.36. The reduction there is valid for every d ≥ 3, if ½r_dα > sτ_d and the finite statement (P) holds. I take s = 1/10 for d = 8 (½r_8α = 0.0241 > 0.0043) and s = 1/5 for d = 9 (0.0310 > 0.0077). (P) was verified by the program of [T] with these data (`a9_profile_iv.cpp`, interval arithmetic): d = 8: 30438 cells, d = 9: 30200 cells, all ϱ > 0, all χ, no exception.

**3.2 The case h ≤ k.** By (A3) κ_dE w_K(G)−|c| > (κ_d−r_d)D+½(k−h) > 0.

**3.3 The case h > k.** Let x ∈ K, ⟨x,e⟩ = h, ϱ = |x| ≤ 1, z = x/ϱ, ⟨z,e⟩ = cos θ, k = cos ϑ; ϱcos θ > cos ϑ gives 0 ≤ θ < ϑ ≤ π/2. Let m_z = max_j(−⟨p_j,z⟩) ∈ [0,1]. As in [T] 5.1, Step 4: every p_j has an angle ≥ ϑ with −e, hence ≥ ϑ−θ with −z, so m_z ≤ cos(ϑ−θ). Therefore for a_1, a_2 > 0
 (10) a_1ϱcos θ−a_2cos ϑ ≤ (a_1²ϱ²+a_2²−2a_1a_2ϱcos(ϑ−θ))^{1/2} ≤ (a_1²ϱ²+a_2²−2a_1a_2ϱm_z)^{1/2}.
If ϱ < (d−2)/d, then |c| < h ≤ ϱ < (d−2)/d ≤ ((d−2)/(2d))ω. So let ϱ ≥ (d−2)/d.

*Case I: m_z ≤ 0.55.* By (10) with a_1 = (d−1)/d, a_2 = 1/d, (A1) and (A2)
 |c| ≤ min{A+e_0/d, ((d−1)/(d+1)+2e_0/(d+1)−e_0²)^{1/2}}, A = A_d(m_z,ϱ) := (((d−1)/d)²ϱ²+1/d²−2((d−1)/d²)ϱm_z)^{1/2}.
By Lemma 2.2 ω ≥ v whenever v ≤ min_{[−m,1]}(Ψ+cτ) for admissible p, κ, η, some c, and some m ≥ m_z and ϱ' ≤ ϱ in place of ϱ (0 ∈ conv{p_j}, so conv({p_j}∪{ϱz}) increases with ϱ). Let t = ((d−2)/(2d))v and e* = max{d(t−A),1/(d+1)}. If
 (11) (d−1)/(d+1)+2e*/(d+1)−e*² < t²,
then |c| < t: for e_0 < d(t−A) the first bound is < t, and for e_0 ≥ d(t−A) the second one is, because e_0 ↦ 2e_0/(d+1)−e_0² has its maximum at 1/(d+1) and decreases afterwards.
 **(N1)** *For d = 8, 9 and all (m_z,ϱ) ∈ [0,0.55]×[(d−2)/d,1] there are such data with (11).*
`a9_ineq_iv.cpp`: the rectangle is divided into cells [m_a,m_b]×[ϱ_a,ϱ_b]; A increases with ϱ and decreases with m, so A_d(m_a,ϱ_b) and v for (m_b,ϱ_a) are used. p, c, v are found in floating point; then (2), Ψ(τ)+cτ ≥ v on [−m_b,1] and (11) are proved with interval arithmetic (outward rounding). Result: d = 8: 94 cells, d = 9: 88 cells, no exception; the difference of the two sides of (11) is > 0.006 (d = 8), > 0.09 (d = 9).

*Case II: m_z ≥ 0.55.* By (9) (with m = m_z) E w_{conv(K∪{z})}(G) ≥ αρ_γ(m_z). Step 4 of [T] 5.1 (from z to e; it uses only this bound, ρ_γ ≥ 2 and m_z ≤ cos(ϑ−θ)) gives E w_K(G) ≥ α(h+k)+γα(h−k), i.e. ½(h−k) ≤ D/(2γα). With (A3):
 |c|−κ_dE w_K(G) < ((d−1)/d)h−k/d+r_dD−κ_dD−((d−2)/(2d))(h+k) = ½(h−k)−D/(2γα) ≤ 0.
 **(N2)** (used for (9)): *for 0.55 ≤ m ≤ 0.988 and ϱ = 1 there are admissible p, κ, η and c with Ψ(τ)+cτ ≥ ρ_γ(m) on [−m,1].* Same program: cells [m_a,m_b], v for m_b is compared with ρ_γ(m_a): 44 cells, no exception, gap > 0.0005. ∎

**Verdict Statement 9: PROVED** for all d ≥ 8 (d ≥ 12 without a computer; for d = 8, …, 11 finite-dimensional inequalities are verified with interval arithmetic). The hint file was not opened.

## 4. Tests, files, end

*Why d = 8 is the limit of this method.* For m = 0, ϱ = 1 (contact points ±u, top point z ⊥ u) the mean width term is exactly 1+√2, and (A2) gives |c| < d/(d+1). One needs d/(d+1) ≤ ((d−2)/(2d))(1+√2); this is true for d ≥ 8 (2.3704 < 2.4142 for d = 8) and false for d = 7 (2.45).

*Independent numerical tests (no part of the proof).* (5): 19240 random linear programs (maximise the left side over λ), no violation. Ψ: agreement with direct quadrature to 6 digits. Lemma 2.2: 400 random contact configurations in R⁴, no violation (smallest difference 10^{−4}, for antipodal pairs). Statement 9: numerical maximisation of the quotient of the two sides over thin bodies above planar polygons with free thickness, d = 7, 8, 9 (180 runs): the maximum is 1, attained only in the limit of segments; ≤ 0.961 if W/(2γ_d) > 1.025R. Statement 8: 300 random examples for the main lemma in R³, no violation.

*Files.* `n121_A9_blind_code/`: `a9_ineq_iv.cpp` ((N1), (N2)), `a9_profile_iv.cpp` ((P) for d = 8, 9; run `./a9_profile_iv 8 1 10 300 153 100` and `./a9_profile_iv 9 1 5 300 153 100`), `iv.h`, outputs `*.out`; run times below one minute.
*Used from my earlier reports:* [H] 1.0–1.3 (inequality (2)), 2.0–2.3, 4.1, 4.4, 4.5; [T] Section 1 and Section 5. From the statement file only A_2 = 1/π is used.

End time: Wed Dec 30 08:11:08 AM PST 2026
