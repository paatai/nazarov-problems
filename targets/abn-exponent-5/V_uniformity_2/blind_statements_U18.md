Curated by Paata Ivanisvili

# N131, uniformity (Constructor B): setting and claims only

f^(ξ) = ∫f(x)e(−xξ)dx, e(t) = e^{2πit}, PW_Σ = {F ∈ L²(ℝ) : F^ = 0 off Σ}, δ(S,Σ) = min{∫_{ℝ∖S}|F|² : F ∈ PW_Σ, ‖F‖ = 1} for measurable S, Σ of finite positive measure, T = |S||Σ|. For the constant C(S,Σ) of the sheet 1/C ≤ δ ≤ 2/C. δ(S,Σ) = δ(Σ,−S), δ(tS,Σ/t) = δ(S,Σ). 𝕋 = ℝ/ℤ.
You may use: (N) δ ≥ c_0e^{−C_0T} (Nazarov). (TN) sup_I|p| ≤ (C_1|I|/|E|)^{n−1}sup_E|p| for p = Σp_j(x)e(μ_jx), μ_j real, n = number of all coefficients, E ⊂ I measurable (Nazarov). (NT) ∫_{𝕋∖E}|p|² ≥ e^{−C_N|E|n}∫_𝕋|p|² for trigonometric polynomials with n terms, |E| ≤ 2/3.
(Z) a function ΣP_j(z)e^{ω_jz} ≢ 0 with N′ = Σ(deg P_j+1), |ω_j| ≤ Ω has at most 3(N′−1)+4rΩ zeros in a disc of radius r. Nazarov's random periodization (proof of the theorem for two general sets, paper abn-constant, Section 6).

(FC): for all M, N, ε there is c(M,N,ε) > 0 with δ(S,Σ) ≥ c(M,N,ε)e^{−(π+ε)|S||Σ|} for all unions S, Σ of at most M, resp. N intervals. Claims U1, U2, U4, U15 of the published text (repository, targets/abn-exponent-2/B/blind_statements_U.md, statements only) may be used.

## Added at 5:45 PM PT (uniformity.md, Section 12)
**Claim U17.** Intervals I_0 (length b_0) and I_1..I_m (lengths ≤ b ≤ b_0) with mutual distances ≥ h, G a measurable subset of the union, Σ a union of N intervals, f ∈ L²(G), k ≥ 1: ∫_{I_k}|f|² ≤ e^D∫_{ℝ∖Σ}|f^|², D = C|G∩I_k|(1+b/h){|Σ_a|+(1+b_0/h)^{1/2}|Σ|}+C log t, a = C log t/h, Σ_a = Σ+[−a,a], t ≥ 2+m+N+(b_0+h)|Σ_a|+b_0/h+N/(h|Σ|).
**Claim U18 (closing argument, conditional).** Let (MS) be the statement: for every dyadic h all h-clusters K of S (parts of S in the components of S+[−h/2,h/2]) except at most (ε/R)A(h)/h of them have log(∫_K|f|²/δ) ≤ p|S∩K|Σ_σ(σ/h)^{1/2}|Σ+[0,p/σ]|+D_0/2 (dyadic σ ∈ [h,A(h)], A(h) = |S+[0,h]|, p = (R/(εw))^C, D_0 = εw|S||Σ|/(CR⁴), f extremal, R = log of the range of scales), and the same with S, Σ exchanged. Then (MS) and the finite case (FC) imply C(S,Σ) ≤ C(ε)e^{(π+ε)|S||Σ|} for all pairs with R ≤ |Σ|^c (|S| = 1).
