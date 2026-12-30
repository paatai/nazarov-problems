Curated by Paata Ivanisvili

# N233, route B: hostile audit of `targets/random-spectra-compactness/constructor_B.md`

Text audited: constructor_B.md, md5 19ccf68e5eef034b6e4e0ae1ddd6804d (statements: blind_statements_B.md, md5 a313a055ebb2f73afcafa17c503f2159).
Started Tuesday 29 December 2026, 5:14 PM PT. constructor_A.md and all other audits / blind files on this target: NOT read.

Status: FINAL (5:42 PM PT). Two complete line-by-line readings of Sections A–H, own derivations of the decisive points (Section 3), an independent finite proof of the passage B3 ⇒ B1 (3.4), attempts to refute each lemma (3.2, 3.7), small numerical tests, literature search.

## 0. Verdicts

| claim | verdict |
|---|---|
| B1 = Theorem 1 (all p < 1, all E, all P, probability → 1) | **VALID** |
| B2 = Corollary (probability ≥ 0.99 for every n) | **VALID** |
| B3 = Theorem 2 (dimension bound) | **VALID** |
| B4 = Theorem 3 (families of n^s functions) | **VALID** |
| B5 = Theorem 4 (Λ(q) for one q > 2) | **VALID** |
| Lemmas 1–4, Proposition 5 (main union bound), Proposition 6, Corollary 7, Lemmas 8, 9, 11, Proposition 10 | **VALID** |

No fatal issue, no gap that needs a fix. All remarks in Section 2 are cosmetic or additions. In particular the passage B3 ⇒ B1 was proved a second time by a finite argument (Section 3.4), which also shows that F can be computed.

## 1. Table: step – what was checked – result (first reading)

| step | what I checked | result |
|---|---|---|
| (A.1)–(A.3) | product formula for uniform sets; exponential moment under (A.1) only (expansion over S, no independence); optimal λ; number of k-subsets | correct |
| Lemma 1 | v = v_0+1 gives βv > 1; packing bound #Δ ≤ kv²N; union bound (n+1)^N·(n(vN)^v)^{k_0}·n^{−βvk_0} ≤ const·n^{−2}; holds for all symmetric Q at once | correct |
| Lemma 2 | growth argument for H_L, K̂(r) = #(H∩(H+r))/#H ≥ 1−κ on Q | correct |
| Lemma 3 | only the qualitative form is used; with best constants t_v is nondecreasing in μ(E), nonincreasing in v; L² form follows from the sup form on {x ∈ E : \|P\|² ≤ 2μ(E)^{−1}∫_E\|P\|²} | correct |
| Lemma 4 | case (i): exponent (Kρ/2)/ω = 4K/β; case (ii): Chebyshev 4ε_0²/(θω) = 1/8, Markov (¼+½ < 1), #B_0 ≤ 8K/ω, #I ≥ Kρ/4, #R(T′) ≤ 64K/(ωρ); three nested codes (S_0, T′, J) are all deterministic subsets of ℤ, only J ⊂ A is used for the probability; exponent βρ/16−βρ/4+o(1) < −βρ/8 | correct |
| (D.2) | net of size ≤ n (c_1 ≤ 1/(4M)); code (S,c′), n^{2σ} codes; #B′ ≤ 16σ′/κ²; k ≥ κ²σ′/4; exponent −12(σ+s)+2σ | correct |
| (D.3) | variance uses b ∉ X only; code (S_0,c′\|S_0) with ≤ 4θσ elements, n^{9θσ} codes for n ≥ n_0(M); B_0 depends on the code, σ, σ′, Ψ only; exponent −βδ_1²σ′/16+βδ_1²σ′/32 ≤ −10s | correct |
| (D.4) | Lemma 4 with K = ⌈C_4s⌉ for p_r and p_{−r} | correct |
| Step 2 of Prop. 5 | summation over levels; numerical constants 11.66 ≤ 12, 13.66 ≤ 14, 3.42 ≤ 4, 19.52 ≤ 20 recomputed; total error ≤ 5δ/8+o(1) | correct |
| Prop. 6, Cor. 7, Thm 3 | kernel decomposition, ‖Ψ̂_2‖ ≤ ε; block structure (E.1); (E.2), (E.4); Gaussian reduction to M = 1 is on the same event; family sizes n^{3s}, n^{4s} against n^{−6s} | correct |
| F.2 | order of constants (p,m,q,B) → c_**,C_**,c′,L,η → η_A,ε_2 → T,δ → H,H_1,H_2 → θ,𝒯 → τ → M,ϵ → n_0; no circle, since ε, C of Prop. 5 do not depend on M | correct |
| Lemma 8, Lemma 9 | all numbers recomputed | correct |
| Case I, Case II | windows, chain sets Y_l, flatness of f^{W_l} at the level s̄_l also for s_l < 1; (F.9), (F.10); final contradiction 4η ≤ 3η | correct |
| Section G | ultrafilter limits, largest zero sets, small shifts, choice of F | correct |
| Section H | constants of Lemma 11, codes n^{5Kθσ} against n^{−βc_9σ/2}; (H.5): n^{6b} against n^{−12b}; bootstrap for K_* | correct |

**Numerical tests (small, only where they can decide a doubt; 5:30 PM PT).** (a) all numerical constants of Sections D, F, H recomputed with 30 digits for several (δ,p), (β,ι): every requirement used in the text holds. (b) (A.2) against Monte Carlo (200 random weight systems): empirical probability ≤ 0.05·bound. (c) packing claim in Lemma 1 on 300 random bounded-degree graphs: number of disjoint connected v-sets ≥ 3.4·#Δ/(v²N). (d) Lemma 2 for four sets Q: K̂ ≥ 1−κ on Q. (e) Lemma 9 for 20 systems F (M from 1 to 64, equal rows, very unequal rows, single characters): left side ≤ 0.03·21/(θM). (f) sums over levels in Step 2, 200,000 random level profiles with (D.6): ≤ 0.21 (first terms), ≤ 0.10 (second terms) of the claimed bounds. (g) inequalities (1), (2) of Lemma 11 for Dirichlet kernels, noisy kernels and mixtures, σ up to 250,000: 𝔼X ≥ 4·(ι/4), 𝔼‖ψ‖² ≤ 1. (h) adaptive minimisation of ∫_E|P|²/∫|P|² (E = sublevel set of |P|², P = lowest eigenvector, 400 starts; p = 0.6 and 0.75, μ(E) = 0.4, n from 64 to 2048): the minimisers found have about 3–5 terms (progressions), and the minimum shows no decay with n (p = 0.6: between 2.6·10⁻⁴ and 1.3·10⁻² without trend). (i) dimension bound, alternating minimisation of M^{−1}Σ_j∫_Z|f_j|² over (Z,U), μ(Z) = 0.4: for M = 16 the values stay at 0.17–0.19 (p = 0.6, n = 512–2048) and 0.025–0.05 (p = 0.75, n = 256–1024), while for M = 1 they are 10⁻³–10⁻⁵; the limit predicted by the proof (clusters of ≤ v_0 terms: 0.097 for v_0 = 2, 0.0022 for v_0 = 4) is respected. (j) B4 with s = 1, φ = 1_{‖Dx‖ ≤ 0.2}, D ≤ n: with the constraint |f̂(a)|² ≤ ‖f‖²/Lev the minimum rises from ~10⁻³ (Lev = 1) to 0.12–0.17 (Lev = 32), n = 2048, 8192, p = 0.6, and from ~10⁻⁶ to 0.04–0.05 (Lev = 64), p = 0.75. Nothing contradicts a lemma or the theorem. Programs and outputs: folder `n233_audit_hostile_B_code/`.

The second reading (own derivations, attempts to refute each step) is Section 3.

## 2. Issues (fatal / to be fixed / cosmetic)

**Fatal: none. To be fixed: none.** Cosmetic points and additions (no influence on the validity):

1. *F is effective (addition).* The text says "F is not explicit (the last step is a compactness argument)". This is a true description of the text, but Lemma F (Section 3.4 below) replaces Proposition 10 by a finite argument; then all constants can be computed, and a rough count gives F(x) = exp(−exp exp(C_px^{−C_p})). Recommended for the paper, at least as a remark.
2. *Self-contained proof.* The only external result used is Turán's lemma for at most v terms (qualitative). Section 3.5 gives a ten-line proof.
3. *Range of F.* In Proposition 10 take c(m) ≤ 1 (the infimum over an empty class is +∞; for a nonempty class c(m) ≤ 1 is automatic), so that F maps to (0,1] as stated.
4. *Rounding of n^p.* The source says "with n^p elements"; the text takes ⌊n^p⌋. For ⌈n^p⌉ (or any N with N ≤ 2n^p): P(S ⊂ A) ≤ (N/n)^{#S} ≤ n^{−(1−p′)#S} for every p′ ∈ (p,1) and n ≥ n_0(p,p′), so Theorem 1 with p′ applies.
5. *Rate (addition).* The proof gives more than "→ 1": for every K there is F = F_{p,K} such that the inequality for all E and all P holds with probability ≥ 1−n^{−K} for n ≥ n_0(p,K). Changes: k_0 = ⌈(N+K+2)/(βv−1)⌉ in Lemma 1; larger C_1, C_2, C_4 (then C) in Proposition 5, so that the exceptional probability is n^{−(K+6)s}; larger C_8 in Lemma 11; 100 replaced by a larger constant in (H.5). Then P(A_n ∉ 𝒢_n(2^{−j})) ≤ n^{−K−1} for n ≥ N_j, and with N_j ≥ j the union over j ≤ k(n) ≤ n costs only a factor n; for μ(E) < 2^{−k(n)} Turán's lemma is used as in the text. As written, the text gives O(k(n)/n), so also a rate. (F must depend on K, because A_n ⊃ {1,…,r} has probability about n^{−(1−p)r}.)
6. *Averaged form of Theorem 2.* The proof uses only M^{−1}Σ_j∫_Z|f_j|² ≤ ϵ for one orthonormal basis; one may state this stronger form.
7. *Uniformity in Proposition 5.* It should be said explicitly that n_0(δ,p,M) depends neither on Ψ nor on s (this is what the proof gives and what Corollary 7 needs).
8. *Sheet text, Section L.* In (2), "By (1) the parts of U with low and high frequency weights vanish on Z separately" uses the vector-valued form of (1) (Proposition 6(a)), not the scalar statement printed in (1); add "(applied to vector-valued polynomials)". The sentence "The function F is not explicit" can be changed according to point 1. In Section I, item (x)(a) of the sheet (a statement on tori) is contained only through item (ix), not directly; (x)(b) is contained directly.
9. *Credit:* see Section 5 (Mikheev, Hare, Fournier for single sets E; Iosevich–Jaming–Mayeli for random spectra and sets E of measure close to 1).

## 3. The points that decide the validity, own derivations

### 3.1 Union bounds: what is the code, what is predicted (β = 1−p)

In every row the predicted set J satisfies J ⊂ A, J ⊂ B(code), and B(code) is a deterministic function of the code (and of the fixed function Ψ and the sizes). Only P(J ⊂ A) ≤ n^{−β#J} is used; J may meet the code set, this does no harm because nothing is conditioned on the code set being in A.

| place | code | number of codes | predicted elements / container | total exponent of n |
|---|---|---|---|---|
| Lemma 1 | Q∩[−n,n]; k_0 connected v-sets | n^{N+k_0}·O(1) | k_0v elements, exact sets | N+k_0(1−βv) ≤ −2 |
| Lemma 4 (i) | {a_1,…,a_K} | n^K | Σ_{b∈A}W_b ≥ Kρ/2, weights ≤ ω (by (A.2)) | K−2K |
| Lemma 4 (ii) | S_0 (≤ 4θK el.), T′ ⊂ B_0(S_0) | n^{8θK}2^{O(K)} | ≥ Kρ/4 of the a_i in R(T′), #R = O(K) | βρK(1/16−1/4)+o(K) |
| (D.2) | S, c′ on S (net) | n^{2σ} | ≥ κ²σ′/4 of S′ in B′, #B′ ≤ 16σ′/κ² | 2σ−12(σ+s) |
| (D.3) | S_0 (≤ 4θσ el.), c′ on S_0 (net) | n^{9θσ}, 9θ = βδ_1²/32 | ≥ δ_1²σ′/8 of S′ in B_0, #B_0 ≤ 256σ′/(θδ_1²) | −βδ_1²σ′/32 ≤ −10s |
| Cor. 7 | S_l, chain, net values, thresholds | n^{3s}+n^{4s} | failure of (E.2)/(E.3) for a fixed function | 4s−6s |
| Lemma 11 | S_0 (≤ Kθσ el.), rounded c on S_0 | n^{5Kθσ} = n^{βc_9σ/4} | ≥ c_9σ of S in B*, #B* ≤ σ/c_9 | −βc_9σ/4 ≤ −4 |
| (H.5) | f̂ on the b_j elements of levels ≤ j | n^{6b} | ≥ κ²σ_k/4 of S_k in a set of ≤ 4σ_k/κ² el. | 6b−12b |

I recomputed every entry; all are as in the text. The decisive row is (D.3): the naive code S costs n^{σ} and fails for p > ½; the code S_0 costs n^{9θσ} with θ ≪ βδ_1².

### 3.2 Main lemma (D.3), rederived

Let Ψ be fixed, ‖Ψ(x)‖_HS ≤ 1, ‖Ψ̂(r)‖_HS ≤ ε. Let S, S′ ⊂ A, σ = #S ≤ σ′ = #S′ ≤ C_3σ, |c_a|, |d_b| ≤ 1 and |∫⟨Ψu,v⟩| > δ_1(σσ′)^{1/2}, u = Σ_Sc_ae_a, v = Σ_{S′}d_be_b. With h = (Ψu)^ we have Σ_b|h(b)|² ≤ σ (Plancherel, ‖Ψ‖_op ≤ 1) and Σ_{b∈S′}|h(b)| > δ_1(σσ′)^{1/2}; hence at least δ_1²σ′/4 elements b ∈ S′ have |h(b)| ≥ (δ_1/2)C_3^{−1/2} =: 2λ. Keep every a ∈ S with probability θ, independently, and divide by θ: 𝔼h_0(b) = h(b), 𝔼|h_0(b)−h(b)|² ≤ θ^{−1}Σ_{a∈A}‖Ψ̂(b−a)‖² < ρ/θ if b is not a heavy row. If ρ/θ ≤ λ²/8, then each such b fails |h_0(b)−h(b)| ≤ λ with probability ≤ 1/8, so by Markov's inequality for some choice at least half of these b satisfy |h_0(b)| ≥ λ, while #S_0 ≤ 4θσ. The set {b ∈ ℤ : |h_0(b)| ≥ λ} has at most λ^{−2}θ^{−2}·4θσ = O_{δ,p}(σ) elements and is known as soon as S_0 and c|S_0 are known (c rounded to a net first). A contains ≥ δ_1²σ′/8 elements of it; probability for one code n^{−(β−o(1))δ_1²σ′/8}, number of codes n^{(8+o(1))θσ}. So θ < βδ_1²/100 suffices, and then ρ, and then ε = ε(ρ) are chosen. The order δ → δ_1 → C_3 → θ → ρ → ε has no circle; the dimension M enters only through the size of the net (a power of a constant, absorbed by n ≥ n_0(M)). Heavy rows: the same trick once more (Lemma 4). There the first sampling predicts the common neighbours T′ (not a cost n^{#T′}, because T′ lies in a container of O(K) elements), and T′ predicts ≥ Kρ/4 of the a_i. I checked that T′ ⊂ A is not used for the probability, so nothing is counted twice.

*Attempts to refute (D.3).* (1) φ = e_λ (one large coefficient): (D.3) is false for p > ½, because A contains ~n^{2p−1} pairs (a,a+λ); in the proof all these b are heavy rows and Lemma 4 is not applicable (p_λ = 1). Consistent. (2) φ with N = ε^{−2} coefficients of size ε on an interval: a bad pair needs clusters with ≥ δN^{1/2} elements of A in an interval of length N; probability n^{1−βδN^{1/2}} per cluster, so n^{−(β−o(1))σ} for σ elements. Consistent with n^{−10s}, s = σ/C. (3) quadratic phase (all |φ̂(r)| ~ n^{−1/2}): bad pairs are progressions S, S′ with #S·#S′ ~ n in which A must have density ≥ cδ²; probability n^{−cσ}. Consistent. (4) φ chosen after A (φ = the phase of ūv): (D.3) false; such φ are not in a family of n^{cσ} fixed functions with c small. This shows that the condition "level ≥ Cs" in B4 is necessary up to the value of C.

### 3.3 Dimension bound (B3), rederived

Let f = (f_1,…,f_M) be an orthonormal basis of U, F(a) ∈ ℂ^M its coefficients, ΣF(a)⊗F(a)* = I, w_a = |F(a)|² ≤ 1, Σw_a = M, level ℓ(a) = M/w_a. Only the averaged hypothesis M^{−1}Σ_j∫_Z|f_j|² ≤ ϵ is used, so the text proves slightly more than it states.

*Low and high levels separate (Lemma 8).* Let g = part of f with levels > Hs, u = (rounded) part with levels ≤ s; u has at most s elements, so u is one of n^{3s} fixed functions. On Z we have u+g = R with ∫_Z|R|² ≤ 3(ϵ+ε_2+2τ²)M, hence |u|² ≤ |R|²+2|⟨g,u⟩| there. For the fixed function ũ = u1[|u|² ≤ TM]/(TM)^{1/2}, |ũ| ≤ 1, the quadratic form g ↦ ∫|⟨g,ũ⟩|² splits: part with small coefficients ≤ δM/2 by Prop. 5 (rank-one symbol, HS norm |ũ|² ≤ 1, coefficients c_a = M^{−1/2}F(a), Σ|c_a|² ≤ 1); structured part ≤ v_0Σ_a|⟨F(a),ũ⟩|² ≤ v_0|ũ|² pointwise, i.e. a rank effect of relative size v_0/M. So ∫_{|u|²≤TM}|⟨g,u⟩|² ≤ 2δTM² once M ≥ 2v_0/(δT), and u is small on Z. Here "M large" and "δ independent of M" are both needed, and both hold.

*Many scales (Case I).* Every window W_l carries energy ≥ M/(2L). On Y_l (a set coded by the ≤ s_l elements of level ≤ s_l) the window has energy ≥ c_**e_lM by (E.3); on Y_{l+1} it has at most half of this; uniform integrability gives μ(Y_l∖Y_{l+1}) ≥ c′ for L > 1/c′ disjoint sets: impossible. μ(Y_l) ≥ m/2 holds for all l at once because Lemma 8 is applied to each s_l separately with the same Z (no accumulation of errors): checked.

*One scale (Case II).* g_0 = Σζ_aF(a)e_a. For fixed x, 𝔼|g_0|² = θ²|f°|²+θ(1−θ)Σ_{A°}w_a: the diagonal term does not depend on x. The fluctuation of |g_0|²/(θM) is O((θM)^{−1/2}) in L², because Σ_b|⟨F(a),F(b)⟩|² ≤ w_a and w_a ≤ 1. So for M ≫ θ^{−3}(ηm)^{−2} the set Z* = {|g_0|² ≤ θt_0M} contains Z up to measure m/2 and f° is small on Z* (≤ 3η); Z* is coded by at most s̄ ≤ 5θs_2 elements, while |F(a)|² ≤ H_2M/s_2 ≤ 4LH_2W/s_2 = W/(C_**·5θs_2) on the window, W = e°M ≥ M/(4L) (this is exactly the choice 20LH_2C_**θ = 1); so (E.3) applies to f° and Z* and gives ∫_{Z*}Φ° ≥ c_**e° ≥ 4η. Contradiction. I checked the degenerate cases s_l < 1, 5θs_2 < 1 (then s̄ = 1 and one uses M ≥ 4LC_**) and s > n.

*Dependence of Z on A_n:* Z is arbitrary. The only sets to which a probabilistic statement is applied are Y_l and Z*, and these belong to fixed families of at most n^{4s̄} sets. This is the point where the adaptivity of E is removed, and it is correct.

### 3.4 Passage B3 ⇒ B1: independent finite proof (no ultrafilter, explicit constants)

Section G of the text is correct (step by step check in the table). As an independent test I proved the same statement without limits; this also makes F effective.

**Lemma F.** *Let A ⊂ ℤ be finite, m ∈ (0,1], M ≥ 2, ϵ ∈ (0,½], B ≥ 1, q > 2 with (U) ‖f‖_q ≤ B‖f‖_2 for f ∈ L²_A; (D) there are no Z, μ(Z) ≥ m/2, and U ⊂ L²_A, dim U = M, with ∫_Z|f|² ≤ ϵ‖f‖_2² on U. Put γ_0 = (2B²)^{−q/(q−2)}, κ = min{m/(4M), mγ_0/2}, R = ⌈4/κ⌉, ε_M = ϵ and, for k = M−1,…,1, a_k = 9κ²ε_{k+1}/(1280M²), ε_k = (κ/2)a_k^{2^R−1}. Then ∫_E|f|² ≥ ε_1‖f‖_2² for all f ∈ L²_A and all measurable E with μ(E) ≥ m.*

Proof. For V ⊂ L²_A, dim V = k, let N_V = Σ_j|g_j|² (g_j an orthonormal basis of V; N_V does not depend on it). Then |g|² ≤ ‖g‖²N_V for g ∈ V, ∫N_V = k. Suppose ‖f‖ = 1, ∫_E|f|² < ε_1. We construct V_k ⊂ L²_A, Z_k (1 ≤ k ≤ M) with dim V_k = k, μ(Z_k) ≥ m−(3/2)(k−1)κ, ∫_{Z_k}N_{V_k} ≤ ε_k, starting with V_1 = span f, Z_1 = E. For k = M this contradicts (D), since μ(Z_M) ≥ m−3m/8.
*Step k → k+1.* V = V_k, N = N_V, τ_i = a_k^{2^i−1} (0 ≤ i ≤ R), so τ_0 = 1, τ_{i+1} = a_kτ_i² ≤ τ_i/2. The R sets {τ_{i+1} < N ≤ τ_i} are disjoint; fix i < R for which the measure is ≤ 1/R ≤ κ/4. Let Y = {N ≤ τ_{i+1}}. Then μ(Z_k∖Y) ≤ ε_k/τ_R = κ/2, so μ(Y) ≥ m/2. As ∫_YN ≤ ½, ∫_{𝕋∖Y}N ≥ k/2, and (U) with Hölder's inequality gives μ(𝕋∖Y) ≥ γ_0. Hence μ(Y)(1−μ(Y)) ≥ κ. The function b(t) = μ(Y∖(Y−t)) is continuous, b(0) = 0, and its mean is μ(Y)(1−μ(Y)); so b(t) = κ for some t. On Y∖(Y−t) we have N(x) ≤ τ_{i+1} < N(x+t), and outside a set of measure ≤ κ/4 even N(x+t) > τ_i ≥ 2τ_{i+1}. So ∫|N(x+t)−N(x)|dx ≥ (3κ/4)(τ_i/2).
Let V′ = {g(·+t) : g ∈ V} ⊂ L²_A, P, P′ the orthogonal projections onto V, V′. N(·+t)−N = N_{V′}−N_V is the diagonal of the kernel of P′−P, so its L¹ norm is at most the trace norm ‖P′−P‖_1 ≤ 2k‖P′−P‖_op, and ‖P′−P‖_op = max{dist(g′,V) : g′ ∈ V′, ‖g′‖ = 1} because dim V = dim V′. So there is such a g′ with r := dist(g′,V) ≥ 3κτ_i/(16M). Put g = (g′−Pg′)/r, V_{k+1} = V⊕span g, Z_{k+1} = Y∩(Y−t). Then μ(Z_{k+1}) = μ(Y)−κ ≥ μ(Z_k)−(3/2)κ; on Z_{k+1}, ∫|g′|² ≤ ∫_{Y−t}N(x+t)dx = ∫_YN ≤ τ_{i+1} and ∫|Pg′|² ≤ ∫_YN ≤ τ_{i+1}; hence ∫_{Z_{k+1}}N_{V_{k+1}} ≤ τ_{i+1}+4τ_{i+1}/r² ≤ 5τ_{i+1}/r² ≤ (1280M²/(9κ²))·τ_{i+1}/τ_i² = ε_{k+1}. ∎

(The inequality "L¹ norm of N_{V′}−N_V ≤ 2k·max dist" was also tested on 300 random spaces: ratio ≤ 0.64.)

So Theorem 1 holds with c(m) = ε_1 ≥ exp(−2^{RM}·C·log(M/(κϵ))), explicit in terms of the constants M(m/2), ϵ(m/2) of Theorem 2 and q, B of Theorem 4, all of which are explicit in principle. The remark "F is not explicit" of the text can be replaced by "F can be computed, but it is extremely small".

*Size of the constants (count for fixed p; "poly" = at most C_pm^{−C_p}).* Turán: t_{v_0}(m) ≥ (m/C)^{2v_0−1}, so c_2, c_*, c_**, c′, η, η_A, ε_2, δ and 1/L, 1/T are ≥ 1/poly. Proposition 5: δ_1 ~ δ/log(1/δ), θ ~ δ_1², ρ ~ δ_1⁶, ε ~ ρ, C(δ,p) = poly(1/δ). Lemma 2: L_1 ~ (#Q/κ)log(#Q/κ), N_1 ≤ (L_1+1)^{2#Q}, so N(ε) ≤ exp(poly); D(N,p) ~ N², so C_δ, C_*, H, H_1 = H^{⌈1/ε_2⌉+1}, H_2, 1/θ, 1/τ and M ~ θ^{−3}(ηm)^{−2} are ≤ exp(poly). Lemma F: κ ~ m/M, R ~ M/m, log(1/c(m)) ≤ 2^{RM}·poly ≤ exp exp(poly). Thresholds: log n_0 ≤ N(ε)·poly + M·poly ≤ exp(poly), so N_k ≤ exp exp(poly(2^k)) and t_{N_k}(2^{−k}) ≥ exp(−exp exp(poly(2^k))). Hence Theorem 1 holds with F(x) = exp(−exp exp(C_px^{−C_p})). (A rough but complete count; only the number of exponentials is claimed.)

### 3.5 Turán's lemma in the qualitative form (Lemma 3): short complete proof

This removes the only external citation of the proof of Theorem 1. *Claim:* t_1(m) = m, t_v(m) = (1/8)·c(m)·t_{v−1}(m²/2), c(m) = ∫_{|t|≤m²/4}4sin²(πt)dt, satisfy ∫_E|P|² ≥ t_v(m)‖P‖_2² for all t.p. P with at most v terms and all E with μ(E) ≥ m.
Proof. v = 1 is clear. Let v ≥ 2, P = Σ_{j≤v}c_je_{λ_j}. For t ∈ 𝕋 let Q_t(x) = e_{−λ_1}(t)P(x+t)−P(x) = Σ_{j≥2}c_j(e_{λ_j−λ_1}(t)−1)e_{λ_j}(x), a polynomial with at most v−1 terms. ∫μ(E∩(E−t))dt = μ(E)² ≥ m², so 𝒯_0 = {t : μ(E∩(E−t)) ≥ m²/2} has measure ≥ m²/2. For t ∈ 𝒯_0, by induction, 4∫_E|P|² ≥ ∫_{E∩(E−t)}|Q_t|² ≥ t_{v−1}(m²/2)Σ_{j≥2}|c_j|²|e_{λ_j−λ_1}(t)−1|². Integrate over 𝒯_0: for an integer λ ≠ 0 the function |e_λ(t)−1|² has the distribution of 4sin²(πt), so its integral over 𝒯_0 is ≥ c(m). Hence 4∫_E|P|² ≥ c(m)t_{v−1}(m²/2)Σ_{j≥2}|c_j|². The same holds with λ_2 in the role of λ_1; add the two inequalities. ∎

### 3.6 Λ(q) statement (B5), rederived in outline

Flat P = Σ_Sc_ae_a, |c_a| ≤ 1, #S = σ, with ι = σ^{−1}∫_{|P|²≥Tσ}|P|². A θ-sample P_0 of P satisfies |P−P_0|² ≲ σ/θ ≪ Tσ outside a small error in the fourth moment, if T ≥ 1024/(θ²ι). So ψ = σ^{−1/2}P_01[|P_0|² ≥ Tσ/4], a function known from S_0 and c|S_0, has norm O(1/ι) and correlation ≥ ι/8 with σ^{−1/2}P; so ≥ cι⁴σ elements of S lie among the ≤ σ/(cι⁴) large coefficients of ψ. Cost n^{5Kθσ}, K ~ ι^{−2}; gain n^{−βcι⁴σ/2}; so θ ~ βι⁶ is allowed, T ~ ι^{−13}. This gives I_P(T) ≲ T^{−1/13} up to T = n^{β/3} (the limit comes from the factor (e/c_9²)^k), hence ‖P‖_{2+β/39} ≲ σ^{1/2}. The passage to general f is a summation over levels with D_j = G(h_j)−G(h_{j−1}), and (H.5) needs the full code f̂|{levels ≤ j} with b_j elements against ≥ 25b_j/β predicted elements. I checked: the 2nd and 4th moments of N (4σ²θ^{−2} uses σ ≥ θ^{−1}, true because σ ≥ T), θT ≥ 16, 𝔼X ≥ (3/8)ι−ι/8, P(𝔅) ≤ 5/K, 2(5/K)^{1/2} = ι/8, c_9 = ι²/(256K), 5Kθ = βc_9/4, 8/39 < ½, r ≤ q_1, 2(q−1) ≤ q_1, ΣΓ_j² ≤ 4, and the bootstrap K_*^q ≤ CK_*^{q−2}. All correct. The result is known for uniform sets in the stronger form of Bourgain; so B5 is in no danger.

### 3.7 Does the proof prove too much? (situations where the conclusion is false)

1. *p = 1* (Fejér kernels; B1 and B3 false): all exponents contain β = 0, every union bound fails. 2. *Walsh system* on 𝔽_2^N instead of 𝕋: for two elements a ≠ b of A the function w_a−w_b vanishes on half of the group, so B1 is false for every A with two elements, also for random A. For p < ½ (v_0 = 1, only one-term clusters) the proof of B3 works there without change, and B3 is true; the passage B3 ⇒ B1 breaks exactly at the step "b(t) takes the value κ" (connectedness of 𝕋). For p > ½ also B3 is false (U = span{w_{x_i}(1−w_y)} for the ~n^{2p−1} pairs with a fixed difference y), and the proof breaks at Lemma 3, which is false for two Walsh functions. 3. *A chosen with structure* (e.g. a random translate of a fixed set): (R) fails for #S = 2 already. 4. *Families of n^{Cs} functions with large C* in B4: false (take φ = indicator of the sublevel set of a polynomial of level s with rounded coefficients); in the proof the exponent −6s no longer pays for the family. 5. *M = 1 in B3 by the same argument:* Lemma 9 gives nothing, because the noise of the sampling is of order 1. So each hypothesis is used where it must be used.

6. *Small σ.* For σ < 1/(4θ) the code S_0 is empty and the proof says that (D.3) cannot fail at all. Direct check: for non-heavy b, |h(b)| ≤ (σρ)^{1/2}, so |B(c,d)| ≤ (σ′ρ)^{1/2}(σσ′)^{1/2} ≤ (C_3ρ/(4θ))^{1/2}(σσ′)^{1/2} = (δ_1/45)(σσ′)^{1/2}. Consistent. In the same way case (ii) of Lemma 4 is empty for K < ω/ε_0² = 32/θ, because W(b) ≤ Kε_0² < ω.

## 4. Does the theorem answer the question of the sheet?

Yes, exactly as asked. The question (Nazarov, problem 5): ½ < p < 1, A a random subset of {1,…,n} with n^p elements; is there F > 0 independent of n such that with probability 0.99, for all P with spectrum in A and all measurable E ⊂ [0,2π] with |E| > 0, ∫_E|P|² ≥ F(|E|)∫_I|P|²? Theorem 1 gives one function F = F_p for all n; the good event concerns A_n only, and on it the inequality holds for all P and all E simultaneously, so E may be chosen after A_n and P. The model of the sheet (uniform distribution on subsets with ⌊n^p⌋ elements) satisfies (R), see (A.1). "Probability → 1" gives ≥ 0.99 for n ≥ n_*(p); for n < n_* one lowers F by Turán's lemma with at most n_* terms (Corollary). All p ∈ (0,1) are covered, all numbers of terms, no restriction on E. Quantifier check: F is defined before n, via c(2^{−k}) and the thresholds N_k, which depend only on p, because all exceptional probabilities are bounded in terms of n, p, m only. What stays open: the true order of F for ½ < p < 1 (known: F(x) ≤ γx^{2ℓ_2−1} is necessary; the constants of this proof are iterated exponentials), and the deterministic question for Λ(q) sets (N127).

## 5. Novelty and credit

Search on 29 December 2026 (web and arXiv; about ten queries: the title and wording of problem 5, uniform Zygmund inequalities for Λ(p) sets, random spectra and sets of positive measure, annihilating pairs and random spectra, containers/fingerprints and Λ(p) sets): no solution and no paper on the question was found. Nearest results: for a *fixed* set E and every Λ(q) set, q > 2, the constant is finite, but depends on E (Mikheev, Mat. Sb. 98 (1975); Hare, Colloq. Math. 56 (1988), Theorem A; related work of Fournier); for random spectra and sets E of measure close to 1 (depending on the Λ(q) constant) Iosevich–Jaming–Mayeli, arXiv:2502.13786, Theorem 3.7; Zygmund-lacunary spectra (p < ½): Nazarov 1993. Theorems 1–3 are new as far as I can tell. Theorem 4 is weaker than Bourgain's theorem (Acta Math. 1989) and Burstein–Iosevich–Krause (arXiv:2609.12566); only the short proof may be new. The idea "a small random part of S predicts a positive part of S′ inside a small container" is in the spirit of Maurey's empirical method, of the graph container method (Kleitman–Winston; Balogh–Morris–Samotij, Saxton–Thomason), and also of Talagrand's "explicit witnesses" for selector processes (Selector processes on classes of sets, Probab. Theory Related Fields 2006), which should be added to the credits. The small-shift argument is the one of the project's Sidon paper; it goes back in spirit to the Amrein–Berthier argument.

## 6. Not checked

The Russian original of Nazarov 1993 (Theorem 1.4) was not reachable from here; I know the statement only from quotations (sup form with the constant (14/μ(E))^{v−1}, e.g. in arXiv:math/0612367), and the L² form with exponent v−½ follows from it; since only the qualitative form is needed and Section 3.5 proves it, nothing depends on this. The bibliographic details in Section J of the text were checked only for the papers named in Section 5 above. No other audit, no blind reconstruction and not constructor_A.md was read.
