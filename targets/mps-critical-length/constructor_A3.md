Curated by Paata Ivanisvili

# N138 at the critical length, third report: all complex coefficients for sets of locally sub-critical density

- Problem N138, target mps-critical-length. Continues `constructor_A.md` (audited text md5 5a90e1890826f518d6e17c2c7e096356, with the recorder's
  errata appended) and `constructor_A2.md` (md5 3f5d3ff121896d91c6cd0200e65cef79). Neither file is changed here.
- Started 02:24 PT, first complete version 02:58 PT, corrected 03:01 PT, 22 December 2026. **Status: PARTIAL for N138. Theorem 7 and Corollaries 8–12 proved
  [own check only, not audited].**

Notation. e(x) = e^{2πix}; weights are 1/rank, ranks counted from the smallest frequency; D⁺(Λ) = lim_{r→∞} sup_x #(Λ∩[x,x+r])/r (upper
uniform density); a set is separated if inf |λ-λ'| > 0 over λ ≠ λ'; κ = 2+√2.

## 1. Statements

> **Theorem 7 (an L² lower bound on a shorter interval implies the L¹ lower bound).** Let T > 0, 0 < ρ < T/2, A > 0, and let
> λ_1 < … < λ_N be real numbers with
>   (7.1)  ∫_{|t| ≤ T/2-ρ} |Σ_j c_j e(λ_j t)|² dt ≥ A Σ_j |c_j|²   for all c ∈ C^N.
> Then ∫_{|t| ≤ T/2} |Σ_j a_j e(λ_j t)| dt ≥ c Σ_j |a_j|/j for all a ∈ C^N, with the explicit constant c = c(T, ρ, A) > 0 of (2.9), which
> does not depend on N, on the λ_j or on a.
>
> **Corollary 8 (Nazarov's theorem).** If λ_{j+1} - λ_j ≥ 1 and T > 1, then ∫_{|t|≤T/2}|Σ a_je(λ_jt)|dt ≥ c(T) Σ|a_j|/j. The proof below is
> short, and gives c(T) ≥ c_0 (T-1)³ for 1 < T ≤ 2 (Jaming and Saba have the exponent 15/2).
>
> **Corollary 9 (density instead of gaps).** Let Λ_∞ ⊂ R be separated and D⁺(Λ_∞) < T. There is c > 0 such that for every finite
> {λ_1 < … < λ_N} ⊂ Λ_∞ and all a ∈ C^N, ∫_{|t|≤T/2}|Σ a_je(λ_jt)|dt ≥ c Σ|a_j|/j. The constant is uniform: for T, γ, R_0 > 0 and
> 0 < θ < 1 one constant c(T, γ, R_0, θ) > 0 serves all finite sets with gaps ≥ γ and #(Λ∩[x, x+R_0]) ≤ θTR_0 for all x ∈ R.
>
> **Corollary 10 (critical length 1, N138).** For R_0 ≥ 1 and 0 < θ < 1 there is c(R_0, θ) > 0 such that for every finite 1-separated set
> with #(Λ∩[x, x+R_0]) ≤ θR_0 for all x and all a ∈ C^N, ∫_{-1/2}^{1/2}|Σ a_je(λ_jt)|dt ≥ c Σ|a_j|/j. In particular, for M ∈ N and δ > 0
> there is c(M, δ) > 0 for all 1-separated sets with λ_{k+M} - λ_k ≥ M + δ for all k (for instance, one gap ≥ 1+δ among any M
> consecutive gaps). Consequently, if C(1) = 0, then for every M and δ there are 1-separated sets, with arbitrarily small ratio, that
> contain M consecutive gaps all < 1+δ.
>
> **Corollary 11 (gaps tending to infinity; explicit constant).** Let (λ_k)_{k≥0} increase with λ_{k+1} - λ_k → ∞, let T > 0, and let A_2 > 0
> be the constant of Kahane and Haraux on the interval |t| ≤ T/4: ∫_{|t|≤T/4}|Σ c_ke(λ_kt)|²dt ≥ A_2Σ|c_k|² for finite sums. Then
> ∫_{|t|≤T/2}|Σ_{k=0}^N a_ke(λ_kt)|dt ≥ c(T, T/4, A_2) Σ_{k=0}^N |a_k|/(k+1) for all N and a. Jaming, Kellay, Saba and Wang proved the
> existence of a constant by compactness and asked for an estimate of it; here it is an explicit function of T and of the L² constant.
>
> **Corollary 12 (sub-critical part plus boundedly many lattice runs, length 1).** Let Λ be finite and 1-separated, Λ = S ∪ R disjoint, let S
> satisfy the condition of Corollary 10, and let R be the union of K lattice runs of Λ (sets of consecutive elements of Λ in one coset of
> Z). Then ∫_{-1/2}^{1/2}|Σ_{λ_j∈Λ}a_je(λ_jt)|dt ≥ c(R_0, θ, K) Σ|a_j|/j. (More generally R may be any part with
> Σ_{λ_j∈R}|a_j|/j ≤ C_R∫_I|f| for all a; for runs C_R ≤ 260.1K by Corollary E of the paper.)

Together, Corollaries 10 and 12 reduce N138 to sets that are not, for fixed R_0, θ, K, a union of a set as in Corollary 10 and at most K
lattice runs. (By Corollary I of the paper, the slowly drifting runs of that corollary may be used in place of lattice runs, with 272.68K.)

## 2. Proof of Theorem 7

I = [-T/2, T/2], I' = [-T/2+ρ, T/2-ρ]. Functions on I are identified with functions on the circle C = R/TZ; û(n) = T^{-1}∫_I u(t)e(-nt/T)dt,
‖·‖ is the norm of L²(I), so ‖u‖² = TΣ_n|û(n)|². For ψ ∈ L¹(I) let ψ^♯(y) = ∫_Iψ(t)e(yt)dt. Note A ≤ T (one coefficient in (7.1)).

**Step 0: separation.** Coefficients 1 and -1 at two frequencies at distance h give 2A ≤ ∫_{I'}|1-e(ht)|²dt ≤ 4π²h²∫_{I}t²dt = π²h²T³/3. So
the gaps are ≥ γ := (6A)^{1/2}/(πT^{3/2}), and λ_k - λ_j ≥ γ(k-j) for k > j. (If a larger lower bound for the gaps is known, it may be used
as γ.)

**Step 1: biorthogonal functions on I'.** Let V = span{e(λ_k·)} ⊂ L²(I'). For b ∈ C^N the functional Σ_kc_ke(λ_k·) ↦ Σ_kb_kc_k is well defined
on V and has norm ≤ A^{-1/2}‖b‖_2 by (7.1). By the Riesz representation theorem it is v ↦ ∫_{I'}vQ_b with \bar{Q_b} ∈ V and
‖Q_b‖ ≤ A^{-1/2}‖b‖_2; Q_b depends linearly on b. With q_j := Q_{e_j}, extended by 0,
  ∫_{I'}q_j(t)e(λ_kt)dt = δ_jk,   ‖Σ_jb_jq_j‖ ≤ A^{-1/2}‖b‖_2 for all b ∈ C^N.                                                        (2.1)

**Step 2: smoothing that keeps exactness.** Fix once and for all g_0 ∈ C_c^∞((-1,1)), g_0 ≥ 0, ∫g_0 = 1; put b_0 = ‖g_0‖_2 and
B = sup_ξ(1+ξ²)|∫g_0(s)e(ξs)ds| ∈ [1, ∞). Let g(s) = ρ^{-1}g_0(s/ρ), ĝ(x) = ∫g(s)e(xs)ds, so |ĝ(x)| ≤ B/(1+ρ²x²), ĝ(0) = 1, and define
  ψ_j(t) := ∫ q_j(t-s) e(-λ_js) g(s) ds.
Then ψ_j ∈ C^∞(R), supp ψ_j ⊂ I' + [-ρ,ρ] = I, so all derivatives of ψ_j vanish at ±T/2. By Fubini, for all real y,
  ψ_j^♯(y) = q_j^♯(y) ĝ(y-λ_j),   hence   ψ_j^♯(λ_k) = δ_jk exactly,                                                                (2.2)
and, since |q_j^♯| ≤ ‖q_j‖_1 ≤ (T/A)^{1/2},
  |ψ_j^♯(y)| ≤ (T/A)^{1/2} B (1+ρ²(y-λ_j)²)^{-1}.                                                                                    (2.3)
Moreover ‖ψ_j‖_∞ ≤ ‖q_j‖‖g‖_2 ≤ A_0 := b_0(ρA)^{-1/2}, and by Minkowski's inequality and (2.1) with the coefficients b_je(-λ_js),
  ‖Σ_jb_jψ_j‖ ≤ ∫g(s)‖Σ_jb_je(-λ_js)q_j‖ds ≤ A^{-1/2}‖b‖_2.                                                                            (2.4)
For points with mutual distances ≥ h, Σ(1+ρ²(y-x_i)²)^{-1} ≤ 2Σ_{d≥0}(1+ρ²h²d²)^{-1} ≤ 2+π/(ρh). So
W := sup_yΣ_j(1+ρ²(y-λ_j)²)^{-1} ≤ 2+π/(ργ) and W' := sup_yΣ_{n∈Z}(1+ρ²(y+n/T)²)^{-1} ≤ 2+πT/ρ.

**Step 3: the dual function (McGehee–Pigno–Smith, Nazarov).** Let J_m = {j ≤ N : 2^m ≤ j < 2^{m+1}}, u_j = a_j/|a_j| (u_j = 1 if a_j = 0), and
p_m = Σ_{j∈J_m}(ū_j/j)ψ_j. Since Σ_{J_m}1/j ≤ 1 and Σ_{J_m}1/j² ≤ 2^{-m}, we have |p_m| ≤ A_0 and, by (2.4), ‖p_m‖ ≤ A^{-1/2}2^{-m/2}.
Let x_m = |p_m|/A_0 ∈ [0,1]. As p_m ∈ C^∞(C), x_m is Lipschitz on C, so its analytic completion h_m = x̂_m(0) + 2Σ_{n≥1}x̂_m(n)e(nt/T) is
continuous and belongs to the disc algebra; Re h_m = x_m and ‖h_m‖ ≤ √2‖x_m‖ ≤ √2A_0^{-1}A^{-1/2}2^{-m/2}. For 0 < ε ≤ 1 put
G_m = exp(-εΣ_{l>m}h_l). Then Ĝ_m(n) = 0 for n < 0, |G_m| = exp(-εΣ_{l>m}x_l) ≤ 1, and, since |e^{-z}-1| ≤ |z| for Re z ≥ 0,
  ‖G_m - 1‖ ≤ εΣ_{l>m}‖h_l‖ ≤ κεA_0^{-1}A^{-1/2}2^{-m/2}.                                                                             (2.5)
Let F = Σ_mp_mG_m. Since x ≤ ε^{-1}e^ε(1-e^{-εx}) for 0 ≤ x ≤ 1, telescoping gives
  |F| ≤ A_0Σ_mx_me^{-εΣ_{l>m}x_l} ≤ A_0ε^{-1}e^εΣ_m(e^{-εΣ_{l>m}x_l} - e^{-εΣ_{l≥m}x_l}) ≤ eA_0/ε.                                      (2.6)

**Step 4: the coefficients.** Let P_k = ∫_IF(t)e(λ_kt)dt and k ∈ J_m. Expanding each G_l in L²(C),
  P_k = Σ_lΣ_{n≥0}Ĝ_l(n)p_l^♯(λ_k+n/T),   p_l^♯(y) = Σ_{j∈J_l}(ū_j/j)ψ_j^♯(y).                                                        (2.7)
*n = 0.* By (2.2), p_l^♯(λ_k) = ū_k/k for l = m and 0 for l ≠ m. These terms give Ĝ_m(0)ū_k/k, and |Ĝ_m(0)-1| ≤ T^{-1/2}‖G_m-1‖.
*n ≥ 1, l ≥ m-1.* By Cauchy–Schwarz and Parseval the l-th term is at most T^{-1/2}‖G_l-1‖(Σ_{n≥1}|p_l^♯(λ_k+n/T)|²)^{1/2}. By (2.3) and
1/j ≤ 2^{-l} on J_l, Σ_n|p_l^♯(λ_k+n/T)|² ≤ 4^{-l}(T/A)B²W·Σ_{j∈J_l}Σ_n(1+ρ²(λ_k+n/T-λ_j)²)^{-1} ≤ (T/A)B²WW'2^{-l}. With (2.5) the l-th term is
≤ κB(WW')^{1/2}(A_0A)^{-1}ε2^{-l}, and the sum over l ≥ max(0, m-1) is ≤ 8κB(WW')^{1/2}(A_0A)^{-1}ε/k, because 2^{-m} < 2/k.
*n ≥ 1, l ≤ m-2.* Here the one-sided spectrum of G_l is essential. For j ∈ J_l, j < 2^{m-1}, so λ_k + n/T - λ_j ≥ D + n/T with
D := γ2^{m-1} > γk/4. By (2.3) and Σ_{J_l}1/j ≤ 1, |p_l^♯(λ_k+n/T)| ≤ (T/A)^{1/2}Bρ^{-2}(D+n/T)^{-2}, and Σ_{n≥1}(D+n/T)^{-4} ≤ T/(3D³). With
(2.5) the l-th term is ≤ κT^{1/2}Bρ^{-2}(√3A_0A)^{-1}ε2^{-l/2}D^{-3/2}. Summing Σ_l2^{-l/2} ≤ κ and using D^{-3/2} ≤ 8γ^{-3/2}/k, these terms are
≤ (8/√3)κ²T^{1/2}Bρ^{-2}γ^{-3/2}(A_0A)^{-1}ε/k in total. Altogether
  |kP_k - ū_k| ≤ C_1ε,
  C_1 := κ(TA)^{-1/2}A_0^{-1} + 8κB(WW')^{1/2}(A_0A)^{-1} + (8/√3)κ²T^{1/2}Bρ^{-2}γ^{-3/2}(A_0A)^{-1}.                                   (2.8)

**Step 5.** Let ε := min{1, 1/(2C_1)}. Then Re(a_kP_k) ≥ |a_k|(1-C_1ε)/k ≥ |a_k|/(2k). With f = Σa_je(λ_j·),
Σ|a_k|/(2k) ≤ Re∫_IFf dt ≤ (eA_0/ε)∫_I|f|dt, that is
  ∫_I|f|dt ≥ c Σ_k|a_k|/k,   c := ε/(2eA_0),  ε = min{1, 1/(2C_1)}.   ∎                                                             (2.9)

*Monotonicity.* With γ from Step 0, c is non-decreasing in A: 1/(A_0A) = (ρ/A)^{1/2}/b_0 decreases, (TA)^{-1/2}/A_0 = (ρ/T)^{1/2}/b_0 is
constant, W and γ^{-3/2} decrease as γ grows, and 1/A_0 increases. So one lower bound for the constants A of a class of sets gives one
constant c for the whole class; this is used in Corollaries 9, 10 and 12.

*Where the length is used.* Only through (7.1): the window and the diagonal dominance of Nazarov's proof are replaced by the exact
biorthogonal functions (2.2), and the convolution with g localizes their spectrum without disturbing exactness.

## 3. Proofs of the corollaries

*Corollary 8.* Put T' = (1+T)/2 > 1 and ρ = (T-1)/4, so I' has length T'. Ingham's inequality with an explicit constant: let
k(t) = cos(πt/T') on |t| ≤ T'/2, so 0 ≤ k ≤ 1 and k^♯(x) = (2T'/π)cos(πT'x)/(1-4T'²x²). For 1-separated frequencies,
Σ_{i≠j}|k^♯(λ_i-λ_j)| ≤ (2T'/π)·2Σ_{d≥1}(4T'²d²-1)^{-1} = (2T'/π)(1-(π/2T')cot(π/2T')) for each j, so
∫_{I'}|Σc_je(λ_j·)|² ≥ ∫k|Σc_je(λ_j·)|² ≥ cot(π/(T+1))Σ|c_j|². So (7.1) holds with A = cot(π/(T+1)) > 0, and we may take γ = 1. As T ↓ 1,
A ~ π(T-1)/4, ρ = (T-1)/4, A_0 ~ (T-1)^{-1}, W, W' ~ (T-1)^{-1}, A_0A ~ 1, so C_1 ~ (T-1)^{-2} and c ~ (T-1)³ (constants absolute). ∎

*Corollary 9.* Let D⁺(Λ_∞) < T' < T and ρ = (T-T')/2. By Kahane's theorem the exponentials of a separated set with D⁺ < T' form a Riesz
sequence in L²(|t| ≤ T'/2), i.e. (7.1) holds for Λ_∞ with some A > 0; it is inherited by all finite subsets. Theorem 7 applies.
*Uniformity.* Let T' = (1+θ)T/2 and let A(Λ) be the best constant in (7.1) on |t| ≤ T'/2; it is invariant under translations of Λ, which
multiply the sum by a unimodular function. If the infimum of A over the class were 0, take Λ_n in the class with A(Λ_n) → 0 and
translate them so that consecutive ones are at distance ≥ R_0+γ. The union Λ_∞ is separated (gaps ≥ γ), and every interval of length R_0
meets at most one of the translates, so #(Λ_∞∩[x,x+R_0]) ≤ θTR_0 for all x and D⁺(Λ_∞) ≤ θT < T'. By Kahane's theorem A(Λ_∞) > 0, while
A(Λ_n) ≥ A(Λ_∞) for all n, a contradiction. Now apply Theorem 7 with ρ = (T-T')/2 and A = the positive infimum. ∎

*Corollary 10.* This is Corollary 9 with T = 1, γ = 1. For the second statement let R_0 ≥ M/θ. An interval of length R_0 with s ≤ M points
satisfies s ≤ θR_0. If s ≥ M+1, the first and the last of the s points are at distance ≥ ⌊(s-1)/M⌋(M+δ) ≥ (s-1)(1+δ/M) - (M+δ) and
≤ R_0, so s ≤ 1 + (R_0+M+δ)/(1+δ/M). With θ := (1+(1+δ/M)^{-1})/2 < 1 this is ≤ θR_0 for R_0 large. The last statement is the
contrapositive: if λ_{k+M} - λ_k < M+δ, then all M gaps between λ_k and λ_{k+M} are < 1+δ, because they are ≥ 1. ∎

*Corollary 11.* Since the gaps tend to infinity, the sequence is separated and (Kahane 1962; Haraux gave an explicit constant) (7.1)
holds on |t| ≤ T/4 with A_2 for all finite sums. Theorem 7 with ρ = T/4 applies; the rank of λ_k in {λ_0, …, λ_N} is k+1. ∎

*Corollary 12.* Let r(λ) be the rank of λ in Λ. For λ_j < λ_k in S we have λ_k - λ_j ≥ r(λ_k) - r(λ_j), as Λ is 1-separated. Carry out
Section 2 for the set S on the interval of length 1 with the weights 1/r(λ) and the blocks J_m = {λ∈S : 2^m ≤ r(λ) < 2^{m+1}}. The
estimates used only #J_m ≤ 2^m, Σ_{J_m}1/r ≤ 1, Σ_{J_m}1/r² ≤ 2^{-m}, the separation of S, and in the case l ≤ m-2 that
λ_k - λ_j ≥ r(λ_k) - r(λ_j) ≥ 2^{m-1}; so (2.6) and (2.8) hold for all λ_k ∈ S with k replaced by r_k = r(λ_k). For λ_k ∈ R the n ≥ 1 part
is bounded as before, and the n = 0 part is at most Σ_{λ_j∈S}r_j^{-1}|ψ_j^♯(λ_k)| ≤ A^{-1/2}BΣ_{λ_j∈S}r_j^{-1}(1+ρ²(λ_k-λ_j)²)^{-1}. The j with
r_j ≥ r_k/2 give at most 2A^{-1/2}BW/r_k; for r_j < r_k/2 we have λ_k - λ_j ≥ r_k/2, and they give at most
A^{-1/2}B·4ρ^{-2}r_k^{-2}(1+log r_k) ≤ 4A^{-1/2}Bρ^{-2}/r_k. So |P_k| ≤ C_2/r_k for λ_k ∈ R, with C_2 = A^{-1/2}B(2W+4ρ^{-2}) + 1/2. Hence
  ½Σ_{λ_k∈S}|a_k|/r_k ≤ Re∫_IFf dt - ReΣ_{λ_k∈R}a_kP_k ≤ (eA_0/ε)∫_I|f| + C_2C_R∫_I|f|,
and adding Σ_{λ_k∈R}|a_k|/r_k ≤ C_R∫_I|f| gives the claim. For S as in Corollary 10, (7.1) holds with A = A(R_0, θ) by the uniform part of
Corollary 9; for K lattice runs C_R ≤ 260.1K. ∎

## 4. What is left of N138

Near-minimizing sets must contain, for every M and δ, stretches of M consecutive gaps < 1+δ, and must not be covered by a sub-critical
set plus boundedly many (possibly slowly drifting) runs. The simplest open case remains the dyadic chains of Question 9.2 of the paper:
runs of length about 2^i in cosets θ_i + Z.

*Why this method stops at density one (heuristic).* On a run of n consecutive integers, (7.1) fails on every shorter interval as n → ∞. On
I itself, chains with jumps θ_{i+1}-θ_i not close to 1/2 (mod 1) may have bounded biorthogonal functions (smallest eigenvalues of the Gram
matrices on I for alternating shifts 0, 0.3: 0.59, 0.46, 0.38, 0.33 at N = 26, 120, 502, 2036, `code_A/gram_dyadic.py` [numerical]; for
shifts 0, 0.5: 0.48, 0.33, 0.23, 0.17), but these functions need not vanish at the end points ±1/2. Then block l leaks into a later run
in θ_m + Z by about |p_l(1/2)e(θ_m) - p_l(-1/2)||G_l(1/2)|/(2πλ_k); the sum over l can be of order (A_0/ε)/λ_k, not ≤ 1/(2k). Biorthogonal
functions that vanish at ±1/2 to the order needed would exist only for sets with room (missing points) near every junction, and leaving
that room makes them large near the junctions; this is the local Muckenhoupt condition for exponential systems. So the end points are
the obstacle here as well, as in constructor_A2.md, §7.

## 5. Numerics [numerical, evidence only]
`code_A/biorthogonal_dual_check.py` builds F of Section 2 (T = 1) for random, alternating and constant phases and checks (2.2) and the
errors of (2.8). For gaps 1,1,1,3/2 (density 0.889, ρ = 0.03, ε = 0.05): N = 64 and 256, max_k|kP_k - ū_k| ≤ 0.067 and 0.080, sup|F| ≤ 4.9
and 6.1, exactness of (2.2) to 3·10⁻⁶. For seven gaps 1 and one 3/2 (density 0.941, ρ = ε = 0.02): errors ≤ 0.033 and sup|F| ≤ 6.2 at
N = 256. The proof needs errors ≤ 1/2; they do not grow with N.

## 6. Literature
- The construction is that of McGehee–Pigno–Smith in Nazarov's form (On a proof of the Littlewood conjecture by McGehee, Pigno and Smith, St.
  Petersburg Math. J. 7 (1996), 265–275); new here, as far as I can see, is the use of exact biorthogonal functions of a Riesz sequence on
  a shorter interval, smoothed by (2.2), in place of a window with diagonal dominance.
- Kahane: Sur les fonctions moyenne-périodiques bornées, Ann. Inst. Fourier 7 (1957), 293–314: for separated Λ, D⁺(Λ) < |I| implies a Riesz
  sequence in L²(I) (frequencies e(λt)); see also Beurling's interpolation theorem. Kahane (1962) and Haraux (1989) for gaps → ∞, quoted from
  arXiv:2409.07093, Theorem 1.2 and the text after it. Ingham (1936) for Corollary 8.
- Quantitative Nazarov: Jaming–Kellay–Saba, arXiv:2303.10919 (T ≥ 72); Jaming–Saba, survey arXiv:2311.17714, Theorem C and Theorem 4.2:
  exponent 15/2 as T ↓ 1. The survey's Question 3 and Jaming–Kellay–Saba–Wang (arXiv:2409.07093, text after Theorem 1.5) ask for an
  estimate of the constant when the gaps tend to infinity: Corollary 11 expresses it through the L² constant.
- I found no published L¹ inequality of Nazarov's type under a density condition (three web searches on 22 December 2026 and the papers
  above; not a complete search). Theorem 7 may be folklore to specialists in nonharmonic Fourier series; I have not seen it stated.

## 7. Steps an auditor should attack hardest
1. Step 1: (2.1), in particular that Q_b is linear in b and the bound holds for all b at once.
2. Step 2: exactness of (2.2) after smoothing, supports, and that all derivatives vanish at ±T/2 (needed for x_m Lipschitz on the circle).
3. Step 3: h_m is in the disc algebra, so Ĝ_m(n) = 0 for n < 0; without this the terms l ≤ m-2 are not small.
4. Step 4: the constant in the case l ≤ m-2 (D > γk/4), and the factor T^{-1/2} from Parseval.
5. Corollary 9: Kahane's theorem as quoted (separated sets, D⁺ < length of the interval), and the union argument for uniformity.
6. Corollary 12: ranks in Λ for the blocks of S, and the n = 0 terms at frequencies of R.

## Errata after the audit (added by the recorder, 22 December 2026)

The audited text has the md5 7a6858c7cdd3d6b8952fc1c04f35d8bc. After the audit the author corrected the times in the header line; everything else
above this section is identical with the audited text (compared line by line; md5 of the text above this section: eab66525940b629fcbcc815cb919d248).
No correction below changes an argument.

- **F1** (Step 2 of Section 2). Read W := 2+π/(ργ) and W' := 2+πT/ρ, the upper bounds of the two suprema. With the suprema themselves C_1 and c
  in (2.8), (2.9) would depend on the λ_j.
- **F2** (Corollary 12 and the end of its proof; last paragraph of Section 1). The bound 260.1 for one lattice run in an arbitrary 1-separated set
  is Theorem D of the paper, summed over the K runs; Corollary E assumes that Λ itself is a union of runs. For slowly drifting pieces cite
  Theorem H (κ ≤ 10⁻³, constant 272.68 for each piece) instead of Corollary I.
- **F3** (Corollary 8, Section 6). Jaming and Saba have the exponent 15/2, and 7+η for every η > 0 by the remark at the end of their Section 4.
- **F4** (Corollary 11). The constant is expressed through T and the L² constant of the sequence on |t| ≤ T/4; the latter depends on the
  sequence. It is not an estimate in terms of the gaps alone.
- **Simplification** (from the blind reconstruction). For l ≥ m-1 the Cauchy–Schwarz inequality in L²(I) gives
  |∫p_l(G_l-1)e(λ_k·)| ≤ ‖p_l‖‖G_l-1‖ ≤ κε2^{-l}/(A_0A) directly; B, W, W' are not needed for these terms.
