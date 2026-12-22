Curated by Paata Ivanisvili

# Blind reconstruction A — target `rademacher-exponent-2` (problem N080)

Level 1. From the repository only `blind_statements_A.md` was read. Third-party sources that were opened are listed at the end.

## 0. Statements and verdicts

Setting (from the statements file): ξ_k, k ∈ ℤ, are independent Rademacher signs on (Ω,P); 𝕋 = ℝ/ℤ with Lebesgue measure m; Q = Ω×𝕋, μ = P×m; e(θ) = e^{2πiθ}; L²_RF is the space of f(ω,θ) = Σ_k ξ_k(ω)a_k e(kθ), (a_k) ∈ ℓ²(ℤ), ‖f‖² = ∫_Q|f|²dμ = Σ|a_k|²; a random constant is a function b ∈ L^∞(Ω). κ\* is the infimum of the κ > 0 for which there is C_κ < ∞ with ∫_Q|f|²dμ ≤ exp(C_κ log^κ(2/μ(E)))∫_E|f|²dμ for all f ∈ L²_RF and all measurable E ⊂ Q with μ(E) > 0.

*Theorem 1:* ∫_Q|f|²dμ ≤ exp(C log²(2/μ(E)) max{1, log log(2/μ(E))}) ∫_E|f−b|²dμ if ‖b‖_∞ < ‖f‖/20. *Corollary 2:* κ\* = 2. *Corollary 3:* ∫_Q|log|f||^p dμ ≤ (Cp)^{2p}(log(e+p))^p if ‖f‖ = 1, p ≥ 1.

| Claim | Verdict | What is proved below |
|---|---|---|
| Theorem 1 | **VALID** | Own complete proof of the stronger Theorem A: the inequality holds with exp(C log²(2/μ(E))), without the factor max{1, log log(2/μ(E))}. Theorem 1 follows at once. |
| Corollary 2 | **VALID** | κ\* = 2, and κ = 2 itself is admissible (the infimum is attained). The lower bound κ\* ≥ 2 of [NNS, Section 4] was checked in detail; it is correct up to one misprint. |
| Corollary 3 | **VALID** | The stronger bound (Cp)^{2p}, without the factor (log(e+p))^p; the power 2p of p is optimal. |

**Theorem A.** There is an absolute constant C such that for every f ∈ L²_RF, every random constant b with ‖b‖_∞ < ‖f‖/20 and every measurable E ⊂ Q with μ(E) > 0,

  ∫_Q |f|² dμ ≤ exp( C log²(2/μ(E)) ) ∫_E |f − b|² dμ.

Since max{1, log log(2/μ(E))} ≥ 1, Theorem A implies Theorem 1 with the same C. By the example in Section 8 the exponent log² in Theorem A cannot be lowered, so Theorem A is sharp up to the value of C. No correction of the statements is necessary; the logarithmic factors in Theorem 1 and Corollary 3 are superfluous. (The statements file does not claim this stronger form. The proof uses only two imported theorems, (T) and (HW) below; it was re-checked line by line after the first version, in particular for a hidden factor n^{Cn} and for the number of steps.)

## 1. Conventions and imported theorems

|S| is Lebesgue measure of S ⊂ 𝕋 or S ⊂ ℝ. For E ⊂ Q, E_ω = {θ : (ω,θ) ∈ E}; subsets of 𝕋 are also regarded as 1-periodic subsets of ℝ. All sets E are taken in the product σ-algebra (change E by a null set). φ_m(ω,θ) = ξ_m(ω)e(mθ) is the orthonormal basis of L²_RF; f = Σ a_m φ_m; f_t(ω,θ) = f(ω,θ+t) = (Σ a_m e(mt) φ_m)(ω,θ) ∈ L²_RF. C, c denote positive absolute constants that may change from line to line.

**1.1. Every ω.** As |ξ_m(ω)| = 1, for every ω the series Σ ξ_m(ω)a_m e(mθ) converges in L²(𝕋), uniformly in ω. We use the representative of f given by it; it is jointly measurable (take a subsequence of partial sums whose tails (Σ_{|m|>M_j}|a_m|²)^{1/2} are summable; for every ω it converges for a.e. θ). Hence ∫_𝕋 |f(ω,θ)|² dθ = ‖f‖² for **every** ω. This property of Rademacher (unimodular) coefficients is used again, in a stronger form, in Lemma 5.

**1.2. Imported theorems.**

(T) *Turán-type lemma* [N, Theorem 1.5 and Lemma 3.3]. Let p(t) = Σ_{k=1}^ν c_k e^{iλ_k t}, c_k ∈ ℂ, λ_1 < … < λ_ν real, let I be a bounded interval and S ⊂ I measurable, |S| > 0. Then with an absolute constant K ≥ 1

  sup_I |p| ≤ (K|I|/|S|)^{ν−1} sup_S |p|,  (∫_I |p|²)^{1/2} ≤ (K|I|/|S|)^{ν−1/2} (∫_S |p|²)^{1/2}.

(In [N] the first inequality is stated for I = [−½,½] with K = 316, with the remark that the general case follows by a linear substitution; the second is Lemma 3.3 there and follows from the first by Chebyshev's inequality; K is the larger of the two constants.) The constant does not depend on the frequencies.

(HW) *Hanson–Wright inequality* [RV, Theorem 1.1], for signs. There is an absolute h ∈ (0,1] such that for every real M×M matrix R and the vector ξ of M independent Rademacher signs, P(|ξᵀRξ − tr R| > s) ≤ 2exp(−h min(s²/‖R‖²_HS, s/‖R‖)) for all s ≥ 0.

**1.3. Exponentials on a short interval.** For 0 < δ ≤ 1 let H_δ = L²((0,δ), ds/δ) with norm |||·|||, and e_m(s) = e(ms), so |||e_m||| = 1. For a finite Λ ⊂ ℤ put Exp(Λ) = span{e_λ : λ ∈ Λ},

  d_Λ(m) = d_{Λ,δ}(m) = dist_{H_δ}(e_m, Exp(Λ)) ∈ [0,1],  Γ(Λ) = det(⟨e_λ, e_λ'⟩_{H_δ})_{λ,λ'∈Λ}.

Exponentials with distinct frequencies are linearly independent on (0,δ), so Γ(Λ) > 0, and for m ∉ Λ

(1.1) Γ(Λ∪{m}) = Γ(Λ) d_Λ(m)²; in particular 0 < Γ(Λ) ≤ 1.

Let n ≥ 1 and let p be a linear combination of at most n+1 exponentials e_m with |||p||| = 1. Then

(1.2) |{s ∈ (0,δ) : |p(s)| ≤ e^{−nv}}| ≤ K e^{−v} δ for all v ≥ 0,

(1.3) sup_{(0,δ)} |p| ≤ 2(2K)^n.

*Proof.* (1.2): let S be the set on the left. If |S| > 0, then by (T) 1 = |||p||| ≤ sup_{(0,δ)}|p| ≤ (Kδ/|S|)^n e^{−nv}. (1.3): by Chebyshev, S = {|p| ≤ 2} has |S| ≥ ¾δ, so sup|p| ≤ (2K)^n·2 by (T). ∎

## 2. Plan

Put L = log(2/μ(E)). In [NNS] f is approximated on short intervals by exponential sums with n ~ L² terms, one spreading step costs a factor e^{CnL} and about n steps are needed to double μ(E); this gives L²·L·L²·L = L⁶. Here

* n ~ L, because the number of bad directions of the form g ↦ ∫_E|g|² is at most CL (Lemma 1; Hanson–Wright instead of a Hilbert–Schmidt norm);
* one step costs only e^{Cn} and multiplies μ(E) by 1+c with an absolute c > 0. For this the shifts are taken at random: it suffices that E is almost invariant under shifts in the crude sense that E_ω has density ≥ 1−c₀ in (x,x+δ) for half of the points of E, because an intersection of N ~ L shifted copies of E of measure e^{−CL} is still good enough (Lemma 3). A sampling lemma for exponential sums (Lemma 2) turns the resulting linear relations into a description of the spectrum of f by n frequencies at the scale 1/δ (Lemma 4), and Parseval's identity in the space variable turns this into local approximation (Lemma 5);
* the scale δ is the median, over E, of the largest scale at which E_ω is dense near a given point (Lemma 6). Points with smaller scales are then surrounded by intervals of length ≤ δ which contain a fixed proportion of the complement of E_ω.

So there are at most CL steps, each at the cost e^{CL}: total e^{CL²}.

## 3. Few bad directions

**Lemma 1.** There is an absolute constant C₁ ≥ 1 such that for every measurable E' ⊂ Q with μ(E') > 0 and every random constant b there is a subspace V = V(E',b) ⊂ L²_RF with dim V ≤ C₁ log(2/μ(E')) + 1 and

(3.1) ∫_{E'} |g − zb|² dμ ≥ ½ μ(E') ‖g‖² for all g ∈ L²_RF, g ⊥ V, and all z ∈ ℂ.

*Proof.* Write μ' = μ(E'). Let B be the bounded self-adjoint operator on L²_RF with ⟨Bg,g'⟩ = ∫_{E'} g ḡ' dμ, and V₀ the range of its spectral projection for [0, μ'/2). If g ⊥ V₀, then ∫_{E'}|g|² ≥ ½μ'‖g‖².

*Dimension of V₀.* Let g_1,…,g_d (d ≥ 1) be orthonormal in V₀, g_i = Σ_m g_i(m)φ_m, and G = Σ_i |g_i|². Then ∫_{E'} G dμ = Σ⟨Bg_i,g_i⟩ ≤ dμ'/2. The matrix P_{kl} = Σ_i g_i(k) \overline{g_i(l)} is an orthogonal projection of rank d in ℓ²(ℤ). For M ∈ ℕ let

  G_M(ω,θ) = Σ_i |Σ_{|m|≤M} g_i(m)φ_m|² = Σ_{|k|,|l|≤M} H_{kl} ξ_kξ_l, H_{kl} = P_{kl} e((k−l)θ).

For fixed θ the matrix H is a compression of DPD* with a diagonal unitary D, so H is Hermitian, ‖H‖ ≤ 1 and ‖H‖_HS ≤ ‖P‖_HS = √d. Its imaginary part is antisymmetric, so G_M = ξᵀRξ with R = Re H = ½(H + H̄), ‖R‖ ≤ 1, ‖R‖_HS ≤ √d, and tr R = Σ_{|k|≤M} P_{kk} =: d_M → d as M → ∞. For s ≥ d/8 we have min(s²/d, s) ≥ s/8, so (HW), applied for each fixed θ, gives

  ∫_{E'} |G_M − d_M| dμ ≤ (d/8)μ' + ∫_{d/8}^∞ 2e^{−hs/8} ds = (d/8)μ' + (16/h)e^{−hd/64}.

G_M → G in L¹(Q). Hence dμ'/2 ≥ ∫_{E'}G ≥ dμ' − (d/8)μ' − (16/h)e^{−hd/64}, i.e. (3/8)dμ' ≤ (16/h)e^{−hd/64}. Let C₁ = 128/h. If d ≥ C₁log(2/μ'), then (3/8)d ≥ 48(log 2)/h > 16/h and e^{−hd/64} ≤ (μ'/2)² < μ', a contradiction. So every finite orthonormal system in V₀ has fewer than C₁log(2/μ') elements, i.e. dim V₀ < C₁log(2/μ').

*The random constant.* Let u be the orthogonal projection of 1_{E'}b ∈ L²(Q) to L²_RF and V = V₀ + ℂu. If g ⊥ V, then ∫_{E'} g b̄ dμ = ⟨g,u⟩ = 0, hence ∫_{E'}|g−zb|² = ∫_{E'}|g|² + |z|²∫_{E'}|b|² ≥ ½μ'‖g‖². ∎

## 4. A sampling lemma for exponential sums

**Lemma 2.** There is an absolute constant A₀ such that the following holds. Let n ≥ 1, N ≥ 2(n+1), 0 < δ ≤ 1, let W ⊂ H_δ be the span of n+1 exponentials e_{m_0},…,e_{m_n} (m_j distinct integers), and let t_1,…,t_N be independent and uniformly distributed in (0,δ). Then for every A ≥ A₀

(4.1) P{ there is p ∈ W with |||p||| = 1 and Σ_{k=1}^N |p(t_k)|² ≤ e^{−2An} } ≤ e^{−AN/8}.

*Proof.* For t ∈ (0,δ) let w_t ∈ W be such that p(t) = ⟨p,w_t⟩ for p ∈ W; by (1.3), |||w_t|||² = sup{|p(t)|² : |||p||| = 1} ≤ 4(2K)^{2n}. Let Q_k be the operator on W with ⟨Q_kp,p⟩ = Σ_{i≤k}|p(t_i)|², η = e^{−2An} < 1, M_k = Q_k + ηI. The event in (4.1) is 𝓑 = {λ_min(Q_N) ≤ η}. As Q_{k+1} = Q_k + w_{t_{k+1}}⊗w̄_{t_{k+1}},

  det M_N = η^{n+1} ∏_{k=0}^{N−1} (1 + Y_{k+1}), Y_{k+1} = ⟨M_k^{−1}w_{t_{k+1}}, w_{t_{k+1}}⟩ = sup_{0≠p∈W} |p(t_{k+1})|²/⟨M_kp,p⟩.

Let X_{k+1} = max{0, ½log(1/(2ηY_{k+1}))} if λ_min(Q_k) ≤ η, and X_{k+1} = 0 otherwise. Fix t_1,…,t_k with λ_min(Q_k) ≤ η and take p ∈ W, |||p||| = 1, ⟨Q_kp,p⟩ ≤ η; p does not depend on t_{k+1}. Then ⟨M_kp,p⟩ ≤ 2η, so 2ηY_{k+1} ≥ |p(t_{k+1})|², and X_{k+1} > nv (v ≥ 0) implies |p(t_{k+1})| < e^{−nv}. By (1.2), P(X_{k+1} > nv | t_1,…,t_k) ≤ Ke^{−v}. Hence

  E[exp(X_{k+1}/(2n)) | t_1,…,t_k] ≤ 1 + ∫_0^∞ e^v K e^{−2v} dv = 1 + K, and E exp((1/2n)Σ_{k=1}^N X_k) ≤ (1+K)^N.

On 𝓑 we have λ_min(Q_k) ≤ λ_min(Q_N) ≤ η for all k ≤ N, therefore log(1+Y_{k+1}) ≥ log Y_{k+1} ≥ log(1/(2η)) − 2X_{k+1} and

  log det M_N ≥ −2An(n+1) + 2AnN − N log 2 − 2ΣX_k.

On the other hand, on 𝓑 the smallest eigenvalue of M_N is at most 2η and the other n eigenvalues are at most tr Q_N + η ≤ 4N(2K)^{2n} + 1 ≤ 5N(2K)^{2n}, so

  log det M_N ≤ log 2 − 2An + n log(5N) + 2n² log(2K).

Comparing, and using N − n ≥ N/2, 2n ≤ N, N ≥ 4 (so (N+1)log 2 ≤ nN and log(5N) ≤ N),

  2ΣX_k ≥ 2An(N−n) − (N+1)log 2 − n log(5N) − 2n² log(2K) ≥ (A − C₂)nN, C₂ = 2 + log(2K).

By Markov's inequality P(𝓑) ≤ exp(−(A−C₂)N/4 + N log(1+K)) ≤ e^{−AN/8} as soon as A ≥ A₀ := 2C₂ + 8log(1+K). ∎

*Comment (not used).* The exponents are right: if the frequencies are within distance 1/δ of each other and all t_k fall into an interval of length e^{−A}δ (probability about e^{−A(N−1)}), then a suitable p is as small as (Ce^{−A})^n at all t_k. A union bound over a net in W would cost e^{Cn²}; the determinant avoids this.

**Constants for the rest of the proof.** Fix c₀ ∈ (0, 1/16] with C₁log(1/(1−c₀)) ≤ 1/8, and A = max{A₀, 3}. For a set E with 0 < μ(E) ≤ 1 put

(4.2) L = log(2/μ(E)) ≥ log 2, n = ⌈2C₁(L + log 4)⌉ + 2, N = 4n.

Then n ≤ CL and, because (1−c₀)^N ≥ e^{−N/(8C₁)} ≥ e^{−N/8} and N ≥ 12,

(4.3) e^{−AN/8} ≤ ⅛(1−c₀)^N.

## 5. Random shifts

**Lemma 3.** Let E ⊂ Q, μ(E) > 0, and 0 < δ ≤ 1 be such that

(5.1) μ{(ω,x) ∈ E : |E_ω ∩ (x,x+δ)| ≥ (1−c₀)δ} ≥ ½μ(E).

For t ∈ (0,δ)^N put E_t = {(ω,x) : x+t_k ∈ E_ω for k = 1,…,N} and 𝒯 = {t : μ(E_t) ≥ ¼(1−c₀)^N μ(E)}; let P_δ be the uniform distribution on (0,δ)^N.

(a) P_δ(𝒯) ≥ ¼(1−c₀)^N.

(b) Let f ∈ L²_RF, let b be a random constant and ε > 0 with ∫_E|f−b|²dμ ≤ ε²μ(E). For every t ∈ 𝒯 there is a subspace of ℂ^N of dimension at least N−n on which ‖Σ_k c_k f_{t_k}‖ ≤ κ₀|c|, where κ₀² = 8N(1−c₀)^{−N}ε².

*Proof.* (a) By Fubini, ∫ μ(E_t) dP_δ(t) = ∫_Q (|E_ω∩(x,x+δ)|/δ)^N dμ(ω,x) ≥ ½(1−c₀)^N μ(E). Since μ(E_t) ≤ μ(E) (use one coordinate), the left side is at most P_δ(𝒯)μ(E) + ¼(1−c₀)^N μ(E).

(b) Let t ∈ 𝒯 and V = V(E_t,b) from Lemma 1. As log(2/μ(E_t)) ≤ log 4 + L + N log(1/(1−c₀)),

  dim V ≤ C₁(L+log 4) + 1 + N/8 ≤ n/2 + n/2 = n.

The subspace {c ∈ ℂ^N : Σ_k c_kf_{t_k} ⊥ V} has dimension ≥ N−n. For such c let g = Σ_k c_kf_{t_k} and z = Σ_k c_k. By (3.1) and Cauchy–Schwarz

  ‖g‖² ≤ (2/μ(E_t)) ∫_{E_t} |Σ_k c_k(f_{t_k} − b)|² dμ ≤ (2|c|²/μ(E_t)) Σ_k ∫_{E_t} |f_{t_k} − b|² dμ.

If (ω,x) ∈ E_t then x+t_k ∈ E_ω; since b does not depend on x, ∫_{E_t}|f_{t_k}−b|²dμ ≤ ∫_E|f−b|²dμ ≤ ε²μ(E). So ‖g‖² ≤ 2Nε²μ(E)|c|²/μ(E_t) ≤ κ₀²|c|². ∎

## 6. Approximate spectrum and local approximation

**Lemma 4.** Let E, δ satisfy (5.1), let f = Σa_mφ_m, ‖f‖ = 1, and let b, ε be as in Lemma 3(b). There is Λ ⊂ ℤ with |Λ| = n and

(6.1) Σ_{m∈ℤ} |a_m|² d_{Λ,δ}(m)² ≤ κ₁², κ₁² := e^{C₃L}ε², C₃ absolute.

*Proof.* *Step 1: a weight ρ.* For t ∈ (0,δ)^N and m ∈ ℤ let v_t(m) = (e(−mt_k))_{k≤N} ∈ ℂ^N, |v_t(m)|² = N, and G_t = Σ_m |a_m|² v_t(m)v_t(m)*. This is a positive semidefinite N×N matrix, continuous in t, and ⟨G_tc,c⟩ = Σ_m|a_m|²|Σ_k c_ke(mt_k)|² = ‖Σ_k c_kf_{t_k}‖². Let Π_t be the spectral projection of G_t for the interval [0,κ₀²]; it is a Borel function of t. By Lemma 3(b) and the minimax principle rank(I − Π_t) ≤ n for t ∈ 𝒯. Also Σ_m|a_m|²|Π_tv_t(m)|² = tr(Π_tG_tΠ_t) ≤ Nκ₀². Define

  ρ(m)² = κ₀² + P_δ(𝒯)^{−1} ∫_𝒯 |Π_tv_t(m)|² dP_δ(t); then Σ_m |a_m|²ρ(m)² ≤ (N+1)κ₀².

*Step 2: n+1 frequencies.* Claim: for any distinct m_0,…,m_n ∈ ℤ there is j with

(6.2) ρ(m_j) ≥ c_n D_j, D_j = dist_{H_δ}(e_{m_j}, span{e_{m_i} : i ≠ j}), c_n = e^{−An}/(2(n+1)).

Let t ∈ 𝒯. The n+1 vectors (I−Π_t)v_t(m_j) lie in a space of dimension ≤ n, so Σ_j z_j(I−Π_t)v_t(m_j) = 0 for some z ≠ 0. Put p = Σ_j z̄_je_{m_j} ≠ 0. The k-th coordinate of Σ_jz_jv_t(m_j) is the complex conjugate of p(t_k), and |||p||| ≥ |z_j|D_j for each j. Hence

  (Σ_k|p(t_k)|²)^{1/2} = |Σ_j z_jΠ_tv_t(m_j)| ≤ Σ_j |z_j||Π_tv_t(m_j)| ≤ |||p||| Σ_j |Π_tv_t(m_j)|/D_j.

By Lemma 2 (with W = span{e_{m_j}}, N = 4n ≥ 2(n+1)), (4.3) and Lemma 3(a), the left side is at least e^{−An}|||p||| for all t ∈ 𝒯 outside a set of P_δ-measure ≤ e^{−AN/8} ≤ ½P_δ(𝒯). Averaging over 𝒯 and using Cauchy–Schwarz, Σ_j ρ(m_j)/D_j ≥ ½e^{−An}, which gives (6.2) for some j.

*Step 3: choice of Λ.* For n-element sets Λ ⊂ ℤ let 𝓗(Λ) = ∏_{λ∈Λ}ρ(λ)²/Γ(Λ) ≥ κ₀^{2n} > 0, and choose Λ with 𝓗(Λ) ≤ 4 inf 𝓗. Claim: ρ(m) ≥ ½c_n d_Λ(m) for every m ∈ ℤ. For m ∈ Λ this is trivial. Let m ∉ Λ, Λ⁺ = Λ∪{m}, and apply (6.2) to the n+1 elements of Λ⁺. By (1.1) the distance D belonging to λ ∈ Λ⁺ is (Γ(Λ⁺)/Γ(Λ⁺∖{λ}))^{1/2}.

If (6.2) holds for the element m, then ρ(m) ≥ c_nd_Λ(m). If it holds for some λ ∈ Λ, put Λ' = Λ⁺∖{λ}. From 𝓗(Λ') ≥ ¼𝓗(Λ) we get ρ(m)² ≥ ¼ρ(λ)²Γ(Λ')/Γ(Λ), and (6.2) says ρ(λ)² ≥ c_n²Γ(Λ⁺)/Γ(Λ'). Multiplying, ρ(m)² ≥ ¼c_n²Γ(Λ⁺)/Γ(Λ) = ¼c_n²d_Λ(m)².

*Step 4.* Σ_m|a_m|²d_Λ(m)² ≤ 4c_n^{−2}(N+1)κ₀² = 16(n+1)²e^{2An}(N+1)·8N(1−c₀)^{−N}ε² ≤ e^{C₃L}ε², because n, N ≤ CL and L ≥ log 2. ∎

**Lemma 5.** Let Λ ⊂ ℤ be finite, 0 < δ ≤ 1, f = Σa_mφ_m ∈ L²_RF, and r_ω(x) = dist_{H_δ}(f(ω,x+·), Exp(Λ)). Then for **every** ω

  ∫_𝕋 r_ω(x)² dx = Σ_{m∈ℤ} |a_m|² d_{Λ,δ}(m)².

*Proof.* In L²(𝕋;H_δ) the function x ↦ f(ω,x+·) has the orthogonal expansion Σ_m ξ_m(ω)a_m e(mx) e_m. Let R be the orthogonal projection of H_δ onto Exp(Λ)^⊥. Then r_ω(x) = |||Rf(ω,x+·)|||, Rf(ω,x+·) = Σ_m ξ_m(ω)a_m e(mx) Re_m, and by orthogonality of the functions e(mx) in L²(𝕋), ∫_𝕋 r_ω² = Σ_m |ξ_m(ω)a_m|² |||Re_m|||² = Σ_m |a_m|²d_Λ(m)². ∎

## 7. One step; proof of Theorem A

**Lemma 6.** There are absolute constants c₁ > 0 and C₄ with the following property. Let f ∈ L²_RF, ‖f‖ = 1, let b be a random constant with ‖b‖_∞ < 1/20, let 0 < μ(E) and L = log(2/μ(E)). Then at least one of the following holds:

(i) 1 ≤ e^{C₄L} ∫_E |f−b|² dμ;

(ii) there is a measurable U ⊂ Q with μ(U) ≥ (1+c₁)μ(E) and ∫_U |f−b|² dμ ≤ e^{C₄L} ∫_E |f−b|² dμ.

*Proof.* *The scale.* For (ω,x) ∈ E let

  δ(ω,x) = sup{δ ∈ (0,1] : |E_ω∩(x,x+s)| ≥ (1−c₀)s for all s ∈ (0,δ]} (sup ∅ = 0).

By continuity in s it is enough to test rational s, so δ(·,·) is measurable, and |E_ω∩(x,x+s)| ≥ (1−c₀)s for all s ∈ (0,δ(ω,x)]. By Lebesgue's density theorem δ(ω,x) > 0 for a.e. (ω,x) ∈ E. Let

  δ\* = sup{δ ∈ (0,1] : μ{(ω,x)∈E : δ(ω,x) ≥ δ} ≥ ½μ(E)} ∈ (0,1].

By continuity of μ from above μ{(ω,x)∈E : δ(ω,x) ≥ δ\*} ≥ ½μ(E), and if δ\* < 1, then μ{(ω,x)∈E : δ(ω,x) > δ\*} ≤ ½μ(E), i.e. the set F' = {(ω,x)∈E : 0 < δ(ω,x) ≤ δ\*} has μ(F') ≥ ½μ(E). In particular (5.1) holds with δ = δ\*. Let ε > 0 be any number with ∫_E|f−b|² ≤ ε²μ(E), and let Λ, κ₁ be as in Lemma 4 for δ = δ\*. (At the end ε² ↓ μ(E)^{−1}∫_E|f−b|²; the alternative below and the set U depend only on E.)

*Case δ\* = 1.* The e_m are orthonormal in H_1, so d_Λ(m) = 1 for m ∉ Λ, and Lemma 4 says Σ_{m∉Λ}|a_m|² ≤ κ₁². Let q = Σ_{m∈Λ}a_mφ_m; then ‖f(ω,·)−q(ω,·)‖_{L²(𝕋)} ≤ κ₁ for every ω. Let Ω₁ = {ω : |E_ω| ≥ 1−c₀}. If δ(ω,x) = 1 for some x, then ω ∈ Ω₁, hence P(Ω₁) ≥ ½μ(E). For a.e. ω ∈ Ω₁ (|b(ω)| < 1/20) the function q(ω,·) − b(ω) is an exponential sum with frequencies in Λ∪{0}, so (T) with |E_ω| ≥ ½ gives

  (19/20)² ≤ (‖f(ω,·)‖_{L²(𝕋)} − |b(ω)|)² ≤ ∫_𝕋|f−b|² ≤ 2κ₁² + 2(2K)^{2n+1}∫_{E_ω}|q−b|² ≤ 6(2K)^{2n+1}( ∫_{E_ω}|f−b|² + κ₁² ).

Integrate over Ω₁ and divide by P(Ω₁) ≥ ½μ(E): (19/20)² ≤ 6(2K)^{2n+1}(2μ(E)^{−1}∫_E|f−b|²dμ + κ₁²). Let ε² ↓ μ(E)^{−1}∫_E|f−b|²; since κ₁² = e^{C₃L}ε², n ≤ CL and μ(E)^{−1} ≤ e^L, (i) follows.

*Case δ\* < 1.* Let 𝒥 be the countable family of open arcs J ⊂ 𝕋 with rational endpoints and |J| ≤ δ\*/2, and

  U = ⋃_{J∈𝒥} {ω : |J∩E_ω| > ½|J|} × J.

*The measure of U.* U is measurable, and by Lebesgue's density theorem U ⊃ E up to a null set. Let (ω,x) ∈ F' and J_x = [x, x+δ(ω,x)]. As δ(ω,x) < 1, continuity and maximality give |E_ω∩J_x| = (1−c₀)|J_x|. Divide J_x into four equal arcs J^i. Then |J^i∖E_ω| ≤ c₀|J_x| = 4c₀|J^i| ≤ ¼|J^i|; so J^i, whose length is ≤ δ\*/4, lies in an arc J ∈ 𝒥 with |J| ≤ 1.4|J^i| and |J∩E_ω| ≥ ¾|J^i| > ½|J|. Hence J_x ⊂ U_ω. By Vitali's covering lemma there are, for a.e. ω, at most countably many disjoint arcs J_{x_1}, J_{x_2},… (x_i ∈ F'_ω) with Σ|J_{x_i}| ≥ ⅕|F'_ω|. Therefore

  |U_ω∖E_ω| ≥ Σ_i|J_{x_i}∖E_ω| = c₀Σ_i|J_{x_i}| ≥ (c₀/5)|F'_ω|, and μ(U) ≥ μ(E) + (c₀/5)μ(F') ≥ (1+c₀/10)μ(E).

So c₁ = c₀/10.

*Smallness on U.* Fix ω (outside a null set). Let k₀ = ⌈2/δ\*⌉, so k₀δ\* ≤ 3. By Lemmas 4 and 5, ∫_𝕋 Σ_{k<k₀} r_ω(x+k/k₀)² dx = k₀∫_𝕋 r_ω² ≤ k₀κ₁², so there is x = x(ω) with Σ_{k<k₀} r_ω(x_k)² ≤ k₀κ₁², where x_k = x+k/k₀. Let J\*_k = [x_k, x_k+δ\*] and let p_k ∈ Exp(Λ) (1-periodic functions) be such that p_k(x_k+·) is the best approximation to f(ω,x_k+·) in H_{δ\*}. Then

(7.1) Σ_{k<k₀} ∫_{J\*_k} |f(ω,y) − p_k(y)|² dy = δ\*Σ_k r_ω(x_k)² ≤ 3κ₁².

As 1/k₀ ≤ δ\*/2, every arc of length ≤ δ\*/2 is contained in one of the J\*_k. Let J_1,…,J_I be finitely many arcs of 𝒥 with |J_i∩E_ω| > ½|J_i|. Passing to a minimal subfamily with the same union we may assume that no point lies in three of them (of three arcs of length ≤ ½ with a common point x, the one reaching farthest to the left of x and the one reaching farthest to the right of x cover the third). Let J_i ⊂ J\*_{k(i)} and p = p_{k(i)}. The function p − b(ω) is an exponential sum with frequencies in Λ∪{0}, so by (T)

  ∫_{J_i}|f−b|² ≤ 2∫_{J_i}|f−p|² + 2(2K)^{2n+1}∫_{J_i∩E_ω}|p−b|² ≤ 6(2K)^{2n+1}( ∫_{J_i∩E_ω}|f−b|² + ∫_{J_i}|f−p_{k(i)}|² ).

Sum over i. Since each point is covered at most twice, (7.1) gives

  ∫_{J_1∪…∪J_I} |f−b|² dθ ≤ 12(2K)^{2n+1}( ∫_{E_ω}|f−b|² dθ + 3κ₁² ).

U_ω is a countable union of such arcs, so by monotone convergence the same bound holds for ∫_{U_ω}|f−b|². The bound for the error term, 3κ₁², is the same for all ω. Integrating over Ω,

  ∫_U|f−b|²dμ ≤ 12(2K)^{2n+1}( ∫_E|f−b|²dμ + 3κ₁² ).

Let ε² ↓ μ(E)^{−1}∫_E|f−b|²dμ; then κ₁² → e^{C₃L}μ(E)^{−1}∫_E|f−b|² ≤ e^{(C₃+1)L}∫_E|f−b|²dμ, and (ii) follows. ∎

**Proof of Theorem A.** f ≠ 0 because ‖b‖_∞ < ‖f‖/20; by homogeneity ‖f‖ = 1. Let E_0 = E, and as long as alternative (i) of Lemma 6 fails for E_k let E_{k+1} = U be the set from (ii). Then 1 ≥ μ(E_k) ≥ (1+c₁)^kμ(E), so for some k ≤ L/log(1+c₁) alternative (i) holds for E_k. Since log(2/μ(E_j)) ≤ L for all j,

  1 ≤ e^{C₄L}∫_{E_k}|f−b|²dμ ≤ e^{C₄(k+1)L}∫_E|f−b|²dμ ≤ e^{CL²}∫_E|f−b|²dμ

(L ≥ log 2 was used). ∎

**Theorem 1** follows, since log²(2/μ(E)) ≤ log²(2/μ(E))·max{1, log log(2/μ(E))}.

## 8. Corollary 2

*Upper bound.* Theorem A with b = 0 shows that κ = 2 is admissible, so κ\* ≤ 2. (Theorem 1 as stated also gives κ\* ≤ 2, because log²(2/μ)·max{1, log log(2/μ)} ≤ C_η log^{2+η}(2/μ) for 0 < μ ≤ 1 and every η > 0.)

*Lower bound; check of [NNS, Section 4].* Let N ≥ 2 and

  g_N(θ) = sin^{2N}(2πθ) = Σ_{|j|≤N} α_j e(2jθ), α_j = (−1)^j 4^{−N} binom(2N, N+j),

  f_N(ω,θ) = Σ_{|j|≤N} ξ_{2j}(ω) α_j e(2jθ) ∈ L²_RF.

Let X_N = {ξ_{2j} = 1 for |j| ≤ N}, S_N = {|θ| ≤ e^{−2N}}, E_N = X_N×S_N. Then μ(E_N) = 2^{−(2N+1)}·2e^{−2N} = (2e)^{−2N} and log(2/μ(E_N)) ≤ 5N. On E_N we have f_N = g_N and |g_N(θ)| ≤ (2π|θ|)^{2N} ≤ exp(−4N² + 2N log(2π)) ≤ e^{−2N²}, so ∫_{E_N}|f_N|²dμ ≤ e^{−4N²}. Finally ‖f_N‖² = Σα_j² = ∫_𝕋 sin^{4N}(2πθ)dθ = 4^{−2N}binom(4N,2N) ≥ 1/(4N). If the inequality defining κ\* held with some κ < 2, we would get 1/(4N) ≤ exp(C_κ(5N)^κ − 4N²) for all N ≥ 2, which is false for large N. Hence no κ < 2 is admissible and κ\* ≥ 2. (The same example gives for the best constant D(μ) in ‖f‖² ≤ D∫_E|f|², μ(E) ≥ μ, the bound D(μ) ≥ exp(c log²(2/μ)) for small μ, so Theorem A gives the right order of log D(μ).)

In [NNS] the set T_N is printed as [−e^{CN}, e^{CN}]; it must be [−e^{−CN}, e^{−CN}]. The random signs are indexed there by n although the frequencies are 2n; this is only a relabelling. Otherwise the example is correct as printed. ∎

## 9. Corollary 3

Let ‖f‖ = 1, p ≥ 1, and m(s) = μ{|f| ≤ e^{−s}} for s ≥ 0. If m(s) > 0, Theorem A with b = 0 and E = {|f| ≤ e^{−s}} gives, with ℓ = log(2/m(s)), 1 ≤ e^{Cℓ²}e^{−2s}m(s) ≤ e^{Cℓ²−2s}, so ℓ ≥ (2s/C)^{1/2} and m(s) ≤ 2exp(−(2s/C)^{1/2}). In particular f ≠ 0 a.e., and

  ∫_Q (log⁻|f|)^p dμ = ∫_0^∞ ps^{p−1}m(s)ds ≤ 2p∫_0^∞ s^{p−1}e^{−(2s/C)^{1/2}}ds = 2(C/2)^pΓ(2p+1) ≤ 2(2C)^p p^{2p}

(substitute s = Cu²/2 and use Γ(2p+1) ≤ (2p)^{2p}). By Chebyshev μ{|f| ≥ e^s} ≤ e^{−2s}, so ∫_Q(log⁺|f|)^p dμ ≤ 2^{−p}Γ(p+1) ≤ p^p. Together

  ∫_Q |log|f||^p dμ ≤ (C'p)^{2p} ≤ (C'p)^{2p}(log(e+p))^p. ∎

*Optimality.* For f = f_N/‖f_N‖ from Section 8, |log|f|| ≥ 2N² − ½log(4N) ≥ N² on E_N, so ∫_Q|log|f||^pdμ ≥ N^{2p}(2e)^{−2N}; with N = ⌈p⌉+1 this is ≥ (cp)^{2p}. So the power 2p of p in Corollary 3 cannot be lowered.

*Remark (not used).* If one starts only from Theorem 1 as stated, then 1 ≤ exp(Cℓ²max{1, log ℓ} − 2s) gives ℓ ≥ c(s/log(e+s))^{1/2}. So for S = log⁻|f| the variable Y = (S/log(e+S))^{1/2} satisfies μ{Y ≥ y} ≤ 2e^{−cy}, and S ≤ C(1+Y²)log(e+Y). Hence E S^p ≤ (C p² log(e+p))^p (split at Y = p²: below it log(e+Y) ≤ 2log(e+p); above it Y^{2p}(log(e+Y))^p ≤ C^p e^{cY/2}). This is exactly the bound stated in Corollary 3, so Corollary 3 is the natural counterpart of Theorem 1 in its stated form.

## 10. Special and degenerate cases

* f = a₀ξ₀: |f−b| ≥ (19/20)|a₀|, trivial. With b = f = ξ₀ the right side vanishes, so some condition on b is needed. The proof uses the condition only in the case δ\* = 1, through ∫_𝕋|f(ω,·)−b(ω)|² ≥ (19/20)²‖f‖². It therefore gives for every random constant b: ess inf_ω ∫_𝕋|f(ω,θ)−b(ω)|²dθ ≤ exp(C log²(2/μ(E)))∫_E|f−b|²dμ.
* E = Ω₁×𝕋: ∫_E|f|² = P(Ω₁)‖f‖² by 1.1; E = Ω×S: ∫_E|f|² = |S|‖f‖². No exponential loss; smallness needs simultaneous localization in ω and θ, as in Section 8. In the proof the first example is the case δ\* = 1 in the first step.
* μ(E) close to 1: log(2/μ(E)) ≥ log 2, so the exponent is bounded below and there is no contradiction for E = Q.
* The order log(2/μ(E')) in Lemma 1 is right: for E' = {ξ_0 = … = ξ_n = 1}×(0, 1/(100n²)) every combination Σ_{k≤n}a_kφ_k with Σa_k = 0 is a bad direction (|Σa_k(e(kθ)−1)| ≤ 2πθn^{3/2}|a|), so there are at least n of them, while log(2/μ(E')) ≤ Cn.
* The claim is neither trivially true nor trivially false. By Section 8 the exponent log² is attained; with S_N = {|θ| ≤ 4^{−N}} there, log(2/μ(E_N)) = (4N+1)log 2 and log(‖f_N‖²/∫_{E_N}|f_N|²) ≥ 8N²log 2 − CN, so the constant C in Theorem A is at least 1/(2 log 2), even if only small μ(E) are considered.
* E with parts at very different scales, e.g. E = ⋃_{j≤J}Ω_j×S_j with P(Ω_j) = 1/J and S_j made of intervals of length 2^{−j}, J ≥ e^L: no single scale carries a fixed proportion of E, and a step "at one scale" would gain only a factor 1+C/J. This is why δ\* is a median and why U uses all arcs of length ≤ δ\*/2; the error does not accumulate over the scales because all arcs inside J\*_k use the same approximant p_k, and it does not accumulate over ω because of Lemma 5.

## 11. The question on the sheet; literature

[NNS], after Theorem 1.1: "The power 6 on the RHS is not the best possible, but we will show that it cannot be replaced by any number less than 2." Corollary 2 answers the question for κ\*: κ\* = 2. By Theorem A the power 2 itself is allowed, so the optimal inequality is exp(C log²(2/μ(E))) up to the value of C. This also settles the first open problem in Section 6 of [Ni] ("Proving that the constant is strictly larger than 2 seems to be an interesting problem (in case it is true)"): it is not true.

*In print.* I found no exponent smaller than 6. I went through the list of papers citing [NNS] in a citation index (27 entries) and searched the text of the 15 that have an arXiv version, among them [NNS2], [Ni], arXiv:1507.04994, 1711.03615, 1905.02101, 1912.09928, 2012.07453, 2511.21455: all of them quote log⁶ or (Cp)^{6p}, or use the log-integrability only qualitatively. The most recent one, arXiv:2612.30202 (18 December 2026), Appendix A, reproves the inequality for a related system, again with log⁶. Web searches for an improvement found nothing.

## 12. Numerical sanity checks (folder `code_blind_A/`)

They test the logic of the lemmas, not the constants; nothing in the proof depends on them.

* `check_sampling_lemma.py` (Lemma 2, N = 4n, n = 2, 4, 8; frequencies 0..n and 2^j on (0,1), 0..n on (0,½), and algebraic polynomials as the limit of clustered frequencies): −log λ_min(Q_N)/(2n) stays bounded (largest value 1.43 in 20000 trials for n = 2, 0.69 in 6000 trials for n = 8), in these runs its tail is far below e^{−AN/8} already for A ≥ ½ (the lemma claims this only for A ≥ A₀), and the determinant inequality used in the proof holds in all tested cases.
* `check_bad_directions.py` (Lemma 1): for E' = one pattern × short arc the count of bad directions grows linearly in log(2/μ(E')); over 400 random unions of patterns × arcs the largest ratio count/log(2/μ(E')) is 0.73 (this is a test of the linear order, not of the worst constant).
* `check_one_scale_chain.py`: a toy example with 8 signs (all 256 patterns), a set E = patterns × arcs and f a bad direction of the form ∫_E|g|². The spectral count in Lemma 3(b), (6.2), the exchange step (Step 3 of Lemma 4) and the identity of Lemma 5 (relative error ≤ 10^{−12}) are confirmed.
* `check_spreading_geometry.py`: the inequality |U| ≥ (1+c₀/10)|E| for random subsets of a discrete circle; the test uses c₀ = 1/16, for which the guaranteed relative gain is 0.006; the smallest gain observed is 0.04.
* `check_lower_bound.py`: for the example of Section 8 with the best arc, log(‖f_N‖²/∫_E|f_N|²)/log²(2/μ(E)) increases to 1/(2 log 2) = 0.7213… (0.7204 for N = 1000), in agreement with Section 10.

## 13. Where a log log would come from

[NNS, Lemma 2.1] measures the distance to the spectrum by Θ(m) = ∏_{λ∈Λ}min(1, δ|m−λ|). One has d_Λ(m) ≥ (Cn)^{−n}Θ(m) (integrate e_m − q, q ∈ Exp(Λ), against the convolution of the n two-point measures δ_0 − e(−λs_λ)δ_{s_λ}, λ ∈ Λ, 0 < s_λ ≤ δ/n: it annihilates q, its integral against e_m is ∏_λ(1 − e((m−λ)s_λ)), and s_λ can be chosen with |1 − e((m−λ)s_λ)| ≥ c·min(1, δ|m−λ|/n); then use (1.3) to pass from the sup norm to |||·|||), and a factor of this size is really present when all λ are within distance 1/δ of m: by Newton's interpolation formula for λ ↦ e(λs) then d_Λ(m) ≤ (2π)^nΘ(m)/n!. Working with Θ instead of d_Λ (and with the differential equation of [NNS, Appendix B] instead of Lemma 5) costs n^{Cn} = e^{CL log L} per step and gives exactly the form of Theorem 1 in the statements file. The distances d_Λ themselves are what the exchange argument produces and what Lemma 5 needs, so the factor disappears.

## References

* [NNS] F. Nazarov, A. Nishry, M. Sodin, Log-integrability of Rademacher Fourier series, with applications to random analytic functions, Algebra i Analiz 25 (2013), no. 3, 147–184; arXiv:1301.0529 (source read completely: Theorems 1.1 and 2.1, Sections 2.1–2.16, Section 4, Appendices A–C).
* [NNS2] F. Nazarov, A. Nishry, M. Sodin, Distribution of zeroes of Rademacher Taylor series, arXiv:1507.02340 (searched for the exponent).
* [N] F. Nazarov, Local estimates for exponential polynomials and their applications to inequalities of the uncertainty principle type, Algebra i Analiz 5 (1993), no. 4, 3–66 = St. Petersburg Math. J. 5 (1994) 663–717 (Theorem 1.5 and Lemma 3.3 checked in the author's file).
* [RV] M. Rudelson, R. Vershynin, Hanson–Wright inequality and sub-gaussian concentration, Electron. Commun. Probab. 18 (2013), no. 82; arXiv:1306.2872 (Theorem 1.1 checked).
* [Ni] A. Nishry, Topics in the value distribution of random analytic functions, PhD thesis, arXiv:1310.7542 (Sections 5 and 6 of Part II read).
