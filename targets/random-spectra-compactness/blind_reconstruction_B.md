Curated by Paata Ivanisvili

# Blind reconstruction B (level 2) for N233: Turán's lemma for polynomials with a random sparse spectrum

Reader B, started 29 December 2026, 17:48 Pacific time. Files on N233 that were opened: `n233_blind_statements.md` and `n233_blind_statements_level2.md`, nothing else.
STATUS: complete (29 December 2026, 18:16 Pacific time); all proofs were read a second time, line by line, after writing.

## 0. Verdict table

| item | verdict | where | remarks |
|---|---|---|---|
| **B1** main claim | **PROVED** (as stated, all A_n with (R)) | §7 | uses B3, L10, L3 and B5 in the form of §8 |
| **B2** | **PROVED** (as stated) | §7 | failure probability 0 for n < n_1(p), → 0 as n → ∞ |
| **B3** dimension bound | **PROVED** (as stated) | §5 | probability ≥ 1−2/n−4n^{−2} for n ≥ n_0 |
| **B4** low complexity | **PROVED** (as stated) | §4 | |
| **B5** Λ(q) | **PROVED** (as stated, all A_n with (R)) | §8 | q = 2+2β/(30+β), own proof, no use of Bourgain's theorem |
| L1, L2, L3 | PROVED | §3 | L3 qualitatively, with an own proof; explicit constant from the literature as a remark |
| L4 rows | PROVED | §1 | exponent βρK/8 |
| L5 main union bound | PROVED | §2 | ε, C independent of M; all p < 1 |
| L6 low complexity | PROVED | §4 | (b) with n_0 independent of M (Grothendieck's inequality) |
| L7 separation of scales | PROVED | §5.4 | |
| L8 many scales | PROVED WITH CHANGES | §5.6 | only the wording is made precise (energy ≥ M/(4L), measure ≥ c′/2) |
| L9 one scale | PROVED | §5.7, §5.8 | constant 21 confirmed |
| L10 | PROVED, stronger | §6 | finite proof; the Λ(q) hypothesis is not needed |
| L11 flat polynomials | PROVED, stronger | §8 | exponent 1/5 instead of 1/13 |

Open gaps: none known to me. Changes to the statements: §9.7. Order of the constants: §5.2 and §9.2.

## 1. Notation, the counting fact, L4 (rows)

β = 1−p, v_0 = ⌊1/β⌋, A = A_n. ⟨x,y⟩ on ℂ^M is linear in x, antilinear in y; for G ∈ ℂ^M, G⊗G* is the matrix w ↦ ⟨w,G⟩G. ĝ(r) = ∫g e_{−r}dμ for scalar, vector or matrix valued g. "n ≥ n_0(…)" : n larger than a number depending only on p and on the parameters listed. Bounds for numbers of elements (σ, K, …) may be real numbers. All exceptional events are sets of values of the finite random variable A, so there are no measurability questions. Property (R) is used in the whole report only through

**(CF) Counting fact.** Let D ⊂ ℤ be a deterministic finite set, k > 0 real, #D ≤ Λk, eΛn^{−β} ≤ 1. Then P(#(A∩D) ≥ k) ≤ (eΛn^{−β})^k.
*Proof.* Put k′ = ⌈k⌉. If #(A∩D) ≥ k, then A contains a subset of D∩[n] with k′ elements. There are at most binom(#D,k′) ≤ (e#D/k′)^{k′} ≤ (eΛ)^{k′} such subsets, each one is ⊂ A with probability ≤ n^{−βk′}. So P ≤ (eΛn^{−β})^{k′} ≤ (eΛn^{−β})^k. ∎

(and through the same count with more structure in L4 and L1).

**Lemma 1 (= L4; true as stated, with explicit ε_0 and a better exponent).** Let ρ ∈ (0,1), ε_0² := βρ/144. Let p_r ∈ [0,ε_0²] (r ∈ ℤ) be fixed numbers with Σp_r ≤ 1 and let X = {a ∈ A : Σ_{b∈A}p_{b−a} ≥ ρ}. Then P(#X ≥ K) ≤ n^{−βρK/8} for all real K > 0 and n ≥ n_0(ρ).

*Proof.* R_j := {r : 2^{−j−1}ε_0² < p_r ≤ 2^{−j}ε_0²}, j = 0,1,2,…; since Σp_r ≤ 1, #R_j ≤ 2^{j+1}ε_0^{−2}. J := ⌊log_2(4n/ρ)⌋,
k_j := ⌈k′_j⌉, k′_j := ρ2^jε_0^{−2}/(8(j+1)²).
As 2^j/(j+1)² ≥ 4/9 for all integers j ≥ 0, k_j ≥ ρε_0^{−2}/18 = 8/β.

(i) *If a ∈ [n], B′ is a finite set and Σ_{b∈A∖B′}p_{b−a} ≥ ρ/2, then #((A∖B′)∩(a+R_j)) ≥ k_j for some j ∈ {0,…,J}.* The b with p_{b−a} ≤ ρ/(4n) contribute at most ρ/4, because #A ≤ n. For the others b−a ∈ R_j with 2^{−j}ε_0² > ρ/(4n), so j ≤ J. If the claim were false, the others would contribute at most Σ_jk′_j2^{−j}ε_0² = (ρ/8)Σ_j(j+1)^{−2} ≤ (ρ/8)(π²/6) < ρ/4, a contradiction.

(ii) *Greedy choice.* Let X ≠ ∅. Start with B_0 = ∅. If B_{i−1} ⊂ A is constructed and some a_i ∈ X has Σ_{b∈A∖B_{i−1}}p_{b−a_i} ≥ ρ/2, take j_i from (i) and a set B′_i ⊂ (A∖B_{i−1})∩(a_i+R_{j_i}) with exactly k_{j_i} elements, and put B_i = B_{i−1}∪B′_i. The process ends with some B = B_m, and then Σ_{b∈B}p_{b−a} ≥ ρ/2 for every a ∈ X. Hence
(ρ/2)#X ≤ Σ_{b∈B}Σ_{a∈X}p_{b−a} ≤ Σ_{b∈B}1 = #B = Σ_{i≤m}k_{j_i} (here Σp_r ≤ 1 is used again).
So #X ≥ K implies: there are m ≥ 1, a_1,…,a_m ∈ [n], j_1,…,j_m ∈ {0,…,J} with Σk_{j_i} ≥ ρK/2 and pairwise disjoint sets B′_i ⊂ a_i+R_{j_i}, #B′_i = k_{j_i}, with ∪B′_i ⊂ A.

(iii) *Count.* The number of choices of (a_i,B′_i) for given j_i = j is at most
n·binom(#R_j,k_j) ≤ n(e2^{j+1}ε_0^{−2}/k′_j)^{k_j} = n(16e(j+1)²/ρ)^{k_j} ≤ n^{βk_j/8}·n^{βk_j/8}
for n ≥ n_0(ρ), since k_j ≥ 8/β and j ≤ J = O(log(n/ρ)). By (R) (disjointness!) P(∪B′_i ⊂ A) ≤ n^{−βΣk_{j_i}}. Therefore
P(#X ≥ K) ≤ Σ_{m≥1}Σ_{(j_i): Σk_{j_i} ≥ ρK/2} n^{−(3/4)βΣk_{j_i}} ≤ n^{−(β/4)ρK/2}·Σ_{m≥1}(Σ_{j≤J}n^{−βk_j/2})^m,
and Σ_{j≤J}n^{−βk_j/2} ≤ (J+1)n^{−4} ≤ 1/2 for n ≥ n_0(ρ). The last sum is ≤ 1. ∎

Remark. The centres a_i are not counted as elements of A (only as n possibilities each); their cost n is paid by the k_{j_i} ≥ 8/β new elements that each centre brings. This is where the smallness of max p_r is needed.

## 2. L5 (main union bound)

**Definition.** For σ ≥ 1 (real) let 𝓕_M(σ) be the (random) set of all u = Σ_{a∈A}c_ae_a, c_a ∈ ℂ^M, with #{a : c_a ≠ 0} ≤ σ and |c_a| ≤ σ^{−1/2}. So ‖u‖_2 ≤ 1.

**Lemma 2.1 (blocks).** Let σ_0 ≥ 1, σ_k = 2^kσ_0, u = Σ_{a∈A}c_ae_a, Σ|c_a|² ≤ 1, |c_a|² ≤ 1/σ_0. Then u = Σ_{k=0}^{k_1}α_ku_k with u_k ∈ 𝓕_M(σ_k), pairwise disjoint spectra, α_k ≥ 0, Σα_k² ≤ 5, 2^{k_1} ≤ 4n.
*Proof.* Order A so that |c_a| decreases; S_0 = the first ⌊σ_0⌋ elements, S_1 = the next ⌊σ_1⌋ elements, and so on until A is exhausted. α_k := σ_k^{1/2}max_{S_k}|c_a|. Then α_0² ≤ 1. If k ≥ 1 and S_k ≠ ∅, then S_{k−1} is full, #S_{k−1} = ⌊σ_{k−1}⌋ ≥ σ_{k−1}/2, and max_{S_k}|c_a|² ≤ min_{S_{k−1}}|c_a|² ≤ (2/σ_{k−1})Σ_{S_{k−1}}|c_a|², so α_k² ≤ 4Σ_{S_{k−1}}|c_a|². Sum: Σα_k² ≤ 1+4. Also 2^{k−1} ≤ σ_{k−1} ≤ 2#S_{k−1} ≤ 2n. Put u_k = α_k^{−1}Σ_{S_k}c_ae_a (u_k = 0 if α_k = 0). ∎

**(E1)** If h ∈ L²(𝕋;ℂ^M), ‖h‖_2 ≤ 1, v = Σ_{b∈S′}d_be_b ∈ 𝓕_M(σ′) (S′ ⊂ A, #S′ ≤ σ′) and |∫⟨h,v⟩dμ| > τ > 0, then #{b ∈ S′ : |ĥ(b)| ≥ (τ/2)σ′^{−1/2}} ≥ τ²σ′/4.
*Proof.* τ < Σ_{b∈S′}|ĥ(b)||d_b| ≤ σ′^{−1/2}Σ_{S′}|ĥ(b)|. The b with |ĥ(b)| < (τ/2)σ′^{−1/2} contribute ≤ τ/2. So for the set B of the other b: τ/2 ≤ σ′^{−1/2}Σ_B|ĥ(b)| ≤ σ′^{−1/2}(#B)^{1/2}. ∎
**(E2)** #{b ∈ ℤ : |ĥ(b)| ≥ t} ≤ ‖h‖_2²/t² (Bessel).
**(E3)** For κ ∈ (0,1) the unit ball of ℂ^M has a κ-net 𝒩_κ inside the ball with #𝒩_κ ≤ (3/κ)^{2M}. The number of subsets of [n] with at most N elements is ≤ (n+1)^N ≤ n^{2N} (n ≥ 2).

If Ψ: 𝕋 → End(ℂ^M) is bounded, then ∫⟨Ψu,v⟩ = Σ_{a,b}⟨Ψ̂(b−a)c_a,d_b⟩, i.e. (Ψu)^(b) = Σ_aΨ̂(b−a)c_a, and ∫⟨Ψu,v⟩ is the conjugate of ∫⟨Ψ*v,u⟩.

**Lemma 2.2 (far scales; no smallness of Ψ̂ needed).** There are L_0 = L_0(p) and n_0(M) such that for M ∈ ℕ, n ≥ n_0(M), σ ≥ 1, j ∈ ℕ with j ≥ L_0, 2^j ≤ 4n, σ′ = 2^jσ, and every fixed Ψ with ‖Ψ(x)‖_op ≤ 1 for all x, the following holds with probability ≥ 1−2n^{−(3+j)σ}: |∫⟨Ψu,v⟩| ≤ τ_j := 2^{−βj/8} for all u ∈ 𝓕_M(σ), v ∈ 𝓕_M(σ′), and for all u ∈ 𝓕_M(σ′), v ∈ 𝓕_M(σ).

*Proof.* By the last remark (replace Ψ by Ψ*) it is enough to treat u ∈ 𝓕_M(σ), v ∈ 𝓕_M(σ′). Let τ = τ_j and suppose |∫⟨Ψu,v⟩| > τ, u = Σ_{a∈S}c_ae_a, #S ≤ σ. With h = Ψu, ‖h‖_2 ≤ 1, (E1) gives B ⊂ A, #B ≥ τ²σ′/4, |ĥ(b)| ≥ (τ/2)σ′^{−1/2} on B.
*Code.* κ := τ²/12; c̃_a ∈ σ^{−1/2}𝒩_κ with |c̃_a−c_a| ≤ κσ^{−1/2} (a ∈ S), ũ = Σ_{a∈S}c̃_ae_a, h̃ = Ψũ. Then ‖h̃‖_2 ≤ ‖ũ‖_2 ≤ 1, ‖h̃−h‖_2 ≤ κ, and by (E2) at most 16κ²σ′/τ² = τ²σ′/9 of the b have |(h̃−h)^(b)| ≥ (τ/4)σ′^{−1/2}. So the set D := {b ∈ ℤ : |(h̃)^(b)| ≥ (τ/4)σ′^{−1/2}}, *which is determined by the code (S,(c̃_a)_{a∈S}) and by the fixed Ψ*, satisfies
#(A∩D) ≥ τ²σ′/4−τ²σ′/9 ≥ τ²σ′/8, #D ≤ 16σ′/τ² = 128τ^{−4}·(τ²σ′/8).
*Count.* For a fixed code (CF) with Λ = 128τ^{−4} = 128·2^{βj/2} ≤ 256n^{β/2} gives probability ≤ (256e·n^{−β/2})^{τ²σ′/8} ≤ n^{−βτ²σ′/32} for n ≥ n_0. The number of codes is at most n^{2σ}(36·2^{βj/4})^{2Mσ} ≤ n^{(3+j)σ} if n ≥ 36^{2M}. Finally τ²σ′ = 2^{−βj/4}2^jσ ≥ 2^{3j/4}σ, and L_0 is chosen so that (β/32)2^{3j/4} ≥ 2(3+j) for j ≥ L_0. ∎

**Lemma 2.3 (near scales; here the sampling makes all p < 1 possible).** Let δ_1 ∈ (0,1), L ∈ ℕ. Put, in this order,
θ := βδ_1²2^{−L}/768, ρ := θδ_1²2^{−L}/1024, ε := ε_0(ρ) = (βρ/144)^{1/2} (Lemma 1), κ := θδ_1²/91, c_2 := βρδ_1²/256.
For M ∈ ℕ, n ≥ n_0(δ_1,L,M), all σ,σ′ ≥ 1 with 2^{−L} ≤ σ/σ′ ≤ 2^L and every fixed Ψ with ‖Ψ(x)‖_HS ≤ 1 for all x, ‖Ψ̂(r)‖_HS ≤ ε for all r, with probability ≥ 1−2n^{−2c_2σ′}: |∫⟨Ψu,v⟩| ≤ δ_1 for all u ∈ 𝓕_M(σ), v ∈ 𝓕_M(σ′).

*Proof.* **Heavy rows.** p_r := ‖Ψ̂(−r)‖_HS² ≤ ε², Σp_r = ∫‖Ψ‖_HS² ≤ 1 (Parseval). H := {b ∈ A : Σ_{a∈A}‖Ψ̂(b−a)‖_HS² ≥ ρ}. By Lemma 1 with K = δ_1²σ′/16 the event Ω_1 = {#H < δ_1²σ′/16} has P(Ω_1^c) ≤ n^{−βρδ_1²σ′/128} = n^{−2c_2σ′}. The diagonal a = b needs no extra treatment (r = 0 is one of the r).
Assume Ω_1 and |∫⟨Ψu,v⟩| > δ_1 with u = Σ_{a∈S}c_ae_a ∈ 𝓕_M(σ), v ∈ 𝓕_M(σ′). Put h = Ψu, ‖h‖_2 ≤ 1. By (E1) there is B ⊂ A with #B ≥ δ_1²σ′/4 and |ĥ(b)| ≥ (δ_1/2)σ′^{−1/2} on B. For B_1 := B∖H: #B_1 ≥ (3/16)δ_1²σ′.
**Sampling.** Let ζ_a (a ∈ S) be independent (auxiliary randomness, A is frozen), P(ζ_a=1) = θ = 1−P(ζ_a=0), u′ = θ^{−1}Σ_{a∈S}ζ_ac_ae_a, h′ = Ψu′. For b ∈ B_1, since S ⊂ A and b ∉ H,
𝔼|ĥ′(b)−ĥ(b)|² = ((1−θ)/θ)Σ_{a∈S}|Ψ̂(b−a)c_a|² ≤ (θσ)^{−1}Σ_{a∈A}‖Ψ̂(b−a)‖_HS² ≤ ρ/(θσ).
The expected number of b ∈ B_1 with |ĥ′(b)−ĥ(b)| ≥ (δ_1/8)σ′^{−1/2} is ≤ #B_1·(64σ′/δ_1²)·ρ/(θσ) ≤ #B_1/16. By Markov's inequality (twice) there is a choice of ζ such that S″ := {a ∈ S : ζ_a = 1} has #S″ ≤ 4θσ and |ĥ′(b)| ≥ (3δ_1/8)σ′^{−1/2} for at least (3/4)#B_1 ≥ δ_1²σ′/8 elements b ∈ B_1.
**Code.** For a ∈ S″ choose c̃_a ∈ θ^{−1}σ^{−1/2}𝒩_κ, |c̃_a−c_a/θ| ≤ κθ^{−1}σ^{−1/2}; ũ = Σ_{S″}c̃_ae_a, h̃ = Ψũ. Then ‖h̃−h′‖_2² ≤ 4θσκ²θ^{−2}σ^{−1} = 4κ²/θ, ‖h̃‖_2² ≤ 4/θ. By (E2) at most 256κ²σ′/(θδ_1²) ≤ δ_1²σ′/32 of the b have |(h̃−h′)^(b)| ≥ (δ_1/8)σ′^{−1/2}. So D := {b ∈ ℤ : |(h̃)^(b)| ≥ (δ_1/4)σ′^{−1/2}} is determined by the code (S″,(c̃_a)_{a∈S″}) and
#(A∩D) ≥ δ_1²σ′/8−δ_1²σ′/32 ≥ δ_1²σ′/16, #D ≤ (16σ′/δ_1²)(4/θ) = Λ·δ_1²σ′/16, Λ := 1024/(θδ_1⁴).
**Count.** For a fixed code, (CF): P(#(A∩D) ≥ δ_1²σ′/16) ≤ (eΛn^{−β})^{δ_1²σ′/16} ≤ n^{−βδ_1²σ′/32} for n ≥ (eΛ)^{2/β}. Number of codes: ≤ n^{8θσ}·(3/κ)^{2M·4θσ} ≤ n^{12θσ} for n ≥ (3/κ)^{2M}, and 12θσ ≤ 12θ2^Lσ′ = βδ_1²σ′/64. So P(Ω_1 and the bound fails) ≤ n^{−βδ_1²σ′/64} ≤ n^{−2c_2σ′}. ∎

**Proposition 2.4 (= L5; true as stated).** Let δ ∈ (0,1). Choose L ≥ L_0(p) with Σ_{j>L}2^{−βj/8} ≤ δ/20, then δ_1 := δ/(10(2L+1)), then ε, c_2 from Lemma 2.3 and C := 8/c_2. All these depend on δ, p only. Then L5 holds with ε, C, n ≥ n_0(δ,p,M).

*Proof.* Put σ_0 = Cs (≥ 8), σ_k = 2^kσ_0, 0 ≤ k ≤ k_1, 2^{k_1} ≤ 4n; there are at most (3+log_2n)² ≤ n pairs (k,l). Apply Lemma 2.2 (|k−l| > L) and Lemma 2.3 (|k−l| ≤ L) to all pairs. The exceptional probabilities are ≤ 2n^{−3σ_0} ≤ 2n^{−8s} and ≤ 2n^{−2c_2σ_0} ≤ 2n^{−8s}; the sum over the pairs is ≤ 2n^{1−8s} ≤ n^{−6s}. Outside this event decompose u = Σα_ku_k, v = Σα′_lv_l by Lemma 2.1:
|∫⟨Ψu,v⟩| ≤ Σ_{k,l}α_kα′_l·|∫⟨Ψu_k,v_l⟩| ≤ 5·((2L+1)δ_1+2Σ_{j>L}2^{−βj/8}) ≤ 5(δ/10+δ/10) = δ,
because Σ_kα_kα′_{k+j} ≤ 5 for each fixed j ∈ ℤ (Cauchy–Schwarz). ∎

**What is counted (answer to the question on p > ½).** Near scales: the code is a random part S″ of the spectrum of u with ≤ 4θσ elements plus rounded coefficients; predicted is the set D of O_{δ,p}(σ′) integers, of which A must contain ≥ δ_1²σ′/16. Entropy 12θσ·log n against gain (βδ_1²/32)σ′·log n; θ is chosen after δ_1, β, L, so no condition p < ½ is needed. The code is a deterministic index of the union bound; A is not conditioned on anything. That S ⊂ A is used at one place only: in the variance bound through the row sums over a ∈ A, and the exceptional rows H are removed on the event Ω_1. M enters only through (3/κ)^{2M} ≤ n, that is through n_0; ε, C, c_2 do not depend on M.

## 3. L1, L2, L3

**Lemma 3.1 (= L1; true as stated).** For N ∈ ℕ there is D = D(N,p) such that for n ≥ n_0(N), with probability ≥ 1−1/n: #X_Q ≤ D for all Q = −Q ⊂ ℤ∖{0} with #Q ≤ N. (This one event is called Ω_L1(N).)
*Proof.* k_0 := v_0+1 > 1/β, c_3 := (β−1/k_0)/3 > 0, D := (2N+1)/c_3. For k ≥ k_0: βk−1 ≥ 3c_3k. Only Q∩[−n,n] matters, which leaves ≤ (2n+1)^N ≤ n^{2N} sets Q. Fix Q. In the graph on ℤ in which r, r′ are joined iff r−r′ ∈ Q all degrees are ≤ N. A connected set with k elements containing a given point is the set of points of a closed walk with 2(k−1) steps from this point (go around a spanning tree), so there are ≤ N^{2k} of them, and ≤ nN^{2k} ≤ n^{1+c_3k} connected k-sets inside [n] if n ≥ N^{2/c_3}. If #X_Q > D, the components of G_Q with more than v_0 elements are disjoint connected subsets of A with sizes k_1,…,k_m ≥ k_0, Σk_i > D. By (R) the probability is at most
Σ_mΣ_{k_1,…,k_m≥k_0, Σk_i>D}Π_i n^{1+c_3k_i−βk_i} ≤ Σ_mΣ_{(k_i)}n^{−2c_3Σk_i} ≤ n^{−c_3D}Σ_{m≥1}(Σ_{k≥1}n^{−c_3k})^m ≤ n^{−c_3D} for n ≥ n_0.
Sum over Q: n^{2N−c_3D} = n^{−1}. ∎

**Lemma 3.2 (= L2; true as stated; also K̂(−r) = K̂(r)).**
*Proof.* Λ_J := {Σ_{q∈Q}j_qq : j_q ∈ ℤ, |j_q| ≤ J}, #Λ_J ≤ (2J+1)^{#Q}. Let J_0 = J_0(#Q,κ) be the first integer with (1+κ)^{J_0} > (2J_0+1)^{#Q}. Then #Λ_{J+1} ≤ (1+κ)#Λ_J for some J < J_0 (otherwise #Λ_{J_0} ≥ (1+κ)^{J_0}). Let K := |Σ_{λ∈Λ_J}e_λ|²/#Λ_J ≥ 0. K̂(r) = #(Λ_J∩(Λ_J+r))/#Λ_J ∈ [0,1], K̂(0) = 1. For q ∈ Q the sets Λ_J, Λ_J+q lie in Λ_{J+1}, so #(Λ_J∩(Λ_J+q)) ≥ 2#Λ_J−#Λ_{J+1} ≥ (1−κ)#Λ_J. K̂(r) ≠ 0 only for r ∈ Λ_{2J}: at most N_1(#Q,κ) := (4J_0+1)^{#Q} values r (made nondecreasing in #Q by taking maxima). ∎

**Lemma 3.3 (= L3, qualitative; explicit constants: Nazarov 1993, Theorem 1.4).** For v ∈ ℕ, m ∈ (0,1] the number t_v(m) := inf{∫_E|P|²dμ : ‖P‖_2 = 1, P has at most v terms, μ(E) ≥ m} is positive. (It is ≤ 1, nondecreasing in m, nonincreasing in v.)
*Proof (own, for completeness).* If not, there are P_j = Σ_{i≤v}c_i^je_{r_i^j}, r_1^j,…,r_v^j distinct, Σ_i|c_i^j|² = 1, μ(E_j) ≥ m, ∫_{E_j}|P_j|² → 0. Pass to a subsequence such that c^j → c and, for every k ∈ ℤ^v, k·r^j = 0 for all large j or k·r^j ≠ 0 for all large j. Λ := {k : k·r^j = 0 for all large j} is a subgroup of ℤ^v, and Nk ∈ Λ, N ≥ 1, implies k ∈ Λ. Let 𝕊 be the unit circle, ω_j(x) = (e_{r_1^j}(x),…,e_{r_v^j}(x)) ∈ 𝕊^v, ν_j = image of μ under ω_j. ∫z^kdν_j = 1 if k·r^j = 0, else 0; this tends to 1_Λ(k). So ν_j → ν weakly, where ν is the Haar measure of the closed group 𝔾 = {z : z^k = 1 for k ∈ Λ}. The dual ℤ^v/Λ is finitely generated without torsion, so 𝔾 ≅ 𝕊^d. R(z) := Σc_iz_i. The characters z_i, z_l (i ≠ l) differ on 𝔾, since r_i^j ≠ r_l^j; so ∫|R|²dν = Σ|c_i|² = 1, R is a nonzero trigonometric polynomial on 𝔾 ≅ 𝕊^d and ν{R = 0} = 0. Take τ > 0 with ν{|R| ≤ 2τ} ≤ m/4. For large j Σ_i|c_i^j−c_i| ≤ τ, hence μ{|P_j| ≤ τ} ≤ ν_j{|R| ≤ 2τ}, and limsup ν_j{|R| ≤ 2τ} ≤ m/4 (closed set). So ∫_{E_j}|P_j|² ≥ τ²m/2 for large j, a contradiction. ∎

*Explicit form (only a remark, not used).* Nazarov, Algebra i Analiz 5 (1993), no. 4, 3–66, Theorem 1.4: Σ|c_i| ≤ (16e/(πμ(E)))^{v−1}sup_E|P| for P = Σ_{i≤v}c_ie_{r_i} and measurable E, μ(E) > 0. Applied to {x ∈ E : |P(x)|² ≤ (2/μ(E))∫_E|P|²}, which has measure ≥ μ(E)/2, it gives t_v(m) ≥ (m/2)(πm/(32e))^{2(v−1)}.

**Consequences.** (a) If g: 𝕋 → ℂ^M has at most v frequencies, ∫_E|g|² ≥ t_v(μ(E))∫|g|² (sum over the coordinates). (b) If moreover φ: 𝕋 → [0,1], ∫φ ≥ m, then μ{φ ≥ m/2} ≥ m/2, so ∫φ|g|² ≥ (m/2)t_v(m/2)∫|g|².

## 4. L6 (functions of low complexity) and claim B4

**Lemma 4.1 (= L6(a); true as stated).** Let δ ∈ (0,1). Constants: (ε,C) from Prop. 2.4 for the parameter δ/4; N := N_1(⌊ε^{−2}⌋,ε); D := D(N,p); C_δ := max(C,2D/δ). They depend only on δ, p. Then L6(a) holds on Ω_L1(N), outside an event of probability ≤ n^{−6s} (for each fixed u).

*Proof.* Ψ(x) := u(x)⊗u(x)*. ‖Ψ(x)‖_HS = |u(x)|² ≤ 1, 0 ≤ Ψ(x) ≤ I, ⟨Ψg,g⟩ = |⟨g,u⟩|². Q_0 := {r : ‖Ψ̂(r)‖_HS > ε} has ≤ ε^{−2} elements (Parseval). Let K be the kernel of L2 for Q_0 and κ = ε, Q := {r ≠ 0 : K̂(r) ≠ 0}; Q = −Q, #Q ≤ N. Ψ_1 := K∗Ψ, Ψ_2 := Ψ−Ψ_1. Then 0 ≤ Ψ_1(x) ≤ I, ‖Ψ_2(x)‖_HS ≤ 2 and ‖Ψ̂_2(r)‖_HS = (1−K̂(r))‖Ψ̂(r)‖_HS ≤ ε for all r (for r ∈ Q_0 because 1−K̂ ≤ ε, ‖Ψ̂(r)‖_HS ≤ 1). All these objects are determined by the fixed u, so Prop. 2.4 may be applied to Ψ_2/2 and gives, for u = v = g/√M (note Σ|G(a)|² = tr ΣG(a)⊗G(a)* ≤ M and |G(a)|²/M ≤ 1/(Cs)): |∫⟨Ψ_2g,g⟩| ≤ 2(δ/4)M = δM/2.
*Structured part.* ∫⟨Ψ_1g,g⟩ = Σ_{a,b∈A}⟨Ψ̂_1(b−a)G(a),G(b)⟩, and Ψ̂_1(b−a) ≠ 0 only if a = b or b−a ∈ Q, so only pairs in one component of G_Q contribute: ∫⟨Ψ_1g,g⟩ = ∫⟨Ψ_1g_X,g_X⟩+Σ_𝒞∫⟨Ψ_1g_𝒞,g_𝒞⟩, 𝒞 = components with ≤ v_0 elements, g_X = part with spectrum in X_Q. The first term is ≤ ‖g_X‖_2² ≤ D·M/(C_δs) ≤ δM/2. For #𝒞 ≤ v_0 and w ∈ ℂ^M: |⟨g_𝒞(x),w⟩|² ≤ v_0Σ_{a∈𝒞}|⟨G(a),w⟩|² (Cauchy–Schwarz), hence
Σ_𝒞∫⟨Ψ_1g_𝒞,g_𝒞⟩ = Σ_𝒞∫K(y)∫|⟨g_𝒞(x),u(x−y)⟩|²dμ(x)dμ(y) ≤ v_0∫∫K(y)Σ_{a∈A}|⟨G(a),u(x−y)⟩|² ≤ v_0∫|u|²,
since Σ_a|⟨G(a),w⟩|² = ⟨(ΣG(a)⊗G(a)*)w,w⟩ ≤ |w|². *This is the only place where ΣG⊗G* ≤ I (and not only its trace) is used.* Sum: v_0∫|u|²+δM. ∎

**Lemma 4.2 (Grothendieck's inequality, with a short proof).** If a finite complex matrix satisfies |Σm_{ab}z_aw_b| ≤ δ for all |z_a|,|w_b| ≤ 1, then |Σm_{ab}⟨x_a,y_b⟩| ≤ 11δ for all x_a,y_b in the unit ball of ℂ^M, for every M.
*Proof.* Let S (≤ Σ|m_{ab}|) be the supremum over all M, x, y; it is the same for unit balls of any Hilbert space. Let γ be a standard complex Gaussian vector, X_a = ⟨x_a,γ⟩, Y_b = ⟨y_b,γ⟩; then 𝔼X_aȲ_b = ⟨x_a,y_b⟩. Let X′_a = X_a1{|X_a| ≤ 2}, X″_a = X_a−X′_a, the same for Y. Then 𝔼|X″_a|² ≤ ∫_4^∞te^{−t}dt = 5e^{−4} < 0.303². From X_aȲ_b = X′_aȲ′_b+X″_aȲ′_b+X_aȲ″_b: |Σm_{ab}𝔼X_aȲ_b| ≤ 4δ+0.303S+0.303S (first term pointwise; the others by the definition of S in the Hilbert space L²(Ω)). So S ≤ 4δ/0.394 < 11δ. ∎

**Lemma 4.3 (= L6(b); true as stated, n_0 independent of M).** Let m ∈ (0,1]. Constants: c_1 := (m/2)t_{v_0}(m/2); (ε,C) from Prop. 2.4 for the parameter c_1/44 *with M = 1*; N := N_1(⌊ε^{−2}⌋,ε), D := D(N,p), C_* := max(C,2D), c_* := c_1/4. Then L6(b) holds on Ω_L1(N), outside an event of probability ≤ n^{−6s} (for each fixed φ).

*Proof.* As before with Ψ = φ (scalar): φ_1 = K∗φ ∈ [0,1], φ_2 = φ−φ_1 ∈ [−1,1], |φ̂_2(r)| ≤ ε. Prop. 2.4 for φ_2, M = 1: |Σ_{a,b∈A}φ̂_2(b−a)c_ad̄_b| ≤ c_1/44 for all scalar families with Σ|c_a|²,Σ|d_b|² ≤ 1, |c_a|²,|d_b|² ≤ 1/(Cs). Let g ≠ 0 be as in L6(b), G(a) = |G(a)|x_a, |x_a| = 1, w_a = |G(a)|/√W. Taking c_a = w_az_a, d_b = w_bz̄′_b with |z_a|,|z′_b| ≤ 1 we see that the matrix m_{ab} = φ̂_2(b−a)w_aw_b satisfies the hypothesis of Lemma 4.2 with δ = c_1/44. So |∫φ_2|g|²| = W|Σm_{ab}⟨x_a,x_b⟩| ≤ c_1W/4.
Structured part: as in Lemma 4.1 there are no cross terms between components, so by consequence (b) of §3 for the functions φ(·−y):
∫φ_1|g|² ≥ Σ_𝒞∫K(y)∫φ(x−y)|g_𝒞(x)|²dμ(x)dμ(y) ≥ c_1Σ_𝒞‖g_𝒞‖_2² ≥ c_1(W−D·W/(C_*s)) ≥ c_1W/2.
Together ∫φ|g|² ≥ c_1W/2−c_1W/4 = c_*W. ∎

**(U) Union over families.** Let 𝒰_s, Φ_s (s ∈ [n]) be deterministic families with at most n^{4s} functions u, φ as in L6 (M fixed for 𝒰_s). Then, for n ≥ n_0, with probability ≥ 1−2/n−4n^{−2} the inequalities of L6(a), (b) hold for all s ∈ [n] and all u ∈ 𝒰_s, φ ∈ Φ_s at once: Σ_sn^{4s}n^{−6s} ≤ 2n^{−2}.

**Claim B4: PROVED** with c = c_*(p,m), C = C_*(p,m). Apply Lemma 4.3 (M = 1, g = f, W = ‖f‖_2²) to every φ ∈ Φ_{n,s}: the exceptional probability is ≤ 1/n+Σ_{s≥1}n^{s−6s} ≤ 1/n+2n^{−5} → 0. ∎

## 5. Claim B3 (dimension bound): L7, L8, L9

### 5.1 Set-up
p ∈ (0,1), m ∈ (0,1], q > 2, B ≥ 1 are given. Assume ‖f‖_q ≤ B‖f‖_2 on L²_A and let (Z,U) be a pair with μ(Z) ≥ m, dim U = M, ∫_Z|f|² ≤ ϵ‖f‖_2² on U. f = (f_1,…,f_M) orthonormal basis of U, F(a) = f̂(a) ∈ ℂ^M, w_a = |F(a)|². Orthonormality means ΣF(a)⊗F(a)* = I_M; so Σw_a = M, Σ_a|⟨F(a),w⟩|² = |w|², and w_a² ≤ Σ_b|⟨F(b),F(a)⟩|² = w_a gives w_a ≤ 1. Levels ℓ(a) = M/w_a ∈ [M,∞] (elements with F(a) = 0 have level ∞ and play no role); f^I, ν(I) as in the statement; ν is a probability measure with finite support in [M,∞).
(5.1) #{a : ℓ(a) ≤ s} ≤ s, because such a have w_a ≥ M/s.
(5.2) ∫_Z|f|² = Σ_i∫_Z|f_i|² ≤ ϵM.
(5.3) If the components of g: 𝕋 → ℂ^M are in L²_A, then ‖g‖_q² = ‖Σ|g_i|²‖_{q/2} ≤ Σ‖g_i‖_q² ≤ B²∫|g|².
(5.4) *Rounding.* For κ ∈ (0,1), n ≥ n_0(κ,M) there is a deterministic set 𝒱 ⊂ ℂ^M, 0 ∈ 𝒱, #𝒱 ≤ n, such that each F, |F| ≤ 1, has F̃ ∈ 𝒱 with |F̃−F|² ≤ (κ/2)|F|²+κ/(2n). (F̃ = 0 if |F|² ≤ κ/(2n); if 2^{−i−1} < |F|² ≤ 2^{−i}, 0 ≤ i ≤ log_2(2n/κ), take F̃ ∈ 2^{−i/2}𝒩_{√κ/2}. So #𝒱 ≤ 1+(1+log_2(2n/κ))(36/κ)^M ≤ n.) Hence, with f̃^I := Σ_{ℓ(a)∈I}F̃(a)e_a: ∫|f̃^I−f^I|² ≤ κM.

### 5.2 Constants, in the order of their choice
1. c_*, C_* from L6(b) for (p, m/2). 2. c′ := (c_*/(2B²))^{q/(q−2)}. 3. L := ⌈4/c′⌉ ≥ 4. 4. η := c_*m/(1280L²). 5. δ := ε_2 := η/64; H := max(C_δ,4LC_*) with C_δ from L6(a). 6. J_1 := ⌈1/(4Lε_2)⌉, H_1 := H^{J_1}, J_2 := ⌈1/ε_2⌉, R_1 := 2H_1H^{2J_2}. 7. θ := 1/(16LC_*R_1), τ := c_*/(32L), ω_0 := min(m/8,(c_*/(4B²))^{q/(q−2)}). 8. **Now M**: M ≥ 64v_0/η, M ≥ 4LC_*R_1, (63/(θ³M))^{1/2} ≤ τω_0/4. 9. κ ≤ min(η/64, c_*c′/(64L)) with 4√κθ^{−2} ≤ τω_0/4, 1/κ ∈ ℕ. 10. ϵ := η/64. 11. n ≥ n_0(all these).
Constants 1–7 do not depend on M; this is possible because C_δ, C_* (that is ε, C in L5) are independent of M. No circle.

### 5.3 The deterministic families
For s ∈ [n] let 𝒰_s be the set of all u = g̃/|g̃| (u = 0 where g̃ = 0), g̃ = Σ_{a∈S}G̃(a)e_a, S ⊂ [n], #S ≤ s, G̃(a) ∈ 𝒱. Let Φ_s be the set of all 1_Y with μ(Y) ≥ m/2, where Y is of type
 (I) Y = ∩_{j≤i}{x : |g̃_j(x)|² < λ}, 1 ≤ i ≤ L, λ := c_*M/(32L), g̃_j = Σ_{a∈S_j}G̃(a)e_a, S_1,…,S_i ⊂ [n] disjoint, Σ#S_j ≤ s, G̃(a) ∈ 𝒱; or
 (II) Y = {x : (|g̃(x)|²/(θM)−(1−θ)ẽ)/θ < τ}, g̃ as in 𝒰_s, ẽ ∈ κℤ∩[0,1].
#𝒰_s ≤ n^{3s}, #Φ_s ≤ L(Ln+1)^sn^s+n^{3s}(1+1/κ) ≤ n^{4s} for n ≥ n_0. Let Ω* be the event (U) of §4 for 𝒰_s (L6(a) with δ) and Φ_s (L6(b) with m/2). P(Ω*) ≥ 1−2/n−4n^{−2}. From now on A ∈ Ω*; everything that follows is deterministic.

### 5.4 Lemma 5.1 (= L7; true as stated)
*On Ω*: if s > 0 and ν((s,Hs]) ≤ ε_2, then ∫_Z|f^{(0,s]}|² ≤ ηM.*
*Proof.* If s < M, f^{(0,s]} = 0. Let s ≥ M, s′ := min(⌊s⌋,n), f̃ := f̃^{(0,s]}, u := f̃/|f̃|. By (5.1) u ∈ 𝒰_{s′}. Pointwise
|f̃| = ⟨f̃,u⟩ = ⟨f̃−f^{(0,s]},u⟩+⟨f,u⟩−⟨f^{(s,Hs]},u⟩−⟨f^{(Hs,∞)},u⟩.
Square (factor 4), integrate over Z, and in the last term **replace Z by 𝕋** (the integrand |⟨f^{(Hs,∞)},u⟩|² is ≥ 0):
∫_Z|f̃|² ≤ 4(κM+ϵM+ε_2M+∫_𝕋|⟨f^{(Hs,∞)},u⟩|²dμ).
L6(a) applies to g = f^{(Hs,∞)}: ΣG⊗G* ≤ I, |G(a)|² < M/(Hs) ≤ M/(C_δs′). So the last integral is ≤ v_0+δM ≤ (η/64+η/64)M. Total ∫_Z|f̃|² ≤ (20/64)ηM and ∫_Z|f^{(0,s]}|² ≤ 2(20/64)ηM+2κM ≤ ηM. ∎
**Dependence of Z:** Z depends on A and f in an arbitrary way; it never enters a code. It is removed by the bold step: only the low complexity function u and the non-negative integrand over all of 𝕋 remain.

(5.5) *Consequence.* If s_1 = 0 or ν((s_1,Hs_1]) ≤ ε_2, and ν((s_2,Hs_2]) ≤ ε_2, Hs_1 ≤ s_2, then ∫_Z|f^{(Hs_1,s_2]}|² ≤ 3(η+η+ε_2)M ≤ 9ηM (write f^{(Hs_1,s_2]} = f^{(0,s_2]}−f^{(0,s_1]}−f^{(s_1,Hs_1]}).

### 5.5 Two consequences of L6(b) and of the Λ(q) bound
(Λ1) *Let g have components in L²_A, W = ∫|g|² > 0, and let ∫_Y|g|² ≥ c_*W for a measurable Y. Then G := Y∩{|g|² ≥ c_*W/2} has μ(G) ≥ c′.* Indeed c_*W/2 ≤ ∫_G|g|² ≤ μ(G)^{1−2/q}‖g‖_q² ≤ μ(G)^{1−2/q}B²W by Hölder and (5.3).
(Λ2) *If g has components in L²_A and μ(G) ≤ ω_0, then ∫_G|g|² ≤ ω_0^{1−2/q}B²W ≤ (c_*/4)W.* (Same inequality.)

### 5.6 Lemma 5.2 (= precise form of L8; what changes in the wording: see 9.7)
*On Ω* there is a t > 0 with ν([t,H_1t]) ≥ 1/(4L).*
*Proof.* Suppose ν([t,H_1t]) < 1/(4L) for all t > 0.
**(a) Gaps.** For every t > 0 the J_1 disjoint intervals (H^{i−1}t,H^it], 1 ≤ i ≤ J_1, lie in [t,H_1t]; one of them has ν ≤ 1/(4LJ_1) ≤ ε_2. So there is t* ∈ [t,H_1t] with ν((t*,Ht*]) ≤ ε_2.
**(b) Windows.** t_0 := 0. Let t_{i−1} be given with ν((0,t_{i−1}]) ≤ 3(i−1)/(4L), 1 ≤ i ≤ L. Then ν((t_{i−1},∞)) ≥ 1/4+3/(4L) ≥ 1/(2L), so t′_i := min{t : ν((t_{i−1},t]) ≥ 1/(2L)} exists (finite support). Take t_i ∈ [t′_i,H_1t′_i] with ν((t_i,Ht_i]) ≤ ε_2 from (a). Then 1/(2L) ≤ ν((t_{i−1},t_i]) ≤ ν((t_{i−1},t′_i))+ν([t′_i,H_1t′_i]) < 1/(2L)+1/(4L), so ν((0,t_i]) ≤ 3i/(4L). As ν((t_{i−1},Ht_{i−1}]) ≤ ε_2 < 1/(2L), Ht_{i−1} < t_i. Put
g_i := f^{(Ht_{i−1},t_i]}, W_i := ∫|g_i|² ≥ M(1/(2L)−ε_2) ≥ M/(4L), g̃_i := f̃^{(Ht_{i−1},t_i]}, i = 1,…,L.
By (5.5) ∫_Z|g_i|² ≤ 9ηM, so ∫_Z|g̃_i|² ≤ (18η+2κ)M ≤ 20ηM.
**(c) Decreasing sets.** Y_0 := 𝕋, Y_i := Y_{i−1}∩{|g̃_i|² < λ}. By Chebyshev μ(Z∖Y_i) ≤ L·20ηM/λ = 640L²η/c_* = m/2, so **μ(Y_i) ≥ m/2** for i ≤ L. (The set Z is used only for this lower bound; Y_i itself is of type (I).)
**(d) Each step loses a fixed measure:** μ(Y_{i−1}∖Y_i) ≥ c′/2 for i = 1,…,L. First, ∫_{Y_{i−1}}|g_i|² ≥ c_*W_i: for i = 1 this is trivial (Y_0 = 𝕋, c_* ≤ 1). For i ≥ 2 put s′ := min(⌊t_{i−1}⌋,n) (t_{i−1} ≥ M ≥ 1 because ν((0,t_{i−1}]) > 0). Y_{i−1} is determined by the disjoint sets S_j = {a : ℓ(a) ∈ (Ht_{j−1},t_j]}, j ≤ i−1, with together ≤ s′ elements by (5.1), and by the values F̃(a) ∈ 𝒱; so 1_{Y_{i−1}} ∈ Φ_{s′}. For a in the spectrum of g_i: |F(a)|² < M/(Ht_{i−1}) ≤ 4LW_i/(4LC_*t_{i−1}) ≤ W_i/(C_*s′). So L6(b) gives the claim.
By (Λ1) G_i := Y_{i−1}∩{|g_i|² ≥ c_*W_i/2} has μ(G_i) ≥ c′. On G_i, |g_i|² ≥ c_*M/(8L) = 4λ; on Y_i, |g̃_i|² < λ. So |g_i−g̃_i|² > λ on G_i∩Y_i, hence μ(G_i∩Y_i) ≤ κM/λ = 32Lκ/c_* ≤ c′/2, and μ(Y_{i−1}∖Y_i) ≥ μ(G_i∖Y_i) ≥ c′/2.
**(e)** The L sets Y_{i−1}∖Y_i are disjoint, so Lc′/2 ≤ 1 (more precisely ≤ 1−m/2 < 1), but L ≥ 4/c′. Contradiction. ∎

### 5.7 Lemma 5.3 (sampling; first part of L9, true as stated with the constant 21)
*Let A° ⊂ A, f° = Σ_{a∈A°}F(a)e_a, e° = M^{−1}∫|f°|², ζ_a independent with values in {0,1}, mean θ, g_0 = Σ_{a∈A°}ζ_aF(a)e_a. Then 𝔼∫| |g_0|²/(θM)−θ|f°|²/M−(1−θ)e° |²dμ ≤ 21/(θM).*
*Proof.* Fix x; F_a := F(a)e_a(x), z := f°(x) = ΣF_a, ξ_a := ζ_a−θ; 𝔼ξ_a = 0, 𝔼ξ_a² = θ(1−θ), |ξ_a| ≤ 1. Then |g_0(x)|² = |θz+Σξ_aF_a|² = θ²|z|²+θ(1−θ)Σ|F_a|²+Δ with Σ|F_a|² = e°M and
Δ = 2θRe Σ_aξ_a⟨F_a,z⟩ + 2Σ_{a<b}ξ_aξ_bRe⟨F_a,F_b⟩ + Σ_a(ξ_a²−θ(1−θ))|F_a|² =: Δ_1+Δ_2+Δ_3.
𝔼Δ_1² ≤ 4θ²·θΣ_a|⟨F(a),z⟩|² ≤ 4θ³|z|² (by ΣF⊗F* = I). 𝔼Δ_2² ≤ 4θ²Σ_{a<b}|⟨F(a),F(b)⟩|² ≤ 2θ²Σ_a|F(a)|² ≤ 2θ²M (again by ΣF⊗F* = I). 𝔼Δ_3² ≤ Σ𝔼ξ_a⁴|F_a|⁴ ≤ θΣ|F(a)|² ≤ θM (by w_a ≤ 1). With ∫|z|²dμ ≤ M: 𝔼∫Δ² ≤ 3(4θ³+2θ²+θ)M ≤ 21θM. Divide by (θM)². ∎
*Role of M:* |g_0|² has mean of order θM and variance of order θM; without ΣF⊗F* = I (for instance if all F(a) were parallel) 𝔼Δ_2² could be of order θ²M². So f°, up to a small measure in size |f°|²/M, is determined by the random part of A° only when M ≫ θ^{−3}.

### 5.8 Lemma 5.4 (= second part of L9; true as stated)
*On Ω* there is no t > 0 with ν([t,H_1t]) ≥ 1/(4L).*
*Proof.* Suppose there is one.
**(a) The window.** The J_2 disjoint intervals (H^{−i}t/2,H^{−i+1}t/2], 1 ≤ i ≤ J_2, give s_1 = H^{−i}t/2 with ν((s_1,Hs_1]) ≤ 1/J_2 ≤ ε_2; the intervals (H^{i}H_1t,H^{i+1}H_1t], 0 ≤ i < J_2, give s_2 = H^iH_1t with ν((s_2,Hs_2]) ≤ ε_2. Put T := Hs_1 ≤ t/2. Then [t,H_1t] ⊂ (T,s_2], s_2 ≤ R_1T. Let A° := {a : T < ℓ(a) ≤ s_2}, f° := f^{(T,s_2]}, e° := ν((T,s_2]) ≥ 1/(4L), W° := ∫|f°|² = e°M ≥ M/(4L). By (5.1) #A° ≤ s_2 ≤ R_1T; |F(a)|² < M/T on A°; since s_2 ≥ M (levels are ≥ M), T ≥ M/R_1 ≥ 4LC_*. By (5.5) ∫_Z|f°|² ≤ 9ηM.
**(b) The random part.** Let ζ, g_0 be as in Lemma 5.3 and V := (|g_0|²/(θM)−(1−θ)e°)/θ. Then 𝔼∫|V−|f°|²/M|²dμ ≤ 21/(θ³M), 𝔼Σζ_a = θ#A°. By Markov (1/3+1/4 < 1) fix ζ such that S″ := {a ∈ A° : ζ_a = 1} has #S″ ≤ 4θ#A° and ∫|V−|f°|²/M|² ≤ 63/(θ³M). (ζ is auxiliary randomness for the fixed A, f; afterwards S″ is just one of the sets counted in Φ_{s′}.)
**(c) Rounding.** g̃_0 := Σ_{a∈S″}F̃(a)e_a, ẽ ∈ κℤ∩[0,1], |ẽ−e°| ≤ κ, Ṽ := (|g̃_0|²/(θM)−(1−θ)ẽ)/θ. Since ‖g̃_0−g_0‖_2 ≤ (κM)^{1/2}, ‖g_0‖_2 ≤ M^{1/2}: ∫||g̃_0|²−|g_0|²| ≤ 3κ^{1/2}M and ∫|Ṽ−V| ≤ 3κ^{1/2}θ^{−2}+κθ^{−1} ≤ 4κ^{1/2}θ^{−2}. So
∫|Ṽ−|f°|²/M|dμ ≤ 4κ^{1/2}θ^{−2}+(63/(θ³M))^{1/2} ≤ τω_0/2, and Exc := {|Ṽ−|f°|²/M| ≥ τ/2} has μ(Exc) ≤ ω_0.
**(d) The set Y := {Ṽ < τ}.** It is of type (II), determined by S″, F̃|_{S″}, ẽ. On Y∖Exc: |f°|²/M < 3τ/2. Points of Z with |f°|²/M < τ/2 outside Exc are in Y. So
μ(Y) ≥ μ(Z)−μ(Z∩{|f°|² ≥ τM/2})−μ(Exc) ≥ m−18η/τ−m/8 ≥ m/2, since 18η/τ = 576m/(1280L) ≤ m/8 (L ≥ 4).
(Again Z is used only to see that Y is large; Z itself is not coded.) So 1_Y ∈ Φ_{s′} with s′ := max(1,⌊4θ#A°⌋) ≤ n.
**(e) Contradiction.** For a ∈ A°: |F(a)|² < M/T ≤ 4LW°/T ≤ W°/(C_*s′), because s′ ≤ T/(4LC_*): this is clear if s′ = 1, and otherwise s′ ≤ 4θR_1T = T/(4LC_*). By L6(b) for φ = 1_Y, g = f°: ∫_Y|f°|² ≥ c_*W°. On the other hand by (d) and (Λ2)
∫_Y|f°|² ≤ (3τ/2)M+∫_{Exc}|f°|² ≤ (3c_*/(64L))·4LW°+(c_*/4)W° = (3/16+1/4)c_*W° < c_*W°. ∎

### 5.9 Claim B3: PROVED
Lemmas 5.2 and 5.4 contradict each other. So on Ω*, if ‖f‖_q ≤ B‖f‖_2 on L²_A, there is no pair (Z,U) with the M and ϵ of 5.2. P(Ω*) ≥ 1−2/n−4n^{−2}, M and ϵ depend only on p, m, q, B. ∎

**Remarks.** (1) The case distinction is complete: either ν([t,H_1t]) < 1/(4L) for all t (§5.6) or not (§5.8). (2) What is needed from the Λ(q) hypothesis is only (Λ1), (Λ2), i.e. uniform integrability of |g|²/∫|g|² for vector-valued g. (3) L6(b) is applied to f° although S″ ⊂ A° is a part of the spectrum of f°: no independence is needed, because L6(b) holds simultaneously for all g and for all members of the deterministic family. (4) Where M must be large: v_0 ≤ (η/64)M in L7; M ≥ 4LC_*R_1 (so that T ≥ 4LC_*); M ≫ θ^{−3}(τω_0)^{−2} in 5.8(c).

## 6. L10 (from the dimension bound to one function)

**Lemma 6.1 (= L10; true, and the Λ(q) hypothesis is superfluous: c depends only on m, M, ϵ).** Let m ∈ (0,1], M ∈ ℕ, ϵ ∈ (0,1]. There is c = c(m,M,ϵ) > 0 such that: if A ⊂ ℤ is finite and there is no pair (Z,U), μ(Z) ≥ m/2, U ⊂ L²_A, dim U = M, ∫_Z|f|² ≤ ϵ‖f‖_2² on U, then ∫_E|f|² ≥ c‖f‖_2² for all f ∈ L²_A and all E with μ(E) ≥ m.

*Notation.* For a subspace V ⊂ L²_A, dim V = k ≥ 1, with orthonormal basis f_1,…,f_k: P_V = orthogonal projection of L²(𝕋) onto V; S_V(x) := Σ|f_j(x)|² = max{|f(x)|² : f ∈ V, ‖f‖_2 ≤ 1}. V_y := {f(·+y) : f ∈ V} ⊂ L²_A (translation invariance of L²_A), S_{V_y}(x) = S_V(x+y), D(y) := ‖P_V−P_{V_y}‖. y ↦ P_{V_y} is norm continuous (the f_j are trigonometric polynomials), D(0) = 0.
*Constants.* ω := m/(4M), t := t_M(m/2) ∈ (0,1] (Lemma 3.3), I := ⌈2/ω⌉; for λ ∈ (0,1]: Λ(λ) := 2+20M/(λω), 𝒢(λ) := λtΛ(λ)^{−I}/245.

**Step lemma.** *Let 1 ≤ k < M, λ ∈ (0,1], dim V = k, μ{S_V ≤ 𝒢(λ)} ≥ m/2. Then there is V′ ⊂ L²_A, dim V′ = k+1, with μ{S_{V′} ≤ λ} ≥ μ{S_V ≤ 𝒢(λ)}−ω.*
*Proof.* λ_i := Λ(λ)^i𝒢(λ), γ_i := (5λ_i/λ)^{1/2}, Z_i := {S_V ≤ λ_i}, 0 ≤ i ≤ I. Then λ_I = λt/245, so γ_i ≤ γ_I = √t/7 ≤ 1/7, and λ_i^{1/2} ≤ γ_i. The Z_i increase, so for some i < I: μ(Z_{i+1}∖Z_i) ≤ 1/I ≤ ω/2. Fix this i and write Z = Z_i, γ = γ_i.
**(a) D(y) ≥ γ for some y.** Suppose D(y) < γ for all y. P̄ := ∫P_{V_y}dμ(y) commutes with translations, so P̄e_r = π_re_r; and ‖P̄−P_V‖ ≤ γ. As ‖(P_V−π_r)e_r‖ = ‖(P_V−P̄)e_r‖ ≤ γ and P_V is an orthogonal projection, π_r is within γ of 0 or of 1. Let P_0 be the projection onto span{e_r : π_r ≥ 1−γ}. Then ‖P̄−P_0‖ ≤ γ, ‖P_V−P_0‖ ≤ 2γ < 1, so rank P_0 = k ≤ M. Take f ∈ V, ‖f‖_2 = 1, g := P_0f: at most M terms, ‖g‖_2 ≥ 1−2γ ≥ 1/2. Since |f|² ≤ S_V ≤ λ_i on Z,
√t/2 ≤ (∫_Z|g|²)^{1/2} ≤ λ_i^{1/2}+2γ ≤ 3γ ≤ 3√t/7 < √t/2 (left: Lemma 3.3, μ(Z) ≥ m/2), a contradiction.
**(b) Small loss.** By continuity there is y with D(y) = γ exactly. Z−y = {S_{V_y} ≤ λ_i}. Let h_j := f_j−P_{V_y}f_j = (P_V−P_{V_y})f_j, ‖h_j‖_2 ≤ γ. With the reproducing kernel k_x ∈ V_y of V_y, ‖k_x‖² = S_{V_y}(x), Bessel gives Σ_j|P_{V_y}f_j(x)|² = Σ_j|⟨f_j,k_x⟩|² ≤ S_{V_y}(x). So on Z−y: S_V ≤ 2λ_i+2Σ_j|h_j|². If moreover x ∉ Z_{i+1}, then S_V(x) > λ_{i+1} = 2λ_i+20Mλ_i/(λω) = 2λ_i+4Mγ²/ω, so Σ_j|h_j(x)|² > 2Mγ²/ω; by Chebyshev this set has measure ≤ kγ²·ω/(2Mγ²) ≤ ω/2. Hence μ((Z−y)∖Z) ≤ ω/2+μ(Z_{i+1}∖Z_i) ≤ ω and μ(Z∩(Z−y)) ≥ μ(Z)−ω ≥ μ(Z_0)−ω.
**(c) New dimension.** For orthogonal projections ‖P−P′‖ = max(‖(1−P)P′‖,‖(1−P′)P‖), because (P−P′)² = P(1−P′)P+(1−P)P′(1−P) is block diagonal. So with (V_1,V_2) = (V,V_y) or (V_y,V) there is f ∈ V_2, ‖f‖_2 = 1, with g := f−P_{V_1}f of norm γ. V′ := V_1⊕ℂg ⊂ L²_A has dimension k+1 and S_{V′} = S_{V_1}+|g|²/γ². On Z∩(Z−y) both S_{V_1}, S_{V_2} are ≤ λ_i, so |f|² ≤ λ_i, |P_{V_1}f|² ≤ λ_i, |g|² ≤ 4λ_i and S_{V′} ≤ λ_i+4λ_i/γ² ≤ 5λ_i/γ² = λ. ∎

*Proof of Lemma 6.1.* λ^{(M)} := ϵ, λ^{(k)} := 𝒢(λ^{(k+1)}) (k = M−1,…,1), c := ωλ^{(1)}. Suppose f ∈ L²_A, ‖f‖_2 = 1, μ(E) ≥ m, ∫_E|f|² < c. V := ℂf has S_V = |f|² and μ{S_V ≤ λ^{(1)}} ≥ m−c/λ^{(1)} = m−ω. Apply the step lemma M−1 times: after k−1 steps dim = k and μ{S ≤ λ^{(k)}} ≥ m−kω ≥ 3m/4. So there is U ⊂ L²_A, dim U = M, Z := {S_U ≤ ϵ}, μ(Z) ≥ 3m/4 ≥ m/2, and ∫_Z|f|² ≤ ∫_ZS_U‖f‖_2² ≤ ϵ‖f‖_2² on U. This was excluded. ∎

*Why the chain of levels is needed:* λ_i ≪ γ_i² (new dimension, (c)) and γ_i² ≪ λ_{i+1} (small loss, (b)) are both required; the pigeonhole over i makes them compatible. The common ratio Λ(λ) depends only on the target λ, m, M, so there is no circle.

## 7. Claims B1 and B2

**Claim B1: PROVED (for all A_n with (R); it uses B3, L10, Lemma 3.3 and B5 in the form proved in §8).**
*Proof.* Let q > 2, B ≥ 1 be the numbers of B5 (they depend only on p). For j = 0,1,2,… let m_j := 2^{−j}. B3 for (p, m_j/2, q, B) gives M_j, ϵ_j; Lemma 6.1 for (m_j,M_j,min(ϵ_j,1)) gives c_j ∈ (0,1]. All of them depend only on p and j. If A_n satisfies the inequality of B5 and the conclusion of B3 for m_j/2, then ("no pair with μ(Z) ≥ m_j/2") Lemma 6.1 gives
(7.1)_j ∫_E|P|² ≥ c_j‖P‖_2² for all P ∈ L²_{A_n} and all E with μ(E) ≥ m_j.
Let π_j(n) be the supremum, over all random sets A_n ⊂ [n] with (R), of the probability that (7.1)_j fails. By B5 and B3 (whose o(1) do not depend on the distribution) π_j(n) → 0 as n → ∞, for each fixed j.
*One function F for all E.* Let J(n) be the largest J ∈ {0,…,n} with Σ_{j≤J}π_j(n′) ≤ 2^{−J} for all n′ ≥ n (J(n) := −1 if there is none). For fixed J the condition holds for all large n, so J(n) → ∞. Hence for every j the set {n : J(n) < j} is finite, and
F(x) := min({c_j}∪{t_n(2^{−j}) : n ∈ ℕ, J(n) < j}) > 0 for x ∈ [2^{−j},2^{−j+1})∩(0,1], j = 0,1,2,…
is a function (0,1] → (0,1] that depends only on p. With probability ≥ 1−2^{−J(n)} → 1 the inequalities (7.1)_j hold for all j ≤ J(n). Then let P ∈ L²_{A_n} and μ(E) ∈ [2^{−j},2^{−j+1}). If j ≤ J(n), use (7.1)_j. If j > J(n), P has at most n terms and ∫_E|P|² ≥ t_n(μ(E))‖P‖_2² ≥ t_n(2^{−j})‖P‖_2² ≥ F(μ(E))‖P‖_2². ∎
(E may depend on A_n and P: (7.1)_j is a statement about all E at once. The dependence was removed in 5.4 and 5.6–5.8; in Lemma 6.1 A is a fixed finite set and nothing is random.)

**Claim B2: PROVED.**
*(R) for exactly N = ⌊n^p⌋ elements.* 1 ≤ N ≤ n. For #S = k ≤ N: P(S ⊂ A_n) = Π_{i<k}(N−i)/(n−i) ≤ (N/n)^k ≤ n^{−(1−p)k}, because (N−i)/(n−i) ≤ N/n; for k > N the probability is 0.
*Large n.* By B1 there is n_1 = n_1(p) such that for n ≥ n_1 the event of B1 has probability ≥ 0.99.
*Small n.* For n < n_1 every P ∈ L²_{A_n} has at most N ≤ n_1 terms, so ∫_E|P|²dμ ≥ t_{n_1}(μ(E))‖P‖_2² for every value of A_n (probability 1).
*From 𝕋 to [0,2π].* For measurable E ⊂ [0,2π] let E′ = {x ∈ [0,1) : 2πx ∈ E}; μ(E′) = |E|/(2π). If P(t) = Σ_{a∈A_n}c_ae^{iat}, then P(2πx) = Σc_ae_a(x) and ∫_E|P(t)|²dt = 2π∫_{E′}|P(2πx)|²dμ(x), the same factor 2π for E = [0,2π]. So B2 holds with
F_p(y) := min(F(y/2π), t_{n_1}(y/2π)), y ∈ (0,2π]. ∎

**More precisely:** for the function F_p the failure probability is 0 for n < n_1 and ≤ 2^{−J(n)} → 0 for n ≥ n_1; 0.99 may be replaced by any number < 1 (with n_1, hence F_p, depending on it).

## 8. L11 and claim B5 (for all A_n with (R); no quotation of Bourgain's theorem is needed)

**Lemma 8.1 (= L11, with the better exponent 1/5).** There is C_7 = C_7(p) such that for n ≥ n_0, with probability ≥ 1−1/n: for all S ⊂ A, σ = #S ≥ 1, |c_a| ≤ 1, P = Σ_{a∈S}c_ae_a and 1 ≤ T ≤ n^{β/3}: ∫_{|P|²≥Tσ}|P|²dμ ≤ C_7T^{−1/5}σ.

*Proof.* c_θ := β/1024, C_8 := max(1/c_θ, 96/β, (5760·256·c_θ^{−2})^{1/5}), C_7 := 2C_8. By monotonicity in T it suffices to prove the bound ασ, α := C_8T^{−1/5}, for T = 2^i ≤ n^{β/3} (lost factor 2^{1/5}). Fix σ ∈ [n] and such a T. If α > 1 the bound is trivial (∫|P|² ≤ σ). If T > σ, the set is empty (|P| ≤ σ). So let α ≤ 1, T ≤ σ; then ασ ≥ C_8σ^{4/5} ≥ C_8 and α³σ ≥ C_8³σ^{2/5} ≥ 1.
Put λ = (Tσ)^{1/2}, Φ(z) = χ(|z|/λ)z, χ(r) = min(1,max(0,2r−1)). Then Φ(z) = 0 for |z| ≤ λ/2, Φ(z) = z for |z| ≥ λ, |Φ(z)−Φ(z′)| ≤ 3|z−z′|.
**Large coefficients.** Suppose ∫_{|P|≥λ}|P|² > ασ for some S ⊂ A, #S = σ, and (c_a). h := Φ∘P, α_1 := σ^{−1}∫hP̄ = σ^{−1}∫χ|P|² ∈ (α,1]; ‖h‖_2² = ∫χ²|P|² ≤ α_1σ, and α_1σ = Σ_{a∈S}ĥ(a)c̄_a ≤ Σ_S|ĥ(a)|. For B := {a ∈ S : |ĥ(a)| ≥ α_1/2}: Σ_B|ĥ(a)| ≥ α_1σ/2, so #B ≥ α_1σ/4 ≥ ασ/4, and |ĥ| ≥ α/2 on B.
**Sampling.** θ := c_θα; θσ ≥ c_θC_8 ≥ 1. ζ_a independent with mean θ, P′ := θ^{−1}Σ_{a∈S}ζ_ac_ae_a, Y := P′−P = Σ(ζ_a/θ−1)c_ae_a. For every x: 𝔼|Y|² ≤ σ/θ and 𝔼|Y|⁴ ≤ 3(σ/θ)²+σ/θ³ ≤ 4σ²/θ² (in the fourth moment only terms survive in which every index occurs at least twice; 𝔼(ζ_a/θ−1)² ≤ 1/θ, 𝔼(ζ_a/θ−1)⁴ ≤ 1/θ³; θσ ≥ 1). If Φ(P′(x)) ≠ Φ(P(x)), then |P(x)| ≥ λ/4, or |P(x)| < λ/4, |P′(x)| > λ/2 and so |Y(x)| > λ/4. Hence
𝔼‖Φ(P′)−h‖_2² ≤ 9(μ{|P| ≥ λ/4}·σ/θ+(16/λ²)·4σ²/θ²) ≤ 9(16σ/(Tθ)+64σ/(Tθ²)) ≤ 720σ/(Tθ²).
Fix ζ with #S″ ≤ 4θσ, S″ = {ζ_a = 1}, and ‖Φ(P′)−h‖_2² ≤ 2880σ/(Tθ²).
**Code.** For a ∈ S″ take c̃_a in a fixed 1/n-net (≤ (3n/θ)² points) of the disc |z| ≤ 1/θ, |c̃_a−c_a/θ| ≤ 1/n; P̃ := Σ_{S″}c̃_ae_a, h̃ := Φ(P̃). ‖P̃−P′‖_2² ≤ #S″/n² ≤ 1/n, so
‖h̃−h‖_2² ≤ 5760σ/(Tθ²)+18/n ≤ α³σ/256+α³σ/256 = α³σ/128, because Tα⁵ = C_8⁵ ≥ 5760·256c_θ^{−2} and α³σ ≥ 1 (n ≥ 4608).
So |(h̃−h)^(b)| ≥ α/4 for at most 16α^{−2}·α³σ/128 = ασ/8 numbers b, and D := {b ∈ ℤ : |(h̃)^(b)| ≥ α/4} satisfies
#(A∩D) ≥ ασ/4−ασ/8 = ασ/8, #D ≤ 16‖h̃‖_2²/α² ≤ 20σ/α² = 160α^{−3}·(ασ/8).
**Count.** 160α^{−3} ≤ 160T^{3/5} ≤ 160n^{β/5}. (CF): for a fixed code the probability is ≤ (160e·n^{β/5−β})^{ασ/8} ≤ n^{−βασ/16} for n ≥ n_0. Codes: ≤ n^{8θσ}(3n/θ)^{8θσ} ≤ n^{20θσ} (since 1/θ ≤ (1024/β)n^{β/15}, (3n/θ)² ≤ n³), and 20θσ = 20c_θασ ≤ βασ/32. So the probability for (σ,T) is ≤ n^{−βασ/32} ≤ n^{−βC_8/32} ≤ n^{−3}; there are ≤ n² pairs (σ,T). ∎

**Corollary 8.2 (flat functions).** Let κ_0 := β/15, q_2 := 2+2κ_0. On the event of Lemma 8.1: ‖u‖_{q_2} ≤ C_9 = C_9(p) for all real σ ≥ 1, u ∈ 𝓕_1(σ).
*Proof.* P := σ^{1/2}u has σ_1 ≤ σ terms (let σ_1 ≥ 1) and |c_a| ≤ 1. Let T_* be the largest power of 2 with T_* ≤ n^{β/3}, so T_* ≥ n^{β/3}/2. Split |P|^{q_2} = |P|²|P|^{2κ_0} according to |P|² < σ_1; 2^iσ_1 ≤ |P|² < 2^{i+1}σ_1 (2^i < T_*); |P|² ≥ T_*σ_1 (here use |P|² ≤ σ_1²):
∫|P|^{q_2} ≤ σ_1^{1+κ_0}+Σ_i(2^{i+1}σ_1)^{κ_0}C_72^{−i/5}σ_1+σ_1^{2κ_0}C_7T_*^{−1/5}σ_1 ≤ σ_1^{1+κ_0}(1+2C_7Σ_i2^{−2i/15}+2C_7),
because κ_0 ≤ 1/15 and σ_1^{κ_0}T_*^{−1/5} ≤ 2n^{κ_0−β/15} = 2. So ‖u‖_{q_2} = σ^{−1/2}‖P‖_{q_2} ≤ C_9(σ_1/σ)^{1/2} ≤ C_9. ∎

**Lemma 8.3 (separated scales are almost orthogonal to functions of low complexity).** There is L_1 = L_1(p) such that for n ≥ n_0, σ ≥ 1, j ≥ L_1, 2^j ≤ 4n, σ′ = 2^jσ and every deterministic family 𝓗 of at most n^{20σ} functions h ∈ L²(𝕋), ‖h‖_2 ≤ 1, with probability ≥ 1−n^{−20}: |∫hv̄dμ| ≤ 2^{−βj/8} for all h ∈ 𝓗, v ∈ 𝓕_1(σ′).
*Proof.* τ := 2^{−βj/8}. If it fails for h, then by (E1) #(A∩D_h) ≥ τ²σ′/4 for D_h := {b ∈ ℤ : |ĥ(b)| ≥ (τ/2)σ′^{−1/2}}, #D_h ≤ 4σ′/τ² = 16τ^{−4}(τ²σ′/4), 16τ^{−4} ≤ 32n^{β/2}. (CF): probability ≤ (32e·n^{−β/2})^{τ²σ′/4} ≤ n^{−βτ²σ′/16} ≤ n^{−(β/16)2^{3j/4}σ} ≤ n^{−40σ} if L_1 is chosen with (β/16)2^{3L_1/4} ≥ 40. Sum over 𝓗. ∎

**Elementary inequalities.** 2 < q < 3, u(z) := |z|^{q−2}z, z,w ∈ ℂ:
(8.1) |z+w|^q ≤ |z|^q+q Re(u(z)w̄)+3(|z|^{q−2}|w|²+|w|^q); (8.2) |u(z+w)−u(z)| ≤ 2|w|(|z|+|w|)^{q−2}.
*Proof.* ψ(s) = |z+sw|^q is C², ψ′(0) = q Re(u(z)w̄), |ψ″(s)| ≤ q(q−1)|z+sw|^{q−2}|w|² ≤ 6(|z|^{q−2}+|w|^{q−2})|w|²; |(d/ds)u(z+sw)| ≤ (q−1)|z+sw|^{q−2}|w|. ∎

**Proposition 8.4 (= B5: PROVED for all A_n with (R)).** Let q := 4q_2/(q_2+2) = 2+2β/(30+β). There is B = B(p) such that for n ≥ n_0(p), with probability ≥ 1−2/n: ‖f‖_q ≤ B‖f‖_2 for all f ∈ L²_A.

*Proof.* Note 2 < q < q_2 < 3 and 1/2 = 1/q_2+(q−2)/q.
**Families.** For 2^k ≤ 4n let 𝓗_k be the set of all U/‖U‖_2, U = u(G_1+G_2)−u(G_1) ≠ 0, G_i = Σ_{a∈S_i}g_ae_a, S_1,S_2 ⊂ [n] disjoint, #S_1+#S_2 ≤ 2^{k+1}, g_a ∈ n^{−4}(ℤ+iℤ) with real and imaginary part in [−2,2]. #𝓗_k ≤ (1+2n(4n⁴+1)²)^{2^{k+1}} ≤ n^{20·2^k}. By Lemma 8.3 (σ = 2^k, at most n pairs (k,j)) and Lemma 8.1, with probability ≥ 1−1/n−n^{−19} the conclusions of Lemma 8.1 and of Lemma 8.3 for all 𝓗_k and all admissible j hold. Assume this. Let f = Σ_{a∈A}c_ae_a, ‖f‖_2 = 1.
**Blocks.** Lemma 2.1 (M = 1, σ_0 = 1): f = Σ_kα_kf_k, f_k ∈ 𝓕_1(2^k), Σα_k² ≤ 5. Fix a residue class mod L_1, let k(1) < k(2) < … be its elements ≤ k_1, a_i := α_{k(i)}, φ_i := f_{k(i)}, F_0 := 0, F_i := F_{i−1}+a_iφ_i, X := max(1,max_i‖F_i‖_q). By Cor. 8.2 ‖φ_i‖_q ≤ ‖φ_i‖_{q_2} ≤ C_9 (C_9 ≥ 1). (8.1) with z = F_{i−1}, w = a_iφ_i and Hölder (∫|F|^{q−2}|φ|² ≤ ‖F‖_q^{q−2}‖φ‖_q²) give, with C_10 = 3(C_9²+√5C_9³),
(8.3) ‖F_i‖_q^q ≤ ‖F_{i−1}‖_q^q+q a_i|∫u(F_{i−1})φ̄_i|+C_10a_i²X^{q−2}.
**Linear terms.** u(F_{i−1}) = Σ_{l<i}U_l, U_l := u(F_l)−u(F_{l−1}). By (8.2), as a_l|φ_l| = |F_l−F_{l−1}|: |U_l| ≤ 2a_l|φ_l|(2|F_{l−1}|+|F_l|)^{q−2}, so by Hölder with 1/2 = 1/q_2+(q−2)/q: ‖U_l‖_2 ≤ 2a_lC_9(3X)^{q−2} ≤ 6C_9a_lX^{q−2}.
Let F̃_l be F_l with all coefficients rounded to the nearest point of n^{−4}(ℤ+iℤ). Then ‖F̃_l−F_l‖_∞ ≤ n^{−3}, |F_l| ≤ n^{1/2}, so by (8.2) ‖u(F̃_l)−u(F_l)‖_∞ ≤ 2n^{−3}(n^{1/2}+1)^{q−2} ≤ n^{−2}. Ũ_l := u(F̃_l)−u(F̃_{l−1}) differs from U_l by ≤ 2n^{−2}, and Ũ_l = 0 or Ũ_l/‖Ũ_l‖_2 ∈ 𝓗_{k(l)}, because Σ_{l′≤l}2^{k(l′)} ≤ 2^{k(l)+1}. For l < i we have k(i)−k(l) = L_1(i−l) ≥ L_1, so by Lemma 8.3
|∫U_lφ̄_i| ≤ 2^{−βL_1(i−l)/8}‖Ũ_l‖_2+2n^{−2} ≤ 2^{−β(i−l)/8}·6C_9a_lX^{q−2}+4n^{−2}.
Hence Σ_ia_i|∫u(F_{i−1})φ̄_i| ≤ 6C_9X^{q−2}Σ_{d≥1}2^{−βd/8}Σ_ia_ia_{i−d}+√5·n·4n^{−2} ≤ C_11X^{q−2}+1, C_11 := 30C_9/(2^{β/8}−1).
**End.** Sum (8.3): ‖F_i‖_q^q ≤ q(C_11X^{q−2}+1)+5C_10X^{q−2} ≤ C_12X^{q−2} for all i, C_12 := 3C_11+3+5C_10. So X = 1 or X² ≤ C_12; X ≤ C_12^{1/2}. Adding the L_1 residue classes, ‖f‖_q ≤ L_1C_12^{1/2} =: B. ∎

**On the literature.** For uniformly distributed sets a much stronger statement is Bourgain's theorem (Acta Math. 162 (1989), 227–245, Theorem 1): for every q₀ > 2 a generic set of ⌊n^{2/q₀}⌋ elements of {1,…,n} has Λ(q₀)-constant ≤ C(q₀). We do not use it: Prop. 8.4 gives a small q−2 = 2β/(30+β), but for every A_n with (R) and with probability ≥ 1−2/n. Hence B1 and B2 are obtained in the full form stated.

## 9. Special questions, order of all constants, changes to the statements

**9.1 Logical order.** L4 → L5. L1, L2, L3, L5 → L6 → B4. L6 → L7, L8, L9 → B3. L11 → B5. B5, B3, L10, L3 → B1 → B2. No step uses a later one.

**9.2 Order of the constants in B1 (one value m = m_j = 2^{−j}).** β, v_0; then (B5) c_θ, C_8, C_7, κ_0, q_2, C_9, L_1, q, B; then B3 is used with m/2, so L6(b) is used with m/4: c_1 = c_1(m/4), the L5-constants (L, δ_1, θ, ρ, ε, κ, c_2, C) for the parameter c_1/44 and M = 1, N, D, C_*, c_*; then c′, L, η, δ = ε_2 = η/64, the L5-constants for δ/4, C_δ, H; then J_1, H_1, J_2, R_1; then θ, τ, ω_0; **then M**; then κ, ϵ; then n_0. Finally (L10) ω, t, Λ(·), 𝒢(·), c_j. The only delicate point is that everything before M must not depend on M; this is guaranteed because in L5 the number M occurs only in the number (3/κ)^{2M} of rounded coefficient values, which is absorbed by n ≥ n_0(M).

**9.3 Where the dependence of E and Z on A and P is removed.** No union bound over E or Z is made anywhere.
(1) L10 is deterministic: A is fixed, E enters only through {S_V ≤ λ}, and the hypothesis "no pair (Z,U)" speaks about all Z.
(2) L7: ∫_Z|⟨f^{high},u⟩|² ≤ ∫_𝕋|⟨f^{high},u⟩|², and u comes from a deterministic family with ≤ n^{3s} members.
(3) L8, L9: Z is only used to see that a set Y from a deterministic family has measure ≥ m/2.

**9.4 Vector-valued functions, ΣF(a)⊗F(a)* = I, large M.** The identity is used (i) in L6(a): the structured part is ≤ v_0∫|u|² ≤ v_0, a bounded number and not a multiple of M, so it is ≤ (η/64)M for large M; (ii) in the sampling lemma, for 𝔼Δ_1² and 𝔼Δ_2²; (iii) for w_a ≤ 1. In L6(b) one must not apply L5 to φ_2·I_M, because ‖φ_2I_M‖_HS = √M|φ_2|; the scalar case M = 1 together with Grothendieck's inequality gives constants (and n_0) independent of M. In L9 the density θ of the sample is chosen before M; then the error 21/(θM) is made small by M.

**9.5 p ≥ ½.** The naive code (whole spectrum of u, #S elements) costs n^{(1−β)#S} and is useless for near scales if β ≤ ½. In Lemma 2.3 the code is a random part of S with ≤ 4θσ elements; in Lemma 8.1 (σ = #S) and in 5.8 the same device is used. In the far scales (Lemma 2.2, Lemma 8.3) the longer function has 2^j ≥ 2^{L_0} times more elements, so the shorter one may be coded completely.

**9.6 Small n, exact number of elements, [0,2π].** See §7 (proof of B2): (R) holds for the uniform distribution on subsets with exactly ⌊n^p⌋ elements for every n ≥ 1; for n < n_1(p) the deterministic bound t_{n_1} is used, for every A_n; the substitution t = 2πx multiplies both sides by 2π.

**9.7 Changes to the statements of the level 2 file.** None of the statements L1–L11, B1–B5 was found to be false.
- L4: holds with n^{−βρK/8}, for all real K > 0, ε_0² = βρ/144.
- L8: the wording is imprecise. After the gaps are removed the windows have energy ≥ M/(4L), and after rounding the L disjoint sets have measure ≥ c′/2; L ≥ 4/c′ is enough. Precise form: Lemma 5.2.
- L9: the sentence "determined, up to a small measure, by a random part" is made precise in 5.8 (b)–(d).
- L10: the hypothesis ‖f‖_q ≤ B‖f‖_2 is not needed; c depends only on m, M, ϵ.
- L11: holds with T^{−1/5} instead of T^{−1/13}.
- B5: proved for all A_n with (R), q = 2+2β/(30+β), probability ≥ 1−2/n; Bourgain's theorem is not used.
- B1–B4: proved exactly as stated.

**9.8 What is quoted, what was not done.** Quoted without proof: only standard facts (Parseval, Bessel, Hölder, Markov, volume bound for κ-nets, duality of compact abelian groups, a nonzero trigonometric polynomial on a torus vanishes only on a null set). L3 and Grothendieck's inequality are proved here (they may be quoted instead). F and F_p are not explicit in this form (Lemma 3.3 is a compactness argument; with the explicit t_v(m) from Nazarov's Theorem 1.4, see §3, the numbers c_j are explicit, with very small values). No search for novelty was made. Numerical checks (elementary constants only): (8.1), (8.2), the Lipschitz constant 3 of Φ, 5e^{−4} < 0.303², the constant 21 of L9 on random orthonormal systems, the projection identity in §6, the kernel of L2 for two sets Q; no contradiction. The level is 2 (the statements of the key lemmas were known to me; proofs, L10 without Λ(q), Lemma 8.3 and Prop. 8.4 are my own).
