Curated by Paata Ivanisvili

# N233 (Nazarov's unsolved problem 5): the answer is yes for every p < 1. Constructor B

Problem N233 (W001-Q5). Started Tuesday 29 December 2026, 3:52 PM PT; complete text 4:52 PM PT; later changes: see the log at the end. Mechanism: probability (union bounds after random sampling), suprema over the unit ball of coefficients.

**Status: PROVED (complete proof in this file, not yet checked by anybody else).** For every p ∈ (0,1) there is a function F > 0, independent of n, such that with probability tending to 1 the inequality ∫_E|P|² ≥ F(|E|)∫|P|² holds for all polynomials P with spectrum in A_n and all measurable E of positive measure, which may depend on A_n and P. This answers the question of the sheet (½ < p < 1, probability 0.99) positively; there is no restriction on the number of terms of P. F is not explicit (the last step is a compactness argument). Not claimed: any explicit or sharp F, infinite random sets, anything about general Λ(q) sets (problem N127) or unions of two Zygmund-lacunary sets (N132).

## 1. Claims

Notation: 𝕋 = ℝ/ℤ, μ = Lebesgue measure on 𝕋, [n] = {1,…,n}, e_r(x) = e^{2πirx}; L²_A = space of trigonometric polynomials with spectrum in the finite set A ⊂ ℤ; ‖·‖_q = norm of L^q(𝕋,μ). For p ∈ (0,1), **A_n is a random subset of [n] with P(S ⊂ A_n) ≤ n^{−(1−p)#S} for all S ⊂ [n]**. This holds if A_n is uniformly distributed among the subsets with ⌊n^p⌋ elements, and if the events a ∈ A_n (a ≤ n) are independent with probability n^{p−1}.

> **Theorem 1.** Let p ∈ (0,1). There is F: (0,1] → (0,1], depending only on p, such that with probability tending to 1 as n → ∞: ∫_E|P|²dμ ≥ F(μ(E))∫_𝕋|P|²dμ for all P ∈ L²_{A_n} and all measurable E ⊂ 𝕋 with μ(E) > 0.
>
> **Corollary (Nazarov's question).** For p ∈ (0,1) there is F_p: (0,2π] → (0,∞) such that for every n ∈ ℕ, if A_n is uniformly distributed among the subsets of {1,…,n} with ⌊n^p⌋ elements, then with probability at least 0.99: ∫_E|P(t)|²dt ≥ F_p(|E|)∫_0^{2π}|P(t)|²dt for all P(t) = Σ_{a∈A_n}c_ae^{iat} and all measurable E ⊂ [0,2π] with |E| > 0.
>
> **Theorem 2 (dimension bound).** Let p ∈ (0,1), m ∈ (0,1], q > 2, B ≥ 1. There are M ∈ ℕ and ϵ > 0 such that the probability of the following event tends to 0 as n → ∞: ‖f‖_q ≤ B‖f‖_2 for all f ∈ L²_{A_n}, and there are a measurable Z ⊂ 𝕋 with μ(Z) ≥ m and a linear space U ⊂ L²_{A_n} with dim U = M and ∫_Z|f|²dμ ≤ ϵ‖f‖_2² for all f ∈ U.
>
> **Theorem 3 (sets of low complexity).** Let p ∈ (0,1), m ∈ (0,1]. There are c > 0 and C ≥ 1 such that the following holds. For each n and each integer s, 1 ≤ s ≤ n, let Φ_{n,s} be a deterministic family of at most n^s measurable functions φ: 𝕋 → [0,1] with ∫φdμ ≥ m. With probability tending to 1 as n → ∞: ∫φ|f|²dμ ≥ c‖f‖_2² for all s, all φ ∈ Φ_{n,s} and all f ∈ L²_{A_n} with |f̂(a)|² ≤ ‖f‖_2²/(Cs) for all a.
>
> **Theorem 4 (weak form of Bourgain's Λ(q) theorem, short proof).** Let p ∈ (0,1). There are q > 2 and B ≥ 1, depending only on p, such that with probability tending to 1 as n → ∞: ‖f‖_q ≤ B‖f‖_2 for all f ∈ L²_{A_n}.

## 2. Claim ledger

| claim | tag | where | depends on |
|---|---|---|---|
| Lemma 1 (components), Lemma 2 (kernel) | [proved] | B | – |
| Lemma 3 (Turán's lemma) | [known: Nazarov 1993; a short proof exists] | B | – |
| Lemma 4 (few heavy rows for a fixed function) | [proved] | C | – |
| Proposition 5 (uniform part, main union bound) | [proved] | D | Lemma 4 |
| Proposition 6, Corollary 7 (functions of low complexity); Theorem 3 | [proved] | E | Lemmas 1–3, Prop. 5 |
| Theorem 2 (dimension bound) | [proved] | F | Cor. 7 |
| Theorem 4 (Λ(q) for one q > 2) | [proved; weaker than Bourgain 1989] | H | – |
| Proposition 10 (compactness, small shifts) | [proved; argument of targets/sidon-spectra-uniform] | G | Theorem 2 |
| Theorem 1, Corollary | [proved] | G | Theorems 2, 4, Prop. 10, Lemma 3 |
| explicit F | not claimed | – | – |

## 3. Idea of the proof

*(1) A set S′ that is correlated with S is determined by a small random part of S.* Let φ be a fixed bounded function with small Fourier coefficients, and suppose that ∫φu v̄ ≥ δ for two flat polynomials u, v with spectra S, S′ ⊂ A of about σ elements. The naive union bound over S fails for p > ½. But h = φ̂*û is well approximated at most points of S′ by the same expression for a random part S_0 ⊂ S with θσ elements; so A contains ≥ cδ²σ elements of a set B_0 of only O(σ) elements that is determined by S_0. This has probability n^{−(1−p)cδ²σ}, and there are only n^{O(θσ)} sets S_0. (S_0 is a "fingerprint", B_0 a "container", as in the container method for hypergraphs.) So with overwhelming probability n^{−cσ} of failure a fixed φ is not correlated with flat polynomials of level σ, and φ may be chosen from a family of n^{c′σ} functions. The large Fourier coefficients of φ are treated separately: modulo boundedly many elements they decompose A into clusters of at most 1/(1−p) elements, where Turán's lemma applies. Result: *sets that are determined by s elements of A cannot be zero sets of polynomials of level ≥ Cs* (Theorem 3).
*(2) Dimension bound.* Let an M-dimensional space U ⊂ L²_A vanish on Z. Order the frequencies by their weight in U. By (1), the parts of U of low and of high level are orthogonal in a strong sense, so they vanish on Z separately. If the energy of U is spread over many scales, each new scale makes the common zero set smaller by a fixed amount; this can happen only boundedly many times. If a positive part of the energy lives on one scale s, then, for large M, the zero set is already determined by a random part of θs frequencies (law of large numbers over an orthonormal basis of U: the noise of the sampling is constant up to O((θM)^{−1/2})), which contradicts (1).
*(3) From the dimension bound to the inequality:* compactness and small shifts, as for Sidon sets in `targets/sidon-spectra-uniform`.

# PROOFS

## A. Conventions and the random model

𝕋 = ℝ/ℤ with Lebesgue measure μ, e_r(x) = e^{2πirx}, [n] = {1,…,n}, #S = number of elements. ⟨v,w⟩ is the scalar product of ℂ^M (linear in v), |v| the norm; for u ∈ ℂ^M, u⊗u* is the operator w ↦ ⟨w,u⟩u; ‖·‖_HS and ‖·‖_op are the Hilbert–Schmidt and the operator norm. For vector- or operator-valued functions û(r) = ∫u(x)e_{−r}(x)dx, and Plancherel's formula holds for the norms |·| and ‖·‖_HS. L²_A is the space of trigonometric polynomials (t.p.) with spectrum in A.
Fix p ∈ (0,1) and put **β = 1−p**, **v_0 = ⌊1/β⌋**. A = A_n is a random subset of [n]. The only property used in Sections B–F is

(A.1) P(S ⊂ A) ≤ n^{−β#S} for every S ⊂ [n].

*Uniformly random sets with N = ⌊n^p⌋ elements:* for #S = k ≤ N, P(S ⊂ A) = ∏_{i<k}(N−i)/(n−i) ≤ (N/n)^k ≤ n^{−βk}. *Independent selectors with mean n^{p−1}:* equality.

**(A.2)** *Let W_b ∈ [0,ω] (b ∈ [n]), ΣW_b ≤ w, x > 0. Then P(Σ_{b∈A}W_b ≥ x) ≤ (e·w·n^{−β}/x)^{x/ω}.*
Proof. We may assume x > wn^{−β}. For λ > 0, by (A.1), 𝔼exp(λΣ_{b∈A}W_b) = 𝔼∏_b(1+1_{b∈A}(e^{λW_b}−1)) = Σ_{S⊂[n]}P(S⊂A)∏_{b∈S}(e^{λW_b}−1) ≤ ∏_b(1+n^{−β}(e^{λW_b}−1)) ≤ exp(n^{−β}w(e^{λω}−1)/ω), since e^{λW}−1 ≤ (W/ω)(e^{λω}−1) for 0 ≤ W ≤ ω. Take e^{λω} = x/(wn^{−β}) and use Markov's inequality. ∎

**(A.3)** The number of subsets of [n] with at most k elements is ≤ (n+1)^k ≤ n^{2k}. If B ⊂ ℤ, #B ≤ b, then P(#(A∩B) ≥ k) ≤ (eb/k)^k n^{−βk} for integers k ≥ 1 (there are at most (eb/k)^k subsets with k elements).

"For n ≥ n_0(…)" means: for all n larger than a number depending only on the parameters in brackets.

## B. The structured part: three lemmas

**Lemma 1 (components).** *For Q ⊂ ℤ∖{0}, Q = −Q, let G_Q be the graph on A in which a, a′ are joined iff a−a′ ∈ Q, and let X_Q be the union of its connected components with more than v_0 elements. For every N there is D(N,p) such that P(#X_Q ≤ D(N,p) for all symmetric Q with #Q ≤ N) ≥ 1−n^{−1} for n ≥ n_0(N,p).*
Proof. Let v = v_0+1; then βv > 1. All degrees of G_Q are ≤ N. *A component Δ with #Δ ≥ v contains at least #Δ/(v²N) pairwise disjoint connected sets with v elements:* take a maximal family Δ_1,…,Δ_k of such sets (k ≥ 1). The connected components of Δ∖⋃Δ_i have fewer than v elements, and each of them has a neighbour in ⋃Δ_i, which has at most kvN neighbours; so #Δ ≤ kv+kvN(v−1) ≤ kv²N.
Let k_0 = ⌈(N+2)/(βv−1)⌉ and D(N,p) = k_0v²N. If #X_Q > D(N,p), then A contains k_0 disjoint sets with v elements that are connected in the graph on [n] with the difference set Q. For given Q there are at most n(vN)^{v} such connected sets (choose one element, then successively a new element that differs from an earlier one by an element of Q). There are at most (n+1)^N sets Q∩[−n,n]. By (A.1) the probability is at most (n+1)^N(n(vN)^v)^{k_0}n^{−βvk_0} ≤ 2^N(vN)^{vk_0}n^{N−(βv−1)k_0} ≤ 2^N(vN)^{vk_0}n^{−2}. ∎

**Lemma 2 (kernel).** *Let Q ⊂ ℤ be finite, κ ∈ (0,1). There is a t.p. K ≥ 0 with ∫K = 1, 0 ≤ K̂ ≤ 1, K̂(r) ≥ 1−κ for r ∈ Q, and #{r : K̂(r) ≠ 0} ≤ N_1(#Q,κ), where N_1(·,κ) is nondecreasing.*
Proof. For integers L ≥ 0 let H_L = {Σ_{r∈Q}j_rr : j_r ∈ {0,…,L}}; #H_L ≤ (L+1)^{#Q}. There is L < L_1(#Q,κ) with #H_{L+1} ≤ (1+κ)#H_L, since otherwise #H_L ≥ (1+κ)^L for L ≤ L_1, which is false for large L_1 = L_1(#Q,κ) (nondecreasing in #Q). Put K = (#H_L)^{−1}|Σ_{h∈H_L}e_h|²; then K̂(r) = #(H_L∩(H_L+r))/#H_L. For r ∈ Q, H_L∪(H_L+r) ⊂ H_{L+1}, so #(H_L∩(H_L+r)) ≥ 2#H_L−#H_{L+1} ≥ (1−κ)#H_L. The number of frequencies is at most (#H_L)² ≤ (L_1+1)^{2#Q}. ∎

**Lemma 3 (Turán's lemma, qualitative form).** *There is a nondecreasing function t_v: (0,1] → (0,1] with ∫_E|P|² ≥ t_v(μ(E))‖P‖_2² for all t.p. P with at most v terms and all measurable E ⊂ 𝕋, μ(E) > 0.*
This is Nazarov's form of Turán's lemma [Naz93, Theorem 1.4]: ‖P‖_{L²(𝕋)} ≤ (C/μ(E))^{v−1/2}‖P‖_{L²(E)}. (A short proof of the qualitative statement: `targets/sidon-spectra-uniform/blind_reconstruction_A.md`, Lemma 1 and Section 10.)

## C. Rows

**Lemma 4.** *Let ρ ∈ (0,1). Put ω = βρ/8, θ = βρ/128, ε_0(ρ,p) = (θω/32)^{1/2}. Let (p_r)_{r∈ℤ} be fixed numbers with 0 ≤ p_r ≤ ε_0², Σp_r ≤ 1. Then for all integers K ≥ 1 and all n ≥ n_0(ρ,p)*
P(#{a ∈ A : Σ_{b∈A}p_{b−a} ≥ ρ} ≥ K) ≤ n^{−βρK/16}.

Proof. Suppose that a_1,…,a_K ∈ A are different and Σ_{b∈A}p_{b−a_i} ≥ ρ for all i. Let W(b) = Σ_{i≤K}p_{b−a_i}. Then W ≤ 1, Σ_{b∈ℤ}W(b) ≤ K and Σ_{b∈A}W(b) ≥ Kρ.

*Case (i): Σ_{b∈A, W(b)<ω}W(b) ≥ Kρ/2.* For fixed a_1,…,a_K (no condition on them) this has probability at most (2en^{−β}/ρ)^{Kρ/(2ω)} = (2en^{−β}/ρ)^{4K/β} ≤ n^{−2K} by (A.2), if n^{β/2} ≥ 2e/ρ. There are at most n^K sets {a_1,…,a_K} ⊂ [n]. So case (i) occurs for some a_1,…,a_K with probability at most n^{−K}.

*Case (ii): Σ_{b∈T}W(b) ≥ Kρ/2, where T = {b ∈ A : W(b) ≥ ω}.* Let ζ_1,…,ζ_K be auxiliary independent selectors with mean θ, S_0 = {a_i : ζ_i = 1}, W_0(b) = θ^{−1}Σ_iζ_ip_{b−a_i}. Then 𝔼_ζW_0(b) = W(b), Var W_0(b) ≤ θ^{−1}Σ_ip_{b−a_i}² ≤ θ^{−1}ε_0²W(b), so for b ∈ T
P_ζ(W_0(b) < W(b)/2) ≤ 4ε_0²/(θW(b)) ≤ 4ε_0²/(θω) = 1/8.
Hence 𝔼_ζΣ_{b∈T}W(b)1[W_0(b)<W(b)/2] ≤ (1/8)Σ_TW. By Markov's inequality we can fix the ζ_i such that #S_0 ≤ 4θK and T′ = {b ∈ T : W_0(b) ≥ W(b)/2} satisfies Σ_{T′}W ≥ (3/4)Σ_TW ≥ 3Kρ/8. Now:
 – T′ ⊂ B_0 := {b ∈ ℤ : W_0(b) ≥ ω/2}, and B_0 is determined by S_0; #B_0 ≤ (2/ω)ΣW_0(b) ≤ (2/ω)θ^{−1}#S_0 ≤ 8K/ω.
 – Let I = {i : Σ_{b∈T′}p_{b−a_i} ≥ ρ/8}. Since 3Kρ/8 ≤ Σ_iΣ_{b∈T′}p_{b−a_i} ≤ #I+Kρ/8, we have #I ≥ Kρ/4.
 – For i ∈ I, a_i ∈ R(T′) := {a ∈ [n] : Σ_{b∈T′}p_{b−a} ≥ ρ/8}, and #R(T′) ≤ 8#T′/ρ ≤ 64K/(ωρ).
So in case (ii) there are S_0 ⊂ [n] with #S_0 ≤ 4θK, T′ ⊂ B_0(S_0), and a set {a_i}_{i∈I} ⊂ R(T′) with at least Kρ/4 elements which is contained in A. There are at most n^{8θK} sets S_0, at most 2^{8K/ω} sets T′ for each S_0, at most 2^{64K/(ωρ)} subsets of R(T′). By (A.1) the probability is at most n^{8θK}2^{72K/(ωρ)}n^{−βρK/4} ≤ n^{−βρK/8} for n ≥ n_0(ρ,p), as 8θ = βρ/16. Altogether P ≤ n^{−K}+n^{−βρK/8} ≤ n^{−βρK/16} for n ≥ n_0(ρ,p). ∎

## D. The uniform part: the main union bound

**Proposition 5.** *For every δ ∈ (0,1) there are ε = ε(δ,p) ∈ (0,1) and C = C(δ,p) ≥ 1 such that for every M ∈ ℕ, n ≥ n_0(δ,p,M) and real s ≥ 1 the following holds. Let Ψ: 𝕋 → End(ℂ^M) be a fixed (deterministic) measurable function with ‖Ψ(x)‖_HS ≤ 1 for all x and ‖Ψ̂(r)‖_HS ≤ ε for all r ∈ ℤ. With probability at least 1−n^{−6s},*
(D.1) |∫⟨Ψu,v⟩dμ| ≤ δ *for all u = Σ_{a∈A}c_ae_a, v = Σ_{b∈A}d_be_b, c_a,d_b ∈ ℂ^M, with Σ|c_a|² ≤ 1, Σ|d_b|² ≤ 1, |c_a|² ≤ 1/(Cs), |d_b|² ≤ 1/(Cs).*
*(ε and C do not depend on M.)*

Proof. Let B(c,d) = ∫⟨Ψu,v⟩dμ = Σ_{a,b∈A}⟨Ψ̂(b−a)c_a,d_b⟩ and ‖c‖² = Σ|c_a|²; then |B(c,d)| ≤ ‖c‖‖d‖, because ‖Ψ(x)‖_op ≤ 1. Let p_r = ‖Ψ̂(r)‖_HS²; Σp_r = ∫‖Ψ‖_HS² ≤ 1. 𝔹 is the closed unit ball of ℂ^M; it has a τ-net with at most (1+2/τ)^{2M} elements.
*Constants.* C_1 = (96/β)^{1/2}; J = J(δ,p) ∈ ℕ with 28C_1·2^{−J/2} ≤ δ/8; δ_1 = δ/(16(2J+1)); C_3 = 8C_1²/δ_1²; θ = βδ_1²/288; ρ = θδ_1²/(512C_3); ε = ε_0(ρ,p) (Lemma 4); C_2 = max(C_3, 320/(βδ_1²)); C_4 = 160/(βρ); C is so large that C ≥ 256C_4/δ² and 12C_2/C+80C_1C^{−1/2} ≤ δ/8; c_1 = min(β/16, 1/(4M)). Let
X = {a ∈ A : Σ_{b∈A}p_{b−a} ≥ ρ} ∪ {b ∈ A : Σ_{a∈A}p_{b−a} ≥ ρ}.

**Step 1 (three events).** *With probability at least 1−n^{−6s}, for n ≥ n_0(δ,p,M): for all nonempty S,S′ ⊂ A, all c: S → 𝔹, d: S′ → 𝔹, with σ = #S, σ′ = #S′,*
(D.2) |B(c,d)| ≤ (C_1((min(σ,σ′)+s)/max(σ,σ′))^{1/2}+n^{−c_1})(σσ′)^{1/2};
(D.3) |B(c,d)| ≤ δ_1(σσ′)^{1/2} *if S,S′ ⊂ A∖X and max(σ,σ′) ≥ C_2s;*
(D.4) #X ≤ 4C_4s.
Since ⟨Ψu,v⟩ is the complex conjugate of ⟨Ψ*v,u⟩ and (Ψ*)^(r) = Ψ̂(−r)*, the roles of S and S′ can be exchanged; so we treat the case σ ≤ σ′ and double the probabilities.

*Proof of (D.2), σ ≤ σ′.* Let κ = C_1((σ+s)/σ′)^{1/2}+n^{−c_1}. If κ ≥ 1, use |B(c,d)| ≤ (σσ′)^{1/2}. Let κ < 1 and let 𝓝 be a κ/4-net of 𝔹; #𝓝 ≤ (9/κ)^{2M} ≤ 9^{2M}n^{2Mc_1} ≤ n for n ≥ n_0(M). Choose c′: S → 𝓝 with |c_a−c′_a| ≤ κ/4; then |B(c,d)−B(c′,d)| ≤ (κ/4)(σσ′)^{1/2}. Put h(b) = Σ_{a∈S}Ψ̂(b−a)c′_a for b ∈ ℤ. By Plancherel Σ_b|h(b)|² ≤ Σ|c′_a|² ≤ σ, and |B(c′,d)| ≤ Σ_{b∈S′}|h(b)|. Suppose |B(c,d)| > κ(σσ′)^{1/2}. The elements b ∈ S′ with |h(b)| < (κ/4)(σ/σ′)^{1/2} contribute at most (κ/4)(σσ′)^{1/2}; so S″ = {b ∈ S′ : |h(b)| ≥ (κ/4)(σ/σ′)^{1/2}} satisfies Σ_{S″}|h| ≥ (κ/2)(σσ′)^{1/2}, and by Cauchy–Schwarz #S″ ≥ κ²σ′/4. Thus A contains at least k = ⌈κ²σ′/4⌉ elements of B′ = {b ∈ ℤ : |h(b)| ≥ (κ/4)(σ/σ′)^{1/2}}, a set that is determined by (S,c′), and #B′ ≤ 16σ′/κ². For fixed (S,c′), S ⊂ [n], this has probability at most (64e/κ⁴)^kn^{−βk} ≤ n^{−βk/2} ≤ n^{−βκ²σ′/8} by (A.3), because κ^{−4} ≤ n^{β/4}. There are at most n^{2σ} pairs (S,c′) with #S = σ. As βκ²σ′/8 ≥ βC_1²(σ+s)/8 = 12(σ+s), the probability is at most n^{2σ−12(σ+s)} ≤ n^{−10−12s}; summing over σ,σ′ ≤ n and the two orders, we get at most 2n^{−8−12s}.

*Proof of (D.3), σ ≤ σ′, σ′ ≥ C_2s, on the event (D.2).* If C_1((σ+s)/σ′)^{1/2} ≤ δ_1/2, then (D.3) follows from (D.2) as soon as n^{−c_1} ≤ δ_1/2. Otherwise (σ+s)/σ′ > δ_1²/(4C_1²) = 2/C_3, and s/σ′ ≤ 1/C_2 ≤ 1/C_3; hence
(D.5) σ′/C_3 < σ ≤ σ′.
Let 𝓝 now be a δ_1/4-net of 𝔹, #𝓝 ≤ (9/δ_1)^{2M}, and choose c′: S → 𝓝 and h as before (δ_1 in place of κ). If (D.3) fails, then S″ = {b ∈ S′ : |h(b)| ≥ (δ_1/4)(σ/σ′)^{1/2}} has at least δ_1²σ′/4 elements. *We replace S by a small random part.* Let ζ_a (a ∈ S) be auxiliary independent selectors with mean θ, S_0 = {a ∈ S : ζ_a = 1}, h_0(b) = θ^{−1}Σ_{a∈S_0}Ψ̂(b−a)c′_a. Then 𝔼_ζh_0 = h, and for b ∈ S″, since b ∈ A∖X and S ⊂ A,
𝔼_ζ|h_0(b)−h(b)|² ≤ θ^{−1}Σ_{a∈S}|Ψ̂(b−a)c′_a|² ≤ θ^{−1}Σ_{a∈A}p_{b−a} ≤ θ^{−1}ρ,
P_ζ(|h_0(b)−h(b)| > |h(b)|/2) ≤ 4ρ/(θ|h(b)|²) ≤ 64ρσ′/(θδ_1²σ) ≤ 64C_3ρ/(θδ_1²) = 1/8.
Moreover 𝔼_ζ#S_0 = θσ, and 𝔼_ζΣ_{b∈ℤ}|h_0(b)|² ≤ θ^{−2}𝔼_ζΣ_{a∈S_0}|c′_a|² ≤ σ/θ by Plancherel. By Markov's inequality we can fix the ζ_a such that
#S_0 ≤ 4θσ, Σ_b|h_0(b)|² ≤ 4σ/θ, #{b ∈ S″ : |h_0(b)| ≥ |h(b)|/2} ≥ ½#S″ ≥ δ_1²σ′/8.
So A contains at least k = ⌈δ_1²σ′/8⌉ elements of the set B_0 = {b ∈ ℤ : |h_0(b)| ≥ (δ_1/8)(σ/σ′)^{1/2}}, which is determined by S_0 and c′|_{S_0}, and #B_0 ≤ (4σ/θ)·64σ′/(δ_1²σ) = 256σ′/(θδ_1²). For fixed S_0 ⊂ [n] and c′|_{S_0} this has probability at most (2048e/(θδ_1⁴))^kn^{−βk} ≤ n^{−βk/2} ≤ n^{−βδ_1²σ′/16} for n ≥ n_0(δ,p), by (A.3). The number of possible pairs (S_0,c′|_{S_0}) is at most n^{8θσ}(#𝓝)^{4θσ} ≤ n^{9θσ′} for n ≥ n_0(δ,p,M). Since 9θ = βδ_1²/32, for given σ,σ′ the probability is at most n^{−βδ_1²σ′/32} ≤ n^{−10s}. Summing over σ,σ′ ≤ n and the two orders: at most 2n^{2−10s} ≤ 2n^{−8s}.

*Proof of (D.4).* Lemma 4 with K = ⌈C_4s⌉, for (p_r) and for (p_{−r}): with probability at least 1−2n^{−βρC_4s/16} = 1−2n^{−10s} both sets in the definition of X have fewer than K ≤ 2C_4s elements. The three exceptional probabilities add up to at most n^{−6s} for n ≥ n_0. ∎(Step 1)

**Step 2 (summation over levels).** Assume (D.2)–(D.4), and let c,d be as in (D.1). First ‖c1_X‖² ≤ #X/(Cs) ≤ 4C_4/C ≤ δ²/64, and the same for d. So replacing c,d by c1_{A∖X}, d1_{A∖X} changes B(c,d) by at most δ/4. Let now c = d = 0 on X. For j ≥ 0 let s_j = 2^jCs, S_j = {a : 1/(2s_j) < |c_a|² ≤ 1/s_j}, c^{(j)} = c1_{S_j}, σ_j = #S_j, γ_j = ‖c^{(j)}‖, and define S′_k, d^{(k)}, σ′_k, γ′_k in the same way for d. Then
(D.6) σ_j/(2s_j) ≤ γ_j² ≤ σ_j/s_j, Σγ_j² ≤ 1, and the same for d.
The levels j > j_1 := ⌈3log_2n⌉ satisfy Σ_{j>j_1}γ_j² ≤ n2^{−j_1} ≤ n^{−2}; we drop them, with an error of at most 2/n. The functions s_j^{1/2}c^{(j)}, s_k^{1/2}d^{(k)} have values in 𝔹. So, by (D.6), a bound |B(c,d)| ≤ τ(σσ′)^{1/2} in Step 1 gives |B(c^{(j)},d^{(k)})| ≤ 2τγ_jγ′_k. Trivially |B(c^{(j)},d^{(k)})| ≤ γ_jγ′_k. We split the pairs (j,k).
 (α) *|j−k| ≤ J and max(σ_j,σ′_k) ≥ C_2s.* By (D.3) the sum is at most 2δ_1Σ_{|j−k|≤J}γ_jγ′_k ≤ 2δ_1(2J+1) = δ/8.
 (β) *max(σ_j,σ′_k) < C_2s.* By (D.6) γ_j², γ′_k² are at most (C_2/C)2^{−j}, (C_2/C)2^{−k}; the sum of γ_jγ′_k is at most (C_2/C)(Σ_{j≥0}2^{−j/2})² ≤ 12C_2/C.
 (γ) *|j−k| > J, j,k ≤ j_1.* By (D.2) and (a+b)^{1/2} ≤ a^{1/2}+b^{1/2}, |B(c^{(j)},d^{(k)})| is at most
 2C_1γ_jγ′_k(min(σ_j,σ′_k)/max(σ_j,σ′_k))^{1/2} + 2C_1γ_jγ′_k(s/max(σ_j,σ′_k))^{1/2} + 2n^{−c_1}γ_jγ′_k.
 The third terms have sum ≤ 2n^{−c_1}(j_1+1).
 *First terms.* Claim: γ_jγ′_k(min/max)^{1/2} ≤ √2·2^{−|j−k|/2}(γ_j²+γ′_k²). By symmetry let σ_j ≤ σ′_k. If k > j, use σ_j^{1/2} ≤ (2s_j)^{1/2}γ_j and γ′_k ≤ (σ′_k/s_k)^{1/2}: the left side is ≤ γ_j²(2s_j/s_k)^{1/2}. If j > k, then γ_j² ≤ σ_j/s_j ≤ σ′_k/s_j ≤ 2(s_k/s_j)γ′_k², so γ_jγ′_k ≤ √2·2^{−(j−k)/2}γ′_k². So the sum over |j−k| > J is at most √2·2Σ_{i>J}2^{−i/2}·(Σγ_j²+Σγ′_k²) ≤ 14·2^{−J/2}.
 *Second terms.* Consider the pairs with σ_j ≤ σ′_k. Then γ_jγ′_k(s/σ′_k)^{1/2} ≤ γ_j(s/s_k)^{1/2} = C^{−1/2}2^{−k/2}γ_j. For fixed k, Σ_{j≤k}γ_j ≤ (k+1)^{1/2}; for j > k we have γ_j ≤ (σ′_k/s_j)^{1/2} ≤ (2s_k/s_j)^{1/2} (σ′_k ≤ 2s_kγ′_k² ≤ 2s_k), so Σ_{j>k}γ_j ≤ √2Σ_{i≥1}2^{−i/2} ≤ 4. So these pairs contribute at most C^{−1/2}Σ_k2^{−k/2}((k+1)^{1/2}+4) ≤ 20C^{−1/2}, and by symmetry all pairs at most 40C^{−1/2}.
 Hence (γ) contributes at most 2C_1(14·2^{−J/2}+40C^{−1/2})+2n^{−c_1}(j_1+1).
Altogether |B(c,d)| ≤ δ/4+2/n+δ/8+(12C_2/C+80C_1C^{−1/2})+28C_1·2^{−J/2}+2n^{−c_1}(j_1+1) ≤ δ for n ≥ n_0(δ,p,M), if C is chosen with 12C_2/C+80C_1C^{−1/2} ≤ δ/8. ∎

*Remark (what makes this work).* For p > ½ the number n^{pσ} of sets S ⊂ A with σ elements is much larger than the inverse probability n^{(1−p)δ²σ/8} of the bad event for one S. The point is that S need not be known: a random part S_0 with θσ elements determines a set B_0 of only O_{δ,p}(σ) elements that contains a large part of S′. This needs the smallness of the coefficients Ψ̂(r) (through ρ, i.e. through Lemma 4); for S′ = S+λ and |Ψ̂(λ)| ≈ 1 it is false. The entropy s of the family of functions Ψ enters only through the flatness 1/(Cs).

## E. Functions of low complexity

Let v_0 = ⌊1/β⌋ as above. For N ∈ ℕ let 𝒞_n(N) be the event of Lemma 1; it has probability ≥ 1−n^{−1} for n ≥ n_0(N,p).

**Decomposition.** Let Ψ: 𝕋 → End(ℂ^M) be measurable with ‖Ψ(x)‖_HS ≤ 1, ε ∈ (0,1). Let Q = {r ≠ 0 : ‖Ψ̂(r)‖_HS ≥ ε or ‖Ψ̂(−r)‖_HS ≥ ε}, so #Q ≤ 2ε^{−2}, and let K be the kernel of Lemma 2 for Q and κ = ε. Put Ψ_1(x) = (Ψ*K)(x) = ∫Ψ(x−y)K(y)dy and Ψ_2 = ½(Ψ−Ψ_1). Then ‖Ψ_1(x)‖_HS ≤ 1, ‖Ψ_2(x)‖_HS ≤ 1, Ψ̂_1 = K̂Ψ̂, and ‖Ψ̂_2(r)‖_HS = ½(1−K̂(r))‖Ψ̂(r)‖_HS ≤ ε for all r (it is 0 for r = 0, ≤ κ/2 for r ∈ Q, ≤ ε/2 otherwise). Let Q_1 = {r ≠ 0 : K̂(r) ≠ 0}; Q_1 = −Q_1 and #Q_1 ≤ N(ε) := N_1(⌈2ε^{−2}⌉,ε).
On the event 𝒞_n(N(ε)) let X_1 = X_{Q_1} (Lemma 1), #X_1 ≤ D(N(ε),p), and let Δ run through the connected components of G_{Q_1} with at most v_0 elements. For g = Σ_{a∈A}G(a)e_a, G(a) ∈ ℂ^M, let g_S = Σ_{a∈S}G(a)e_a. If a, b lie in different components, then Ψ̂_1(b−a) = 0; so
(E.1) ∫⟨Ψ_1g,g⟩dμ = ∫⟨Ψ_1g_{X_1},g_{X_1}⟩dμ + Σ_Δ∫⟨Ψ_1g_Δ,g_Δ⟩dμ.

**Proposition 6.** *(a) For δ ∈ (0,1) there is C_δ = C_δ(δ,p) such that for M ∈ ℕ, n ≥ n_0(δ,p,M), s ≥ 1 and every fixed measurable u: 𝕋 → ℂ^M with |u(x)| ≤ 1, on the event 𝒞_n(N(ε(δ/4,p))) and outside an event (depending on u and s) of probability ≤ n^{−6s},*
(E.2) ∫|⟨g,u⟩|²dμ ≤ v_0∫|u|²dμ + δM
*for all g = Σ_{a∈A}G(a)e_a, G(a) ∈ ℂ^M, with Σ_{a∈A}G(a)⊗G(a)* ≤ I_M and |G(a)|² ≤ M/(C_δs) for all a.*
*(b) For m ∈ (0,1] there are c_* = c_*(p,m) > 0, C_* = C_*(p,m), N_* = N_*(p,m) such that for n ≥ n_0(p,m), s ≥ 1 and every fixed measurable φ: 𝕋 → [0,1] with ∫φ ≥ m, on the event 𝒞_n(N_*) and outside an event (depending on φ and s) of probability ≤ n^{−6s},*
(E.3) ∫φ|g|²dμ ≥ c_*W
*for all M ∈ ℕ and all g = Σ_{a∈A}G(a)e_a, G(a) ∈ ℂ^M, with W = Σ|G(a)|² and |G(a)|² ≤ W/(C_*s) for all a.*

Proof of (a). Let Ψ = u⊗u*; ‖Ψ(x)‖_HS = |u(x)|² ≤ 1 and ⟨Ψg,g⟩ = |⟨g,u⟩|². Decompose Ψ = Ψ_1+2Ψ_2 with ε = ε(δ/4,p) from Proposition 5, and apply Proposition 5 (with δ/4) to Ψ_2 and c_a = d_a = M^{−1/2}G(a): Σ|c_a|² = M^{−1}tr ΣG(a)⊗G(a)* ≤ 1 and |c_a|² ≤ 1/(C_δs). If C_δ ≥ C(δ/4,p), then 2|∫⟨Ψ_2g,g⟩| ≤ δM/2. For Ψ_1 use (E.1). The first term is at most ‖g_{X_1}‖_2² ≤ #X_1·M/(C_δs) ≤ δM/2 if C_δ ≥ 2D(N(ε),p)/δ. For w ∈ ℂ^M we have, since #Δ ≤ v_0,
Σ_Δ|⟨g_Δ(x),w⟩|² = Σ_Δ|Σ_{a∈Δ}e_a(x)⟨G(a),w⟩|² ≤ v_0Σ_{a∈A}|⟨G(a),w⟩|² ≤ v_0|w|².
With w = u(x−y): Σ_Δ∫⟨Ψ_1g_Δ,g_Δ⟩dμ = ∬K(y)Σ_Δ|⟨g_Δ(x),u(x−y)⟩|²dydx ≤ v_0∬K(y)|u(x−y)|²dydx = v_0∫|u|². ∎

Proof of (b). Let c_2 = (m/8)t_{v_0}(m/2) (Lemma 3). *The case M = 1.* Decompose φ = φ_1+2φ_2 with ε = ε(c_2,p). Then 0 ≤ φ_1 ≤ 1 and ∫φ_1 = ∫φ ≥ m, so {φ_1 ≥ m/2} has measure ≥ m/2, and ∫φ_1|P|² ≥ (m/2)t_{v_0}(m/2)‖P‖_2² = 4c_2‖P‖_2² for t.p. P with at most v_0 terms. Let C′ = max(C(c_2,p), 4D(N(ε),p)), and let f ∈ L²_A with |f̂(a)|² ≤ ‖f‖_2²/(C′s) for all a. By Proposition 5 (δ = c_2, M = 1), 2|∫φ_2|f|²| ≤ 2c_2‖f‖_2² outside an event of probability ≤ n^{−6s}. By (E.1), as φ_1 ≥ 0, ∫φ_1|f|² ≥ Σ_Δ∫φ_1|f_Δ|² ≥ 4c_2(‖f‖_2²−‖f_{X_1}‖_2²) ≥ 3c_2‖f‖_2². So
(E.4) ∫φ|f|² ≥ c_2‖f‖_2².
*General M, on the same event.* Choose T_1 = T_1(c_2) ≥ 1 with (1+T_1)e^{−T_1} ≤ c_2/8 (≤ 1/64) and C_* = 4T_1C′. Let z be a standard complex Gaussian vector in ℂ^M (𝔼|⟨w,z⟩|² = |w|²), c_a = ⟨G(a),z⟩, c′_a = c_a1[|c_a|² ≤ T_1|G(a)|²], f = Σc_ae_a = ⟨g,z⟩, f′ = Σc′_ae_a. Then 𝔼|c_a−c′_a|² = (1+T_1)e^{−T_1}|G(a)|², so 𝔼‖f−f′‖_2² ≤ c_2W/8 and 𝔼‖f′‖_2² ≥ W−c_2W/8 ≥ 3W/4. If ‖f′‖_2² ≥ W/4, then |c′_a|² ≤ T_1W/(C_*s) ≤ ‖f′‖_2²/(C′s), and (E.4) holds for f′. Hence 𝔼∫φ|f′|² ≥ c_2(𝔼‖f′‖_2²−W/4) ≥ c_2W/2, and by |f|² ≥ ½|f′|²−|f−f′|²
∫φ|g|² = 𝔼∫φ|f|² ≥ ½·c_2W/2 − c_2W/8 = c_2W/8. Put c_* = c_2/8. ∎

**Families.** Let M ∈ ℕ, τ ∈ (0,1). *Rounding:* there is a finite set 𝒩 ⊂ ℂ^M, 0 ∈ 𝒩, #𝒩 ≤ n^{1/2} for n ≥ n_0(M,τ), such that for every w ∈ ℂ^M with |w| ≤ 1 there is w′ ∈ 𝒩 with |w−w′| ≤ τ|w| if |w| ≥ 1/n, and w′ = 0 if |w| < 1/n. (Take 0 and all 2^{−k}y, 0 ≤ k ≤ log_2n, y in a τ/2-net of 𝔹.) For F: A → 𝔹 let F′ be the rounded function; then for every S ⊂ A
(E.5) Σ_{a∈S}|F(a)−F′(a)|² ≤ τ²Σ_{a∈S}|F(a)|²+1/n.
Let 𝒰_s be the set of all u = Σ_{a∈S}y_ae_a with S ⊂ [n], #S ≤ s, y_a ∈ 𝒩. Let L ∈ ℕ and a finite set 𝒯 ⊂ (0,∞) be given, and let 𝒴_s be the set of all Y = {x : |u_i(x)|² ≤ t_iM for i = 1,…,l} with l ≤ L+1, t_i ∈ 𝒯, u_i = Σ_{a∈S_i}y_ae_a, S_1 ⊂ … ⊂ S_l ⊂ [n], #S_l ≤ s, y_a ∈ 𝒩. By (A.3), #𝒰_s ≤ n^{3s} and #𝒴_s ≤ n^{4s} for n ≥ n_0(M,τ,L,𝒯) (a chain S_1 ⊂ … ⊂ S_l is given by S_l and the numbers min{i : a ∈ S_i}).

**Corollary 7.** *Let δ ∈ (0,1), T ≥ 1, m ∈ (0,1] and M, τ, L, 𝒯 be fixed. With probability tending to 1 as n → ∞ the following holds for all integers s, 1 ≤ s ≤ n:*
*(i) (E.2) holds with ũ = (TM)^{−1/2}u·1[|u|² ≤ TM] in place of u, for every u ∈ 𝒰_s (and all g as in Proposition 6(a));*
*(ii) (E.3) holds with φ = 1_Y and the constants c_*(p,m/2), C_*(p,m/2), for every Y ∈ 𝒴_s with μ(Y) ≥ m/2 (and all g as in Proposition 6(b)).*
Proof. For each n these are finitely many deterministic functions; the exceptional probabilities add up to at most Σ_s(n^{3s}+n^{4s})n^{−6s} → 0, and the events 𝒞_n(N) used have probability ≥ 1−n^{−1}. ∎

**Proof of Theorem 3.** Let c = c_2 and C = C′ be the numbers in the proof of Proposition 6(b), case M = 1. For each φ ∈ Φ_{n,s} the inequality (E.4) holds for all f as in Theorem 3, on the event 𝒞_n(N_*) and outside an event of probability ≤ n^{−6s}. The sum of these probabilities is at most Σ_{s≥1}n^s·n^{−6s} → 0. ∎

## F. The dimension bound

For q > 2, B ≥ 1 let 𝓛_q(B) be the event that ‖f‖_q ≤ B‖f‖_2 for all f ∈ L²_A.

**Theorem 2.** *Let p ∈ (0,1), m ∈ (0,1], q > 2, B ≥ 1. There are M ∈ ℕ and ϵ > 0 such that with probability tending to 1 as n → ∞ the following holds: if A_n ∈ 𝓛_q(B), then there are no measurable Z ⊂ 𝕋 with μ(Z) ≥ m and linear space U ⊂ L²_{A_n} with dim U = M and ∫_Z|f|²dμ ≤ ϵ‖f‖_2² for all f ∈ U.*

**F.1. Notation.** Let A ∈ 𝓛_q(B), let Z, U be as in the theorem (with M, ϵ to be chosen), and suppose that A has the properties of Corollary 7 with the parameters chosen in F.2. We look for a contradiction. Let f_1,…,f_M be an orthonormal basis of U, f = (f_1,…,f_M): 𝕋 → ℂ^M. Then f = Σ_{a∈A}F(a)e_a with F(a) = (f̂_1(a),…,f̂_M(a)), and
(F.1) Σ_{a∈A}F(a)⊗F(a)* = I_M, w_a := |F(a)|² ≤ 1, Σ_aw_a = M, ∫_Z|f|²dμ ≤ ϵM.
For w_a > 0 let ℓ(a) = M/w_a ∈ [M,∞) be the *level* of a. For an interval I ⊂ (0,∞) put f^I = Σ_{ℓ(a)∈I}F(a)e_a, ν(I) = M^{−1}Σ_{ℓ(a)∈I}w_a, f^{≤s} = f^{(0,s]}, f^{>s} = f^{(s,∞)}. Then ν is a probability measure, ν((0,M)) = 0, ∫|f^I|² = ν(I)M, and
(F.2) #{a : ℓ(a) ≤ s} ≤ s (each such a has w_a ≥ M/s);
(F.3) ∫_G|f^I|²dμ ≤ B²μ(G)^{1−2/q}ν(I)M for measurable G ⊂ 𝕋 (Hölder's inequality and 𝓛_q(B) for each of the M components of f^I);
(F.4) if I ⊂ (t,∞), then the coefficients G(a) of f^I satisfy |G(a)|² < M/t, and ΣG(a)⊗G(a)* ≤ I_M.
Since 0 ≤ w_a ≤ 1, the rounded function F′ and (E.5) are available. In particular, if u = Σ_{ℓ(a)≤s}F′(a)e_a, then ∫|u−f^{≤s}|² ≤ 2τ²M for n ≥ τ^{−2}.

**F.2. Parameters** (in this order; each depends only on p, m, q, B and the earlier ones).
 1. c_** = c_*(p,m/2), C_** = C_*(p,m/2) (Proposition 6(b)); c′ = (c_**/(2B²))^{q/(q−2)}; L = ⌊1/c′⌋+1; η = c_**/(16L).
 2. η_A ∈ (0,1) with 3Lη_A^{1/2} ≤ m/2, 7η_A^{1/2} ≤ c_**/(4L), 36η_A ≤ ηm; ε_2 = η_A/112.
 3. T ≥ 1 with B²(2/T)^{1−2/q} ≤ η_A/4; δ ∈ (0,1) with 4(2δT)^{1/2} ≤ η_A/4.
 4. H = max(2, C_δ, 2LC_**) with C_δ from Proposition 6(a); H_1 = H^{⌈1/ε_2⌉+1}; H_2 = (H_1/H)³.
 5. θ = 1/(20LH_2C_**); 𝒯 = {η_A^{1/2}} ∪ {jθ²η : j ∈ ℕ, j ≤ 2/(θη)+2}.
 6. τ ∈ (0,¼) with τ² ≤ ε_2 and 18τ ≤ θηm/8.
 7. M ∈ ℕ with M ≥ 2v_0/(δT), M ≥ 4LC_**, (105/(θM))^{1/2} ≤ θηm/8; ϵ = ε_2. Finally n ≥ n_0.
*(H, H_1, H_2, θ do not depend on M. This is possible because ε and C in Proposition 5 do not depend on M.)*

**F.3. Separation of scales. Lemma 8.** *If s > 0 and ν((s,Hs]) ≤ ε_2, then ∫_Z|f^{≤s}|²dμ ≤ η_AM.*
Proof. If s < M, then f^{≤s} = 0. Let s ≥ M, s̄ = min(⌊s⌋,n), u = Σ_{ℓ(a)≤s}F′(a)e_a. By (F.2), u ∈ 𝒰_{s̄}. We have ∫|u−f^{≤s}|² ≤ 2τ²M and ∫|u|² ≤ (1+2^{1/2}τ)²M ≤ 2M. Let E = {|u|² ≤ TM}, g = f^{>Hs}. The coefficients of g satisfy |G(a)|² < M/(Hs) ≤ M/(C_δs̄) and ΣG(a)⊗G(a)* ≤ I_M. By Corollary 7(i)
(F.5) ∫_E|⟨g,u⟩|²dμ ≤ TM(v_0∫|u|²dμ/(TM)+δM) ≤ 2v_0M+δTM² ≤ 2δTM².
Put R = f−f^{(s,Hs]}+(u−f^{≤s}). Then u = R−g, so |u|² = ⟨R,u⟩−⟨g,u⟩ ≤ ½|R|²+½|u|²+|⟨g,u⟩|, i.e. |u|² ≤ |R|²+2|⟨g,u⟩|. As ∫_Z|R|² ≤ 3(ϵ+ε_2+2τ²)M, Cauchy–Schwarz and (F.5) give
∫_{Z∩E}|u|² ≤ 3(ϵ+ε_2+2τ²)M+2(2δT)^{1/2}M.
Moreover μ(𝕋∖E) ≤ 2/T, so ∫_{𝕋∖E}|f^{≤s}|² ≤ B²(2/T)^{1−2/q}M ≤ η_AM/4 by (F.3). Therefore
∫_Z|f^{≤s}|² ≤ 2∫_{Z∩E}|u|²+2∫|u−f^{≤s}|²+∫_{𝕋∖E}|f^{≤s}|² ≤ (6(ϵ+ε_2+2τ²)+4τ²)M+4(2δT)^{1/2}M+η_AM/4 ≤ (28ε_2+η_A/4+η_A/4)M ≤ η_AM. ∎

**F.4. Good thresholds.** Call s *good* if ν((s,Hs]) ≤ ε_2.
(F.6) *For every t > 0 there is a good s ∈ [t, tH_1/H²]; then Hs ≤ tH_1/H.* Indeed, the ⌈1/ε_2⌉ intervals (tH^i,tH^{i+1}], 0 ≤ i < ⌈1/ε_2⌉, are disjoint, so one of them has ν ≤ ε_2; s = tH^i.
We distinguish: **Case I:** ν([t,H_1t]) < 1/(4L) for all t > 0. **Case II:** ν([t,H_1t]) ≥ 1/(4L) for some t > 0.

**F.5. Case I (the energy is spread over many scales).** *Construction of L windows.* Let s_1 = M/(2H); it is good because ν((0,M)) = 0 and Hs_1 < M. Suppose that good numbers s_1 < … < s_l (l ≤ L) are constructed with ν((0,Hs_l]) ≤ 3(l−1)/(4L). Then ν((Hs_l,∞)) ≥ 1−3(L−1)/(4L) ≥ 1/(2L), so t_l = min{t : ν((Hs_l,t]) ≥ 1/(2L)} exists, and ν((Hs_l,t_l)) < 1/(2L). Let s_{l+1} ≥ t_l be the good number given by (F.6) for t = t_l; then Hs_{l+1} ≤ H_1t_l. Put W_l = (Hs_l,s_{l+1}] and e_l = ν(W_l). Then e_l ≥ 1/(2L), and ν((Hs_l,Hs_{l+1}]) ≤ ν((Hs_l,t_l))+ν([t_l,H_1t_l]) ≤ 1/(2L)+1/(4L) = 3/(4L). So the construction can be continued up to s_{L+1}.
*The sets Y_l.* Let u_l = Σ_{ℓ(a)≤s_l}F′(a)e_a (l = 1,…,L+1; u_1 = 0) and Y_l = {x : |u_i(x)|² ≤ η_A^{1/2}M for i = 1,…,l}. By Lemma 8, ∫_Z|u_l|² ≤ 2η_AM+4τ²M ≤ 3η_AM, so by Chebyshev's inequality μ(Z∖Y_{L+1}) ≤ 3Lη_A^{1/2} ≤ m/2. Hence μ(Y_l) ≥ m/2 for all l ≤ L+1. By (F.2), Y_l ∈ 𝒴_{s̄_l} with s̄_l = min(max(⌊s_l⌋,1),n).
*Lower bound.* Let 1 ≤ l ≤ L and g = f^{W_l}, W = ∫|g|² = e_lM ≥ M/(2L). If s_l ≥ 1, the coefficients satisfy |F(a)|² < M/(Hs_l) ≤ 2LW/(Hs_l) ≤ W/(C_**s̄_l), as H ≥ 2LC_**. If s_l < 1, then s̄_l = 1 and |F(a)|² ≤ 1 ≤ 2LW/M ≤ W/C_**, as M ≥ 4LC_**. So Corollary 7(ii) gives
(F.7) ∫_{Y_l}|f^{W_l}|²dμ ≥ c_**e_lM.
*Upper bound on Y_{l+1}.* f^{W_l} = f^{≤s_{l+1}}−f^{≤s_l}−f^{(s_l,Hs_l]} = u_{l+1}−u_l+r with ∫|r|² ≤ 3(2τ²+2τ²+ε_2)M ≤ 15ε_2M. So ∫_{Y_{l+1}}|f^{W_l}|² ≤ 3(2η_A^{1/2}+15ε_2)M ≤ 7η_A^{1/2}M ≤ c_**M/(4L) ≤ ½c_**e_lM. With (F.7) and (F.3)
½c_**e_lM ≤ ∫_{Y_l∖Y_{l+1}}|f^{W_l}|² ≤ B²μ(Y_l∖Y_{l+1})^{1−2/q}e_lM, i.e. μ(Y_l∖Y_{l+1}) ≥ c′.
The sets Y_l∖Y_{l+1}, 1 ≤ l ≤ L, are disjoint. So Lc′ ≤ 1, which contradicts L > 1/c′. Case I is impossible.

**F.6. Case II (a positive part of the energy lives on one scale).** Let ν([t,H_1t]) ≥ 1/(4L). We may assume t ≥ M (if t < M replace t by M; ν((0,M)) = 0). By (F.6) there are good numbers s_1 ∈ [t/H_1, t/H²] and s_2 ∈ [H_1t, H_1²t/H²]. Then Hs_1 < t. Put W° = (Hs_1,s_2] ⊃ [t,H_1t], f° = f^{W°}, Φ° = |f°|²/M, e° = ν(W°) = ∫Φ° ≥ 1/(4L), A° = {a : ℓ(a) ∈ W°}. We have #A° ≤ s_2, s_2/(Hs_1) ≤ (H_1/H)³ = H_2, and by Lemma 8, applied to s_1 and s_2,
(F.8) ∫_ZΦ°dμ ≤ 3(2η_A+ε_2) ≤ 9η_A.
*Sampling.* Let ζ_a (a ∈ A°) be auxiliary independent selectors with mean θ, S_0 = {a ∈ A° : ζ_a = 1}, g_0 = Σ_{a∈S_0}F(a)e_a.
**Lemma 9.** *𝔼_ζ∫| |g_0|²/(θM) − θΦ° − (1−θ)e° |²dμ ≤ 21/(θM).*
Proof. Fix x, let ξ_a = ζ_a−θ (independent, mean 0, |ξ_a| ≤ 1, 𝔼ξ_a² = θ(1−θ)) and Ξ = Σ_{a∈A°}ξ_aF(a)e_a(x), so g_0(x) = θf°(x)+Ξ and
|g_0|² = θ²|f°|² + 2θRe⟨Ξ,f°⟩ + Σξ_a²w_a + Σ_{a≠b}ξ_aξ_b⟨F(a),F(b)⟩e_{a−b}(x).
The mean is θ²|f°|²+θ(1−θ)e°M. By (F.1), Σ_a|⟨F(a),w⟩|² ≤ |w|² for w ∈ ℂ^M. The second term has variance at most 4θ²·θΣ_a|⟨F(a),f°(x)⟩|² ≤ 4θ³|f°(x)|²; the third at most Σ𝔼ξ_a⁴w_a² ≤ θΣw_a² ≤ θM; the fourth at most 2θ²Σ_{a,b}|⟨F(a),F(b)⟩|² ≤ 2θ²Σ_a|F(a)|² ≤ 2θ²M. So the variance of |g_0(x)|²/(θM) is at most 3(4θΦ°(x)/M+1/(θM)+2/M) ≤ (12Φ°(x)+9)/(θM). Integrate over x. ∎
By Markov's inequality we can fix the ζ_a such that #S_0 ≤ 5θs_2, Σ_{a∈S_0}w_a ≤ 5θM, and the integral in Lemma 9 is ≤ 105/(θM). Let u = Σ_{a∈S_0}F′(a)e_a and Φ = |u|²/(θM). By (E.5), ‖u−g_0‖_2² ≤ 5τ²θM+1/n ≤ 6τ²θM, and ‖g_0‖_2² ≤ 5θM, so ∫|Φ−|g_0|²/(θM)|dμ ≤ (θM)^{−1}‖u−g_0‖_2(‖u−g_0‖_2+2‖g_0‖_2) ≤ 18τ. Hence
(F.9) ∫|Φ−θΦ°−(1−θ)e°|dμ ≤ ς := 18τ+(105/(θM))^{1/2} ≤ θηm/4.
*The zero set of f° is determined by S_0.* Let t_0 be a multiple jθη (j ∈ ℕ) with (1−θ)e°+θη ≤ t_0 ≤ (1−θ)e°+2θη, and Z* = {x : Φ(x) ≤ t_0} = {x : |u(x)|² ≤ θt_0M}. As θt_0 ∈ 𝒯, Z* ∈ 𝒴_{s̄} with s̄ = min(max(⌊5θs_2⌋,1),n). On Z∖Z* we have θΦ°+|Φ−θΦ°−(1−θ)e°| > θη, so by (F.8), (F.9) μ(Z∖Z*) ≤ (9θη_A+ς)/(θη) ≤ m/4+m/4, and μ(Z*) ≥ m/2. On Z* we have θΦ° ≤ Φ−(1−θ)e°+|Φ−θΦ°−(1−θ)e°| ≤ 2θη+|…|, so
(F.10) ∫_{Z*}Φ°dμ ≤ 2η+ς/θ ≤ 3η.
*Contradiction.* The coefficients of f° satisfy |F(a)|² < M/(Hs_1) ≤ H_2M/s_2, and W := ∫|f°|² = e°M ≥ M/(4L). If s̄ ≤ 5θs_2, then |F(a)|² ≤ 4LH_2W/s_2 ≤ 20θLH_2W/s̄ = W/(C_**s̄). Otherwise s̄ = 1 and |F(a)|² ≤ 1 ≤ 4LW/M ≤ W/C_**. So Corollary 7(ii) for Y = Z* gives ∫_{Z*}Φ° ≥ c_**e° ≥ c_**/(4L) = 4η. This contradicts (F.10). So Case II is impossible, too, and Theorem 2 is proved. ∎

## G. From the dimension bound to the question

**Theorem 1.** *Let p ∈ (0,1). There is a function F: (0,1] → (0,1], depending only on p, such that with probability tending to 1 as n → ∞*
∫_E|P|²dμ ≥ F(μ(E))∫_𝕋|P|²dμ *for all t.p. P with spectrum in A_n and all measurable E ⊂ 𝕋 with μ(E) > 0.*
*Here A_n is a uniformly random subset of [n] with ⌊n^p⌋ elements, or any random subset of [n] with property (A.1).*

By Theorem 4 (Section H) there are q > 2, B ≥ 1, depending only on p, with P(A_n ∈ 𝓛_q(B)) → 1. (For uniformly random sets and probability ≥ 1−η instead of → 1 one can use Bourgain's theorem, with B = B(p,η).) For m ∈ (0,1] let M = M(m/2), ϵ = ϵ(m/2) be the numbers from Theorem 2 for m/2, q, B, and let 𝒢_n(m) be the class of all A ⊂ [n] such that A ∈ 𝓛_q(B) and there are no measurable Z with μ(Z) ≥ m/2 and U ⊂ L²_A, dim U = M, with ∫_Z|f|² ≤ ϵ‖f‖_2² on U. By Theorem 2, P(A_n ∈ 𝒢_n(m)) → 1 for every m.

**Proposition 10.** *For every m ∈ (0,1] there is c(m) > 0 such that ∫_E|f|²dμ ≥ c(m)‖f‖_2² for all n, all A ∈ 𝒢_n(m), all f ∈ L²_A and all measurable E with μ(E) ≥ m.*

Proof (compactness and small shifts; the argument of `targets/sidon-spectra-uniform`, Sections 4 and 5 of the blind reconstruction, written out for the present situation). Suppose not. Then for every i ∈ ℕ there are n_i, A_i ∈ 𝒢_{n_i}(m), E_i with μ(E_i) ≥ m and f_i ∈ L²_{A_i} with ‖f_i‖_2 = 1, ∫_{E_i}|f_i|² ≤ 1/i. Fix a nonprincipal ultrafilter 𝓤 on ℕ; lim denotes limits along 𝓤, "for almost all i" means for all i in a member of 𝓤.

*(a) Sets.* 𝓐 is the set of sequences Z = (Z_i) of measurable subsets of 𝕋; Z and Z′ are identified if lim μ(Z_i△Z′_i) = 0. μ(Z) = lim μ(Z_i), d(Z,Z′) = lim μ(Z_i△Z′_i); Z ⊂ Z′ means lim μ(Z_i∖Z′_i) = 0; Boolean operations are defined termwise.
(G.1) *If Z^1 ⊃ Z^2 ⊃ … in 𝓐, there is Z ∈ 𝓐 with Z ⊂ Z^k for all k and d(Z^k,Z) → 0; the same for increasing sequences (Z^k ⊂ Z).* Proof: we may assume Z_i^1 ⊃ Z_i^2 ⊃ … for every i. Let α_k = μ(Z^k), α = lim_kα_k, J_k = {i ≥ k : |μ(Z_i^j)−α_j| ≤ 1/k for all j ≤ k}. Then J_k ∈ 𝓤, J_1 ⊃ J_2 ⊃ …, ⋂J_k = ∅. For i ∈ J_k∖J_{k+1} put Z_i = Z_i^k, and Z_i = ∅ for i ∉ J_1. If i ∈ J_k, then Z_i = Z_i^{k′} for some k′ ≥ k with i ∈ J_{k′}; so Z_i ⊂ Z_i^k and |μ(Z_i)−α_{k′}| ≤ 1/k′ ≤ 1/k. Hence Z ⊂ Z^k and |μ(Z)−α| ≤ 1/k+α_k−α for all k; so μ(Z) = α and d(Z^k,Z) = α_k−α → 0. For increasing sequences take complements.

*(b) Functions.* 𝓗 is the space of sequences f = (f_i), f_i ∈ L²_{A_i}, sup‖f_i‖_2 < ∞, modulo sequences with lim‖f_i‖_2 = 0, with the scalar product lim⟨f_i,g_i⟩. As A_i ∈ 𝓛_q(B), Hölder's inequality gives
(G.2) ∫_Y|f_i|²dμ ≤ B²μ(Y)^{1−2/q}‖f_i‖_2² for measurable Y ⊂ 𝕋.
We say f = 0 on Z if lim∫_{Z_i}|f_i|² = 0; by (G.2) this does not depend on the representatives. V(Z) = {f ∈ 𝓗 : f = 0 on Z} is a linear space. Obviously Z ⊂ Z′ implies V(Z′) ⊂ V(Z); V(Z)∩V(Z′) = V(Z∪Z′); if f = 0 on Z^k for all k and d(Z^k,Z) → 0, then f = 0 on Z; if μ(Z) = 1, then V(Z) = {0} (all by (G.2)).
(G.3) *If μ(Z) > m/2, then dim V(Z) < M.* Otherwise there are f^{(1)},…,f^{(M)} ∈ V(Z), orthonormal in 𝓗. For almost all i we have μ(Z_i) ≥ m/2, and for all z ∈ ℂ^M the function g = Σz_jf_i^{(j)} satisfies ‖g‖_2² ≥ ½|z|² and ∫_{Z_i}|g|² ≤ |z|²Σ_j∫_{Z_i}|f_i^{(j)}|² ≤ (ϵ/2)|z|² ≤ ϵ‖g‖_2². So span{f_i^{(j)}} is an M-dimensional space which contradicts A_i ∈ 𝒢_{n_i}(m).

*(c) Shifts.* For t = (t_i) ∈ 𝕋^ℕ let τ_tf = (f_i(·+t_i)) and Z−t = (Z_i−t_i), Z_i−t_i = {x : x+t_i ∈ Z_i}. The spaces L²_{A_i} are invariant under shifts. So τ_t is a linear isometry of 𝓗 onto itself, μ(Z−t) = μ(Z), V(Z−t) = τ_tV(Z).

*(d) Largest zero sets.* Let V ⊂ 𝓗 be a linear subspace and 𝓐_V = {Z ∈ 𝓐 : V ⊂ V(Z)}. By (b), 𝓐_V is closed under finite unions and under limits of increasing sequences. Let μ(Z^k) → sup{μ(Z) : Z ∈ 𝓐_V} with Z^k ∈ 𝓐_V. The limit Z[V] of the increasing sequence Z^1∪…∪Z^k belongs to 𝓐_V and has the largest possible measure; so Z ⊂ Z[V] for all Z ∈ 𝓐_V (consider Z∪Z[V]). Clearly Z[τ_tV] = Z[V]−t, and V ⊂ V′ implies Z[V′] ⊂ Z[V]. If V = V(Z), then Z ⊂ Z[V], so V(Z[V]) ⊂ V(Z) = V, and V ⊂ V(Z[V]) by definition: V(Z[V]) = V.

*(e) A set whose zero space is invariant under small shifts.* Let E = (E_i), f = (f_i): μ(E) ≥ m, f ∈ V(E), ‖f‖ = 1. Put V_0 = V(E) ≠ {0}, Z_0 = Z[V_0] ⊃ E, κ_k = 2^{−k−3}m. Suppose that Z_k ∈ 𝓐 and V_k = V(Z_k) are constructed with Z_k = Z[V_k] and μ(Z_k) ≥ m−Σ_{j<k}κ_j ≥ 3m/4. Consider the statement
(G.4) *τ_tV_k = V_k for every t ∈ 𝕋^ℕ with μ(Z_k∖(Z_k−t)) ≤ κ_k.*
If it is true, stop. Otherwise choose t with μ(Z_k∖(Z_k−t)) ≤ κ_k and τ_tV_k ≠ V_k, put Z′ = Z_k∩(Z_k−t), V_{k+1} = V(Z′), Z_{k+1} = Z[V_{k+1}]. By (d), V(Z_{k+1}) = V_{k+1}. V_{k+1} contains V(Z_k) = V_k and V(Z_k−t) = τ_tV_k, two different spaces of the same finite dimension (G.3); so dim V_{k+1} > dim V_k. From V_k ⊂ V_{k+1} we get Z_{k+1} ⊂ Z_k, and μ(Z_{k+1}) ≥ μ(Z′) ≥ μ(Z_k)−κ_k.
The construction stops: otherwise dim V_k ≥ k for all k, although V_k = V(Z_k) with μ(Z_k) ≥ 3m/4 > m/2, which contradicts (G.3) for k = M.

*(f) Contradiction.* Let the construction stop at k; write Z = Z_k, V = V_k = V(Z) ≠ {0}, κ = κ_k > 0. If μ(Z∖(Z−t)) ≤ κ, then τ_tV = V, so Z−t = Z[V]−t = Z[τ_tV] = Z[V] = Z and μ(Z∖(Z−t)) = 0. So
(G.5) *there is no t ∈ 𝕋^ℕ with 0 < μ(Z∖(Z−t)) ≤ κ.*
On the other hand 0 < μ(Z) < 1, because V(Z) ≠ {0}. For t ∈ 𝕋 let b_i(t) = μ(Z_i∖(Z_i−t)) = μ(Z_i)−∫1_{Z_i}(x)1_{Z_i}(x+t)dμ(x). This is a continuous function on 𝕋, b_i(0) = 0 and ∫b_idμ = μ(Z_i)−μ(Z_i)². As 𝕋 is connected, b_i takes all values between 0 and μ(Z_i)(1−μ(Z_i)). Let κ′ = min{κ, ½μ(Z)(1−μ(Z))} > 0. For almost all i there is t_i with b_i(t_i) = κ′ (t_i = 0 for the other i), and then μ(Z∖(Z−t)) = κ′ ∈ (0,κ]. This contradicts (G.5). ∎

*Remark.* By (G.3) at most M steps are made in (e); no limit of the sets Z_k is needed, and (G.1) is used only for the largest zero sets in (d).

**Proof of Theorem 1.** For k ∈ ℕ the probability of A_n ∈ ⋂_{j≤k}𝒢_n(2^{−j}) tends to 1 as n → ∞. (The probabilities of all exceptional events above are bounded by quantities that depend only on n, p and the parameters, not on the distribution of A_n; so the numbers N_k and the function F below depend only on p.) Choose N_1 < N_2 < … such that it is at least 1−1/k for n ≥ N_k, and let k(n) = max{k : N_k ≤ n} for n ≥ N_1; k(n) → ∞. In Lemma 3 we may take the best constants, so t_v is nonincreasing in v. For x ∈ (0,1] let k(x) be the least k ≥ 1 with 2^{−k} ≤ x, and
F(x) = min{c(2^{−k(x)}), t_{N_{k(x)}}(2^{−k(x)})} > 0.
Let n ≥ N_1 and A_n ∈ ⋂_{j≤k(n)}𝒢_n(2^{−j}); this has probability ≥ 1−1/k(n) → 1. Let P have spectrum in A_n, μ(E) = x > 0. If k(x) ≤ k(n), then ∫_E|P|² ≥ c(2^{−k(x)})‖P‖_2² by Proposition 10. If k(x) > k(n), then n < N_{k(x)}, and Lemma 3 with v = n gives ∫_E|P|² ≥ t_n(x)‖P‖_2² ≥ t_{N_{k(x)}}(2^{−k(x)})‖P‖_2². ∎

**Corollary (the question of the sheet).** *For every p ∈ (0,1) there is F_p: (0,2π] → (0,∞), independent of n, such that for every n, with probability at least 0.99, ∫_E|P(t)|²dt ≥ F_p(|E|)∫_0^{2π}|P(t)|²dt for all P(t) = Σ_{a∈A_n}c_ae^{iat} and all measurable E ⊂ [0,2π] with |E| > 0.* Indeed, by Theorem 1 the probability is ≥ 0.99 for n ≥ n_*; put F_p(2πx) = min{F(x), t_{n_*}(x)}: for n < n_* the inequality holds for all A_n by Lemma 3. ∎

## H. A uniform Λ(q) estimate for one q > 2

**Theorem 4.** *Let p ∈ (0,1). There are q > 2, B ≥ 1, depending only on p, such that P(A_n ∈ 𝓛_q(B)) → 1 for all random sets A_n ⊂ [n] with (A.1).*
For uniformly random sets this is weaker than Bourgain's theorem [Bou] (all q < 2/p; constant depending on the confidence level). It is included because the proof is short (the sampling idea again), uses only (A.1), and gives probability → 1.

**H.1. Flat polynomials.** For S ⊂ A, σ = #S ≥ 1, c: S → {|z| ≤ 1}, P = Σ_{a∈S}c_ae_a, T ≥ 1 let I_P(T) = σ^{−1}∫_{|P|²≥Tσ}|P|²dμ. Clearly I_P ≤ 1, I_P is nonincreasing, and I_P(T) = 0 for T > σ, since |P| ≤ σ.

**Lemma 11.** *There is C_7 = C_7(p) such that with probability tending to 1: I_P(T) ≤ C_7T^{−1/13} for all 1 ≤ T ≤ n^{β/3} and all such P (S ⊂ A).*
Proof. *Reduction.* Let 𝒟 be a 1/n-net of the unit disc with #𝒟 ≤ n³. If c′: S → 𝒟, |c_a−c′_a| ≤ 1/n, P′ = Σc′_ae_a, then |P−P′| ≤ σ/n ≤ 1; if |P|² ≥ Tσ and T ≥ 4, then |P| ≥ 2, so |P| ≤ 2|P′|. Hence I_P(T) ≤ 4I_{P′}(T/4) for T ≥ 4. So it suffices to prove I_P(T) ≤ (C_8/T)^{1/13} for P with coefficients in 𝒟 and T a power of 2, 1 ≤ T ≤ n^{β/3}; then C_7 = 4(8C_8)^{1/13} works.
Fix σ ≤ n and T ≤ σ. Let ι = (C_8/T)^{1/13}; we may assume ι < 1. Put
K = 1280/ι², c_9 = ι⁴/327680, θ = βc_9/(20K) = βι⁶/C_10 with C_10 = 327680·25600, C_8 = 1024C_10²/β²;
then T = C_8ι^{−13} = 1024/(θ²ι). Suppose I_P(T) > ι. Let ζ_a (a ∈ S) be auxiliary independent selectors with mean θ, S_0 = {ζ_a = 1}, P_0 = θ^{−1}Σ_{a∈S_0}c_ae_a = P+N. For every x, N(x) is a sum of independent centred variables X_a with 𝔼|X_a|² ≤ θ^{−1}, 𝔼|X_a|⁴ ≤ θ^{−3}; so 𝔼|N|² ≤ σ/θ and 𝔼|N|⁴ ≤ 3σ²θ^{−2}+σθ^{−3} ≤ 4σ²θ^{−2} (σ ≥ T ≥ θ^{−1}). Let
G′ = {x : |P_0|² ≥ Tσ/4}, ψ = σ^{−1/2}P_01_{G′}, X = σ^{−1}∫_{G′}Re(P·P̄_0)dμ = σ^{−1/2}Re∫Pψ̄dμ.
 *(1) 𝔼X ≥ ι/4.* If |P(x)|² ≥ Tσ and |N(x)| ≤ |P(x)|/2 (the latter has probability ≥ 1−4/(θT) ≥ 3/4), then x ∈ G′ and Re(PP̄_0) ≥ ½|P|². If x ∈ G′ and Re(PP̄_0) = |P|²+Re(PN̄) < 0, then |P| < |N|, |P_0| ≤ 2|N|, |N|² ≥ Tσ/16 and Re(PP̄_0) ≥ −2|N|² ≥ −32|N|⁴/(Tσ). So 𝔼1_{G′}Re(PP̄_0) ≥ (3/8)|P|²1[|P|² ≥ Tσ]−128σ/(θ²T), and 𝔼X ≥ (3/8)ι−128/(θ²T) = (3/8)ι−ι/8.
 *(2) 𝔼‖ψ‖_2² ≤ 4.* On G′ we have |P|² ≥ Tσ/16 or |N|² ≥ Tσ/16. So σ𝔼‖ψ‖² ≤ 2∫|P|²+2𝔼∫_{G′}|N|² ≤ 2σ+2(σ/θ)μ(|P|² ≥ Tσ/16)+32𝔼∫|N|⁴/(Tσ) ≤ 2σ+32σ/(θT)+128σ/(θ²T) ≤ 4σ.
 *(3)* Let 𝔅 be the event that #S_0 > Kθσ or ‖ψ‖_2² > K; P(𝔅) ≤ 5/K. As |X| ≤ ‖ψ‖_2, 𝔼|X|1_𝔅 ≤ 2(5/K)^{1/2} = ι/8. So we can fix the ζ_a such that #S_0 ≤ Kθσ, ‖ψ‖_2² ≤ K, X ≥ ι/8.
Now ι/8 ≤ X ≤ σ^{−1/2}Σ_{a∈S}|ψ̂(a)|. So S* = {a ∈ S : |ψ̂(a)| ≥ (ι/16)σ^{−1/2}} satisfies Σ_{S*}|ψ̂| ≥ (ι/16)σ^{1/2} and #S* ≥ ι²σ/(256K) = c_9σ. Hence A contains at least k = ⌈c_9σ⌉ elements of B* = {a ∈ ℤ : |ψ̂(a)| ≥ (ι/16)σ^{−1/2}}, #B* ≤ 256Kσ/ι² = σ/c_9, and B* is determined by σ, T, S_0 and c|_{S_0}. For fixed S_0, c|_{S_0} the probability is at most (e/c_9²)^kn^{−βk} ≤ n^{−βk/2} for n ≥ n_0(p), because c_9^{−2} is at most a constant times ι^{−8} ≤ T^{8/13} ≤ n^{8β/39}. The number of pairs (S_0,c|_{S_0}) is at most n^{2Kθσ+3Kθσ} = n^{βc_9σ/4}. So the probability that such S, c exist (for given σ, T) is at most n^{−βc_9σ/4} ≤ n^{−4}, since c_9σ ≥ c_9T ≥ C_8/327680. Sum over σ ≤ n and T. ∎

**H.2.** Let q_1 = 2+β/39. On the event of Lemma 11, for all P as in H.1,
(H.1) ‖P‖_{q_1} ≤ C_11σ^{1/2}, C_11 = C_11(p).
Indeed, with ϱ = β/78, σ^{−q_1/2}∫|P|^{q_1} = σ^{−1}∫|P|²(|P|²/σ)^ϱ ≤ 1+Σ_{0≤i≤log_2n}2^{(i+1)ϱ}I_P(2^i). For 2^i ≤ n^{β/3} the terms are ≤ 2C_7·2^{i/78−i/13}, with bounded sum; for larger i, I_P(2^i) ≤ C_7n^{−β/39}, 2^{(i+1)ϱ} ≤ 2n^{β/78}, and the sum of these terms is ≤ 2C_7(1+log_2n)n^{−β/78} → 0.

**H.3. General polynomials (proof of Theorem 4).** Let q = 2+β/156 (< 3). With r = 2q/(4−q) we have r ≤ 2+4(q−2) = q_1 and 2(q−1) ≤ q_1.
*Rounding.* Let f ∈ L²_A, ‖f‖_2 = 1. Rounding real and imaginary parts of f̂(a) towards 0 to multiples of n^{−2}, we get f′ with ‖f−f′‖_∞ ≤ 2n·n^{−2} ≤ 1, ‖f′‖_2 ≤ 1, and coefficients in a fixed finite set 𝒟_1 with #𝒟_1 ≤ n^5 (n ≥ n_0), whose nonzero elements have modulus ≥ n^{−2}. So it suffices to bound ‖f‖_q for f ∈ L²_A with ‖f‖_2 ≤ 1 and f̂(a) ∈ 𝒟_1.
*Levels.* For 0 ≤ j ≤ j_1 := ⌊4log_2n⌋ let S_j = {a : 2^{−j−1} < |f̂(a)|² ≤ 2^{−j}}, f_j = Σ_{a∈S_j}f̂(a)e_a, σ_j = #S_j, γ_j = ‖f_j‖_2, b_j = σ_0+…+σ_j, h_j = f_0+…+f_j, h_{−1} = 0; h_{j_1} = f. Then 2^{−j−1}σ_j ≤ γ_j² ≤ 2^{−j}σ_j and Σγ_j² ≤ 1. By (H.1), applied to 2^{j/2}f_j,
(H.2) ‖f_j‖_{q_1} ≤ 2C_11γ_j.
Let K_* = max(1, max_j‖h_j‖_q) and G(z) = |z|^{q−2}z̄. For 2 < q ≤ 3 and z,w ∈ ℂ, with an absolute constant C,
|z+w|^q ≤ |z|^q+qRe(G(z)w)+C(|z|^{q−2}|w|²+|w|^q), |G(z+w)−G(z)| ≤ C(|z|^{q−2}+|w|^{q−2})|w|.
From now on C denotes constants that depend only on p. Integrating the first inequality with z = h_{k−1}, w = f_k, using Hölder's inequality and (H.2), and summing over k, we get for all k ≤ j_1
(H.3) ‖h_k‖_q^q ≤ qΣ_{i≤k}|∫G(h_{i−1})f_idμ| + CK_*^{q−2}.
Put D_j = G(h_j)−G(h_{j−1}), so G(h_{i−1}) = Σ_{j<i}D_j. By the second inequality, Hölder's inequality with (q−2)/q+1/r = 1/2, and (H.2),
(H.4) ‖D_j‖_2 ≤ C(‖h_{j−1}‖_q^{q−2}‖f_j‖_r+‖f_j‖_{2(q−1)}^{q−1}) ≤ CK_*^{q−2}γ_j.
*Union bound.* *With probability tending to 1, for all f as above and all 0 ≤ j < k ≤ j_1*
(H.5) |∫D_jf_kdμ| ≤ C‖D_j‖_2((2^{−k}b_j)^{1/2}+n^{−β/16}γ_k).
Proof: D_j is determined by the restriction of f̂ to S_0∪…∪S_j, a set with b = b_j elements. We may assume b ≥ 1, σ = σ_k ≥ 1. Let κ² = 100b/(βσ)+n^{−β/8}. We have |∫D_jf_k| ≤ 2^{−k/2}Σ_{a∈S_k}|D̂_j(−a)|. If the last sum is ≤ κσ^{1/2}‖D_j‖_2, then (H.5) follows, because 2^{−k/2}σ^{1/2} ≤ 2^{1/2}γ_k. If it is larger, then κ < 1, and by Cauchy–Schwarz S_k ⊂ A contains at least k′ = ⌈κ²σ/4⌉ elements of the set {a : |D̂_j(−a)| ≥ (κ/2)σ^{−1/2}‖D_j‖_2}, which has at most 4σ/κ² elements. For given j, σ and given f̂|_{S_0∪…∪S_j} this has probability at most (16e/κ⁴)^{k′}n^{−βk′} ≤ n^{−βk′/2} ≤ n^{−βκ²σ/8} ≤ n^{−12b} (κ^{−4} ≤ n^{β/4}, n ≥ n_0). For given b there are at most n^b·n^{5b} restrictions. The sum over j ≤ j_1, σ ≤ n, b ≥ 1 of n^{6b−12b} is at most 2(j_1+1)n^{−5} → 0. ∎
*Conclusion.* Let Γ_j = (2^{−j}b_j)^{1/2}. Then Γ_j² ≤ 2Σ_{i≤j}2^{i−j}γ_i² and ΣΓ_j² ≤ 4. By (H.4), (H.5)
Σ_i|∫G(h_{i−1})f_i| ≤ Σ_{j<i≤j_1}|∫D_jf_i| ≤ CK_*^{q−2}(Σ_{j<i}2^{−(i−j)/2}γ_jΓ_j+n^{−β/16}Σ_{j<i}γ_jγ_i) ≤ CK_*^{q−2}(3Σ_jγ_jΓ_j+n^{−β/16}(j_1+1)) ≤ CK_*^{q−2}.
With (H.3), ‖h_k‖_q^q ≤ CK_*^{q−2} for all k. Hence K_*^q ≤ max(1,CK_*^{q−2}), so K_* ≤ C, and ‖f‖_q ≤ K_* ≤ C. ∎

(In the proof of Theorem 4 only Lemma 11 and (H.5) use randomness. Together with Lemma 3, which is a theorem of Nazarov with a short proof, the proof of Theorem 1 is self-contained.)

## I. Bearing on the question of the sheet

The Corollary answers the question of the sheet N233 (Nazarov's problem 5) positively for ½ < p < 1, and for all 0 < p < 1. All sets E are allowed, chosen after A_n, and all polynomials with spectrum in A_n. It contains items (iii), (v), (vi)–(viii), (x) of the sheet qualitatively (not their explicit constants). The necessary decay F(x) ≤ γx^{2ℓ−1} (item (ii)) shows that F must depend on p.
*For coefficient vectors with s terms* (the intermediate question of the task): no restriction log n ≪ s ≤ n^σ is needed.
*What stays open:* an explicit F and its true order; the constants in F.2 are explicit in principle, so Theorem 2 is effective, and only Proposition 10 is not. For p < ½ Nazarov's theorem gives F(x) = exp(−B/x^{2+ε}).
*Remark (other ground sets).* [n] can be replaced by an arbitrary set Λ_n of n integers (with (A.1) for S ⊂ Λ_n, the same F for all choices of Λ_n): the proofs use only #Λ_n = n, except that in Lemma 1 the number of possible sets Q∩(Λ_n−Λ_n) is at most (n²+1)^N instead of (n+1)^N; so take k_0 = ⌈(2N+3)/(βv−1)⌉ there.

## J. Literature

*Read for this work:* the sheet N233; `targets/sidon-spectra-uniform/blind_reconstruction_A.md` (compactness, small shifts); W. Burstein, A. Iosevich, B. Krause, arXiv:2609.12566v1 (abstract and introduction).
*Searched (29 December 2026, web search):* random sparse spectra and local estimates on measurable sets; uniform Zygmund inequalities for Λ(q) sets; recent papers on Λ(q) selection and on lacunary uncertainty principles (e.g. arXiv:2504.18533, 2603.21950, 2603.28227). No work on the question was found, in agreement with the sheet.
*Credit.* Turán's lemma for measurable sets and the question itself: Nazarov [Naz93], [Naz]. Λ(q) sets of maximal density: Bourgain [Bou]; Talagrand (1995 and book); Burstein–Iosevich–Krause [BIK]; Theorem 4 is much weaker, only its short proof may be new. The random sampling is Maurey's empirical method; the counting by fingerprints and containers is in the spirit of the Kleitman–Winston algorithm and of the container method (Balogh–Morris–Samotij, Saxton–Thomason). Section G follows `targets/sidon-spectra-uniform`; the reduction to a dimension bound is Section 1 of BRIEF.md.
*Verdict:* Theorems 1, 2, 3 NEW AS FAR AS WE CAN TELL; Theorem 4 KNOWN (weaker than [Bou], [BIK]).

## K. The steps an auditor should attack hardest

1. **(D.3)**: the replacement of S by S_0. Check: the variance uses only S ⊂ A and b ∉ X; B_0 depends only on (S_0, c′|_{S_0}) and the fixed Ψ; the event "A contains ≥ δ_1²σ′/8 elements of B_0" is estimated for all S_0 ⊂ [n], no independence of A and S_0 is used; ε, C do not depend on M.
2. **Lemma 4**, case (ii): the count of (S_0, T′, {a_i}_{i∈I}); note that T′ costs only 2^{O(K)}, not n^{O(K)}.
3. **Order of the parameters in F.2**: H depends on δ, T but not on M; θ depends on H, ε_2, L but not on M; M is chosen after θ.
4. **Lemma 8**: the vector-valued form of Proposition 5 (rank-one Ψ with ‖Ψ‖_HS ≤ 1) and the bound v_0∫|u|² for the structured part, which uses ΣF(a)⊗F(a)* = I_M.
5. **Case II**: sampling noise is the constant (1−θ)e° up to an L²-error O((θM)^{−1/2}); (F.10) needs an L¹-error ≪ θη.
6. **Theorem 4** (only needed for uniform integrability; Bourgain's theorem can be used instead): the constants in Lemma 11 (T = 1024/(θ²ι) ≤ σ) and the union bound (H.5).
7. **Proposition 10**: V(Z) is finite-dimensional for *all* Z ∈ 𝓐 with μ(Z) > m/2, so largest zero sets can be taken in the whole class 𝓐.

## L. Proposed sheet text (LaTeX)

```latex
\item[(xi)] \emph{The answer is yes for every $p<1$} (fifth pass). For every $p\in(0,1)$ there is a function $F\colon(0,1]\to(0,1]$, independent of $n$,
such that with probability tending to $1$ as $n\to\infty$
\[
\int_E|P|^2\,d\mu\ \ge\ F(\mu(E))\int_{\mathbb T}|P|^2\,d\mu
\]
for all $P$ with spectrum in $A_n$ and all measurable $E\subset\mathbb T$ with $\mu(E)>0$; $E$ may depend on $A_n$ and $P$. (After lowering $F$ the
probability is at least $0.99$ for every $n$.) The function $F$ is not explicit.

\noindent\emph{Proof in brief.} (1) Let $\varphi$ be a fixed function, $0\le\varphi\le1$, $\int\varphi\ge m$. Its large Fourier coefficients split $A_n$, up to
boundedly many elements, into clusters of at most $1/(1-p)$ elements, for which Tur\'an's lemma \cite{Naz93} applies. The part $\varphi_2$ with small
coefficients is not correlated with flat polynomials: if $|\sum_{a\in S,b\in S'}c_a\bar d_b\hat\varphi_2(b-a)|\ge\delta\sigma$ for some
$S,S'\subset A_n$ with about $\sigma$ elements and $|c_a|,|d_b|\le1$, then a random part $S_0\subset S$ with $\theta\sigma$ elements already determines a set of
$O(\sigma)$ integers which contains at least $c\delta^2\sigma$ elements of $A_n$; this has probability at most $n^{4\theta\sigma\cdot2-(1-p)c\delta^2\sigma/2}$.
Hence, with probability tending to $1$, $\int\varphi|f|^2\ge c(p,m)\int|f|^2$ for all $\varphi$ in a family of $n^s$ functions and all $f$ with spectrum in
$A_n$ and $|\hat f(a)|^2\le\|f\|_2^2/(Cs)$. (2) Let $U$ be an $M$-dimensional space of polynomials with spectrum in $A_n$ that vanish (almost) on a set $Z$
with $\mu(Z)\ge m$. By (1) the parts of $U$ with low and high frequency weights vanish on $Z$ separately. If the energy of $U$ is spread over many scales,
the common zero sets decrease by a fixed amount from scale to scale; if a positive part lives on one scale with about $s$ frequencies, then for large $M$ the
zero set is determined, up to small measure, by a random part of $\theta s$ frequencies, which contradicts (1). So $M\le M(p,m)$. (3) By compactness
(ultraproducts) and small shifts, as in the proof of (x), a sequence of counterexamples would give an infinite-dimensional space of functions vanishing on a set
of positive measure, or a set without small shifts; both are impossible. \hfill$\square$

\noindent\emph{Novelty and credit.} The compactness argument is the one of the paper \emph{A uniform Zygmund theorem for Sidon sets}; the uniform integrability used in
(2) follows from Bourgain's theorem \cite{Bou}, or from a short direct argument that gives some $q(p)>2$. The union bound over random parts is related to
Maurey's empirical method and to the container method. No earlier solution was found (searches of December 2026).

\noindent\emph{Open:} an explicit $F$ and its order for $\frac12<p<1$ (by (ii), $F(x)\le\gamma'x^{2\ell_2-1}$ is necessary).
```
Bibliography entries needed: \cite{Naz93}, \cite{Bou} (already on the sheet). Remark for the coordinator: item (ix)–(x) and the paragraph "Open" of the sheet have to be adapted; the status line of the literature stays "open in the literature".

## M. Log
- Tuesday 29 December 2026, PT: 3:52 PM start; 4:20 PM outline (the four ideas); 4:52 PM complete text of Sections A–K; 4:56 PM line-by-line rereading of Sections A–H finished (only constants and wording corrected). `constructor_A.md` was not read.
