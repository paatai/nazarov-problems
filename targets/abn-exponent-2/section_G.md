Curated by Paata Ivanisvili

# N131, Theorem G: boundedly many intervals with gaps that are not too small, against an arbitrary set — full proof

Notation, Λ, X_t and Lemmas 1, 2, 3, 6, 7 as in `section_U.md`. γ(q) = 2 artanh sin(πq/2), 0 < q < 1.

**Theorem G.** Let S ⊂ J_1 ∪ … ∪ J_M, intervals with |J_k| ≤ s and mutual distances ≥ h > 0, and let Σ be any measurable set with 0 < |Σ| < ∞. For every η ∈ (0,1]
  C(S,Σ) ≤ C exp( [(s+h)γ(s/(s+h)) + ηs]·|Σ| ), C = C(M, h/s, η) (independent of the positions of the J_k and of Σ).
**Corollaries.** (a) If S = J_1∪…∪J_M and (s+h)γ(s/(s+h)) ≤ π|S|, then C(S,Σ) ≤ C_ηe^{(π+η)|S||Σ|} for every Σ. (b) (s+h)γ(s/(s+h)) = πs(1+O((s/h)²)) as h/s → ∞: the exponent of widely separated pieces is that of one piece, with an explicit rate. The constant C must depend on M (combs). The roles of S and Σ can be exchanged.

**Lemma 6′.** For α, β > 0 and open G, |G| < ∞, sup_τE_ξ∫_0^τ(α1_G − β1_{ℝ∖G})(X_t)dt ≤ ((α+β)/2π)·γ(α/(α+β))·|G| (τ with finite mean).
*Proof.* This is Lemma 6 with π(1+2h), 2πh replaced by α+β, β. ∎

*Proof of Theorem G.* Let s = 1, T = |Σ|, T large (for bounded T use Nazarov's theorem). C, c, C_i depend only on M, h, η. Let f ∈ L²(S), ‖f‖ = 1, δ = ∫_{ℝ∖Σ}|f^|² minimal, F = f^, F_k = (f1_{J_k})^, ε = δ^{1/2}; log(1/ε) ≤ CT by Nazarov's theorem. G = {|F| > ε}, |G| ≤ T+1.

**Step 1 (coarse set).** Let κ ∈ (0,½). *There are c > 0 and a union G* of at most C closed cells of the grid cTℤ, |G*| ≤ (T+1)/(1−κ), such that |F| ≤ ε′ := e^{ηT}ε outside G*.* G* is the union of the cells I with |I∩G| > (1−κ)|I|. Let I be another cell, c_k the centre of J_k. F_k(ξ)e(c_kξ) has j-th derivative ≤ π^j; let P_k be its Taylor polynomial of degree < D = ⌈LcT⌉ at the centre of I; the error on I is ≤ (πcT/2)^D/D! ≤ (πe/2L)^{LcT}. The function p = ΣP_k(ξ)e(−c_kξ) is a limit of exponential sums with at most MD frequencies; by Nazarov's Turán lemma [N93, Theorem 1.5] sup_I|p| ≤ (C_0/κ)^{MD}sup_{I∖G}|p|, as |I∖G| ≥ κ|I|. Take Lc = η/(2M log(C_0/κ)) and then L so large that (πe/2L)^{LcT} ≤ e^{−ηT}ε. As |p| ≤ (1+M)ε on I∖G, we get |F| ≤ Ce^{ηT/2}ε + ε ≤ ε′ on I.

**Step 2 (far clusters).** Put consecutive J_k into the same cluster if their distance is ≤ T³. For a cluster 𝒦 let F^𝒦 = Σ_{k∈𝒦}F_k. *Then |F^𝒦| ≤ ε″ := C log T·ε′ outside G_1 := {ξ : dist(ξ,G*) ≤ 1}.* Let φ be the convolution of the indicator function of the T³/2-neighbourhood of the hull of 𝒦 with the Gaussian density of standard deviation T². On S, |φ − 1_𝒦| ≤ 2e^{−T²/8}. The function φ^ satisfies |φ^(ξ)| ≤ min(CT³, 1/|ξ|)e^{−2π²T⁴ξ²}, so ∫|φ^| ≤ C log T and ∫_{|ξ|≥1}|φ^| ≤ e^{−T²}. As F^𝒦 = φ^∗F + O(e^{−T²/8}), the claim follows from Step 1.
There is ξ_0 with |F(ξ_0)| ≥ (2T)^{−1/2}, and k_0 with |F_{k_0}(ξ_0)| ≥ |F(ξ_0)|/M. From now on only the cluster of J_{k_0} is used; its intervals are J_1 < … < J_{M′}, M′ ≤ M, with gaps in [h,T³], and Φ = F_1+…+F_{M′}, |Φ| ≤ ε″ off G_1. Put T_k = log⁺(|F_k|/ε″), m = max_kT_k ≤ CT, W = (ξ_0−T³, ξ_0+T³), K = C log T. Then
 (1) log(1/ε) ≤ m(ξ_0) + 2ηT + C log T.
Let c′ > 0 be so small that G** = {dist(ξ,G_1) < c′T} has |G**| ≤ |G*| + ηT + C (possible, since G* has at most C cells).

**Step 3 (two kinds of phases).** *(A) If ξ ∈ G**∩W and τ is the exit time of G**∩W, then m(ξ) ≤ E_ξm(X_τ) + πE_ξτ.* This is Lemma 2 for T_i, where T_i(ξ) = m(ξ).
*(B) If y ∈ W∖G** and m(y) > K+C, there is a stopping time σ, not later than the exit time of W, such that X_t ∉ G_1 for t < σ, and*
  m(y) ≤ E_y[(m(X_σ) + C)·1{X_σ ∈ G_1}] + K + C + CT·P_y(X_σ ∉ W) − πhE_yσ.
Proof of (B). Let M′ ≥ 2 (if M′ = 1 then m(y) = 0, because F_1 = Φ). For 1 ≤ k < M′ put L_k = F_1+…+F_k, R_k = Φ − L_k, Z_k = T_{L_k}+T_{R_k} (T_H = log⁺(|H|/ε″)). Let m(y) = T_i(y). As F_i = L_i − L_{i−1} (L_0 = 0, L_{M′} = Φ) and |Φ(y)| ≤ ε″, there is k ∈ {i−1,i}, 1 ≤ k < M′, with |L_k(y)| ≥ (|F_i(y)|−ε″)/2, and then |R_k(y)| ≥ |L_k(y)|−ε″; so ½Z_k(y) ≥ m(y) − C. L_k and R_k are transforms of functions living to the left and to the right of a gap of length ≥ h, and L_k+R_k = Φ. Lemma 3 (which does not use the lengths of the intervals) gives ΛZ_k ≤ −2πh + ϑ′, ϑ = Arg(1−Φ/R_k), where |Φ| ≤ 2ε″ and Z_k > 2K. With χ_N, ζ_1, ζ_2 defined as in the proof of Lemma 7 (F, ε, Z replaced by Φ, ε″, Z_k) the function φ_k = ½(Z_k − ζ_1 − ζ_2) satisfies |ζ_j| ≤ ¼ and Λφ_k ≤ −πh on O_k = {ξ ∈ W∖G_1 : Z_k(ξ) > 2K+2}, since χ_N = 1 on O_k. [The hull of the cluster has length ≤ CT³, so in the claim of Lemma 4 the numbers of zeros and the variations are ≤ T^C; they are multiplied by e^{−K}.] Let σ be the exit time of O_k ∋ y; Dynkin's formula gives φ_k(y) ≤ E_yφ_k(X_σ) − πhE_yσ. If X_σ ∈ G_1, then φ_k ≤ m + log M + 1 there; if X_σ ∈ W∖G_1, then Z_k ≤ 2K+2; if X_σ ∉ W, use φ_k ≤ CT. ∎(B)

**Step 4 (iteration).** Start at ξ_0. In G**∩W use (A); after it the process is outside G** or outside W. At a point of W∖G** with m > K+C use (B). Stop at the first time θ at which the process is outside W, or at a point of W∖G** with m ≤ K+C, or at the end of a phase (B) with X_σ ∉ G_1. θ is at most the exit time of W, so Eθ < ∞. During (A) the process is in G**. Let ν be the number of the phases (B). Adding up,
  m(ξ_0) ≤ K + C + C·Eν + CT·P(X_θ ∉ W) + E∫_0^θf(X_t)dt,  f = π1_{G**} − πh1_{ℝ∖G**}.
A phase (B) starts outside G** and, if it is not the last one, ends in G_1, at distance ≥ c′T. For a starting point y, P_y(|X_σ−y| ≥ c′T) ≤ C E_yσ/(c′T) (Dynkin's formula for a smooth cut-off function). Hence Eν ≤ 1 + C E θ/(c′T); in the same way P(X_θ ∉ W) ≤ C Eθ/T³ + 1{ξ_0 ∉ W} = C Eθ/T³. So with a constant C_6
  m(ξ_0) ≤ C log T + E∫_0^θ(f + C_6/T)(X_t)dt ≤ C log T + ½(1+h)γ( 1/(1+h) + C_6/(π(1+h)T) )|G**|
by Lemma 6′ (α = π + C_6/T, β = πh − C_6/T > 0). γ is smooth at 1/(1+h) < 1, so the last term is ≤ ½(1+h)γ(1/(1+h))|G**| + C. With (1), |G**| ≤ (T+1)/(1−κ) + ηT + C and C(S,Σ) ≤ 2/δ,
  log C(S,Σ) ≤ 2 log(1/ε) + C ≤ (1+h)γ(1/(1+h))·(1/(1−κ) + η)T + 4ηT + C log T.
κ and η are arbitrary; this is the claim. ∎
