## 5. Sufficiency: what is proved (3 ⇒ 2) and what is missing (2 ⇒ 1)

By Section 4, 1 ⇒ 2 ⇒ 3 ⇒ 4 (every c > 0) and 4 ⇒ 3 (with c/√2). So the sufficiency part of Theorem 1 is equivalent to: **3 with one constant c > 0 ⇒ 1.** Section 5.1 proves 3 ⇒ 2 (both versions). Then the whole theorem reduces to 2 ⇒ 1, which I did not reconstruct (Section 5.2).

*Level.* Section 5.1 was found after the hints were read (08:22 PT); the rule T̂ has the shape of the rule in hint H8 (observed frequencies at a later time, a uniform threshold). The proofs are my own. Section 5.1 does not use the end point devices of the hints.

**Lemma 3 (concentration in the metric d).** If S ~ Bin(N,x) and Y = S/N, then P(√N d(x,Y) ≥ t) ≤ 2e^{−t²} for t ≥ 0.
*Proof.* (Known; Lemma on the angle in Section 8 of `paper/factory-moments`.) For y > x, P(Y ≥ y) ≤ e^{−N D(y‖x)} (Hoeffding), and by concavity of log, −D(y‖x) = 2[y log√(x/y) + (1−y) log√((1−x)/(1−y))] ≤ 2 log(√(xy)+√((1−x)(1−y))) = 2 log cos d(x,y) ≤ −d(x,y)². Symmetrically for y < x; d(x,·) is monotone on each side. ∎

### 5.1 Proposition 4: 3 ⇒ 2 (uniform and pointwise)

Let f satisfy (∂) and 3, with a system of widths s and a constant c; as W_n decreases when c decreases, assume c ≤ 1. Put β = α in the uniform version, β = 0 in the pointwise version, and Σ(p) = Σ_{n∈𝔻, nv(p)≥1} n^αW_n(p). In the uniform version C_U := max{1, sup_pΣ(p)} < ∞, so W_n(p) ≤ C_Un^{−α} on 𝒬; in the pointwise version put C_U = 1. Every width satisfies s_{m,y}(n) ≥ s_0 := (log 4)^{1/2}, because each term exp(−s²) is at most ¼. Also W_n(p) ≥ b_n(f;p) on 𝒬 (source (n,p)).

*The rule.* For k ∈ 𝔻, x ∈ [0,1] let
 Ŵ_k(x) = sup{b_m(f;y) : (m,y) ∈ 𝒬, m ≥ k, kv(y) ≥ 1, d(x,y) ≤ ½c·s_{m,y}(k)·k^{−1/2}} (sup ∅ = 0),
 w_k(x) = k^{−β} if kv(x) < 12, w_k(x) = Ŵ_k(x) if kv(x) ≥ 12.
Let λ' ∈ 𝔻 be large (depending on c and C_U), X_j = S_j/j, let Θ be uniform on (0,1), independent of the tosses, and put T̂ = λ'·min{k ∈ 𝔻 : w_k(X_{λ'k}) < Θ}. For n < λ' we have T̂ > n. For n ∈ 𝔻, n ≥ λ', with K = n/λ' ∈ 𝔻: {T̂ > n} = {w_k(X_{λ'k}) ≥ Θ for all k ∈ 𝔻, k ≤ K} ∈ 𝓕_n (up to auxiliary randomness), and
 (5.1) P_p(T̂>n) = E_p min{1, min_{k∈𝔻, k≤K} w_k(X_{λ'k})}.
(X_{λ'k} takes finitely many values, so no measurability question arises.)

**(a) Lower bound.** If λ' is large, then P_y(T̂>n) ≥ b_n(f;y)/(2C_U) for all (n,y) ∈ 𝒬.
*Proof.* Let n ≥ λ' (otherwise the probability is 1 ≥ b_n). Let k ∈ 𝔻, k ≤ K, X = X_{λ'k}.
(i) If kv(X) < 12, then w_k(X) = k^{−β} ≥ n^{−β} ≥ b_n(f;y)/C_U: in the uniform version b_n(f;y) ≤ W_n(y) ≤ C_Un^{−α}; in the pointwise version w_k(X) = 1.
(ii) Let kv(X) ≥ 12 and kv(y) ≥ 1. The source (n,y) is admissible in Ŵ_k(X) as soon as √k d(X,y) ≤ ½c s_{n,y}(k), and then w_k(X) ≥ b_n(f;y). By Lemma 3 with N = λ'k this fails with probability at most 2exp(−μ s_{n,y}(k)²), μ = λ'c²/4 ≥ 1. As exp(−s²) ≤ ¼, exp(−μs²) ≤ 4^{1−μ}exp(−s²), so the sum over k of these probabilities is at most 2·4^{1−μ}·¼ = 2·4^{−μ}.
(iii) Let kv(X) ≥ 12 and kv(y) < 1. By symmetry let y ≤ ½, so ky ≤ 2kv(y) < 2. Since v(X) ≥ 12/k and v ≤ ¼, k ≥ 48; hence X ≥ v(X) ≥ 12/k if X ≤ ½, and X > ½ ≥ 12/k otherwise. So S_{λ'k} ≥ 12λ', where S_{λ'k} ~ Bin(λ'k, y) has mean λ'ky < 2λ'. By Chernoff's bound this has probability at most (e·λ'ky/(12λ'))^{12λ'} = (eky/12)^{12λ'}. The k with ky < 2 are dyadic, so the sum over k is at most 2(e/6)^{12λ'}.
For large λ' the total failure probability is at most ½. On the complement all w_k(X_{λ'k}), k ≤ K, are ≥ b_n(f;y)/C_U (≤ 1), and (5.1) gives the claim. ∎

**(b) Upper bounds.** Let n ∈ 𝔻, n ≥ λ', K = n/λ'. By (5.1), P_x(T̂>n) ≤ E_x min{1, w_K(X_{λ'K})}.
(b1) *Uniform version:* for every admissible source, b_m(f;y) ≤ W_m(y) ≤ C_Um^{−α} ≤ C_UK^{−α}. So w_K ≤ C_UK^{−α} on [0,1], and P_x(T̂>n) ≤ C_U(λ'/n)^α for all x ∈ [0,1].
(b2) *Cost.* Let p ∈ (0,1), nv(p) ≥ 1, X = X_{λ'K}, D = √K d(X,p); by Lemma 3, P(D ≥ t) ≤ 2e^{−λ't²}.
 *Case A: Kv(p) < 24.* Then 1/v(p) ≤ n < 24λ'/v(p): at most log₂(24λ')+1 values of n, each with n^αP_p(T̂>n) ≤ C (uniform, by (b1)) or ≤ (24λ'/v(p))^α (pointwise).
 *Case B: Kv(p) ≥ 24.* Let 𝒳 be the exceptional event {kv(X) < 12} ∪ {D ≥ c_2√(Kv(p))} with c_2 = cs_0/16 and k = K in the first set. If Kv(X) < 12, then √v(X) < (v(p)/2)^{1/2}, so by (2.1) d(X,p) ≥ √v(p) − √v(X) ≥ 0.29√v(p), and D ≥ 0.29√(Kv(p)). So P(𝒳) ≤ 4exp(−c_3λ'Kv(p)), c_3 = c_3(c) > 0. On 𝒳 use w_K ≤ 1 (pointwise) or w_K ≤ C_UK^{−α} (uniform).
 Off 𝒳 let (m,y) be an admissible source for Ŵ_K(X).
 – If D ≤ ½c s_{m,y}(K), then d(p,y) ≤ c s_{m,y}(K)K^{−1/2}; so (m,y) is admissible for W_K(p), and b_m(f;y) ≤ W_K(p).
 – If D > ½c s_{m,y}(K) (hence D > ½cs_0), then d(p,y) ≤ DK^{−1/2}+½cs_{m,y}(K)K^{−1/2} < 2DK^{−1/2}. Let i ≥ 0 be the integer with 2^{i−1}cs_0 ≤ D < 2^ics_0 and K_i := 4^{−i−2}K. Then K_i ∈ 𝔻 or K_i < 1, and 2DK^{−1/2} < 2^{i+1}cs_0K^{−1/2} = ½cs_0K_i^{−1/2}. Since D < c_2√(Kv(p)), 4^iK^{−1} ≤ 4D²/(c²s_0²K) < 4c_2²v(p)/(c²s_0²) = v(p)/64, so K_iv(p) > 4 (in particular K_i ≥ 1). By (2.1), |√v(y) − √v(p)| ≤ d(p,y) < ½cs_0K_i^{−1/2} < 0.3√v(p), so v(y) ≥ 0.49v(p) > 1/K_i. Therefore (m,y) (note m ≥ K ≥ K_i) is admissible for W_{K_i}(p), because d(p,y) ≤ cs_0K_i^{−1/2} ≤ cs_{m,y}(K_i)K_i^{−1/2}; so b_m(f;y) ≤ W_{K_i}(p).
 Consequently, with 𝟙_i := 1 if K_iv(p) ≥ 1 and 0 otherwise,
 w_K(X) ≤ W_K(p) + Σ_{i≥0}1{D ≥ 2^{i−1}cs_0}𝟙_iW_{K_i}(p) + 1_𝒳·(1 or C_UK^{−α}).
 Take expectations and sum over all n = λ'K in case B with the weight n^α = λ'^αK^α. Since Σ_KK^α𝟙_iW_{4^{−i−2}K}(p) ≤ 4^{(i+2)α}Σ(p), the first two groups give at most λ'^α(1+Σ_{i≥0}2exp(−λ'4^{i−1}c²s_0²)4^{(i+2)α})Σ(p) ≤ CΣ(p). The third group gives, over dyadic K ≥ 24/v(p), at most Σ_K λ'^αK^α·4exp(−c_3λ'Kv(p))·(1 or C_UK^{−α}), which is ≤ C(λ')v(p)^{−α} (pointwise) resp. ≤ C(λ', C_U) (uniform).
 So **Σ_{n∈𝔻, nv(p)≥1} n^αP_p(T̂>n) ≤ C(1+Σ(p)) in the uniform version** (C independent of p), **and it is finite for every p ∈ (0,1) in the pointwise version.** In particular T̂ < ∞ P_p-a.s. for p ∈ (0,1). ∎

**(c) Conclusion.** Apply the construction "The rule T" of Section 3 with N replaced by T̂. Its proof of regularity used only that N is a rule, finite for p ∈ (0,1), with P_x(N>n) ≤ C_0a_n on [0,1] (a_n = n^{−α} in the uniform version by (b1); a_n = 1 in the pointwise version). So T is regular, and M_n(p) = P_p(T>n) ≥ ½w_0P_p(T̂>n) ≥ c'b_n(f;p) on 𝒬 by (a). For the moment sum: the terms with 2^jR and the terms with 2^j > n are treated as in Section 3. For the terms with 2^jT̂, Σ_{nv(p)≥1}n^αP_p(T̂>n2^{−j}) = 2^{jα}Σ_{k∈𝔻, kv(p)≥2^{−j}}k^αP_p(T̂>k); here the k with 2^{−j} ≤ kv(p) < 1 contribute at most C(j+1) (uniform, by (b1)) or Cv(p)^{−α} (pointwise), and the k with kv(p) ≥ 1 are bounded by (b2). With the weights w_j = (1−2^{−γ})2^{−γj} and γ > α the sum over j converges. Together with (∂), which is part of 3, this is condition 2 of Theorem 1, in the same version. ∎

Hence **2 ⇔ 3 ⇔ 4** (for 4 with the constant changed by the factor √2 as in Section 4), and **1 ⇒ 2**.

### 5.2 Proposition 5: unbiased estimation from a regular rule (interior part of 2 ⇒ 1)

*Notation.* For n ≥ 1 and a function F, ⟨F⟩_{n,k}(x) := max_{s≤k}Δ_n(x)^s|F^{(s)}(x)|. 𝓑_N is the Bernstein operator, 𝓑_NF(x) = E F(Y), Y = Bin(N,x)/N.

**Proposition 5.** Let 𝖳 ≥ 1 be a rule, Λ ∈ 𝔻, M_n(p) := P_p(𝖳 > Λn), n ∈ 𝔻, and suppose for all n ∈ 𝔻 and x, p ∈ [0,1]: (i) M_1 ≥ c_1, M_n ≤ 2^γM_{2n}; (ii) M_n(x) ≤ C_AM_n(p) if |x−p| ≤ AΔ_n(p), A ≥ 1; (iii) Δ_n(x)^s|M_n^{(s)}(x)| ≤ C'_sM_n(x), s ≥ 0. Let |g| ≤ A_0 on [0,1], and for all n ∈ 𝔻, p ∈ [0,1] let there be a polynomial P of degree ≤ q' with |g−P| ≤ C_0M_n(p) on I_n(p). Then there are a rule N_Z ≤ C_1𝖳 and an 𝓕_{N_Z}-measurable Z with |Z| ≤ C_2(A_0+C_0) and E_pZ = g(p) for every p with P_p(𝖳<∞) = 1. C_2 depends only on q', γ, c_1, (C_A), (C'_s), not on Λ, A_0, C_0.
(For Λ = 1 and 𝖳 regular, (iii) follows from Lemma 1 and (ii).)

*Proof.* Let B = A_0+C_0 > 0, ν = max{⌈3γ⌉+3, q'+1}; C denotes constants depending only on the data for C_2. Let H ∈ 𝔻 (large, fixed at the end), N_j = H^j (j ≥ 0), N_{−1} = 0, 𝖬_j = M_{N_j} (j ≥ 0), 𝖬_{−1} = 1; so 𝖬_j ≤ H^γ𝖬_{j+1} for j ≥ −1. Let μ_j = 𝖬_j−𝖬_{j+1} = P_p(ΛN_j < 𝖳 ≤ ΛN_{j+1}) (for j = −1: P_p(𝖳 ≤ Λ)). Put R_{−1} = g and, for polynomials σ_j to be chosen,
 (5.2) R_{j+1} = R_j+(𝖬_j/𝖬_{j+1}−1)(R_j−σ_j), so 𝖬_{j+1}R_{j+1} = 𝖬_jR_j−μ_jσ_j and g = Σ_{i=−1}^{j}μ_iσ_i+𝖬_{j+1}R_{j+1}.
*Claim:* with K := C_6H^γB one can choose σ_j of degree ≤ D_j := D·N_{j+1} (D ∈ 𝔻 fixed), with all Bernstein coefficients in degree D_j bounded by C(H)B, so that |R_j| ≤ K for all j ≥ −1.
*The claim gives the proposition.* Observe 𝖳. If ΛN_j < 𝖳 ≤ ΛN_{j+1}, take D_j fresh tosses, S heads among them, and let Z be the S-th Bernstein coefficient of σ_j in degree D_j. Then N_Z = 𝖳+D_j ≤ C_1𝖳, |Z| ≤ C(H)B, and E_p[Z | 𝖳] = σ_j(p). If 𝖳 < ∞ P_p-a.s., E_pZ = Σ_jμ_j(p)σ_j(p) = g(p) by (5.2), since |𝖬_{j+1}R_{j+1}| ≤ K𝖬_{j+1}(p) → 0.

*Choice of σ_j.* Let n = N_{j+1}, N = ε^{−2}n ∈ 𝔻, φ ∈ C^∞(ℝ) odd, |φ| ≤ 1, φ = 1 on [¼,∞), and
 S_j = R_j−(I−𝓑_N)^νR_j = Σ_{l=1}^{ν}(−1)^{l+1}C(ν,l)𝓑_N^lR_j, Ψ_j = S_j+C_8Bφ(S_j/K), σ_j = 𝓑_{D_j}Ψ_j.
The Bernstein coefficients of σ_j in degree D_j are the values Ψ_j(k/D_j), bounded by 2^νK+C_8B. We show below, with constants C_9, X that do not depend on j:
 (5.3) |S_j−R_j| ≤ C_9B and ⟨Ψ_j⟩_{n,2ν} ≤ X on [0,1].
Put C_8 = C_9+1, C_10 = 2C_9+2, C_6 = max{8C_9, 2C_10}. By Lemma 6 below and (5.3), |σ_j−Ψ_j| ≤ CX/D ≤ B/2 if D is large. So |σ_j−R_j| ≤ C_10B everywhere. If |R_j(p)| ≥ K/2, then S_j(p) has the sign of R_j(p) and |S_j(p)| ≥ K/4, so sgn(R_j)(σ_j−R_j) ≥ C_8B−C_9B−B/2 > 0 at p. With ϱ = 𝖬_j/𝖬_{j+1} ∈ [1,H^γ], (5.2) reads R_{j+1} = R_j−(ϱ−1)(σ_j−R_j). Hence |R_{j+1}| ≤ K/2+H^γC_10B ≤ K where |R_j| ≤ K/2, and where |R_j| ≥ K/2, R_{j+1} moves from R_j towards 0 by at most H^γC_10B ≤ K/2, so again |R_{j+1}| ≤ K. (This one-sided correction is the reason why no logarithm is lost.) As |R_{−1}| = |g| ≤ A_0 ≤ K, the claim follows from (5.3).

*Proof of (5.3): structure of R_j.* Assume ⟨Ψ_i⟩_{N_{i+1},2ν} ≤ X for i < j; then ⟨σ_i⟩_{N_{i+1},2ν} ≤ CX (Lemma 6). Let G_j = Σ_{i=−1}^{j−1}μ_iσ_i. By (iii), Δ_{N_{i+1}}^s|μ_i^{(s)}| ≤ C𝖬_i. By Leibniz, (2.2) (Δ_n ≤ (N_{i+1}/n)^{1/2}Δ_{N_{i+1}}) and 𝖬_i ≤ C(N_j/max{N_i,1})^γ𝖬_j, for 2γ < s ≤ 2ν
 (5.4) Δ_n(x)^s|G_j^{(s)}(x)| ≤ CXΣ_{l≥0}H^{−(l+1)(s/2−γ)}𝖬_j(x) ≤ CXH^{−(s/2−γ)}𝖬_j(x).
Fix p and let P be the polynomial for g on I_n(p) (degree ≤ q' < 2ν), |g−P| ≤ C_0M_n(p) ≤ C_0𝖬_j(p) (for j = −1: ≤ C_0). On I_n(p), by (ii), F := P−G_j satisfies |F| ≤ |g−P|+𝖬_j|R_j| ≤ C(K+B)𝖬_j(p), and by (5.4) Δ_n^{2ν}|F^{(2ν)}| = Δ_n^{2ν}|G_j^{(2ν)}| ≤ CXH^{−(ν−γ)}𝖬_j(p). So the Taylor polynomial of F of degree < 2ν at a point of I_n(p) is bounded by C(K+XH^{−(ν−γ)})𝖬_j(p) on I_n(p), and Markov's inequality gives ⟨F⟩_{n,2ν} ≤ C(K+XH^{−(ν−γ)})𝖬_j(p) there. With (iii), Q := F/𝖬_j satisfies
 (5.5) ⟨Q⟩_{n,2ν} ≤ Y := C(K+XH^{−(ν−γ)}) on I_n(p), and R_j = Q+e on I_n(p), |e| = |g−P|/𝖬_j ≤ CB.
*Smoothing.* Let χ be a smooth cut-off, χ = 1 for |x−p| ≤ ¼Δ_n(p), χ = 0 for |x−p| ≥ ½Δ_n(p), ⟨χ⟩_{n,2ν} ≤ C. Write R_j = χQ+χe+(1−χ)R_j. By Lemma 7 below, |(I−𝓑_N)^ν(χQ)| ≤ CY(n/N)^ν = CYε^{2ν}. Clearly |(I−𝓑_N)^ν(χe)| ≤ 2^νCB. For |x−p| ≤ ⅛Δ_n(p), 𝓑_N^l((1−χ)R_j)(x) ≤ K·P(|Y_l−x| ≥ ⅛Δ_n(p)), where Y_l is an l-fold iterated binomial mean; by Bernstein's inequality this is ≤ Kτ, τ := C exp(−cε^{−2}). So
 (5.6) |S_j−R_j| ≤ CYε^{2ν}+CB+CKτ at p.
Similarly ⟨S_j⟩_{n,2ν}(p) ≤ C(Y+ε^{−4ν}(B+Kτ)): the part (I−(I−𝓑_N)^ν)(χQ) has ⟨·⟩_{n,2ν} ≤ CY by Lemma 6, and for a bounded function h, writing h = h⁺−h⁻ and applying Lemma 1 to 𝓑_Nh^±, Δ_n(p)^s|(𝓑_Nh)^{(s)}(p)| ≤ C(Δ_n(p)/Δ_N(p))^s·sup_{|x−p|≤3Δ_N(p)}𝓑_N|h|(x) ≤ Cε^{−2s}·(CB for h from χe, CKτ for h from (1−χ)R_j). Finally, in the formula of Faà di Bruno for φ(S_j/K), a product of factors of orders s_1+…+s_m = s is at most CΠ_i(Y/K+ε^{−2s_i}(B/K+τ)) ≤ C(1+ε^{−2s}(B/K+τ)), if Y ≤ CK. So
 (5.7) ⟨Ψ_j⟩_{n,2ν} ≤ C(Y+ε^{−4ν}(B+Kτ)) =: X.
*Closing the constants.* Let ε^{2ν} = ε_0H^{−γ} (rounded so that N ∈ 𝔻), so τ ≤ C exp(−cH^{γ/ν}) and Kτ ≤ B for large H, and ε^{−4ν} ≤ Cε_0^{−2}H^{2γ}. By (5.5) and (5.7), Y ≤ C(K+H^{−(ν−γ)}(Y+ε_0^{−2}H^{2γ}B)); as ν ≥ 3γ+3, for large H this gives Y ≤ C_11K, and (5.7) is a finite constant X. By (5.6), |S_j−R_j| ≤ C·C_11C_6ε_0B+CB+CB. First fix ε_0 = ε_0(C_6, C_11) so small that the first term is ≤ B; this gives (5.3) with C_9 = 2C+1, where C is independent of C_6 (C_11 does not depend on C_6 or C_9, and C_6 was defined from C_9). Then take H large, then D large. ∎

**Lemma 6.** Let F ∈ C^{2ν}[0,1], ⟨F⟩_{n,2ν} ≤ Y on [0,1], N' ≥ max{n, 2ν}. Then ⟨𝓑_{N'}F⟩_{n,2ν} ≤ CY and |𝓑_{N'}F−F| ≤ C(n/N')Y.
**Lemma 7.** Under the same hypotheses ⟨F−𝓑_{N'}F⟩_{n,2ν−2} ≤ C(n/N')Y. So |(I−𝓑_{N'})^νF| ≤ C(n/N')^νY.
*Proof.* For s ≤ 2ν, (𝓑_{N'}F)^{(s)}(x) = π_sE F^{(s)}(U), with π_s = Π_{i<s}(1−i/N') and U = (T_s+t_1+…+t_s)/N', T_s ~ Bin(N'−s,x), t_i uniform on [0,1] (iterated differences as integrals). By (2.2), Δ_n(U)^{−s} ≤ CΔ_n(x)^{−s}(1+|U−x|/Δ_n(x))^s, and E|U−x|^m ≤ C_mΔ_{N'}(x)^m ≤ C_mΔ_n(x)^m (moments of the binomial law). This gives the first bound. For the second and Lemma 7 use Taylor's formula to order 2 for F^{(s)} at x, |E(U−x)| ≤ s/N' ≤ (n/N')Δ_n(x), E(U−x)²(1+|U−x|/Δ_n(x))^{s+2} ≤ CΔ_{N'}(x)² ≤ C(n/N')Δ_n(x)², and |π_s−1| ≤ s²/N' ≤ C n/N'. ∎

**Corollary 8 (2 ⇒ 1 without end point difficulties).** Let f: [0,1] → (0,1) be continuous and let T be a regular rule with P_p(T<∞) = 1 for *every* p ∈ [0,1], such that for some q' and C_0, for all n ∈ 𝔻 and *all* p ∈ [0,1] there is a polynomial P of degree ≤ q' with |f−P| ≤ C_0P_p(T>n) on I_n(p). Then f has a factory with P_p(N>Cn) ≤ CP_p(T>n) for all n ∈ 𝔻, p ∈ [0,1]. In particular (U) holds if sup_pE_pT^α < ∞, and (P) holds if E_pT^α < ∞ for all p.
*Proof.* Let δ ≤ f ≤ 1−δ, δ > 0, and we may take q' ≥ 2γ. For η > 0 choose n_0 with |f−𝓑_{n_0}f| ≤ η and put g = f−𝓑_{n_0}f. The local errors of g with respect to T are ≤ η (take P = 0), and ≤ C_0''M_n(p), C_0'' = C_0''(n_0), because the Taylor remainder of 𝓑_{n_0}f is ≤ C(n_0)n^{−(q'+1)/2} ≤ C(n_0)CM_n(p) (M_n ≥ c_1n^{−γ}). Let 𝖳 be the rule that runs Λ independent copies T_1, …, T_Λ of T on Λ interleaved streams of tosses and stops when all have stopped: P_p(𝖳>Λn) = h(M_n(p)), h(x) = 1−(1−x)^Λ. As h is concave with h(0) = 0, (i) and (ii) hold for h(M_n) with constants independent of Λ; (iii) also, because x^s|h^{(s)}(x)| ≤ C_sh(x) on [0,1] uniformly in Λ. Since h(x) ≥ ½min{1,Λx}, the local errors of g are ≤ κh(M_n(p)) with κ = max{2C_0''/Λ, 2η}. By Proposition 5 there is Z with E_pZ = g(p) for all p ∈ [0,1], N_Z ≤ C_1𝖳 and |Z| ≤ C_2(η+κ), where C_2 depends neither on η nor on Λ. Choose η, then n_0, then Λ, so that C_2(η+κ) ≤ δ/2. With n_0 further tosses on a separate stream put X = f(S_{n_0}/n_0)+Z ∈ [δ/2,1−δ/2]; E_pX = f(p). Output 1 if U ≤ X, U uniform and independent. The number N of tosses satisfies N ≤ C(1+𝖳) and P_p(𝖳>Λn) ≤ ΛM_n(p). ∎

### 5.3 What is still missing: the end points

Condition 2 gives b_n(f;p) ≤ CP_p(T>n) only for nv(p) ≥ 1, a regular rule that is finite for p ∈ (0,1) but possibly infinite at p ∈ {0,1}, and a moment bound only over nv(p) ≥ 1. What is missing for 2 ⇒ 1 is therefore exactly a **reduction at the end points**: from (∂) and condition 2, construct (or reduce f to) data to which Proposition 5 / Corollary 8 applies. The hints propose this (H7: toss once; wait for the other symbol with killing times K_0, K_1; pass to a function g on (0,1) and to a rule for g with the weight 1/a(p)); I did not carry it out. In particular the uniform version for α ≥ 1, where the end points need more care than (∂) alone suggests, is not reconstructed.

*What follows already.* If f is continuous with values in (0,1), constant (or a polynomial) near 0 and near 1, and satisfies condition 3 (for one c > 0), I expect Corollary 8 to give (U) resp. (P) after stopping T when the observed frequency is near an end point; I did not write this modification out.

I found no counterexample and no reason to doubt 2 ⇒ 1.
