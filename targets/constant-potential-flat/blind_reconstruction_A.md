Curated by Paata Ivanisvili

# Blind reconstruction A (level 1): reflectionless measures for the Riesz transform, codimension one

Version 1, December 21–22, 2026 (PT). Input: `blind_statements_A.md` only. All proofs are my own and were written before the literature was searched (Section 9). No theorem on uniform rectifiability is used, and no computation.

## 0. Verdicts and route

| Statement | Verdict | Where |
|---|---|---|
| Theorem 1 (codimension one: AD-regular reflectionless measures are flat) | VALID | Section 5 |
| Theorem 2 (one flat blow-down is enough, every codimension) | VALID | Section 2 |
| Theorem 3 (infimum of u over the support attained on the support) | VALID | Section 6 |
| Proposition 4 (link) | VALID | Section 3 |

**Route.**

- *Theorem 2.* Compactness and linearization. The heights over the best plane, divided by a tail-weighted flatness, converge strongly in L² to a function h on R^n with (−Δ)^{1/2}h = const and growth |x|^{3/2}; so h is affine and the flatness decays. A separate lemma is needed for measures that live on an n-plane without filling it a priori (Lemma 1.6): a ball of the complement that touches the support would give a logarithmically divergent force.
- *Codimension one.* Near a point where the support is flat at one scale, u = c + |v| with v **harmonic across the support** (Lemma 4.1). Hence F = |∇u|² = |∇v|² extends across the regular part of the support as a subharmonic function. Points touched by balls of the complement are flat (same force argument), so the singular set is porous and negligible (Lemma 4.2). Then the strong maximum principle applies: if F attains its supremum, μ is flat (Lemma 4.3).
- *Theorem 1.* Zoom at points where F is almost equal to sup F. The limits are flat; an exit-scale argument with Lemma 4.3 shows that the flatness persists at **all larger scales**. Theorem 2 finishes the proof.
- *Theorem 3.* Almgren's frequency function at x_0: it is monotone because u ≥ u(x_0) on supp μ, and the Lipschitz bound forces it to be ≡ 1. So u is homogeneous of degree 1 about every point of supp μ.

## 1. General facts (all 1 ≤ n < d)

**1.1 Conventions.** B(x,r) is the open ball, B_r = B(0,r). C, c > 0 denote constants that depend only on d, n, c_0, C_0. Let 𝓡 = 𝓡(d,n,c_0,C_0) be the set of n-AD-regular reflectionless measures with constants c_0, C_0. For μ ∈ 𝓡 put Σ = supp μ. We have c_0r^n ≤ μ(B(x,r)) for x ∈ Σ and μ(B(x,r)) ≤ 2^nC_0r^n for all x. Consequences used all the time: for all x and r > 0

(1.1) ∫_{B(x,r)}|x−y|^{1−n}dμ(y) ≤ C r, ∫_{|x−y|≥r}|x−y|^{−n−1}dμ(y) ≤ C r^{−1}.

Points are μ-null. For Borel A ⊂ Σ, C^{−1}μ(A) ≤ H^n(A) ≤ Cμ(A) (density theorem).

**1.2 The definition without a base point.** Let f be Lipschitz with compact support and ∫f dμ = 0, and g_f(x) = ∫K(x−y)f(y)dμ(y) for x ∉ supp f. Since ∫f dμ = 0, ∫[K(x−y)−K(x)]f(y)dμ(y) = g_f(x) and |g_f(x)| ≤ C_f|x|^{−n−1} for large |x|. So

(1.2) ⟨R(fμ),1⟩ = I_E(f) + ∫_{E^c}g_f dμ, I_E(φ) := ½∬_{E×E}K(x−y)(φ(y)−φ(x))dμ(x)dμ(y),

for E = B(0,N). If E ⊂ E' are bounded Borel sets that contain a neighbourhood of supp φ, then, K being odd,

(1.3) I_{E'}(φ) = I_E(φ) + ∫_{E'∖E}g_φ dμ, g_φ(x) = ∫K(x−y)φ(y)dμ(y).

(The part of the double integral over (E'∖E)×(E'∖E) vanishes, because φ = 0 there; the parts over E×(E'∖E) and (E'∖E)×E are equal.) So (1.2) holds for every bounded Borel set E that contains a neighbourhood of supp f. In particular the notion "reflectionless" is invariant under translations, rotations and dilations: for x ∈ Σ, r > 0

μ_{x,r}(A) := r^{−n}μ(x+rA) belongs to 𝓡, and 0 ∈ supp μ_{x,r}.

**Lemma 1.1 (compactness).** Let μ_j ∈ 𝓡 with 0 ∈ supp μ_j. A subsequence converges weakly (against C_c(R^d)) to some μ ∈ 𝓡 with 0 ∈ supp μ. Moreover: if x_j ∈ supp μ_j and x_j → x, then x ∈ supp μ; every x ∈ supp μ is the limit of points x_j ∈ supp μ_j.

*Proof.* μ_j(B_R) ≤ CR^n gives a weakly convergent subsequence, μ_j → μ. If x_j → x, x_j ∈ supp μ_j, then for r' < r, μ(B(x,r)) ≥ limsup μ_j(closed ball(x,r')) ≥ limsup μ_j(B(x_j,r'−|x_j−x|)) ≥ c_0r'^n; so x ∈ supp μ and μ(B(x,r)) ≥ c_0r^n. If x ∈ supp μ, liminf μ_j(B(x,r)) ≥ μ(B(x,r)) > 0 for all r, which gives points x_j → x; and then μ(B(x,r)) ≤ liminf μ_j(B(x,r)) ≤ liminf μ_j(B(x_j,r+|x_j−x|)) ≤ C_0r^n. So μ is AD-regular with the same constants. Let ∫f dμ = 0. Fix ψ ≥ 0 Lipschitz with compact support, ∫ψdμ = 1, and f_j = f − (∫f dμ_j/∫ψdμ_j)ψ; then ∫f_jdμ_j = 0 and the coefficient tends to 0. In (1.2) for (μ_j,f_j), E = B_N with μ(∂B_N) = 0: the part {|x−y| < ρ} of I_E is ≤ C_{f}N^nρ by (1.1), on the rest the integrand is bounded and continuous apart from a null set of μ×μ, so I_E(f_j) for μ_j converges to I_E(f) for μ; the second term of (1.2) is ≤ C_f/N uniformly in j by (1.1). Let j → ∞, then N → ∞: ⟨R(fμ),1⟩ = 0. ∎

**Lemma 1.2 (truncations are bounded).** For μ ∈ 𝓡, x ∈ Σ, 0 < r < R: |∫_{r≤|y−x|<R}K(x−y)dμ(y)| ≤ C_1.

*Proof.* It is enough to treat the radii 4r < 4R. Let φ_r(y) = φ_0(|y−x|/r), φ_0 = 1 on [0,1], 0 on [2,∞), linear between; m_r = ∫φ_rdμ ∈ [c_0r^n, Cr^n]. The function f = φ_r/m_r − φ_R/m_R has mean 0. Take E = B(x,4R) in (1.2). By (1.3), I_E(φ_r) = I_{B(x,4r)}(φ_r) + ∫_{4r≤|ξ−x|<4R}g_{φ_r}dμ. By (1.1), |I_{B(x,4r)}(φ_r)| ≤ ½∬_{B(x,4r)²}|ξ−y|^{1−n}r^{−1}dμdμ ≤ Cr^n. For |ξ−x| ≥ 4r and |y−x| ≤ 2r, |K(ξ−y)−K(ξ−x)| ≤ Cr|ξ−x|^{−n−1}, so g_{φ_r}(ξ)/m_r = K(ξ−x)+O(r|ξ−x|^{−n−1}). With (1.1), I_E(φ_r)/m_r = ∫_{4r≤|ξ−x|<4R}K(ξ−x)dμ(ξ)+O(1), I_E(φ_R)/m_R = O(1), and ∫_{E^c}|g_f|dμ ≤ C∫_{E^c}R|ξ−x|^{−n−1}dμ ≤ C. As ⟨R(fμ),1⟩ = 0, the claim follows. ∎

**Lemma 1.3 (touching balls).** Let μ ∈ 𝓡, z ∈ Σ, e a unit vector, ρ_0 > 0, and (y−z)·e ≤ |y−z|²/(2ρ_0) for all y ∈ Σ∩B(z,ρ_0). Then ∫_{B(z,ρ_0)}|(y−z)·e||y−z|^{−n−1}dμ(y) ≤ C_2.

*Proof.* For 0 < r < ρ_0 the e-component of ∫_{r≤|y−z|<ρ_0}K(z−y)dμ(y) is −∫_{r≤|y−z|<ρ_0}(y−z)·e|y−z|^{−n−1}dμ, and |t| = −t+2t^+. So the integral over r ≤ |y−z| < ρ_0 is ≤ C_1 + ρ_0^{−1}∫_{B(z,ρ_0)}|y−z|^{1−n}dμ ≤ C_1+C. Let r → 0. ∎

The hypothesis holds if an open ball B(p,ρ_0) does not meet Σ, |z−p| = ρ_0 and e = (p−z)/ρ_0: from |y−p| ≥ ρ_0 we get |y−z|²−2ρ_0(y−z)·e ≥ 0. If Σ lies in an affine subspace L ∋ p, it is enough that B(p,ρ_0)∩L does not meet Σ, and then e is parallel to L.

**Lemma 1.4 (Liouville).** Let h ∈ L¹_loc(R^n), ∫_{B_R}|h| ≤ C_hR^{n+β} for R ≥ 1, with β < 2, and ∫h(−Δ)^{1/2}φdx = 0 for all φ ∈ C_c^∞(R^n) with ∫φ = 0. Then h is an affine function (a constant if β < 1).

*Proof.* For φ in the Schwartz class 𝒮 with ∫φ = 0 we have |(−Δ)^{1/2}φ(x)| ≤ C_φ(1+|x|)^{−n−2}, with C_φ bounded by finitely many seminorms: write (−Δ)^{1/2}φ(x) = c p.v.∫(φ(x)−φ(y))|x−y|^{−n−1}dy; the part |x−y| < |x|/2 and the term with φ(x) decay rapidly, and in the remaining part one may replace |x−y|^{−n−1} by |x−y|^{−n−1}−|x|^{−n−1} up to a rapidly decaying error, because ∫φ = 0. So the integral ∫h(−Δ)^{1/2}φ converges absolutely (β < 2), and by cutting off and correcting the mean the hypothesis extends to all φ ∈ 𝒮 with ∫φ = 0. Let ζ ∈ 𝒮 have a Fourier transform in C_c^∞(R^n∖{0}). Then φ with φ̂ = ζ̂/|ξ| is in 𝒮, ∫φ = 0 and (−Δ)^{1/2}φ = ζ; so ∫hζ = 0. Hence ĥ is supported at the origin, h is a polynomial, and the growth gives the degree. ∎

**Lemma 1.5 (planes).** For affine n-planes and μ ∈ 𝓡, x ∈ Σ, ρ > 0, let P, P' be optimal planes in the definition of E(x,ρ), E(x,2ρ). Then for all y ∈ R^d

|dist(y,P)−dist(y,P')| ≤ C(E(x,ρ)+E(x,2ρ))(ρ+|y−x|).

*Proof.* (Optimal planes exist: planes far from x are not competitive.) If Q is an affine plane of dimension i < n, B(x,ρ/2)∩{dist(·,Q) < tρ} is covered by Ct^{−i} balls of radius 2tρ, so it has measure ≤ Ct^{n−i}ρ^n. So one can choose successively y_0,…,y_n ∈ Σ∩B(x,ρ/2) with dist(y_{i+1},aff(y_0,…,y_i)) ≥ tρ, t = c. In each ball B(y_i,t'ρ), t' ≪ t, Chebyshev's inequality gives a point y_i' ∈ Σ with dist(y_i',P)+dist(y_i',P') ≤ Cηρ, η = E(x,ρ)+E(x,2ρ). We may assume that η is small (otherwise the claim is trivial, since both planes meet B(x,Cρ)). The projections p_i of y_i' to P form a non-degenerate simplex of size ≈ ρ, and dist(p_i,P') ≤ Cηρ. Each q ∈ P is an affine combination Σλ_ip_i with |λ_i| ≤ C(1+|q−x|/ρ), so dist(q,P') ≤ Cη(ρ+|q−x|). Apply this to the projection q of y. Exchange P and P'. ∎

**Lemma 1.6 (measures on an n-plane).** If μ ∈ 𝓡 and Σ is contained in an affine n-plane L, then μ is flat.

*Proof.* Let L = R^n×{0}; μ = H dx', 0 ≤ H ≤ C.

*Σ = L.* Otherwise take p ∈ L∖Σ, ρ_0 = dist(p,Σ) > 0, z ∈ Σ with |z−p| = ρ_0, e = (p−z)/ρ_0. By Lemma 1.3, ∫_{B(z,ρ_0)}|(y−z)·e||y−z|^{−n−1}dμ < ∞. Let λ ∈ (0,1) with C_0λ^n ≤ c_0/2 and s ≤ ρ_0. The shell A_s = {λs ≤ |y−z| < s} has μ(A_s) ≥ c_0s^n/2, while μ({y ∈ L : |y−z| < s, |(y−z)·e| < ηs}) ≤ Cηs^n ≤ c_0s^n/4 for a small constant η. So ∫_{A_s}|(y−z)·e||y−z|^{−n−1}dμ ≥ ηs·s^{−n−1}·c_0s^n/4 = ηc_0/4. Summing over the disjoint shells s = λ^kρ_0, k = 0,1,…, we get ∞, a contradiction.

*H is constant.* Now μ(B(x,r)) ≈ r^n for all x ∈ L, so H ≥ c > 0 a.e. Let T^j be the Riesz transform with kernel x_j/|x|^{n+1} on R^n, 1 ≤ j ≤ n. For Lipschitz f with ∫fH = 0, truncating at |x−y| > ε and letting ε → 0 (truncated Riesz transforms converge in L²), (1.2) becomes ∫_{R^n}H T^j(fH)dx = 0. By approximation in L², with supports in a fixed ball (outside of a larger ball |T^jg(x)| ≤ C|x|^{−n−1}‖g‖_1 for g with mean 0), this holds for all bounded f with compact support and ∫fH = 0. Take f = ψ/H with ψ ∈ C_c^∞(R^n), ∫ψ = 0: ∫H T^jψ = 0. With ψ = ∂_jφ and the sum over j, ΣT^j∂_jφ = γ(−Δ)^{1/2}φ, γ > 0, so ∫H(−Δ)^{1/2}φ = 0 for all φ ∈ C_c^∞(R^n). By Lemma 1.4 with β = 0, H is constant. ∎

*Remark.* The first part is needed: a priori the support could be a proper closed subset of L of positive measure, and the equation only says that the Riesz transform of H is constant on {H > 0}.

## 2. Theorem 2 (every codimension)

Elementary properties of E, for μ ∈ 𝓡 and x ∈ Σ: E(x,r) ≤ C_0^{1/2} (take P ∋ x); if B(x,r) ⊂ B(z,R), then

(2.1) E(x,r) ≤ (R/r)^{(n+2)/2}E(z,R);

and if μ_j → μ as in Lemma 1.1, x_j → x, r < r', then by a continuous cut-off

(2.2) limsup_jE_{μ_j}(x_j,r) ≤ (r'/r)^{(n+2)/2}E_μ(x,r'), E_μ(x,r) ≤ (r'/r)^{(n+2)/2}liminf_jE_{μ_j}(x_j,r').

(For the second inequality take optimal planes P_j; they meet a bounded set, so a subsequence converges.) Put

𝓔(x,r) = sup_{R≥r}(r/R)^{1/2}E(x,R) ≤ C_0^{1/2}.

**Lemma 2.1 (heights over one plane).** Let μ ∈ 𝓡, 0 ∈ Σ, ε = 𝓔(0,1), and let P be an optimal plane for E(0,1). Then ∫_{B_R}dist(y,P)²dμ(y) ≤ CR^{n+3}ε² for all R ≥ 1.

*Proof.* Let R = 2^k and let P_i be optimal for E(0,2^i), P_0 = P. E(0,2^i) ≤ 2^{i/2}ε. By Lemma 1.5, for |y| ≤ 2^k, dist(y,P_0) ≤ dist(y,P_k)+CΣ_{i<k}2^k2^{i/2}ε ≤ dist(y,P_k)+C2^{3k/2}ε. Square and integrate over B_{2^k}: ≤ 2·2^{k(n+2)}2^kε²+C2^{kn}2^{3k}ε². ∎

**Lemma 2.2 (energy estimate of order 1/2).** Let μ, ε, P be as in Lemma 2.1, let π be the orthogonal projection of R^d onto the (d−n)-dimensional space orthogonal to P, and b(y) = π(y−p_0), p_0 ∈ P, so |b(y)| = dist(y,P). For every R ≥ 1

∬_{B_R×B_R}|b(x)−b(y)|²|x−y|^{−n−1}dμ(x)dμ(y) ≤ C_Rε².

*Proof.* Let η ∈ C_c^∞(B_{2R}), 0 ≤ η ≤ 1, η = 1 on B_R, |∇η| ≤ 2/R; b̄ = ∫η²b dμ/∫η²dμ, β = b−b̄, Φ = η²β. Then ∫Φdμ = 0, |b̄| ≤ C_Rε, and π(x−y) = b(x)−b(y) = β(x)−β(y). Use (1.2) with f = Φ_i, E = B_{4R}, take the i-th component of the π-part of K, and sum over i:

½∬_{E×E}(β(x)−β(y))·(η²(x)β(x)−η²(y)β(y))|x−y|^{−n−1}dμdμ = ∫_{E^c}∫(β(x)−β(y))·Φ(y)|x−y|^{−n−1}dμ(y)dμ(x).

(All integrals converge absolutely, since b is affine.) The algebraic identity (p−q)·(s²p−t²q) = |sp−tq|²−(s−t)²p·q gives

½∬_{E×E}|ηβ(x)−ηβ(y)|²|x−y|^{−n−1} = ½∬_{E×E}(η(x)−η(y))²β(x)·β(y)|x−y|^{−n−1} + tail.

The first term on the right is ≤ CR^{−2}∬_{E×E}|x−y|^{1−n}|β(x)|²dμdμ ≤ CR^{−1}∫_{B_{4R}}|β|²dμ ≤ C_Rε² by (1.1) and Lemma 2.1. In the tail, |x| ≥ 4R, |y| ≤ 2R, and because ∫Φdμ = 0 we may replace β(x)·Φ(y)|x−y|^{−n−1} by β(x)·Φ(y)(|x−y|^{−n−1}−|x|^{−n−1}). So the tail is at most

C_R∫|Φ|dμ·∫_{|x|≥4R}|β(x)||x|^{−n−2}dμ(x) + C_R∫|β||Φ|dμ ≤ C_Rε²,

because by Lemma 2.1 and Cauchy–Schwarz ∫_{2^kR≤|x|<2^{k+1}R}|β||x|^{−n−2}dμ ≤ C_R2^{−k(n+2)}2^{k(n+3)/2}2^{kn/2}ε = C_R2^{−k/2}ε. ∎

**Lemma 2.3 (decay).** For every θ ∈ (0,1/2] there is ε_1 = ε_1(θ,d,n,c_0,C_0) > 0 such that for μ ∈ 𝓡, x ∈ Σ, r > 0:

𝓔(x,r) ≤ ε_1 ⟹ E(x,s) ≤ θ𝓔(x,r) for θr ≤ s ≤ r.

*Proof.* Suppose not. After translations, dilations and rotations there are μ_j ∈ 𝓡, 0 ∈ Σ_j, ε_j = 𝓔_j(0,1) → 0, s_j ∈ [θ,1] with E_j(0,s_j) > θε_j, and optimal planes P_j = {y'' = p_j} for E_j(0,1), y = (y',y'') ∈ R^n×R^{d−n}. Here p_j → 0, since 0 ∈ Σ_j and E_j(0,1) → 0. Pass to a subsequence with μ_j → μ ∈ 𝓡. By Lemma 2.1, Σ ⊂ R^n×{0}, so by Lemma 1.6 μ = κH^n|_{R^n×{0}}, κ > 0. Put h_j(y) = (y''−p_j)/ε_j. By Lemmas 2.1 and 2.2

(2.3) ∫_{B_R}|h_j|²dμ_j ≤ CR^{n+3}, ∬_{B_R×B_R}|h_j(x)−h_j(y)|²|x−y|^{−n−1}dμ_jdμ_j ≤ C_R (R ≥ 1).

*Strong convergence.* A subsequence of the vector measures h_jμ_j converges weakly to a measure hμ with ∫_{B_R}|h|²dμ ≤ CR^{n+3}. Let ω ∈ C_c^∞(B_1), 0 ≤ ω ≤ 1, ω = 1 on B_{1/2}, and for ρ ∈ (0,1) let h_j^ρ(x) = ∫ω((x−y)/ρ)h_j(y)dμ_j(y)/∫ω((x−y)/ρ)dμ_j(y), and h^ρ the same for (h,μ). For x ∈ Σ_j the denominator is ≥ cρ^n, so by Cauchy–Schwarz and (2.3)

∫_{B_R}|h_j−h_j^ρ|²dμ_j ≤ Cρ^{−n}∬_{B_{R+1}²∩{|x−y|<ρ}}|h_j(x)−h_j(y)|²dμ_jdμ_j ≤ C_Rρ.

For fixed ρ, h_j^ρ → h^ρ uniformly on B_R∩{|x''| ≤ ρ/8} (weak convergence and equicontinuity), and this set contains Σ_j∩B_R for large j. Since h^ρ → h in L²_loc(μ) as ρ → 0, we get ∫χ|h_j|²dμ_j → ∫χ|h|²dμ for all χ ∈ C_c(R^d).

*Equation for h.* Let φ ∈ C_c^∞(R^n), ∫φdx' = 0. Let f = φ(y')ζ(y'') with a cut-off ζ = 1 near 0, and f_j = f−κ_jψ with a fixed ψ and κ_j → 0 such that ∫f_jdμ_j = 0. The y''-components of (1.2) for (μ_j,f_j), divided by ε_j, are

0 = ½∬_{B_N×B_N}(h_j(x)−h_j(y))(f_j(y)−f_j(x))|x−y|^{−n−1}dμ_jdμ_j + ∫_{|x|≥N}∫(h_j(x)−h_j(y))f_j(y)|x−y|^{−n−1}dμ_j(y)dμ_j(x).

By (2.3) and (1.1) the part |x−y| < ρ of the first term is ≤ C_N(∬_{|x−y|<ρ}|x−y|^{1−n}dμ_jdμ_j)^{1/2} ≤ C_Nρ^{1/2}. On the part |x−y| ≥ ρ (use a continuous cut-off, and N with μ(∂B_N) = 0) the kernel is bounded and converges uniformly, and h_jμ_j⊗μ_j → hμ⊗μ weakly, with masses near ∂B_N controlled by (2.3) and Cauchy–Schwarz. The second term is ≤ C_φ(N^{−1/2}+N^{−1}) uniformly in j (mean value zero, as in Lemma 2.2). Let j → ∞, then N → ∞. Since μ = κdx', and

½∬_{B_N×B_N}(h(x)−h(y))(φ(x)−φ(y))|x−y|^{−n−1}dxdy = ∫_{B_N}h(x) p.v.∫_{B_N}(φ(x)−φ(y))|x−y|^{−n−1}dy dx → c∫_{R^n}h(−Δ)^{1/2}φdx,

we obtain ∫h(−Δ)^{1/2}φ = 0 for all φ ∈ C_c^∞(R^n) with ∫φ = 0. Since ∫_{B_R}|h|dx ≤ CR^{n+3/2}, Lemma 1.4 shows that h is affine.

*Contradiction.* The plane P_j' = {y'' = p_j+ε_jh(y')} gives, with χ ∈ C_c(R^d), χ = 1 on B_1,

E_j(0,s_j)² ≤ θ^{−n−2}ε_j²∫χ(y)|h_j(y)−h(y')|²dμ_j(y) = o(ε_j²),

because ∫χ|h_j|²dμ_j → ∫χ|h|²dμ, ∫χh_j·h dμ_j → ∫χ|h|²dμ and ∫χ|h|²dμ_j → ∫χ|h|²dμ. This contradicts E_j(0,s_j) > θε_j. ∎

**Corollary 2.4.** There are ε_1 > 0 and C such that 𝓔(x,r) ≤ ε_1 implies

(2.4) 𝓔(x,s) ≤ C(s/r)^{1/2}𝓔(x,r), hence E(x,s) ≤ C(s/r)^{1/2}𝓔(x,r), 0 < s ≤ r.

Moreover for every ε' ∈ (0,ε_1] there are δ = δ(ε') and ε = ε(ε') > 0 such that E(x,R) ≤ ε implies 𝓔(x,δR) ≤ ε'.

*Proof.* Take θ = 1/4. If 𝓔(x,r) ≤ ε_1, then 𝓔(x,θr) ≤ max(θ^{1/2}𝓔(x,r), sup_{θr≤s≤r}E(x,s)) ≤ θ^{1/2}𝓔(x,r). Iterate; for the intermediate s use 𝓔(x,s) ≤ (s/s')^{1/2}𝓔(x,s'), s' ≤ s, which follows from the definition. For the second part let δ^{1/2}C_0^{1/2} ≤ ε', ε = δ^{(n+2)/2}ε'. For δR ≤ s ≤ R, (2.1) gives E(x,s) ≤ δ^{−(n+2)/2}ε = ε'; for s ≥ R, (δR/s)^{1/2}E(x,s) ≤ δ^{1/2}C_0^{1/2} ≤ ε'. ∎

**Proof of Theorem 2.** Let ε = ε(ε_1), δ = δ(ε_1) be as in Corollary 2.4, and liminf_{R→∞}E(x_0,R) < ε. There are R_i → ∞ with E(x_0,R_i) < ε, so 𝓔(x_0,δR_i) ≤ ε_1, and by (2.4) E(x_0,s) ≤ C(s/(δR_i))^{1/2}ε_1 for s ≤ δR_i. For fixed s let i → ∞: E(x_0,s) = 0 for all s > 0. So Σ∩B(x_0,s) lies in an n-plane for every s. By AD-regularity Σ∩B(x_0,1) contains n+1 affinely independent points, so this plane does not depend on s ≥ 1, and Σ lies in one n-plane. By Lemma 1.6 μ is flat. **Theorem 2 is proved.** ∎

## 3. Proposition 4 (codimension one, n = d−1)

From now on n = d−1, K(x) = x/|x|^d, and T[u] = 2∇u⊗∇u−|∇u|²I. Let Φ be the radial function with ∇Φ = K: Φ(x) = −|x|^{2−d}/(d−2) for d ≥ 3, Φ(x) = log|x| for d = 2. Then ΔΦ = w_dδ_0. Let μ ∈ 𝓡 and c(y) = K(−y)1_{|y|≥1}.

**3.1 The constant vector A.** For Lipschitz φ with compact support and a bounded Borel set E that contains a neighbourhood of supp φ put

Λ(φ) = −I_E(φ) + ∫φ(x)∫_{E^c}[K(x−y)−c(y)]dμ(y)dμ(x) − ∫φdμ∫_Ec dμ ∈ R^d.

The inner integral converges absolutely (|K(x−y)−K(−y)| ≤ C|x||y|^{−d} for |y| ≥ 2|x|). By (1.3) and the oddness of K, Λ(φ) does not depend on E. (Formally Λ(φ) = ∫φ(x)∫[K(x−y)−c(y)]dμ(y)dμ(x).) If ∫f dμ = 0, then ∫_{E^c}g_fdμ = −∫f(x)∫_{E^c}[K(x−y)−c(y)]dμ(y)dμ(x), so (1.2) gives ⟨R(fμ),1⟩ = −Λ(f). Since Λ is linear, μ is reflectionless if and only if there is A ∈ R^d with

(3.1) Λ(φ) = A∫φdμ for all compactly supported Lipschitz φ.

**3.2 The potential.** Let U(x) = ∫[Φ(x−y)−(Φ(−y)+x·K(−y))1_{|y|≥1}]dμ(y). For |x| ≤ N the part |y| ≥ 2N converges absolutely (integrand O(|x|²|y|^{−d})), and ∫_{|y|<2N}|Φ(x−y)|dμ(y) is bounded, because μ(B(x,r)) ≤ Cr^{d−1}. By Fubini, ΔU = w_dμ and ∇U(x) = V(x) := ∫[K(x−y)−c(y)]dμ(y) for a.e. x, the integral being absolutely convergent for a.e. x and for all x ∉ Σ. Put u(x) = U(x)−A·x. Then Δu = w_dμ, ∇u = V−A.

**3.3 u is Lipschitz.** Let x ∉ Σ, δ = dist(x,Σ), z ∈ Σ, |x−z| = δ, φ(y) = φ_0(|y−z|/δ) with φ_0 from Lemma 1.2, E = B(z,4δ), m = ∫φdμ ≥ c_0δ^{d−1}. Subtract Λ(φ)/m = A from V(x):

∇u(x) = ∫_EK(x−y)dμ(y) + I_E(φ)/m + m^{−1}∫φ(ξ)∫_{E^c}[K(x−y)−K(ξ−y)]dμ(y)dμ(ξ).

The first term is ≤ δ^{1−d}μ(E) ≤ C, since |x−y| ≥ δ on Σ; the second is ≤ C as in the proof of Lemma 1.2; the third is ≤ C∫_{|y−z|≥4δ}δ|y−z|^{−d}dμ(y) ≤ C. So |∇u| ≤ L = L(d,c_0,C_0) on R^d∖Σ. As Σ has Lebesgue measure 0, u is (after correction on a null set) Lipschitz with constant L.

**3.4 The identity (S).** Let X ∈ C_c^1(R^d;R^d), let φ_ε be a radial mollifier supported in B_ε, and u_ε = u∗φ_ε, μ_ε = μ∗φ_ε. For the smooth function u_ε, div T[u_ε] = 2Δu_ε∇u_ε, so −∫T[u_ε]:DX dx = 2w_dJ_ε, J_ε = ∫μ_ε∇u_ε·X dx. Since ∇u_ε → ∇u in L²_loc, it is enough to show J_ε → 0.

Let K_ε = K∗φ_ε. By the mean value property K_ε = K for |x| ≥ ε, and |K_ε(x)| ≤ C min(ε^{1−d},|x|^{1−d}). Let E = B_N contain a neighbourhood of supp X. For small ε

J_ε = ∬_{E×E}(∫φ_ε(x−ξ)X(x)·K_ε(x−y)dx)dμ(ξ)dμ(y) + ∫μ_ε(x)X(x)·[∫_{E^c}(K(x−y)−c(y))dμ(y)−∫_Ec dμ−A]dx.

The bracket is continuous on supp X, so the second term tends to the same expression with μ_ε dx replaced by dμ. In the first term replace X(x) by X(ξ): the error is ≤ C_Xε∬_{E×E}min(ε^{1−d},|ξ−y|^{1−d})dμdμ ≤ C ε(1+log(N/ε)) → 0. What remains is ∬_{E×E}X(ξ)·K̃_ε(ξ−y)dμdμ with the odd kernel K̃_ε = K_ε∗φ_ε, which is ½∬_{E×E}(X(ξ)−X(y))·K̃_ε(ξ−y)dμdμ. The integrand is ≤ C|ξ−y|^{2−d}, which is μ×μ-integrable on E×E by (1.1), and K̃_ε → K off the diagonal; so the limit is ½∬_{E×E}(X(ξ)−X(y))·K(ξ−y)dμdμ. Altogether J_ε → Σ_i(Λ(X_i)_i−A_i∫X_idμ) = 0 by (3.1).

**3.5 Uniqueness.** Let (μ,u) and (μ,ũ) be stationary potentials, μ ≠ 0. Then ũ−u is harmonic and Lipschitz, so ũ = u+ℓ·x+const. In the sense of distributions div T[ũ]−div T[u] = 2div(∇u⊗ℓ+ℓ⊗∇u−(∇u·ℓ)I) = 2(Δu)ℓ = 2w_dμℓ. Both divergences vanish, so ℓ = 0. **Proposition 4 is proved.** ∎

**3.6 Consequences.** (i) *Scaling.* If u is the stationary potential of μ, then u_{x,r}(z) = (u(x+rz)−u(x))/r is the one of μ_{x,r}.

(ii) *Flat measures.* The stationary potential of κH^{d−1}|_{ {z·e = 0} } with value 0 at 0 is m|z·e|, m = w_dκ/2: its tensor T is constant. If this measure is in 𝓡, then m ∈ [m_1,m_2] with 0 < m_1 ≤ m_2 depending on d, c_0, C_0 only.

(iii) *Compactness.* Let μ_j ∈ 𝓡, 0 ∈ Σ_j, μ_j → μ as in Lemma 1.1, and let u_j be the stationary potential of μ_j with u_j(0) = 0. Then u_j → u locally uniformly on R^d and ∇u_j → ∇u locally uniformly on R^d∖Σ, where u is the stationary potential of μ with u(0) = 0. Indeed, the u_j are Lipschitz with the constant L; let u be the limit of a subsequence. Then Δu = w_dμ. If G is compact and G∩Σ = ∅, then G∩Σ_j = ∅ for large j by Lemma 1.1, so the harmonic functions u_j converge with their derivatives near G. As |Σ| = 0 and |∇u_j| ≤ L, ∇u_j → ∇u in L²_loc, so (S) holds for u. By 3.5 the limit does not depend on the subsequence.

## 4. Codimension one: regular points and rigidity

Let μ ∈ 𝓡 (n = d−1) with stationary potential u. A point x ∈ Σ is **regular** if there are ρ > 0 and a harmonic function v on B(x,ρ) with

(4.1) u−u(x) = |v| on B(x,ρ), Σ∩B(x,ρ) = {v = 0}∩B(x,ρ).

Let Reg be the set of regular points and S = Σ∖Reg. Every point of Σ∩B(x,ρ) in (4.1) is regular, so S is closed. Put F = |∇u|² on R^d∖Σ and F = |∇v|² near a regular point. This is consistent, because ∇u = ±∇v off {v = 0} and {v = 0} has empty interior. So **F is continuous and subharmonic on the open set R^d∖S**: locally F = |∇f|² with f harmonic, and ΔF = 2|D²f|² ≥ 0. Moreover F ≤ L².

(*Why this is the right object.* For smooth Σ the condition "average of ∇u from both sides = 0" says that u is locally constant on Σ and that its two outward normal derivatives are equal. Then u−c on one side and −(u−c) on the other side fit together to a C¹, hence harmonic, function.)

**Lemma 4.1.** There are ε_2, δ_0 ∈ (0,1/4], depending only on d, c_0, C_0, such that for μ ∈ 𝓡, x ∈ Σ, r > 0 with E(x,r) ≤ ε_2 there is a harmonic v on B(x,δ_0r) with (4.1) for ρ = δ_0r and |∇v| ≤ L. In particular Σ∩B(x,δ_0r) ⊂ Reg.

*Proof.* Let x = 0, r = 1, u(0) = 0.

(a) *Closeness to flat pictures.* For every κ > 0 there is κ' > 0 such that 𝓔(y,s) ≤ κ', y ∈ Σ, implies: there are a unit vector e = e(y,s) and m = m(y,s) ∈ [m_1,m_2] with

(4.2) |u(y+z)−u(y)−m|z·e|| ≤ κs for |z| ≤ 10s; |(q−y)·e| ≤ κs for q ∈ Σ∩B(y,10s); and every q ∈ y+e^⊥ with |q−y| ≤ 10s has distance ≤ κs from Σ.

Otherwise there are μ_j ∈ 𝓡, 0 ∈ Σ_j, 𝓔_j(0,1) → 0, violating (4.2) for y = 0, s = 1. A subsequence converges to some μ ∈ 𝓡; E_j(0,R) ≤ R^{1/2}𝓔_j(0,1) → 0 for each R ≥ 1, so supp μ lies in a plane by (2.2), and μ is flat by Lemma 1.6. By 3.6 the potentials converge uniformly on bounded sets to some m|z·e|, m ∈ [m_1,m_2], and the supports converge as in Lemma 1.1. So (4.2) holds for large j, a contradiction.

(b) *Uniform smallness.* Fix a small κ, later chosen depending on d, c_0, C_0, with its κ'. If ε_2 is small enough, then by (2.1) and Corollary 2.4 there is δ_1 ∈ (0,1/4), depending only on d, c_0, C_0, with

(4.3) 𝓔(y,s) ≤ κ'(s/δ_1)^{1/2} for all y ∈ Σ∩B_{1/2}, 0 < s ≤ δ_1.

So (4.2) holds for these y, s, and even with a constant κ(s) → 0 as s → 0, uniformly in y.

(c) *Directions.* Let ν(y,s) be the unit normal of an optimal plane for E(y,s), up to sign. By Lemma 1.5 and (4.3), ν(y,s) and ν(y,2s) differ (up to sign) by at most Cκ'(s/δ_1)^{1/2}; the sum over dyadic scales is ≤ Cκ'. The argument of Lemma 1.5 also shows: for y ∈ Σ∩B_{δ_1/4}, ν(y,δ_1/2) and e_0 := ν(0,δ_1) differ by ≤ Cκ' (both planes are close to Σ∩B(y,δ_1/2) in the L² sense), and e(y,s) differs from ν(y,s) by ≤ C(κ+κ'). So if κ and κ' are small, we can choose the signs such that |e(y,s)−e_0| ≤ 1/20 for all y ∈ Σ∩B_{δ_1/4}, 0 < s ≤ δ_1/2.

(d) *Graph.* If y, q ∈ Σ∩B_{δ_1/8}, s = |y−q| > 0, then (4.2) gives |(q−y)·e_0| ≤ κs+s/20 ≤ s/10. Let π_0 be the orthogonal projection onto e_0^⊥. Hence Σ∩B_{δ_1/8} is contained in the graph {p+g(p)e_0} of a function g with Lipschitz constant ≤ 1/9. The compact set D = π_0(Σ∩{|y| ≤ δ_1/10}) contains the disc D_0 = {p ∈ e_0^⊥ : |p| ≤ δ_1/40}: otherwise let p ∈ D_0∖D, let q = π_0(y) be a point of D nearest to p, t = |p−q| > 0. As 0 ∈ D, t ≤ |p| ≤ δ_1/40, |q| ≤ δ_1/20, |y| ≤ δ_1/18. The point q' of y+e(y,t)^⊥ with π_0(q') = p has |q'−y| ≤ 1.1t, and by (4.2) there is y' ∈ Σ with |y'−q'| ≤ κt; so |π_0(y')−p| ≤ κt < t and |y'| ≤ δ_1/18+1.2t < δ_1/10, contradicting the choice of q. So the graph of g over D_0 is contained in Σ, and Σ∩B_{δ_1/40} is contained in this graph. Put δ_0 = δ_1/80, 𝒬 = B_{δ_0}, Γ = Σ∩𝒬, and let 𝒬^± be the parts of 𝒬 above and below the graph (in the direction e_0); 𝒬∖Γ = 𝒬^+∪𝒬^−.

(e) *u is constant on the graph over D_0.* Let y, q be two points of this graph, N ≥ 1, and y = y_0,…,y_N = q the points of the graph over equidistant points of the segment [π_0(y),π_0(q)]. Then |y_{i+1}−y_i| ≤ s_N := 1.1|y−q|/N, and by (4.2) with the constant κ(s_N), |u(y_{i+1})−u(y_i)| ≤ (1+m_2)κ(s_N)s_N. The sum over i is ≤ C κ(s_N)|y−q| → 0 as N → ∞. So u(q) = u(y). Hence u = u(0) = 0 on Σ∩B_{2δ_0}.

(f) *u > 0 on 𝒬∖Γ.* Let z ∈ 𝒬∖Γ, let y ∈ Σ be nearest to z, s = |z−y| ≤ |z| < δ_0. Then |y| < 2δ_0, so u(y) = 0. If the foot point q of z on y+e(y,s)^⊥ satisfied |z−q| < (1−κ)s, then (4.2) would give dist(z,Σ) < s. So |(z−y)·e(y,s)| ≥ (1−κ)s and u(z) ≥ m_1(1−κ)s−κs > 0 if κ is small.

(g) *The harmonic function.* Let v = u on 𝒬^+, v = −u on 𝒬^−, v = 0 on Γ. Since u = 0 on Γ and every segment from 𝒬^+ to 𝒬^− meets Γ, v is Lipschitz on 𝒬 with constant L. The functions v^± = max(±v,0) are ≥ 0, Lipschitz, and harmonic where they are positive; so they are subharmonic in 𝒬. Let ν^± = Δv^± ≥ 0, measures on Γ. We have ν^++ν^− = Δu = w_dμ and Δv = ν^+−ν^− in 𝒬. Let y ∈ Γ, s → 0, e = e(y,s), m = m(y,s), v^±_{y,s}(z) = v^±(y+sz)/s. By (4.2) with constant κ(s) → 0, v^±_{y,s}−m(z·e)^± → 0 uniformly on B_1: the set {z ∈ B_2 : z·e > κ(s)} is connected, does not meet (Σ−y)/s, and contains a point above the graph, namely e_0; similarly below. Let χ ∈ C_c^∞(B_1) be radial, χ ≥ 0, χ(0) > 0, and χ_{y,s}(q) = χ((q−y)/s). Then

s^{1−d}∫χ_{y,s}dν^± = ∫v^±_{y,s}Δχdz = m∫(z·e)^±Δχdz+o(1) = m∫_{e^⊥}χdH^{d−1}+o(1).

The main terms are equal and ≥ c > 0. So ∫χ_{y,s}dν^+/∫χ_{y,s}dν^− → 1 for **every** y ∈ Γ. On the other hand ν^± = a^±μ with bounded a^±, and for μ-a.e. y, ∫χ_{y,s}dν^±/∫χ_{y,s}dμ → a^±(y) (Lebesgue points of the doubling measure μ). Hence a^+ = a^− μ-a.e. and Δv = 0 in 𝒬. So v is harmonic, u = |v| in 𝒬, {v = 0} = Γ, and |∇v| ≤ L. ∎

**Lemma 4.2 (the singular set is negligible).** For every η ∈ (0,1) there is λ ∈ (0,1), depending on η, d, c_0, C_0, such that for μ ∈ 𝓡, x ∈ Σ, r > 0 there are z ∈ Σ∩B(x,r/2) and s ∈ [λr,r/4] with E(z,s) ≤ η. Consequently μ(S) = 0, H^{d−1}(S) = 0, and R^d∖S is connected.

*Proof.* There is c_1 ∈ (0,1/8) such that some ball B(p,c_1r) with |p−x| < r/8 does not meet Σ. Otherwise take a maximal 4c_1r-separated set in B(x,r/16); it has ≥ cc_1^{−d} points, and near each of them there is a point y_i ∈ Σ at distance ≤ c_1r; the balls B(y_i,c_1r) are disjoint, so μ(B(x,r)) ≥ cc_1^{−d}c_0(c_1r)^{d−1}, which exceeds C_0r^{d−1} if c_1 is small. Let ρ_0 = dist(p,Σ) ∈ [c_1r,r/8], z ∈ Σ, |z−p| = ρ_0, e = (p−z)/ρ_0; z ∈ B(x,r/2). By Lemma 1.3 (n+1 = d), ∫_{B(z,ρ_0)}|(y−z)·e||y−z|^{−d}dμ(y) ≤ C_2. For s ≤ ρ_0, the plane z+e^⊥ gives

E(z,s)² ≤ s^{−d−1}∫_{B(z,s)}|(y−z)·e|²dμ ≤ s^{−d}∫_{B(z,s)}|(y−z)·e|dμ.

With s_k = 2^{−k}ρ_0 and Σ_{k: s_k>t}s_k^{−d} ≤ 2t^{−d} we get Σ_{k=0}^{k_0}E(z,s_k)² ≤ 2C_2. So E(z,s_k)² ≤ 2C_2/(k_0+1) ≤ η² for one k ≤ k_0 = k_0(η). This proves the first claim.

Take η = ε_2. By Lemma 4.1, B(z,δ_0s)∩S = ∅, and B(z,δ_0s) ⊂ B(x,r). So μ(S∩B(x,r)) ≤ (1−c)μ(B(x,r)) for all x ∈ Σ, r > 0, with c > 0 independent of x, r. By Lebesgue's density theorem μ(S) = 0, and H^{d−1}(S) ≤ Cμ(S) = 0. Finally let a, b ∈ R^d∖S, a ≠ b, and let B(a,t), B(b,t) be disjoint from S. The projection of S onto (b−a)^⊥ is H^{d−1}-null, so there is a segment parallel to b−a from B(a,t) to B(b,t) that does not meet S. So R^d∖S is connected. ∎

**Lemma 4.3 (rigidity).** Let μ ∈ 𝓡 and M = sup_{R^d∖S}F. If F(y_0) = M for some y_0 ∈ R^d∖S, then μ is flat.

*Proof.* By the strong maximum principle F ≡ M on the connected open set R^d∖S. So 0 = ΔF = 2|D²f|² for the local harmonic functions f (f = u or f = v), and the matrix ∇u⊗∇u = ∇f⊗∇f is locally constant on R^d∖S, hence constant, = P⊗P with |P|² = M. So ∇u ∈ {P,−P} a.e. We have M > 0, since otherwise u is constant and μ = 0. Let e = P/|P|. The Lipschitz function u satisfies ∂_{e'}u = 0 a.e. for e' ⊥ e, so u(x) = G(x·e) with G' = ±|P| a.e. As Δu ≥ 0, G is convex, so G' is non-decreasing. Since μ ≠ 0, u is not affine. Hence G(t) = c+|P||t−a|, and μ = (2|P|/w_d)H^{d−1}|_{ {x·e = a} }. ∎

## 5. Theorem 1

Let μ be (d−1)-AD-regular and reflectionless, μ ∈ 𝓡 = 𝓡(d,d−1,c_0,C_0), u its stationary potential (Proposition 4), and M = sup_{R^d∖S}F = sup_{R^d∖Σ}F ∈ (0,L²]. (The two suprema agree, because F is continuous on R^d∖S and Σ has empty interior.) Choose y_j ∈ R^d∖Σ with F(y_j) → M, z_j ∈ Σ nearest to y_j, ρ_j = |y_j−z_j| > 0. F is invariant under the scaling 3.6(i): F_{x,r}(z) = F(x+rz).

**Step 1. E(z_j,Kρ_j) → 0 for every K ≥ 1.** Consider μ_j = μ_{z_j,ρ_j} with potentials u_j and y_j' = (y_j−z_j)/ρ_j; |y_j'| = dist(y_j',Σ_j) = 1. From every subsequence we can choose a further one with μ_j → μ_∞ ∈ 𝓡, u_j → u_∞ as in 3.6(iii), y_j' → y_∞. By Lemma 1.1 dist(y_∞,Σ_∞) = 1. By 3.6(iii) F_j → F_∞ locally uniformly on R^d∖Σ_∞. So F_∞ ≤ M on R^d∖Σ_∞, hence on R^d∖S_∞, and F_∞(y_∞) = lim F(y_j) = M. By Lemma 4.3 μ_∞ is flat, and (2.2) gives E_{μ_j}(0,K) → 0 along this subsequence.

**Step 2. Flatness at all larger scales.** Let ε_3 = min(ε_2,ε/2), with ε_2 from Lemma 4.1 and ε from Theorem 2. *Claim: for all large j, E(z_j,R) ≤ ε_3 for all R ≥ ρ_j.* Suppose that the claim fails for infinitely many j; consider only these j, and let s_j = inf{R ≥ ρ_j : E(z_j,R) > ε_3}. For every K, (2.1) and Step 1 give E(z_j,R) ≤ K^{(d+1)/2}E(z_j,Kρ_j) ≤ ε_3 for ρ_j ≤ R ≤ Kρ_j and large j; so s_j/ρ_j → ∞. There is t_j ∈ [s_j,2s_j] with E(z_j,t_j) > ε_3, so by (2.1)

(5.1) E(z_j,2s_j) ≥ 2^{−(d+1)/2}ε_3, while E(z_j,s_j/2) ≤ ε_3 ≤ ε_2 for large j.

Rescale: μ_j = μ_{z_j,s_j}, u_j its potential with u_j(0) = 0, y_j' = (y_j−z_j)/s_j → 0. Pass to a subsequence with μ_j → μ_∞ ∈ 𝓡, u_j → u_∞. By Lemma 4.1 (r = 1/2), u_j = |v_j| on B_{δ_0/2} with v_j harmonic, v_j(0) = 0, |∇v_j| ≤ L. A further subsequence of v_j converges in C¹ on compact subsets of B_{δ_0/2} to a harmonic v_∞, and u_∞ = |v_∞| there. Since |∇v_j(y_j')|² = F(y_j) → M and y_j' → 0,

|∇v_∞(0)|² = M > 0.

So near 0 the set {v_∞ = 0} is a smooth hypersurface, Δ|v_∞| = 2|∇v_∞|H^{d−1}|_{ {v_∞ = 0} }, and Σ_∞ = {v_∞ = 0} near 0. Therefore 0 is a regular point of μ_∞ and F_∞(0) = M. As in Step 1, F_∞ ≤ M on R^d∖S_∞. By Lemma 4.3 μ_∞ is flat, and (2.2) gives E_{μ_j}(0,2) → 0. This contradicts (5.1), because E_{μ_j}(0,2) = E(z_j,2s_j). The claim is proved.

**Step 3.** Fix one j as in the claim. Then liminf_{R→∞}E(z_j,R) ≤ ε_3 < ε, z_j ∈ Σ. By Theorem 2 μ is flat. **Theorem 1 is proved.** ∎

*Comment.* The compactness class 𝓡 is used three times: for the zoom at almost maximal points, for the exit scale, and inside Theorem 2. The subharmonicity of F is used only through the strong maximum principle on R^d∖S. No information on F or u at the singular set is needed, except that S is H^{d−1}-null.

## 6. Theorem 3

Let (μ,u) be a stationary potential, μ ≠ 0, L a Lipschitz constant of u, x_0 ∈ Σ = supp μ, u ≥ u(x_0) on Σ. No regularity of μ is assumed. Translate and add a constant: x_0 = 0, u(0) = 0, u ≥ 0 on Σ. Put for r > 0, with u_ν = ∇u·x/|x|,

D(r) = ∫_{B_r}|∇u|²dx, h(r) = ∫_{∂B_r}u²dσ, a(r) = w_d∫_{B_r}u dμ ≥ 0.

**6.1 Identities.** D and h are locally absolutely continuous on (0,∞). For a.e. r

(6.1) rD'(r) = (d−2)D(r)+2r∫_{∂B_r}u_ν²dσ,
(6.2) ∫_{∂B_r}uu_νdσ = D(r)+a(r),
(6.3) rh'(r) = (d−1)h(r)+2r(D(r)+a(r)).

For (6.1) use (S) with X = η(|x|)x, η ∈ C_c^∞([0,∞)) constant near 0: T[u]:DX = (2−d)η|∇u|²+|x|η'(|x|)(2u_ν²−|∇u|²); let η approximate 1_{[0,r]} at a Lebesgue point r. For (6.2) test Δu = w_dμ with the Lipschitz function η(|x|)u. For (6.3) differentiate h(r) = r^{d−1}∫_{S^{d−1}}u(rω)²dω and use (6.2).

**6.2 Positivity.** h(r) > 0 for all r > 0. If h(r) = 0, then u = 0 on ∂B_r, so u ≤ 0 in B_r because u is subharmonic; so u = 0 on Σ∩B_r, and testing Δu = w_dμ with u1_{B_r} ∈ W_0^{1,∞}(B_r) gives D(r) = −w_d∫_{B_r}u dμ = 0. Then u = 0 in B_r and 0 ∉ Σ, a contradiction. In the same way D(r) > 0.

**6.3 The frequency.** Let N = rD/h > 0 and b = ra/h ≥ 0, so r∫_{∂B_r}uu_ν = (N+b)h. By (6.1)–(6.3) and the Cauchy–Schwarz inequality ∫_{∂B_r}u_ν² ≥ (∫_{∂B_r}uu_ν)²/h, for a.e. r

(6.4) N'/N = 2(∫_{∂B_r}u_ν²/D − ∫_{∂B_r}uu_ν/h) ≥ 2((D+a)²/(Dh)−(D+a)/h) = 2(D+a)a/(Dh), that is, N' ≥ 2b(N+b)/r ≥ 0.

(6.5) (d/dr)log(h(r)r^{−d−1}) = 2(N+b−1)/r.

Since u(0) = 0, h(r) ≤ L²w_dr^{d+1}.

*N ≤ 1.* If N(r_0) > 1, then N+b−1 ≥ N(r_0)−1 for r ≥ r_0 and (6.5) gives h(r)r^{−d−1} → ∞ as r → ∞, a contradiction.

*N(0+) = 1.* Let N(0+) = lim_{r→0}N(r) ∈ [0,1] be < 1, and choose R > 0 and κ > 0 with N ≤ 1−κ on (0,R]. By (6.4) ∫_0^R2b²ds/s ≤ N(R) ≤ 1. By (6.5) and h ≤ L²w_dr^{d+1}, for 0 < r < R

−C_R ≤ ∫_r^R(N+b−1)ds/s ≤ (∫_r^Rb²ds/s)^{1/2}(log(R/r))^{1/2}−κlog(R/r) → −∞ (r → 0), a contradiction.

So N ≡ 1. Then (6.4) gives b = 0 a.e., so a ≡ 0, and equality holds in the Cauchy–Schwarz inequality for a.e. r: u_ν = λ(r)u on ∂B_r with λ(r) = D/h = 1/r.

**6.4 Homogeneity about every point of Σ.** From x·∇u = u a.e. and the continuity of u we get u(tx) = tu(x) for t > 0. From a ≡ 0 and u ≥ 0 on Σ we get u = 0 on Σ. So every x_1 ∈ Σ satisfies the hypothesis of the theorem: u ≥ 0 = u(x_1) on Σ. Therefore also (x−x_1)·∇u(x) = u(x) a.e. Subtract: x_1·∇u = 0 a.e., so u(x+tx_1) = u(x) for all x ∈ R^d, t ∈ R, x_1 ∈ Σ. Consequently Σ + tx_1 = Σ. As 0 ∈ Σ and Σ is closed, Σ is a linear subspace V, and u(x) = G(x'') with x'' the projection of x onto V^⊥, G Lipschitz on V^⊥ and harmonic on V^⊥∖{0}.

**6.5 End.** V ≠ R^d, since u = 0 on V and μ ≠ 0. If dim V^⊥ ≥ 2, a function with bounded gradient which is harmonic off one point is harmonic, so Δu = 0, a contradiction. So V = e^⊥ for a unit vector e, and u(x) = α(x·e)^++β(x·e)^−, α+β > 0 because Δu = (α+β)H^{d−1}|_V = w_dμ ≠ 0. In (S) take X = ηe, η ∈ C_c^1: ∫(∂_eu)²∂_eη dx = 0, so (∂_eu)² is constant, α² = β². As α+β > 0, α = β =: m > 0. Undoing the normalization, u(x) = c+m|x·e−a| and μ = (2m/w_d)H^{d−1}|_{ {x·e = a} }. If u is constant on Σ, the hypothesis holds at every point of Σ. **Theorem 3 is proved.** ∎

## 7. Tests on special cases and sharpness of the hypotheses

**7.1 Independent proof for d = 2.** For d = 2, (S) says that p = u_x²−u_y², q = 2u_xu_y satisfy p_x+q_y = 0 and q_x−p_y = 0 in the sense of distributions, that is, (u_x−iu_y)² = p−iq is holomorphic in the whole plane. It is bounded, hence constant: ∇u ∈ {P,−P} a.e. As in Lemma 4.3 u = c+|P||x·e−a|. So in the plane **every** stationary potential with μ ≠ 0 is flat, without lower regularity and without the hypothesis of Theorem 3. This agrees with Theorems 1 and 3. For d ≥ 3, tr T = (2−d)|∇u|² ≠ 0 and there is no holomorphic quantity; the substitute is the subharmonic function F.

**7.2 Parallel hyperplanes.** For μ = Σ_iκ_iH^{d−1}|_{ {x·e = a_i} }, a_1 < … < a_k, the potential is u = G(x·e), G'' = w_dΣκ_iδ_{a_i}, and (S) requires G'(a_i−)²=G'(a_i+)², so G'(a_i−)+G'(a_i+) = 0 for each i. These sums increase strictly with i, so k = 1.

**7.3 Periodic sheets.** Let μ be periodic in d−1 independent directions of the hyperplane {x_d = 0}, with Σ in a slab. By uniqueness of the potential u(x+p)−u(x) is constant for every period p, so u = ℓ·x'+(periodic in x'), and ∇u → (ℓ,±m^±) exponentially fast as x_d → ±∞, with m^++m^− > 0 (total charge per cell). By (S) the horizontal means of T_jd = 2u_ju_d (j < d) and of T_dd = 2u_d²−|∇u|² do not depend on the height; the first gives ℓ_j(m^++m^−) = 0, so ℓ = 0, and the second gives (m^+)² = (m^−)² =: m². If S = ∅, the horizontal mean of the subharmonic function F is a bounded convex function of x_d, hence the constant m². Since T_dd ≤ F, we get T_dd = F, so ∇'u = 0 and μ is flat. This agrees with Theorem 1.

**7.4 Cones.** If Σ is a closed cone such that u is constant on Σ (for example Σ∖{0} smooth, since then u is constant on each component of Σ∖{0} and all components have 0 in their closure), Theorem 3 applies and μ is flat. So cones over smooth hypersurfaces of the sphere, minimal or not, are not reflectionless unless they are hyperplanes. The same argument excludes finite unions of k ≥ 2 hyperplanes with a common point: u is locally constant on the smooth part of Σ by Lemma 4.1 and continuous, and the closures of the pieces are connected through the common point.

**7.4a Two slowly diverging sheets.** Let Σ consist of two disjoint sheets whose distance at scale R is δR with δ → 0 (parallel sheets, or sheets like {x_d = ±log(2+|x'|)}). Then E(x_0,R) ≈ δ → 0, so this is a natural test for Theorem 2. It is excluded by Lemma 2.2: after rescaling to R = 1 the pairs of points on different sheets contribute ≈ ∬δ²(|x'−y'|²+δ²)^{−(n+1)/2}dx'dy' ≈ δ to the left side, while the right side is ≈ δ². (The repulsion of two charged sheets does not decay with the distance, and the curvature cannot balance it.)

**7.5 Supports with an edge** (half-planes, truncated planes): excluded by Lemma 1.3, the force at an edge diverges logarithmically if the density is bounded below. Bounded supports (spheres) are not AD-regular for all r > 0.

**7.6 The statement is of Liouville type; local non-flat examples exist.** If v is harmonic in a ball and ∇v ≠ 0 on {v = 0}, then u = |v| satisfies Δu = 2|∇v|H^{d−1}|_{ {v = 0} } and (S) for X supported in the ball, because T[u] = T[v]. So no local argument can prove flatness.

**7.7 Growth and lower regularity are really used.** Both examples below satisfy (S) on R^d, u ≥ 0, and u = 0 on supp μ, but u is not Lipschitz on R^d.

- u = |x_1x_2|. Here F = x_1²+x_2².
- u = |Re (x_1+ix_2)^{3/2}| (well defined, since z^{3/2} is determined up to sign). Σ consists of three half-hyperplanes with a common edge, under angles of 120°, F = (9/4)|x_1+ix_2|. T[u] is bounded near the edge, which has codimension 2, so (S) holds across it. At the edge the lower bound μ(B(x,r)) ≥ c_0r^{d−1} fails: μ(B(x,r)) ≈ r^{d−1/2}, and the rescalings u(r·)/r tend to 0. So (S) alone allows branch points of codimension 2; the lower bound is what keeps the limits of rescalings in the class 𝓡.

## 8. Remarks

1. The proof of Theorem 1 gives more information on 𝓡 in codimension one: Theorem 2 and Lemmas 1.2, 1.3, 1.6 hold in every codimension; Proposition 4 and Section 4 use n = d−1 essentially (Φ is harmonic only for n = d−1).
2. The lower bound μ(B(x,r)) ≥ c_0r^{d−1} is used for the Lipschitz bound 3.3, for the compactness of 𝓡 (supports converge), and in Lemma 4.2. Theorem 3 does not need it.
3. The statements are correct as they stand. No correction is needed.
4. Imported facts: De la Vallée Poussin/Lebesgue differentiation for doubling measures; the density theorem H^{d−1} ≲ μ; L² convergence of truncated Riesz transforms on R^n; the strong maximum principle; compactness of weakly convergent measures. No theorem on uniform rectifiability is used.

## 9. Literature (searched only after the proofs were written, 23:43–23:46 PT)

- *The question.* Jaye–Nazarov, arXiv:1309.6661, Question 1.2(2), ask whether an AD-regular reflectionless measure for the s-Riesz transform, s an integer, is a multiple of H^s on an s-plane (published version: J. Anal. Math. 135 (2018) 599–638 and J. Eur. Math. Soc. 21 (2019) 549–583). Their definition also requires that the Riesz transform is bounded in L²(μ); the definition in the statements file does not, so the class treated here is not smaller. The case n = 1 is known: Jaye–Nazarov, Lecture Notes in Math. 2116 (2014) 199–229.
- *Status in 2026.* Tolsa's ICM survey, arXiv:2607.16457, Question 4.10, lists 2 ≤ n ≤ d−1 as open and says explicitly that the answer is not known "even in the n-Ahlfors regular case with n = d−1". I found no later solution. Thus Theorem 1 is new for d ≥ 3, as far as this short search can tell.
- *Nearest results.* Chen–Liu–Liu, arXiv:2609.32179 (September 2026), Theorem 1.3: a reflectionless measure which coincides with a flat measure outside a ball is flat (all n, no lower regularity inside the ball); Theorem 1.2: Lipschitz graphs of finite Ḣ^{1/2} energy with density asymptotically constant in L². For AD-regular measures Theorem 2 contains the first of these, because exact flatness outside a ball implies E(x_0,R) → 0. I did not find Theorem 2.
- *Uniform rectifiability* in codimension one: Nazarov–Tolsa–Volberg, arXiv:1212.5229. Not used here.
- *Theorem 3 and Section 4.* The closest work is Tavares–Terracini, Calc. Var. Partial Differential Equations 45 (2012) 273–317 (arXiv:1002.3822): nodal sets of segregated configurations under a weak reflection law, with the same Pohozaev identity and Almgren's frequency function; there the functions vanish on the support of the measures by definition. Theorem 3 (only u ≥ u(x_0) on supp μ, global conclusion) was not found; its method is standard.
- *Disclosure.* No result from a public copy of this repository appeared or was opened. One search result was a third-party web summary of the ICM lecture; the text shown contained only the open status of the question.

## 10. Logical dependencies and points for a referee

Section 1 is self-contained. Theorem 2 uses Lemmas 1.1, 1.4, 1.5, 1.6 and Section 2 only. Proposition 4 uses 1.1–1.2 and Lemma 1.2 (its proof) only. Lemma 4.1 uses Corollary 2.4, Lemmas 1.1, 1.5, 1.6 and 3.6. Lemma 4.2 uses Lemmas 1.3 and 4.1. Lemma 4.3 uses Lemma 4.2. Theorem 1 uses Lemmas 4.1, 4.3, Proposition 4 and Theorem 2. Theorem 3 is independent of everything else. There is no circularity.

Since Theorem 1 answers a question that is listed as open, the following steps deserve an independent check first: Lemma 1.6 (first part), Lemma 2.3 (strong convergence and the equation for h), Lemma 4.1(e)–(g) (u is constant on the regular part and v is harmonic across it), and Step 2 in Section 5 (flatness at all larger scales).
