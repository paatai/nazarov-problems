Curated by Paata Ivanisvili

# N131: short components do not change the exponent in the Amrein–Berthier–Nazarov inequality (third round, constructor A)

**Status.** κ* = π is NOT proved here. Proved: Theorem 1 (short components of Σ can be removed at the price e^{εT}), Corollaries 2 and 3 (exponent π for EVERY measurable S if Σ consists of one interval, or of two intervals of equal length, and boundedly many short intervals at arbitrary positions; also with S and Σ exchanged), Theorem 4 (an exact weighted form of the one-interval theorem), Theorem 5 (for bounded numbers of components the best exponent is attained at an optimal pair of fixed shapes, and uniformity is automatic). Section 8 names one pointwise inequality, (PW), that would give the exponent π for all sets Σ with boundedly many components and all measurable S; it is proved if S or Σ is an interval, tested numerically in general, and open.

## 0. Setting

f^(ξ) = ∫f(x)e(−xξ)dx, e(t) = e^{2πit}. PW_Σ = {F ∈ L²(ℝ) : F^ = 0 a.e. off Σ}. For S, Σ of finite positive measure
 δ(S,Σ) = 1 − ‖P_SP_Σ‖² = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖_2 = 1}.
δ(S,Σ) = δ(Σ,S) (up to a reflection), δ does not change under translations of S or Σ, it decreases if S or Σ grows, and δ(tS,Σ/t) = δ(S,Σ). For the constant C(S,Σ) of the sheet 1/C ≤ δ ≤ 2/C. So "exponent κ" means δ(S,Σ) ≥ C_ε^{-1}e^{−(κ+ε)|S||Σ|}. "Interval" = bounded interval of positive length. A sum of sets is the Minkowski sum.

Known facts that are used:
- (N) δ(S,Σ) ≥ c_0e^{−C_0|S||Σ|} with absolute constants c_0 ∈ (0,1), C_0 ≥ 1 (Nazarov 1993, Theorem 2.2).
- (TN) If p(x) = Σ_jp_j(x)e(μ_jx), μ_j real, p_j polynomials with n coefficients altogether, I is an interval, E ⊂ I measurable, |E| > 0, then sup_I|p| ≤ (C_1|I|/|E|)^{n−1}sup_E|p|, C_1 absolute (Nazarov 1993, Theorem 1.5; polynomials times exponentials are limits of exponential sums with n frequencies).
- (O) δ(S,I) ≥ c(ε)e^{−(π+ε)|S||I|} for every interval I and every S (sheet N131; Abreu–Speckbacher).
- (M2) δ(S,I_1∪I_2) ≥ c(ε)e^{−(π+ε)|S|(|I_1|+|I_2|)} for intervals with |I_1| = |I_2|, any distance, every S (Theorem M2 of round 2, audited).
- (R) For all m and ε there are Q, C: if Σ is contained in m intervals of length ≤ b and S has finite measure, there is a union S* of at most Q intervals with |S*| ≤ (1+ε)|S| and δ(S,Σ) ≥ C^{-1}e^{−εb|S|}δ(S*,Σ) (sheet N131, "Reduction to finitely many intervals").

## 1. Results

**Theorem 1.** For all integers q, M ≥ 1 and all ε ∈ (0,1] there are ρ ∈ (0,1) and C < ∞, depending only on q, M, ε, with the following property. Let S be a union of at most M intervals, Σ′ measurable with 0 < |Σ′| < ∞, and let R_1,…,R_q be intervals with |R_j| ≤ ρ|Σ′|. Put Σ = Σ′∪R_1∪…∪R_q, T = |S||Σ′| and S^♯ = S+[−(ε/M)|S|, 0]. Then S^♯ is a union of at most M intervals, |S^♯| ≤ (1+ε)|S|, and
  δ(S,Σ) ≥ C^{-1}e^{−εT} δ(S^♯, Σ′+[0,ε|Σ′|]).
All positions are arbitrary: S, Σ′ and the R_j may have gaps of any size.

**Corollary 2.** For every q and ε ∈ (0,1] there are ρ > 0, C < ∞: if Σ ⊂ I∪R_1∪…∪R_q with intervals I, R_j and |R_j| ≤ ρ|I|, then for EVERY measurable S of finite measure
  C(S,Σ) ≤ Ce^{(π+ε)|S||I|}.

**Corollary 3.** The same with I replaced by I_1∪I_2, |I_1| = |I_2|, at any distance, and |R_j| ≤ ρ|I_1|:
  C(S,Σ) ≤ Ce^{(π+ε)|S|(|I_1|+|I_2|)}.
Since δ(S,Σ) = δ(Σ,−S), the roles of S and Σ can be exchanged in both corollaries.

**Theorem 4 (weights that increase with the distance).** Let S be a finite union of intervals, J an interval with |J| = |S|, and ϱ : ℝ → [0,∞] nondecreasing on (0,∞) and nonincreasing on (−∞,0). If |g^(0)|² ≤ K∫|g^|²ϱ for all g ∈ L²(J), then |f^(0)|² ≤ K∫|f^|²ϱ for all f ∈ L²(S). (ϱ = 1 off an interval I ∋ 0, ϱ = 0 on I: this is the one-interval theorem, pointwise.)

**Theorem 5 (optimal shapes exist).** For finite unions of intervals S, Σ let κ(S,Σ) = limsup_{t→∞}t^{-1}log(1/δ(S,tΣ)), and let κ_{M,N} be the supremum of κ(S,Σ) over all S, Σ with |S| = |Σ| = 1 and at most M, resp. N components. Then
(i) the supremum κ_{M,N} is attained;
(ii) for every ε > 0 there is C = C(M,N,ε) with δ(S,Σ) ≥ C^{-1}e^{−(κ_{M,N}+ε)|S||Σ|} for all S, Σ with at most M, N components;
(iii) if κ_{M,N} = π for all M (N fixed), then C(S,Σ) ≤ C(N,ε)e^{(π+ε)|S||Σ|} for every measurable S and all Σ with at most N components.
So for bounded numbers of components the question is semiclassical: fixed shapes, t → ∞; uniformity is automatic, and it is enough to study an optimal pair.

Remark. For q ≥ 1 no statement of the kind of Corollary 2 was known when the short intervals are not far from I: the hull of Σ can be much longer than |Σ|, and the theorem on separated pieces needs distances ≥ K(q,ε)|I|.

## 2. Proof of Theorem 1: constants, and the choice of a cluster

*Normalization.* By a dilation |S| = 1; then |Σ′| = T. Let δ = δ(S,Σ). We shall have ρ ≤ 1/q, so |Σ| ≤ 2T and by (N)
 (2.1) δ ≥ c_0e^{−AT}, A := 2C_0 ≥ 2.
If T ≤ T_0, the theorem holds with C = e^{AT_0}/c_0, because δ(·,·) ≤ 1. So let T ≥ T_0, where T_0 depends on q, M, ε only ("T is large").

*Constants*, depending only on q, M, ε, in the order of their choice:
 ℓ = ε/M (length of the windows), γ = ε/16, C_5 = q(A+1)+A, N_w = 10M²/ε, η = min(γ/q, γ/(2N_w));
 for Λ ≥ 1: κ(Λ) = γ/(10Λ²), K(Λ) = (πκ)^{-1}exp(4κC_5/ε) (so K(Λ) ≥ 50Λ²);
 D_0 = 1, Λ_i = 1+MD_i, D_{i+1} = K(Λ_i)+2 (0 ≤ i ≤ M−1).
From now on Λ is one of the numbers Λ_0,…,Λ_{M−1}, chosen below; κ = κ(Λ), K = K(Λ), B = [−K−1,K+1]. Then ν ∈ (0,1) with 2qν log(8C_1|B|/ℓ) ≤ η, and at last ρ ≤ ε/(2q) with eπρ(K+1)/ν ≤ e^{−(A+3)/ν}. (Take the smallest ν, ρ for the M values of Λ.)

*The cluster.* Two neighbouring components of S are D-linked if the gap between them is shorter than D; the maximal chains are the D-clusters. A D-cluster has a hull of length ≤ 1+MD. The number of D-clusters does not increase with D and lies in [1,M]; so for some i ≤ M−1 it is the same for D_i and D_{i+1}. Then the D_i-clusters are the D_{i+1}-clusters: their hulls are ≤ Λ := Λ_i, and their mutual distances are ≥ D_{i+1} = K+2.

Let F be extremal: F ∈ PW_Σ, ‖F‖_2 = 1, ∫_{ℝ∖S}|F|² = δ. We may assume
 (2.2) δ ≤ e^{−2γT} and δ ≤ 1/2;
otherwise δ ≥ ½e^{−εT} and there is nothing to prove. So ∫_S|F|² ≥ 1/2, and there is a cluster S_1 with ∫_{S_1}|F|² ≥ 1/(2M). After a translation the hull of S_1 has its centre at 0. Then
 (2.3) S_1 ⊂ [−Λ/2,Λ/2] and S∩B = S_1.
Put S_1^♯ = S_1+[−ℓ,0] ⊂ S^♯ and w(x) = [x,x+ℓ]. By (2.3)
 (2.4) if |x| ≤ K and x ∉ S_1^♯, then w(x) ⊂ B and w(x)∩S = ∅.
Let δ^♯ = δ(S_1^♯, Σ′+[0,εT]). As S_1^♯ ⊂ S^♯, it is enough to prove δ^♯ ≤ Ce^{εT}δ.

*The multiplier.* Let k = ⌊εT/(2κ)⌋ and φ(x) = (sin(πκx)/(πκx))^k. Then |φ| ≤ 1; φ^ is supported in an interval of length kκ ≤ εT/2;
 (2.5) φ ≥ e^{−γT} on [−3Λ,3Λ], |φ| ≤ e^{−C_5T} for |x| ≥ K.
Indeed sin t/t ≥ 1−t²/6 ≥ e^{−t²/5} for |t| ≤ 1; for |x| ≤ 3Λ we have t = πκ|x| ≤ 1 and kt²/5 ≤ 18kκ²Λ² ≤ 9κΛ²T ≤ γT. For |x| ≥ K, |φ| ≤ (πκK)^{−k} with k ≥ εT/(4κ), and (εT/(4κ))log(πκK) = C_5T.

## 3. The parts F_j, and the choice of indices

Let A_1 = R_1, A_j = R_j∖(R_1∪…∪R_{j−1}), A_0 = Σ∖(R_1∪…∪R_q) ⊂ Σ′, and let F_j have the Fourier transform F^·1_{A_j}. So F = F_0+F_1+…+F_q and Σ_j‖F_j‖² = 1.

*Polynomials.* Let 1 ≤ j ≤ q, let ω_j be the centre of R_j and G_j(x) = e(−ω_jx)F_j(x). As G_j^ is supported in an interval of length ≤ ρT with centre 0 and ‖G_j‖ ≤ 1, |G_j^{(n)}| ≤ (πρT)^n(ρT)^{1/2}. Let n = ⌈νT⌉ ≤ 2νT, let P_j be the Taylor polynomial of G_j at 0 of degree < n, and Q_j(x) = e(ω_jx)P_j(x). On B
 |F_j−Q_j| ≤ (πρT(K+1))^n(ρT)^{1/2}/n! ≤ (eπρ(K+1)/ν)^{νT}T^{1/2} ≤ e^{−(A+3)T}T^{1/2} ≤ e^{−(A+2)T}. (3.1)
A combination v of Q_1,…,Q_q is a function as in (TN) with ≤ qn coefficients. Let E ⊂ B be measurable, |E| ≥ ℓ/4. We use (TN) for the set {x ∈ E : |v(x)|² ≤ 2|E|^{-1}∫_E|v|²}, whose measure is ≥ |E|/2, and get
 ‖v‖_{L²(B)} ≤ (8C_1|B|/ℓ)^{qn}‖v‖_{L²(E)} ≤ e^{ηT}‖v‖_{L²(E)}. (3.2)

*Indices.* Start with 𝒥 = {1,…,q}. If there are numbers c_j (j ∈ 𝒥) with max|c_j| = 1 and ‖Σ_{𝒥}c_jF_j‖_{L²(B)} < e^{−AT}, remove from 𝒥 one index i with |c_i| = 1; then F_i differs in L²(B) by less than e^{−AT} from a combination, with coefficients of modulus ≤ 1, of the F_j that remain. Repeat this as long as possible. For the final set 𝒥 (which may be empty) and U = span{F_j : j ∈ 𝒥} (U = {0} if 𝒥 = ∅):
 (3.3) ‖Σ_{𝒥}c_jF_j‖_{L²(B)} ≥ e^{−AT}max|c_j| for all c ∈ ℂ^𝒥;
 (3.4) for each i ∈ {1,…,q}∖𝒥 there is u_i ∈ U with ‖F_i−u_i‖_{L²(B)} ≤ 2^qe^{−AT}.
For (3.4) let i_1,…,i_r be the removed indices in the order of their removal. The distance d_s of F_{i_s} to U in L²(B) satisfies d_s ≤ e^{−AT}+d_{s+1}+…+d_r; so d_s ≤ 2^{r−s}e^{−AT}.

**Lemma 1.** If T is large, then for all u ∈ U and all measurable E ⊂ B with |E| ≥ ℓ/4
 (3.5) ‖u‖_{L²(B)} ≤ 2e^{ηT}‖u‖_{L²(E)}.
*Proof.* Let u = Σ_{𝒥}c_jF_j with max|c_j| = 1 and v = Σ_{𝒥}c_jQ_j. By (3.1) ‖u−v‖_{L²(B)} ≤ q|B|^{1/2}e^{−(A+2)T}. By (3.2) and (3.3)
 ‖u‖_{L²(B)} ≤ e^{ηT}‖u‖_{L²(E)}+2e^{ηT}q|B|^{1/2}e^{−(A+2)T} ≤ e^{ηT}‖u‖_{L²(E)}+½e^{−AT} ≤ e^{ηT}‖u‖_{L²(E)}+½‖u‖_{L²(B)}. ∎

For |x| ≤ K let 𝒟(x) be the Gram determinant of the F_j, j ∈ 𝒥, in L²(w(x)) (𝒟 = 1 if 𝒥 = ∅). By Lemma 1 the Gram matrices of two such windows satisfy G_w ≤ 4e^{2ηT}G_{w′}, and by (3.3) G_w ≥ (4q)^{-1}e^{−2(η+A)T}. As qη ≤ γ,
 (3.6) max_{|x|≤K}𝒟 ≤ 4^qe^{2γT}min_{|x|≤K}𝒟, min_{|x|≤K}𝒟 ≥ (4q)^{−q}e^{−2q(η+A)T}.

## 4. The windowed determinant

Let m = |𝒥|. For x ∈ ℝ and s = (s_0,…,s_m) ∈ [0,ℓ]^{m+1} let
  W(x,s) = det(F_i(x+s_k)), i ∈ {0}∪𝒥, 0 ≤ k ≤ m   (W(x,s) = F_0(x+s_0) if 𝒥 = ∅),
and let d(x) be the distance of F_0 to U in L²(w(x)). By Andréief's identity and the distance formula for Gram determinants
 (4.1) ∫|W(x,s)|²ds = (m+1)! det Gram(F_i, i ∈ {0}∪𝒥; L²(w(x))) = (m+1)! 𝒟(x)d(x)² (the last equality for |x| ≤ K);
by Hadamard's inequality and ‖F_j‖ ≤ 1 the left side is ≤ (m+1)!∫_{w(x)}|F_0|² for all real x, so
 (4.2) ∫_ℝ∫|W(x,s)|²ds dx ≤ (q+1)! ℓ.

*Spectrum.* For fixed s, W(·,s) is a sum of products ±F_0(x+s_k)Π_{j∈𝒥}F_j(x+s_{k(j)}). All F_i^ are in L¹∩L², F_0^ = 0 off Σ′ and F_j^ = 0 off R_j. So the transform of the product, a convolution, vanishes off Σ′+Σ_{j∈𝒥}R_j; the last sum is an interval of length ≤ qρT ≤ εT/2. Hence W(·,s)φ ∈ PW_{Σ′+Θ} with an interval Θ of length εT that depends neither on s nor on k. By the definition of δ^♯ (which is invariant under translations of the spectrum), after integration in s,
 (4.3) δ^♯ ∫_ℝφ(x)²∫|W(x,s)|²ds dx ≤ ∫_{ℝ∖S_1^♯}φ(x)²∫|W(x,s)|²ds dx.
This is the main point: F_0 alone need not be small off S, but F_0 modulo U is, and the determinant sees F_0 only modulo U; it costs only a short enlargement of the spectrum.

*Upper bound of the right side of (4.3).* On w(x) ⊂ B we have F_0 = F−Σ_{i∉𝒥}(F_i−u_i) modulo U, so by (3.4)
 (4.4) d(x) ≤ ‖F‖_{L²(w(x))}+q2^qe^{−AT} for |x| ≤ K.
If |x| ≤ K and x ∉ S_1^♯, then w(x)∩S = ∅ by (2.4); so the integral of ‖F‖²_{L²(w(x))} over these x is ≤ ℓ∫_{ℝ∖S}|F|² = ℓδ. With (4.1), (4.2), |φ| ≤ 1 and (2.5) the right side of (4.3) is at most
 (q+1)![ max_{|x|≤K}𝒟·(2ℓδ+4Kq²4^qe^{−2AT}) + ℓe^{−2C_5T} ]. (4.5)

**Lemma 2.** If T is large, there is an interval X ⊂ [−3Λ,3Λ] of length ℓ/4 with d(x) ≥ e^{−γT} for all x ∈ X.

*Conclusion.* Given Lemma 2, by (2.5) and (4.1) the left side of (4.3) is ≥ δ^♯(ℓ/4)e^{−4γT}min_{|x|≤K}𝒟. We divide by this and use (3.6):
 δ^♯ ≤ C e^{4γT}[ e^{2γT}(δ+e^{−2AT})+e^{2q(η+A)T−2C_5T} ], C = C(q,M,ε).
By (2.1) e^{−2AT} ≤ e^{−AT} ≤ δ/c_0, and 2q(η+A)−2C_5 ≤ −2A by the choice of C_5. Hence δ^♯ ≤ C′e^{6γT}δ ≤ C′e^{εT}δ. This proves Theorem 1, except for Lemma 2.

*Proof of Lemma 2.* Let [α,β] run through the (at most M) components of the closure of S_1^♯, and let J_k = [α+kℓ/4, α+kℓ/4+3ℓ/4], k = 0,1,…, up to the first k with β ∈ J_k. The J_k cover S_1; as |S_1^♯| ≤ 1+Mℓ ≤ 2, their total number is ≤ 8/ℓ+2M ≤ N_w; they lie in [−Λ/2−1,Λ/2+1]. If d_J := dist_{L²(J)}(F_0,U) ≥ e^{−γT} for one of these J = [y,y+3ℓ/4], then X = [y−ℓ/4,y] has the required property, because w(x) ⊃ J for x ∈ X. Suppose that d_J < e^{−γT} for all J. As in (4.4) there are u_J ∈ U with
 ‖F−u_J‖_{L²(J)} ≤ e^{−γT}+q2^qe^{−AT} ≤ 2e^{−γT}.
Let f_k = ‖F‖_{L²(J_k)} for the intervals that belong to one component. We have S∩[α,α+ℓ) = ∅: a point p of S_1 in it would give [p−ℓ,p] ⊂ S_1^♯, so p−ℓ ≥ α. Hence f_0 ≤ δ^{1/2} ≤ e^{−γT} by (2.2). The set J_k∩J_{k+1} has length ℓ/2, and there ‖u_{J_{k+1}}‖ ≤ f_k+2e^{−γT}. So Lemma 1 gives
 f_{k+1} ≤ ‖u_{J_{k+1}}‖_{L²(B)}+2e^{−γT} ≤ 2e^{ηT}(f_k+2e^{−γT})+2e^{−γT},
and by induction f_k ≤ (8e^{ηT})^ke^{−γT}. As k ≤ N_w and N_wη ≤ γ/2, f_k ≤ 8^{N_w}e^{−γT/2}. Therefore 1/(2M) ≤ ∫_{S_1}|F|² ≤ N_w64^{N_w}e^{−γT}, which is false for large T. ∎

## 5. Proof of Corollaries 2 and 3

*Corollary 2.* Let b = |I| and ε′ = ε/20. Apply (R) with m = q+1 and ε′ (all intervals have length ≤ b): it gives a number Q = Q(q,ε) and a union S* of at most Q intervals with |S*| ≤ (1+ε′)|S| and δ(S,Σ) ≥ C^{-1}e^{−ε′b|S|}δ(S*,Σ). Let ρ be the number of Theorem 1 for q, M = Q, ε′. (Q does not depend on ρ.) Theorem 1 with Σ′ = I and then (O) give
 δ(S*,Σ) ≥ C^{-1}e^{−ε′b|S*|}δ(S*^♯, I+[0,ε′b]) ≥ C^{-1}exp(−ε′(1+ε′)b|S|−(π+ε′)(1+ε′)³b|S|),
because |S*^♯| ≤ (1+ε′)²|S|. The sum of all coefficients of b|S| is ≤ π+14ε′ ≤ π+ε. ∎

*Corollary 3.* Let b = |I_1| = |I_2|, Σ′ = I_1∪I_2; so b ≤ |Σ′| ≤ 2b. The same argument applies; now Σ′+[0,ε′|Σ′|] lies in a union of two intervals of length (1+2ε′)b, and we use (M2) instead of (O) (or (O), if these two intervals meet: then the union is an interval of length ≤ 2(1+2ε′)b). ∎

*More generally:* whenever an exponent is known for Σ′ and all S (or all unions S of boundedly many intervals), and is stable under Σ′ → Σ′+[0,ε|Σ′|], Theorem 1 gives it for Σ′ with boundedly many short intervals added at arbitrary places.

## 6. Proof of Theorem 4: an exact transplantation of L²(S) to an interval

Let S = ∪_{j=1}^n(a_j,b_j) with a_1<b_1<a_2<…<b_n and |S| = 2β; J = (−β,β) (a translation of J does not change |g^|). By Lemma 1 of section_M2 (round 2) there are d ∈ ℝ, c_k > 0 and points p_k in the n−1 gaps such that
 M(x) = x+d−Σ_{k=1}^{n−1}c_k/(x−p_k) maps every (a_j,b_j) increasingly onto J, and S = M^{-1}(J).
Also M′ ≥ 1, for real y the equation M(x) = y has exactly n solutions, all real and simple, and Im M(z) ≥ Im z for Im z > 0. Let E_0 = 1, E_k(x) = c_k^{1/2}/(x−p_k), and (V_kg)(x) = E_k(x)g(M(x)), 0 ≤ k ≤ n−1.

**Lemma 3.** (a) Σ_{M(x)=y}E_k(x)E_l(x)/M′(x) = δ_{kl} for real y. Hence the V_k are isometries of L²(ℝ) with orthogonal ranges, Σ_kV_kV_k* = 1, and V_k*L²(S) ⊂ L²(J).
(b) For t ≥ 0 every V_k maps {g ∈ L² : g^ = 0 off [t,∞)} into itself, and {g ∈ L² : g^ = 0 off (−∞,−t]} into itself.
*Proof.* (a) The left side is the sum of the residues of h = E_kE_l/(M−y) at the zeros of M−y. Near p_k, M−y = −c_k/(z−p_k)+O(1), and M−y = z+O(1) at ∞. So h has no other finite pole, except for k = l ≥ 1, where the residue at p_k is −1; and h = 1/z+O(z^{-2}) at ∞ if k = l = 0, h = O(z^{-2}) otherwise. The sum of all residues gives the claim. For each y the n vectors (E_k(x)M′(x)^{-1/2})_{M(x)=y} are an orthonormal basis of ℂ^n; dy = M′dx on every branch; this gives the rest, with V_k*f(y) = Σ_{M(x)=y}E_k(x)f(x)/M′(x).
(b) The first space is e(tx)H²(ℂ_+), and the functions e(tx)/(x−ζ̄), Im ζ > 0, span a dense subspace. V_k maps such a function to e(tx)·e(t(M(x)−x))·E_k(x)/(M(x)−ζ̄). The rational function E_k/(M−ζ̄) has no pole in Im z ≥ 0 and is O(1/|z|) at ∞, so it is in H²(ℂ_+); e(t(M(z)−z)) is analytic and bounded by 1 in ℂ_+. Since V_k is an isometry, the first claim follows. The second follows by complex conjugation (M and E_k are real on ℝ). ∎

*Proof of Theorem 4.* Let f ∈ L²(S) and g_k = V_k*f ∈ L²(J). Let P be the projection onto one of the spaces in (b). Then PV_k* = PV_k*P, so
 Σ_k‖Pg_k‖² ≤ Σ_k‖V_k*Pf‖² = ‖Pf‖²: Σ_k∫_t^∞|g_k^|² ≤ ∫_t^∞|f^|² and Σ_k∫_{−∞}^{−t}|g_k^|² ≤ ∫_{−∞}^{−t}|f^|² for all t ≥ 0. (6.1)
Since {ξ > 0 : ϱ(ξ) > λ} and {ξ < 0 : ϱ(ξ) > λ} are half-lines for every λ, integration over λ gives Σ_k∫|g_k^|²ϱ ≤ ∫|f^|²ϱ. Moreover g_0^(0) = ⟨V_0*f,1_J⟩ = ⟨f,1_S⟩ = f^(0). So |f^(0)|² = |g_0^(0)|² ≤ K∫|g_0^|²ϱ ≤ K∫|f^|²ϱ. ∎

## 7. Proof of Theorem 5

**Lemma 4 (localization).** For M, ε there are L, C: if S has at most M components and 0 < |Σ| < ∞, there is a union S_1 ⊂ S of components of S with a hull of length ≤ L|S| such that δ(S,Σ) ≥ C^{-1}e^{−ε|S||Σ|}δ(S_1,Σ+[0,ε|Σ|]).
*Proof.* Section 2 with C_5 = A, F extremal, S_1 the cluster found there: Fφ has its spectrum in a translate of Σ+[0,ε|Σ|], ∫|Fφ|² ≥ e^{−2γT}/(2M), and ∫_{ℝ∖S_1}|Fφ|² ≤ δ+e^{−2AT} ≤ (1+1/c_0)δ, since S∩[−K,K] = S_1. ∎

**Lemma 5 (continuity).** Let S be a fixed finite union of closed intervals with positive gaps, S_h = S+[−h,h], N ≥ 1, η > 0. There are h_0 > 0, C < ∞ with δ(S,Σ) ≤ Ce^{η|Σ|}δ(S_h,Σ) for 0 < h ≤ h_0 and all Σ with at most N components.
*Proof.* We may assume |S| = 1 and T = |Σ| ≥ 1. Let F be extremal for (S_h,Σ), where 4h is less than the shortest gap and |S_h| ≤ 2. F is a sum of N functions e(ω_jx)G_j with G_j^ supported in [−T/2,T/2], ‖G_j‖ ≤ 1. The set S_h∖S consists of intervals of length h, each contained in an interval I of length 2h whose other half E lies in ℝ∖S_h. Replace the G_j on I by Taylor polynomials with n = ⌈νT⌉ coefficients: the error is ≤ (2πehT/n)^nT^{1/2} ≤ e^{−(A+1)T} if h ≤ h_0(ν). By (TN), as in (3.2), ∫_I|F|² ≤ C_ν e^{C′NνT}(∫_E|F|²+e^{−(A+1)T}), C′ absolute. With C′Nν ≤ η and (2.1), summation over the I gives ∫_{ℝ∖S}|F|² ≤ Ce^{ηT}δ(S_h,Σ). ∎

*(ii).* If (ii) fails, there are pairs with |S_n| = 1, |Σ_n| = T_n and log(1/δ(S_n,Σ_n)) ≥ (κ_{M,N}+ε)T_n+log n; by (N), T_n → ∞. Lemma 4, applied to S_n and then to Σ_n (exchange of the roles), with a small ε′, gives δ(S_n,Σ_n) ≥ C^{-1}e^{−3ε′T_n}δ(S_n′,Σ_n′) with hulls ≤ L, resp. ≤ LT_n, and measures ≤ (1+Mε′), (1+Nε′)T_n. Cover S_n′ and T_n^{-1}Σ_n′ by the intervals of a fixed fine grid that meet them. After translations only finitely many pairs (S°,Σ°) of coverings occur; they have at most M, N components and measures ≤ 1+2Mε′, 1+2Nε′. For infinitely many n the pair is the same, and δ(S_n,Σ_n) ≥ C^{-1}e^{−3ε′T_n}δ(S°,T_nΣ°) ≥ C^{-1}e^{−(κ(S°,Σ°)+4ε′)T_n}. As κ(S°,Σ°) ≤ κ_{M,N}(1+2Mε′)(1+2Nε′), this is a contradiction if ε′ is small. ∎

*(iii).* The longest component of Σ has length b ≤ |Σ|. By (R) with m = N we pass from S to a union S* of at most Q(N,ε) intervals and then apply (ii) with M = Q(N,ε). ∎

*(i).* Let |S_n| = |Σ_n| = 1 and κ(S_n,Σ_n) → κ_{M,N}. After a translation the longest component of S_n begins at 0. We pass to a subsequence for which the end points of all components converge in [−∞,∞], and call a component *short* if its length tends to 0.
Lemma 4 gives κ(S_n,Σ_n) ≤ ε+κ(S_{n,1},Σ_n+[0,ε]) ≤ ε+κ_{M,N}|S_{n,1}|(1+Nε), where S_{n,1} is one of the clusters of S_n, with a hull ≤ L(M,ε) (the cluster may change with t, but there are at most M of them). Hence liminf|S_{n,1}| ≥ 1−C_Nε. Choose ε so small that C_Nε is less than half of every positive limit length. Then for large n the set S_{n,1} contains all components that are not short; so their positions stay bounded. Let S be the union of their limits; |S| = 1. In the same way we get the limit Σ, |Σ| = 1. (If two limits have a common end point, they form one interval of S.)
Now fix ε_1 > 0, then ε_2 ∈ (0,ε_1) smaller than ρ(ε_1)/4, where ρ(ε_1) is the number of Theorem 1 for max(M,N) and ε_1. For large n apply Theorem 1 with exchanged roles and ε_2 to remove the short components of S_n; this replaces Σ_n by Σ_n+[−ε_2/N,0], so its short components have now lengths ≤ 2ε_2 ≤ ρ(ε_1)/2. Apply Theorem 1 with ε_1 to remove them. For large n the result lies in the sets S_h, Σ_h with h = 3ε_1:
 κ(S_n,Σ_n) ≤ 3ε_1+κ(S_h,Σ_h) (we use κ(S,Σ′) ≥ κ(S,Σ) for Σ′ ⊃ Σ).
By Lemma 5, used for S (uniformly in Σ_h) and then for Σ, limsup_{h→0}κ(S_h,Σ_h) ≤ κ(S,Σ). So κ_{M,N} ≤ κ(S,Σ). Since S and Σ have at most M and N components, the supremum is attained at (S,Σ). ∎

*Remark.* Theorem 1 is needed exactly here: without it an optimizing sequence could keep components whose lengths tend to 0 and which still contribute to the exponent (a "ghost" at a point).

## 8. What is missing: a pointwise inequality

For a finite union S of intervals let u_S be the Martin function of ℂ∖(ℝ∖S) at ∞: positive and harmonic there, 0 on ℝ∖S, u_S(z) = |Im z|+O(1). (u_S(x) is the mean exit time from S of the Cauchy process; for S = (−a,a), u_S(x) = (a²−x²)^{1/2}.)
*max u_S ≤ |S|/2:* with M and J of Section 6, u_J∘M is positive and harmonic in ℂ∖(ℝ∖S) and ~|Im z| at ∞; so u_S ≤ u_J∘M ≤ β = |S|/2.

**(PW), open.** For finite unions S, Σ of intervals and ε > 0 there is C = C(S,Σ,ε) such that for all t ≥ 1, F ∈ PW_{tΣ}, x ∈ S
  |F(x)|² ≤ C exp(2πt|Σ|u_S(x)+εt) ∫_{ℝ∖S}|F|².
In words: up to e^{o(t)} a function with spectrum in tΣ obeys the Phragmén–Lindelöf bound of an entire function of type π|tΣ|, although its type is given by the hull of tΣ. Since u_S ≤ |S|/2, (PW) gives κ(S,Σ) ≤ π|S||Σ|, and by Theorem 5 the exponent π for all Σ with boundedly many components and ALL measurable S.

**Proposition 6.** (PW) is true (a) if Σ is an interval, (b) if S is an interval.
*Proof.* (a) Let |Σ| = 1 and let Σ have the centre 0. For h > 0 the function z ↦ F(z+·) ∈ L²(−h,h) is entire, the logarithm of its norm is subharmonic and ≤ πt|Im z|+O(1), and on ℝ∖S_h, S_h = S+[−h,h], the norm is ≤ (∫_{ℝ∖S}|F|²)^{1/2} =: m. By Phragmén–Lindelöf the norm is ≤ m exp(πtu_{S_h}(z)). The mean value of |F|² over the disc |z−x| < h gives |F(x)|² ≤ (2/(πh))m² max_{|y|≤h}exp(2πtu_{S_h}(x+iy)), and u_{S_h}(x+iy) → u_S(x) uniformly on S as h → 0. (b) Exchange the roles of the variables in Theorem 4 and take the base point x ∈ S and the weight ϱ = 1_{ℝ∖S}, which is monotone on both sides of x because S is an interval: the constant for Σ is at most the constant for an interval of the same length, and (a) applies. ∎

*Evidence [numerical, code_A/pwtest.py, exact heights].* 776 random pairs (≤ 4 and ≤ 3 components, T = 8, 12, 16): the largest value of (1/π)log|F(x)| − |Σ|u_S(x) over x ∈ S is 0.57, 0.46, 0.49; it occurs near the ends of S and is of the same size when Σ is an interval. 36 gradient ascents of log(1/δ) in both sets (T = 6, 8, 10) all end at two intervals. 229 ascents in S for fixed Σ never exceed the value for an interval S.

*A possible route.* Let Σ have the components Σ_1,…,Σ_N, F = ΣF_j, and θ_j(x) = log sup|F_j(x)| over ∫_{ℝ∖S}|F|² ≤ 1. The missing step in the determinant argument is
 (SH) θ_j(x) ≥ E_xθ_j(X_τ) − o(t), x ∈ S (X_τ = exit point of the Cauchy process from S).
It holds in 531 random tests up to O(1). For N = 2 it is an equality when the gap of Σ closes, and trivial when one component shrinks to a point.

*Lines that fail (reasons).* (1) The θ_j do not satisfy (PW), only F does: for S = [−2,2], Σ = [−2.006,0.17]∪[0.181,2.006], θ_1/π exceeds |Σ|u_S by 2.7. (2) "All rates at ∂S equal ⇒ S is an interval" is false for fixed Σ (strict local maxima with 2 and 3 components). (3) A Boole map on each side: the contraction of the clock can move mass into the gaps of S. (4) Direct argument for (SH): the dual function M_2−M_1 is entire of type g (length of the gap of Σ), which only gives the bound by the hull. (5) An inequality without e^{o(t)} is false (matched combs, round 2).
