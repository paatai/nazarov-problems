Curated by Paata Ivanisvili

# N028. Which power of the characteristic, and which power of the norm, a family of homogeneous singular integrals loses against sparse operators: a classification

Problem: N028 (what information is lost when Calderón–Zygmund operators are replaced by sparse operators). Role: constructor A, folder `targets/sparse-information-loss-3`. Started 22 December 2026, 05:48 PT; times of the versions in `MAIN_READY.txt`.

**Status: PROVED** (Theorems 1, 2, 4, Corollary 3, Proposition 5), with lemmas quoted from `targets/sparse-information-loss-2/constructor_A.md` (md5 12e5317187600cdd4a09f6a8d7edd6a6, called **[SL2]** below). [SL2] is under audit (so far VALID); every quoted lemma is listed in 1.1. So the results here stand or fall with those lemmas.

**About the question of the task.** The task calls one Riesz transform R_1, n ≥ 2, open. It is not: [SL2, Theorems 1(a), 2(a), 5, Corollary 3(b)] gives the exact loss [w]_{A_p}^{θ_p} and the power 2 of the norm (up to one logarithm). This report does the second item of the task, the classification for homogeneous multipliers of degree 0.

**What is proved, in words.** (1) The loss is [w]^{θ_p} exactly for the families that do not characterize H¹ (condition (J) fails); this now includes one-sided kernels. (2) If (J) holds, common zeros of the kernels matter: a third exponent μ_p appears (for p = 2: ⅓, between ¼ and ½). For real-analytic kernels, and whenever the common zeros have measure zero, the classification of the power of [w] is complete. (3) In the plane the classification of the power of the norm is complete for real-analytic kernels. (4) For C^∞ kernels with common zeros of positive measure more exponents occur.

**Not claimed.** The exact exponent if (J) holds and the common zeros have positive measure. The power of the norm if (J) fails, there are common zeros and n ≥ 3 (known for R_1 by [SL2]). Whether the logarithm in Theorem 4 is needed. Two weights, matrix weights, kernels that are not smooth or not homogeneous.

---

## Claims

**Definitions.** n ≥ 1, 1 < p < ∞, p′ = p/(p−1). Cubes have sides parallel to the axes, ℓ(Q) is the side, tQ the concentric cube with side tℓ(Q), ⟨f⟩_Q the Lebesgue mean. A weight is a locally integrable w > 0; σ = w^{1−p′}; [w]_{A_p} = sup_Q⟨w⟩_Q⟨σ⟩_Q^{p−1}. A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟; A_𝒮f = Σ_{R∈𝒮}⟨f⟩_R1_R. M is the maximal function over cubes.
𝒯 = (T_1,…,T_{j_0}) is a finite family, T_jf = p.v. K_j∗f, K_j(x) = Ω_j(x/|x|)|x|^{−n}, Ω_j ∈ C^∞(S^{n−1};ℂ) with mean zero, **not all ≡ 0**; m_j is the multiplier of T_j; N_p(w) = max_j‖T_j‖_{L^p(w)→L^p(w)}.
* Z = {u ∈ S^{n−1}: Ω_j(u) = 0 for all j}, the common zeros; |Z| is the surface measure (counting measure for n = 1).
* (J): for every ξ ∈ S^{n−1} there is j with m_j(ξ) ≠ m_j(−ξ). (Janson, Uchiyama: this holds iff ‖f‖_1+Σ‖T_jf‖_1 is an equivalent norm on H¹(ℝⁿ).)

| | p ≥ 2 | p ≤ 2 | p = 2 |
|---|---|---|---|
| λ_p | 1/(p+2) | 1/(3p−2) | 1/4 |
| μ_p | 1/(p+1) | 1/(2p−1) | 1/3 |
| θ_p | 1/2 | 1/(2(p−1)) | 1/2 |

Constants C, c > 0 depend only on n, p, 𝒯, Λ. "The exponent γ is sharp" means: there are w_i ∈ A_p with [w_i]_{A_p} → ∞ and C_n-Carleson families 𝒮_i with ‖A_{𝒮_i}‖_{L^p(w_i)} ≥ c[w_i]^γN_p(w_i); similarly for powers of N_p(w).

> **Theorem 1 (every family).** For every family 𝒯, all w ∈ A_p and all Λ-Carleson 𝒮: ‖A_𝒮‖_{L^p(w)} ≤ C[w]_{A_p}^{θ_p}N_p(w). The exponent θ_p is sharp if (J) fails, and it can be lowered if (J) holds. (No non-degeneracy is assumed; kernels supported in a half-space are allowed.)
>
> **Theorem 2 (common zeros).** (a) If Z ≠ ∅, then for every p there are w_i ∈ A_p, bounded and bounded away from 0, [w_i]_{A_p} → ∞, and 2-Carleson 𝒮_i with ‖A_{𝒮_i}‖ ≥ c[w_i]_{A_p}^{μ_p}N_p(w_i) and ‖A_{𝒮_i}‖ ≥ cN_p(w_i)².
> (b) If (J) holds and |Z| = 0, then ‖A_𝒮‖_{L^p(w)} ≤ C[w]_{A_p}^{μ_p}N_p(w) for all w ∈ A_p and all Λ-Carleson 𝒮.
>
> **Corollary 3 (the power of [w]).** Let |Z| = 0; this holds if all Ω_j are real-analytic. Then the best γ in ‖A_𝒮‖_{L^p(w)} ≤ C[w]_{A_p}^γN_p(w) (all w ∈ A_p, all Λ-Carleson 𝒮, for every Λ) is attained and equals
> θ_p if (J) fails; λ_p if (J) holds and Z = ∅; μ_p if (J) holds and Z ≠ ∅.
> For n ≥ 2 all three cases occur: R_1; all Riesz transforms together; the family Ω_j(u) = u_1²u_j, 1 ≤ j ≤ n. One operator with a real kernel (n ≥ 2), or any one operator for n ≥ 3, belongs to the first case. In the plane one operator can belong to each case: Ω = cos φ, Ω = e^{iφ}, Ω = cos²φ·e^{iφ}. For n = 1 only the second case occurs.
>
> **Theorem 4 (the power of the norm).** Let (J) hold and |Z| = 0, or let n = 2 and all Ω_j be real-analytic. Then for all w ∈ A_p and all Λ-Carleson 𝒮
> ‖M‖_{L^p(w)} ≤ CN_p(w)² and ‖A_𝒮‖_{L^p(w)} ≤ CN_p(w)² log(e+N_p(w)).
> So for real-analytic kernels in the plane the infimum of the β with ‖A_𝒮‖ ≤ CN_p(w)^β is 3/2 if (J) holds and Z = ∅, and 2 in all other cases, for every p.
>
> **Proposition 5 (common zeros of positive measure).** Let C(𝒯) = {ru: r > 0, u ∈ S^{n−1}∖Z} and let s ≥ 2 be such that the set of the v ∈ S^{n−1} that are not sums of at most s−1 vectors of C(𝒯) has interior points. Then for every p there are w_i and 2-Carleson 𝒮_i as in Theorem 2(a) with ‖A_{𝒮_i}‖ ≥ cN_p(w_i)^s and ‖A_{𝒮_i}‖ ≥ c[w_i]^{μ_{p,s}}N_p(w_i), μ_{p,s} = (s−1)/(p(s−1)+1) for p ≥ 2, (s−1)/(ps−1) for p ≤ 2.
> For every n ≥ 2 there are families with real C^∞ kernels that satisfy (J) and this hypothesis with s = n. So for n ≥ 3 Corollary 3 is false without |Z| = 0: for p = 2 the loss is at least [w]^{(n−1)/(2n−1)}, and (n−1)/(2n−1) ≥ 2/5 > 1/3.

**Ledger.** Theorem 1, Theorem 2, Corollary 3, Theorem 4, Proposition 5 [proved, using the lemmas of [SL2] listed in 1.1]. The case (J), Z = ∅ of Corollary 3 and the lower bounds if (J) fails are results of [SL2]. Numerical checks in Section 9 [numerical, not used]. The heuristic value for general C^∞ kernels, and (D) of Section 6 for n ≥ 3 [open].

---

## 1. Tools

**1.0 Conventions.** T_j^t has the kernel K_j(−x) and ‖T_j^t‖_{L^{p′}(σ)} = ‖T_j‖_{L^p(w)}; 𝒯^t = (T_j^t) has the common zeros −Z, and it satisfies (J) iff 𝒯 does. ‖A_𝒮‖_{L^p(w)} = ‖A_𝒮‖_{L^{p′}(σ)}, [σ]_{A_{p′}} = [w]_{A_p}^{p′−1}. "By duality" refers to the passage (p,w,𝒯) → (p′,σ,𝒯^t). In upper bounds 𝒮 is finite. N = N_p(w), K = [w]_{A_p}. For Q ∈ 𝒟: 𝒮_Q = {R ∈ 𝒮: R ⊂ Q}, a_R = ⟨σ⟩_R, σ′ = σ1_Q.
m_σ(𝒮) = max(1,sup_Qσ(Q)^{−1}Σ_{R∈𝒮_Q}σ(R)), and m_w(𝒮) in the same way. If all cubes of 𝒮 have side ≤ 2^L, only Q with ℓ(Q) ≤ 2^L matter, here and in (S2).

**1.1 What is used from [SL2].**
* (S1) [Lemma 1] For 0 < η < 1 a finite Λ-Carleson family is a union of at most Λ/η+1 subfamilies 𝒮′ with: *the cubes R′ ∈ 𝒮′, R′ ⊊ R, cover at most η|R|, for every R ∈ 𝒮′.* (1.1)
* (S2) [1.2; Treil, Lacey–Sawyer–Uriarte-Tuero] ‖A_𝒮‖_{L^p(w)} ≤ C_p(τ_1(𝒮)+τ_2(𝒮)), τ_1(𝒮) = sup_Qσ(Q)^{−1/p}‖Σ_{R∈𝒮_Q}a_R1_R‖_{L^p(w)}, and τ_2 is the dual quantity.
* (S3) [1.4, Lemma 2] Let 𝒮 satisfy (1.1). ℱ ⊂ 𝒮_Q: principal cubes (the maximal cubes of 𝒮_Q, and with F the maximal R ∈ 𝒮_Q, R ⊂ F, with a_R > 2a_F); π(R) = the smallest F ∈ ℱ with R ⊂ F; 𝒮^i = {R ∈ 𝒮_Q: 2^{−i}a_{π(R)} < a_R ≤ 2^{1−i}a_{π(R)}}, i ≥ 0; h(R) = #{R′ ∈ 𝒮^i: π(R′) = π(R), R′ ⊋ R}. Then for 0 < δ ≤ 1 and 𝒮° ⊂ 𝒮^i, pointwise, Σ_{R∈𝒮°}a_R1_R ≤ C_δ sup_{R∈𝒮°}2^{δh(R)}a_R1_R; and Σ_{R∈𝒮^i,h(R)=h}σ(R) ≤ 2^{1−i}η^hm_σ(𝒮)σ(Q).
* (S4) [Lemma 3 and its proof] ‖Σ_{R∈𝒮°}a_R1_R‖_{L^p(w)} ≤ C(Km_σ(𝒮))^{1/p}σ(Q)^{1/p} for 𝒮° ⊂ 𝒮_Q; ‖A_𝒮‖_{L^p(w)} ≤ CK^{1/p}(m_σ(𝒮)^{1/p}+m_w(𝒮)^{1/p′}).
* (S5) [Lemma 7, Steps 2–4, with the change in 5.3] Let c_1 > 0, let 𝒮 satisfy (1.1) with η ≤ η(p), 𝒮° ⊂ 𝒮_Q. Suppose that for R ∈ 𝒮° there are e(R) ⊂ R with w(e(R)) ≥ c_1w(R), a cube P_R ⊃ R of a fixed dyadic lattice with σ′(P_R) ≤ c_1^{−1}σ(R), a set q′(R) ⊂ P_R and j(R) with |T_{j(R)}(σ′1_{q′(R)})| ≥ c_1a_R on e(R). Then ‖Σ_{R∈𝒮°}a_R1_R‖_{L^p(w)} ≤ C(c_1)N m_σ(𝒮)^{1/2}σ(Q)^{1/p}.
* (S6) [Lemmas 9, 10] For every finite Λ-Carleson 𝒮 there are 𝒟′, L and a finite C_nΛ-Carleson 𝒮′ ⊂ 𝒟′ of cubes of side ≤ 2^L with ‖A_𝒮‖_{L^p(w)} ≤ C_n‖A_{𝒮′}‖_{L^p(w)}; if (J) holds, one can choose it so that m_w(𝒮′), m_σ(𝒮′) ≤ CN.
* (S7) [Lemma 7, Step 1] Let A ≥ 1, γ = 2^{−k} with (4A+8)γ ≤ ¼, θ = γⁿ/4. A cube R *splits* if two cubes q, q′ of its grid of side γℓ(R) satisfy dist(q,q′) ≥ Aγℓ(R), σ(q′) ≥ θσ(R), w(q) ≥ θw(R). For w ∈ A_p every cube R contains a cube R^♯ that splits, with ⟨w⟩_{R^♯}⟨σ⟩_{R^♯}^{p−1} ≥ ⟨w⟩_R⟨σ⟩_R^{p−1}.
* (S8) [Lerner 2013, Section 3] ‖Σ_{R∈𝒮}⟨f⟩_{2^mR}1_R‖_{L^p(w)} ≤ c_nm sup‖A_{𝒮″}f‖_{L^p(w)}, f ≥ 0, m ≥ 1, sup over all lattices and all finite 𝒮″ with (1.1), η = ½; for 𝒮 that satisfies (1.1), η = ½.
* (S9) [Theorem 1(c), Theorem 2] If (J) holds and Z = ∅: ‖A_𝒮‖ ≤ CN^{3/2}, ≤ CK^{λ_p}N. If Z = ∅: ‖A_𝒮‖ ≤ CN². If (J) fails, θ_p and the power 2 of N are sharp. For every family λ_p and the power 3/2 are sharp lower bounds.

**1.2 "Seeing".** Let q, q_0 be cubes of equal side with centres y_0, x_0, let ℓ, c_0 > 0. We say that *q sees q_0 (via i; with c_0, ℓ)* if |K_i(x_0−y_0)| ≥ c_0ℓ^{−n} and |K_i(x−y)−K_i(x_0−y_0)| ≤ ½|K_i(x_0−y_0)| for x ∈ q_0, y ∈ q. Then
 |T_if(x)| ≥ ½c_0ℓ^{−n}∫f for x ∈ q_0 and 0 ≤ f ∈ L¹ supported in q. (1.2)
Consequences for f = 1_E, E ⊂ q: w(q_0) ≤ (2ℓⁿ/(c_0|E|))^pN^pw(E); for f = σ1_q: ⟨σ⟩_q^{p−1}⟨w⟩_{q_0} ≤ C(c_0)N^p if ℓ ≤ Cℓ(q); and, for T_i^t and f = 1_{q_0}: σ(q) ≤ CN^{p′}σ(q_0) if ℓ ≤ Cℓ(q). (1.3)

**1.3 Lemma 1.** *N_p(w) ≥ N_p(1) > 0 for every weight w.* Proof. Let x_0 be a Lebesgue point of w, 0 < w(x_0) < ∞, w_r(x) = w(x_0+rx). T_j commutes with translations and dilations, so ‖T_j‖_{L^p(w_r)} = ‖T_j‖_{L^p(w)}. For f ∈ C_c^∞ and a ball B, ∫_B|T_jf|^pw_r ≤ N^p∫|f|^pw_r. As r → 0, w_r → w(x_0) in L¹_loc, and T_jf is bounded; so ∫_B|T_jf|^p ≤ N^p∫|f|^p. ∎

**1.4 Lemma 2 (good cubes).** *Let t ≥ 3. There is i_0 = i_0(n,t) such that in (S6) one can choose 𝒮′ (C(n,t)Λ-Carleson, constant C(n,t) in place of C_n) with* P ∈ 𝒮′, Q ∈ 𝒟′, P ⊂ Q, ℓ(P) ≤ 2^{−i_0}ℓ(Q), ℓ(Q) ≤ 2^L ⟹ tP ⊂ Q̄.
Proof. In the proof of [SL2, Lemma 9] a good cube R ∈ 𝒮 is replaced by P = R^τ, ℓ(P) = 2^{r_0}ℓ(R), and dist_∞(P,ℝⁿ∖Q) ≥ 2^{(i+r_0)/2}ℓ(R)−2^{r_0}ℓ(R) if ℓ(Q) = 2^iℓ(P) ≤ 2^L. This is ≥ tℓ(P) if i ≥ r_0+2log₂(t+1). ∎

**1.5 Lemma 3 (packing, every family).** *For a suitable t = t(𝒯) the family 𝒮′ of Lemma 2 satisfies: m_w(𝒮′) ≤ CN² for p ≥ 2, ≤ CN^p for p ≤ 2, and ≤ CK for all p; dually m_σ(𝒮′) ≤ CN^{p′} for p ≥ 2, ≤ CN² for p ≤ 2, and ≤ CK^{1/(p−1)}.*
Proof. Let |Ω_i(u_0)| > 0. For R ∈ 𝒮′, ℓ = ℓ(R), let R^− = R−Aℓu_0, and let R̂ ⊃ R^− be a cube of one of the 3ⁿ standard dyadic lattices 𝒟^α with ℓ(R̂) ≤ 6ℓ. If A is large (depending on 𝒯, n), then x−y = Aℓu_0+O(ℓ) for x ∈ R, y ∈ R̂, so |T_if| ≥ c ℓ^{−n}∫f on R for 0 ≤ f supported in R̂. (1.4)
Choose t with R̂ ⊂ tR. We treat the finitely many α separately. A cube is R̂ for at most C cubes R, and R ⊂ C R̂; so {R̂} is C-Carleson in 𝒟^α, and by [LN, Lemma 6.3] there are disjoint sets E(R̂) ⊂ R̂ with |E(R̂)| ≥ c|R̂|. Fix Q ∈ 𝒟′, ℓ(Q) ≤ 2^L. At most C cubes R ∈ 𝒮′, R ⊂ Q, have ℓ(R) > 2^{−i_0}ℓ(Q); they contribute at most Cw(Q). For the others R̂ ⊂ tR ⊂ Q̄.
*p ≤ 2.* (1.4) with f = 1_{E(R̂)} gives w(R) ≤ CN^pw(E(R̂)); sum over R. *p ≥ 2.* Let f_ε = Σε_P1_{E(P)}, P running over the different cubes R̂, with independent signs. |f_ε| ≤ 1_Q̄, and by Khinchine's inequality and (1.4) 𝔼|T_if_ε(x)|^p ≥ c(Σ_P|T_i1_{E(P)}(x)|²)^{p/2} ≥ c(#{R: x ∈ R})^{p/2}. So ∫(Σ_R1_R)^{p/2}w ≤ CN^pw(Q), and Hölder's inequality (p/2 ≥ 1) gives Σw(R) ≤ CN²w(Q). By Lemma 1 the term Cw(Q) is harmless. *The bound K* is standard (disjoint E_R ⊂ R, |E_R| ≥ c|R|, w(R) ≤ CKw(E_R)). The statements for σ are dual (shift by +Aℓu_0; take t large enough for both). ∎

**1.6 Lemma 4 (|Z| = 0).** *Let |Z| = 0. There are γ = 2^{−k} and c_0 > 0 such that for every cube R and every cube q of its grid of side γℓ(R) there is a cube q\* of this grid such that q\* sees q and q sees q\* (with c_0, ℓ = ℓ(R)). Hence for all w ∈ A_p: [w]_{A_p} ≤ CN^{2p}, and m_w(𝒮), m_σ(𝒮) ≤ CN² for every finite Λ-Carleson family 𝒮.*
Proof. Let O = S^{n−1}∖Z. O∩(−O) has full measure. For x ∈ [0,1]ⁿ let F(x,y) = min(max_i|Ω_i(v)|,max_i|Ω_i(−v)|), v = (x−y)/|x−y|. For fixed x, F(x,y) > 0 for almost all y. If x_k → x, then F(x_k,y) → F(x,y) for y ≠ x. So, by compactness, there is ε > 0 such that for every x ∈ [0,1]ⁿ the set {y ∈ [0,1]ⁿ: |x−y| > ε, F(x,y) > ε} has measure > ½. Since the Ω_i are Lipschitz, a small γ gives the first statement. *Characteristic:* let q be any cube, R ⊃ q a cube with q in its grid. By (1.3) ⟨σ⟩_{q\*}^{p−1}⟨w⟩_q ≤ CN^p, and σ(q) ≤ CN^{p′}σ(q\*); so ⟨w⟩_q⟨σ⟩_q^{p−1} ≤ CN^{p}N^{p′(p−1)} = CN^{2p}. *Packing:* the proof of [SL2, Lemma 6] applies: assume (1.1) with η = ½γⁿ, E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R}; then |q\*∩E_R| ≥ ½|q\*| and (1.2) with f = 1_{q\*∩E_R} is ≥ c on q. For p ≤ 2: w(q) ≤ CN^pw(E_R), sum over q and R. For p ≥ 2 use f_ε = Σ_{R,q}ε_{R,q}1_{q\*∩E_R} with random signs, which is bounded by γ^{−n}1_Q, and add the inequalities for all T_i, as in Lemma 3. The bound for σ is dual. ∎

---

## 2. Proof of Theorem 1

**2.1 Upper bound.** By duality let p ≥ 2 ([σ]_{A_{p′}}^{1/2} = [w]_{A_p}^{1/(2(p−1))}). Take 𝒮′ from Lemmas 2, 3. By Lemma 3, and since 1/p′ ≥ ½, m_w^{1/p′} ≤ (CK)^{1/p′−1/2}(CN²)^{1/2} and m_σ^{1/p} ≤ CN^{p′/p} ≤ CN (p′ ≤ p, N ≥ c). So (S4) gives
‖A_𝒮‖ ≤ C‖A_{𝒮′}‖ ≤ CK^{1/p}(N+K^{1/p′−1/2}N) ≤ CK^{1/2}N, because 1/p ≤ ½ and K ≥ 1. ∎

**2.2 Sharpness if (J) fails:** (S9).

**2.3 If (J) holds, θ_p can be lowered.**
**Lemma 5.** *If (J) holds, then [w]_{A_p} ≤ CN^{pn} for all w ∈ A_p.*
Proof. For n = 1, |Ω_i(±1)| > 0 for some i, and the argument below with one step applies. Let n ≥ 2, O = S^{n−1}∖Z. *0 ∈ conv O.* Otherwise there is a unit vector e with u·e ≥ 0 on O, hence u·e > 0 on the open set O. As m_j(e)−m_j(−e) is a multiple of ∫_{u·e>0}Ω_j = ∫_{S^{n−1}}Ω_j = 0 for all j, (J) fails at e.
So the convex hull of the open cone C(𝒯) is an open cone that contains 0, that is, ℝⁿ. By Carathéodory's theorem for cones every v is a sum of at most n vectors of C(𝒯). By compactness of S^{n−1} and openness there are ε, c_1, C_1 > 0 such that every unit vector is v = Σ_{t=1}^{n′}α_tu_t, n′ ≤ n, c_1 ≤ α_t ≤ C_1, max_i|Ω_i(u_t)| ≥ ε. Choose A large and then γ as in (S7). Let R split, with q, q′ as in (S7), centres x_0, y_0, x_0−y_0 = τv, |v| = 1, Aγℓ(R) ≤ τ ≤ √nℓ(R). Let z_0 = y_0, z_t = z_{t−1}+τα_tu_t, z_{n′} = x_0, and let q_t be the cube with centre z_t and side γℓ(R) ≤ τ/A. If A is large, q_{t−1} sees q_t, with constants that depend only on 𝒯, A, γ. By (1.3) ⟨σ⟩_{q′}^{p−1}⟨w⟩_{q_1} ≤ CN^p and w(q_t) ≤ CN^pw(q_{t−1}). So ⟨w⟩_R⟨σ⟩_R^{p−1} ≤ C⟨w⟩_q⟨σ⟩_{q′}^{p−1} ≤ CN^{pn}. By (S7) this bounds K. ∎
By (S6), (S4): ‖A_𝒮‖ ≤ CK^{1/p}(N^{1/p}+N^{1/p′}). For p ≥ 2 this is ≤ CK^{1/p}N^{−1/p}·N ≤ CK^{1/p−1/(p²n)}N, and 1/p ≤ θ_p; for p ≤ 2 it is ≤ CK^{1/p}N^{−1/p′}·N ≤ CK^{1/p−1/(pp′n)}N, and 1/p ≤ 1/(2(p−1)) = θ_p. ∎

---

## 3. A common zero: proof of Theorem 2(a)

Let u ∈ Z; so n ≥ 2 or Z = ∅ (for n = 1, Ω_j(1) = −Ω_j(−1)). It is enough to prove, for 1 < q ≤ 2:

**Proposition 6.** *Let u ∈ Z. For all large integers N there are a weight w on ℝⁿ, bounded and bounded away from 0, and a 2-Carleson family 𝒮 with [w]_{A_q} ≤ CN^{2q−1}, max_j‖T_j‖_{L^q(w)} ≤ CN and ‖A_𝒮‖_{L^q(w)} ≥ cN².*

For p ≤ 2 take q = p: [w]^{μ_p}N_p(w) ≤ CN·CN ≤ C‖A_𝒮‖ and N_p(w)² ≤ C‖A_𝒮‖; as ‖A_𝒮‖ ≤ C[w]^{1/(p−1)}, [w] → ∞. For p ≥ 2 let q = p′, take w for the family 𝒯^t (common zero −u) and w̃ = w^{1−q′}. Then N_p(w̃) = max‖T_j^t‖_{L^q(w)} ≤ CN, ‖A_𝒮‖_{L^p(w̃)} ≥ cN², [w̃]_{A_p} = [w]_{A_q}^{p−1} ≤ CN^{(2p′−1)(p−1)} = CN^{p+1}. ∎

**3.1 The weight.** Let m = N, ρ = 1/100, α = n+q/2, δ = N^{−2}, and
σ_0 = 2^{mn} on |x| ≤ 2^{−m}, σ_0 = N^{−1}|x|^{−n} for 2^{−m} < |x| ≤ 1, σ_0 = N^{−1} for |x| > 1; w_0 = σ_0^{1−q};
p_i = 2^{−i}u, B_i = B(p_i,ρ2^{−i}), i ∈ I = {2,…,m−L_0}, L_0 = 5+⌈log₂N⌉;
g(v) = (max(|v|,δ)/ρ)^{−α} for |v| ≤ ρ, g = 1 for |v| > ρ; w = w_0(x)g(2^i(x−p_i)) on B_i, i ∈ I, and w = w_0 elsewhere; σ = w^{−1/(q−1)} ≤ σ_0.
In words: a core of σ-mass ≈ 1, background annuli of σ-mass ≈ 1/N, and peaks of w at the points that see the core in the direction u. Put Θ = N^q. Then ∫_{|v|≤ρ}g ≈ δ^{n−α} = Θ. On B(p_i,2ρ2^{−i}), w_0 ≈ N^{q−1}2^{−in(q−1)}. So
 w(B_i) ≈ N^{q−1}Θ2^{−inq} = N^{2q−1}2^{−inq}. (3.1)

**3.2 The weight g.** (i) [g]_{A_q} ≤ CΘ. (ii) ‖T_j‖_{L^q(g)}^q ≤ CΘ.
(i) Let Q have side r and meet {|v| ≤ ρ}. If dist(0,Q) ≥ r or r ≤ δ, g is comparable to a constant on Q. Otherwise ⟨g⟩_Q ≤ C(1+Θr^{−n}) and ⟨g^{−1/(q−1)}⟩_Q^{q−1} ≤ C min(1,r^α); the product is ≤ CΘ since α > n.
(ii) Let E_{−1} = {|v| > 1}, E_k = {2^{−k−1} < |v| ≤ 2^{−k}} for 0 ≤ k < k_0, E_{k_0} = B(0,2^{−k_0}), 2^{−k_0} ≈ δ; g ≈ 2^{kα} on E_k, k ≥ 0 (g ≈ 1 for |v| ≥ ρ). Let f_k = f1_{E_k}, b_k = ‖f_k‖_{L^q(g)}. By Hölder ∫|f_k| ≤ Cb_k2^{−kn/q′−kα/q}, k ≥ 0. *Neighbours:* Σ_{|l−k|≤1}: g is comparable to a constant on E_{k−1}∪E_k∪E_{k+1}, so T_j has a bounded norm there. *From outside,* v ∈ E_k, l ≤ k−2: |T_jf_l(v)| ≤ C2^{ln}∫|f_l| ≤ C2^{−l(α−n)/q}b_l for l ≥ 0, and ≤ C∫_{|y|>1}|f||y|^{−n} ≤ Cb_{−1} for l = −1. The sum over l is ≤ C‖f‖_{L^q(g)}, and ∫_{|v|≤1}g ≤ CΘ. *From inside,* l ≥ k+2: for k ≥ 0, |T_jf_l(v)| ≤ C2^{kn}∫|f_l| ≤ C2^{kn}2^{−l(n/q′+α/q)}b_l, and with ∫_{E_k}g ≈ 2^{k(α−n)} the contribution to ‖·‖^q_{L^q(g;E_k)} is ≤ C(Σ_l2^{−(l−k)(n/q′+α/q)}b_l)^q, which is summable in k; for k = −1, |T_jf_l(v)| ≤ C|v|^{−n}2^{−l(n/q′+α/q)}b_l, and |v|^{−nq} is integrable on |v| > 1. ∎

**3.3 The characteristics.** [w_0]_{A_q} ≤ CN^{q−1}: a cube Q with side r ≤ dist(0,Q) meets at most the two sides of one of the spheres |x| = 2^{−m}, |x| = 1 with a jump ≤ N of σ_0, so the product is ≤ CN^{q−1}; a cube that is closer to 0 lies in B(0,C_nr), and ⟨σ_0⟩ ≤ C(min(r,1)^{−n}·1[r≥2^{−m}]+2^{mn}1[r<2^{−m}]) (there are N annuli of mass C/N), ⟨w_0⟩ ≤ CN^{q−1}min(r,1)^{n(q−1)} for r ≥ 2^{−m}, and w_0, σ_0 are constant near 0. By the A_q theorem (Hytönen 2012) ‖T_j‖_{L^q(w_0)} ≤ C[w_0]_{A_q}^{1/(q−1)} ≤ CN. (3.2)
[w]_{A_q} ≤ CN^{2q−1}: Let Q have side r. If Q meets no B_i, use [w_0]. If r ≤ ρ2^{−i}/√n for some B_i that Q meets, then Q ⊂ B(p_i,2ρ2^{−i}), where w is comparable to a constant times g(2^i(·−p_i)); use 3.2(i) and Θ ≤ N^{2q−1}. Otherwise let i_1 be the smallest i with Q∩B_i ≠ ∅; then 2^{−i_1} ≤ Cr and Q ⊂ B(0,Cr). By (3.1), w(B(0,Cr)) ≤ w_0(B(0,Cr))+CN^{2q−1}Σ_{2^{−i}≤Cr}2^{−inq} ≤ CN^{q−1}r^nmin(r,1)^{n(q−1)}+CN^{2q−1}min(r,1)^{nq}, so ⟨w⟩_Q ≤ CN^{2q−1}min(r,1)^{n(q−1)}, while ⟨σ⟩_Q ≤ C⟨σ_0⟩_{B(0,Cr)} ≤ C min(r,1)^{−n}.

**3.4 The sparse operator.** Let 𝒟 be the standard dyadic lattice translated by −x_0, where all coordinates of x_0 are 2^{10}/3. The fractional part of 2^{10+k}/3 is ⅓ or ⅔ for k ≥ −10; so in every cube of 𝒟 with side ≤ 2^{10} that contains 0, the distance of 0 from the boundary is at least a third of the side. Let R_i ∈ 𝒟, 0 ∈ R_i, ℓ(R_i) = 2^{3−i}; then B(0,2·2^{−i}) ⊂ R_i, so B_i ⊂ R_i. 𝒮 = {R_i: i ∈ I} is 2-Carleson. For f = σ1_{B(0,1)}, ∫f^qw = σ(B(0,1)) ≤ C, and A_𝒮f ≥ ⟨σ⟩_{R_i} ≥ c2^{in} on B_i. By (3.1) ∫(A_𝒮f)^qw ≥ cΣ_{i∈I}2^{inq}N^{2q−1}2^{−inq} ≥ cN^{2q}.

**3.5 The norm of T = T_j on L^q(w) is ≤ CN.** Let ‖f‖^q = ∫|f|^qw, A_{−1} = {|x| > 1}, A_l = {2^{−l−1} < |x| ≤ 2^{−l}} for 0 ≤ l < m, A_m = B(0,2^{−m}), a_l = ‖f1_{A_l}‖_{L^q(w)}. By Hölder, since σ ≤ σ_0,
 ∫_{A_l}|f| ≤ Ca_lN^{−1/q′} (0 ≤ l < m), ∫_{A_m}|f| ≤ Ca_m, ∫_{|y|>1}|f||y|^{−n} ≤ Ca_{−1}N^{−1/q′}, F := ∫_{B(0,1)}|f| ≤ C‖f‖. (3.3)
*Off ∪B_i:* w = w_0 there and w ≥ w_0 everywhere, so (3.2) gives the bound CN‖f‖.
*On B_i, the part f1_{B_i\*}, B_i\* = B(p_i,2^{−i−2}):* w ≈ N^{q−1}2^{−in(q−1)}g(2^i(·−p_i)) on B_i\*, so by 3.2(ii) and dilation the q-th power is ≤ CΘ∫_{B_i\*}|f|^qw; the B_i\* have bounded overlap, and Θ = N^q.
*On B_i, the part |y| ≤ 2^{−i−4}:* here Ω(u) = 0 is used. For x ∈ B_i let v_i(x) = 2^i|x−p_i|. Then |Ω(x/|x|)| ≤ C|x/|x|−u| ≤ Cv_i(x), so |K(x−y)| ≤ |K(x)|+C|y||x|^{−n−1} ≤ C2^{in}(v_i(x)+2^i|y|), and
 |T(f1_{|y|≤2^{−i−4}})(x)| ≤ C2^{in}v_i(x)F+C2^{in}Σ_{l>i+3}2^{−(l−i)}∫_{A_l}|f|.
First term: ∫_{B_i}v_i^qw ≤ CN^{q−1}2^{−inq}∫_{|v|≤ρ}|v|^qg ≤ CN^{q−1}2^{−inq}, because α < n+q. So Σ_i∫_{B_i}(2^{in}v_iF)^qw ≤ C·N·N^{q−1}F^q ≤ CN^q‖f‖^q. Second term, l < m: by (3.1), (3.3) Σ_iN^{2q−1}(Σ_{l>i}2^{−(l−i)}a_lN^{−1/q′})^q ≤ CN^{2q−1−(q−1)}Σ_la_l^q ≤ CN^q‖f‖^q. Second term, l = m: Σ_{i∈I}CN^{2q−1}2^{−(m−i)q}a_m^q ≤ CN^{2q−1}2^{−L_0q}a_m^q ≤ CN^{q−1}‖f‖^q.
*On B_i, the rest,* y ∉ B_i\*, |y| > 2^{−i−4}: |x−y| ≥ c|y|, so |T(·)(x)| ≤ C∫_{|y|>2^{−i−4}}|f||y|^{−n} ≤ CN^{−1/q′}Σ_{−1≤l≤i+4}2^{l^+n}a_l, l^+ = max(l,0) (i+4 < m). By (3.1) the sum over i of the q-th powers is ≤ CN^{2q−1−(q−1)}Σ_i(Σ_{l≤i+4}2^{−(i−l^+)n}a_l)^q ≤ CN^q‖f‖^q. ∎

---

## 4. Rigidity

Throughout this section |Z| = 0. For z ∈ ℝⁿ let Γ_z = {z}∪{y ≠ z: (z−y)/|z−y| ∈ Z}, a closed null set, the set of the points from which z is not seen.
A **limit configuration** is a pair (z,ν): ν ≠ 0 is a positive Radon measure on ℝⁿ with supp ν ⊂ Γ_z, ν(B(z,ϱ)) ≤ C_νϱ^{n+1/2} for ϱ ≥ 1, and
 ∫(K_j(x−y)−K_j(x′−y))dν(y) = 0 for all x, x′ ∈ ℝⁿ∖Γ_z and all j. (4.1)
(The integral converges absolutely.) We say that 𝒯 has property **(D)** if sup_{0<r<1}r^{−n}ν(B(z,r)) = ∞ for every limit configuration. 𝒯^t has (D) iff 𝒯 has it (reflect ν).

**4.1 Lemma 7.** *If (J) holds and |Z| = 0, there is no limit configuration.*
Proof. Let (z,ν) be one, Γ = Γ_z, U = ℝⁿ∖Γ. Let B_r = B(0,r). Fix x_0 ∈ U and choose ϱ ≥ 1 with x_0 ∈ B_{ϱ/2} and ν(B_{ϱ/8}) > 0, and ψ ∈ C_c^∞(B_{ϱ/4}), 0 ≤ ψ ≤ 1, ψ = 1 on B_{ϱ/8}. μ = ψν ≠ 0 is a finite positive measure on the null set Γ.
*Step 1: h_j := T_jμ|_U is in L¹_loc(ℝⁿ).* By (4.1) the function T_j(ν1_{B_ϱ})(x)+∫_{B_ϱ^c}(K_j(x−y)−K_j(x_0−y))dν(y) is constant on U∩B_{ϱ/2}, and the integral is bounded there. So T_j(ν1_{B_ϱ}) is bounded on U∩B_{ϱ/2}. For x ∈ U∩B_{ϱ/2}
 T_jμ(x) = ψ(x)T_j(ν1_{B_ϱ})(x)+∫_{B_ϱ}(ψ(y)−ψ(x))K_j(x−y)dν(y), so |T_jμ(x)| ≤ C+C∫_{B_ϱ}|x−y|^{1−n}dν(y),
which is locally integrable. For |x| ≥ ϱ/2, |T_jμ(x)| ≤ C|x|^{−n}.
*Step 2: regularization.* Let φ ∈ C_c^∞(B_1), φ ≥ 0, ∫φ = 1, φ_r = r^{−n}φ(·/r), μ_r = μ∗φ_r, 0 < r ≤ 1. The kernel K_j^r = T_jφ_r satisfies |K_j^r| ≤ Cr^{−n} and |K_j^r(y)−K_j(y′)| ≤ Cr|y|^{−n−1} for |y| ≥ 3r, |y′−y| ≤ r. Fix x, let μ′ = μ1_{B(x,3r)}, μ″ = μ−μ′. For x\* ∈ B(x,r)∩U
 |T_jμ_r(x)| ≤ Cr^{−n}μ(B(x,3r))+|T_jμ″(x\*)|+C∫_{|x−y|≥3r}r|x−y|^{−n−1}dμ(y), T_jμ″(x\*) = h_j(x\*)−T_jμ′(x\*).
By the weak type (1,1) inequality for finite measures and by Chebyshev's inequality there is x\* ∈ B(x,r)∩U with |T_jμ′(x\*)| ≤ Cr^{−n}μ(B(x,3r)) and |h_j(x\*)| ≤ 4⟨|h_j|⟩_{B(x,r)} (each fails on at most a quarter of the ball, and |Γ| = 0). So
 |T_jμ_r(x)| ≤ 4⟨|h_j|⟩_{B(x,r)}+C∫(r^{−n}1[|x−y|<3r]+r|x−y|^{−n−1}1[|x−y|≥3r])dμ(y),
and the integral over a bounded set is bounded uniformly in r, because the last kernel has an L¹(dx) norm ≤ C.
*Step 3.* Let g_r = μ_r−‖μ‖φ ∈ C_c^∞, ∫g_r = 0. For large |x|, |T_jg_r(x)| ≤ C|x|^{−n−1}. So ‖g_r‖_1+Σ_j‖T_jg_r‖_1 ≤ C uniformly in r. By Uchiyama's theorem ([Uch82, Corollary 2]; here (J) is used) ‖g_r‖_{H¹} ≤ C. By the maximal characterization of H¹, ‖sup_{s>0}|φ_s∗g_r|‖_1 ≤ C. Let r → 0: φ_s∗g_r → φ_s∗(μ−‖μ‖φ) pointwise for each s, and Fatou's lemma gives G := sup_{s∈ℚ_+}|φ_s∗(μ−‖μ‖φ)| ∈ L¹. So φ_s∗μ ≤ G+C for all rational s. If V is open, μ(V) ≤ liminf_{s→0}∫_Vφ_s∗μ ≤ ∫_V(G+C). Hence μ is absolutely continuous. But μ ≠ 0 lives on a null set. ∎

**4.2 Lemma 8 (compactness).** *Let |Z| = 0, K_0, M_0 ≥ 1, and let 𝒯 have property (D). There are an integer k_0 ≥ 1, γ = 2^{−k} and θ, c_0, κ_0 ∈ (0,1) with the following property. Let R, P be cubes, 3R ⊂ P, ℓ(P) ≤ 18ℓ(R); let ν ≥ 0 be an integrable function (we write ν for the measure ν dx) with ν(R) = a|R|, a > 0, and ν(2^kP) ≤ K_02^{k/2}a|2^kP| for all k ≥ 0. Divide 2^{k_0}P into a grid of cubes of side γℓ(P), and let q_0 ⊂ P be one of them. Then at least one of the following holds.*
(1) *A cube q of the grid sees q_0 (with c_0, ℓ = ℓ(P)) and ν(q) ≥ θa|R|.*
(2) *A cube q of the grid sees q_0 (with c_0, ℓ(P)), and |{y ∈ q: |T_jν(y)| ≥ c_0a}| ≥ κ_0|q| for some j.*
(3) *There is a cube q^+ ⊃ q_0, ℓ(q^+) ≤ 4ℓ(P), with ν(q^+) ≥ M_0a|q^+|.*
*If (J) holds, (1) or (2) holds.*
Proof. Suppose that this is false. For m = 1, 2, … take k_0 = m, γ = 2^{−m}, θ = 2^{−2mn}/m, c_0 = κ_0 = 1/m, and a counterexample (R_m,P_m,ν_m,q_m), normalized by P_m = P = [−½,½]ⁿ, a = 1. After passing to a subsequence R_m → R_∞ (a closed cube), the centres of q_m converge to z ∈ P, and ν_m → ν vaguely. We have ν(R_∞) ≥ 18^{−n} (the upper bound for compact sets, applied to neighbourhoods of R_∞), and ν(B(z,ϱ)) ≤ Cϱ^{n+1/2} for ϱ ≥ 1. Let U = ℝⁿ∖Γ_z and let W ⊂ U be a finite union of closed balls.
*Visibility.* max_i|Ω_i((z−y)/|z−y|)| and |z−y| are bounded below on W. So for large m, W ⊂ 2^mP and every cube of the grid that meets W sees q_m with c_0 = 1/m. As (1) and (2) fail, ν_m(W) ≤ 2^{2mn}θ|R_m| ≤ 1/m, and |{y ∈ W: |T_jν_m(y)| ≥ 1/m}| ≤ C_W/m for all j. Hence ν(U) = 0, and T_jν_m → 0 in measure on W.
*The limit of T_jν_m.* Let ϱ be large, ν(∂B_ϱ) = 0. On W, T_j(ν_m1_{B_ϱ^c}) is a constant b_{j,m,ϱ} plus a function bounded by C_WΣ_{2^k≥ϱ/2}2^{−k(n+1)}ν_m(2^{k+1}P) ≤ C_Wϱ^{−1/2}. Let W′ ⊂ U be compact with W ⊂ int W′. Since ν_m(W′) → 0, T_j(ν_m1_{B_ϱ∩W′}) → 0 in measure (weak type (1,1)), and T_j(ν_m1_{B_ϱ∖W′}) → T_j(ν1_{B_ϱ}) uniformly on W, because the kernel is smooth there and ν(W′) = 0. So the oscillation of T_j(ν1_{B_ϱ}) on W is at most C_Wϱ^{−1/2}. Let ϱ → ∞: (4.1) holds for x, x′ ∈ W, hence for all x, x′ ∈ U. So (z,ν) is a limit configuration.
If (J) holds, this contradicts Lemma 7. In general (D) gives r ∈ (0,1) with ν(B(z,r)) > M_0(4r)ⁿ. Let q^+ be the cube with centre z and side 4r. For large m, q_m ⊂ q^+ and ν_m(q^+) ≥ ν_m(B(z,r)) > M_0|q^+| (lower bound for open sets). So (3) holds, a contradiction. ∎

---

## 5. Proof of Theorem 2(b)

Let (J) hold, |Z| = 0, w ∈ A_p, N = N_p(w), K = [w]_{A_p}. Let 𝔸 be the supremum of ‖A_𝒮‖_{L^p(w)} over all lattices and all finite 𝒮 with (1.1), η = ½. 𝔸 < ∞, and ‖A_𝒮‖ ≤ (2Λ+1)𝔸 for Λ-Carleson 𝒮. For such 𝒮 take 𝒮′ from (S6). We show for every K_0 ≥ 1
 τ_1(𝒮′) ≤ C(K_0)K^{1/(2p−1)}N+(C_1/K_0)𝔸, C_1 independent of K_0. (5.1)
The dual statement is τ_2(𝒮′) ≤ C(K_0)[σ]_{A_{p′}}^{1/(2p′−1)}N+(C_1/K_0)𝔸, and [σ]_{A_{p′}}^{1/(2p′−1)} = K^{1/(p+1)}. Since max(1/(2p−1),1/(p+1)) = μ_p, (S2) gives 𝔸 ≤ C(C(K_0)K^{μ_p}N+(C_1/K_0)𝔸), and a large K_0 finishes the proof.

**5.1 Bad cubes.** Fix Q (ℓ(Q) ≤ 2^L). For R ∈ 𝒮′_Q let P_R be a cube of one of the 3ⁿ lattices with 3R ⊂ P_R, ℓ(P_R) ≤ 18ℓ(R). Call R bad if ⟨σ′⟩_{2^kP_R} > K_02^{k/2}a_R for some k ≥ 0. As 2^kP_R ⊂ 2^{k+6}R, (S1) and (S8) give ‖Σ_{R bad}a_R1_R‖_{L^p(w)} ≤ K_0^{−1}Σ_k2^{−k/2}C_n‖Σ_{R∈𝒮′}⟨σ′⟩_{2^{k+6}R}1_R‖_{L^p(w)} ≤ (C_1/K_0)𝔸σ(Q)^{1/p}.
From now on constants depend on K_0. Take k_0, γ, θ, c_0, κ_0 from Lemma 8. Let P_R\* ⊃ 2^{k_0}P_R be a cube of one of the 3ⁿ lattices, ℓ(P_R\*) ≤ Cℓ(R). {P_R\*} is C-Carleson. By (S1), applied to it and to 𝒮′, we may assume that all P_R\* belong to one lattice and that (1.1) holds for 𝒮′ and for {P_R\*} with a small η, to be chosen. Let R be not bad. Then σ′(P_R\*) ≤ Cσ(R). Let q_0(R) be the cube of the grid of P_R (Lemma 8) with the largest value of w(q_0∩R), and e(R) = q_0(R)∩R; so w(e(R)) ≥ γⁿw(R). R is of *type 1* if (1) of Lemma 8 holds for ν = σ′ and q_0 = q_0(R), otherwise of *type 2*.

**5.2 Type 1.** By (1.2), |T_i(σ′1_q)| ≥ ca_R on e(R). By (S5), (S4) and m_σ(𝒮′) ≤ CN
 ‖Σ_{type 1}a_R1_R‖_{L^p(w)} ≤ C min(N^{3/2},(KN)^{1/p})σ(Q)^{1/p} ≤ C(N^{3/2})^{1−ϑ}(KN)^{ϑ/p}σ(Q)^{1/p} = CK^{1/(3p−2)}Nσ(Q)^{1/p}, ϑ = p/(3p−2),
and 1/(3p−2) ≤ 1/(2p−1).

**5.3 Type 2.** Fix i and let 𝓡_h be the set of the cubes R ∈ 𝒮^i of type 2 with h(R) = h (notation (S3)), G_h = ∪_{R∈𝓡_h}P_R\*. Let R ∈ 𝓡_h. Apply Lemma 8 to ν = σ′1_{G_h}: ν = σ′ on 2^{k_0}P_R, so the hypotheses hold and (1) fails. Hence there are a cube q ⊂ 2^{k_0}P_R that sees q_0(R), j, and a set F_0 ⊂ q, |F_0| ≥ κ_0|q|, with |T_j(σ′1_{G_h})| ≥ c_0a_R on F_0. Let F(R) = F_0∖∪{P_{R′}\*: P_{R′}\* ⊊ P_R\*}. If η is small, |F(R)| ≥ ½κ_0|q|. By (1.2) with f = 1_{F(R)}: w(R) ≤ Cw(e(R)) ≤ CN^pw(F(R)). The sets F(R) with different P_R\* are disjoint, and P_R\* determines R up to C choices. So
 Σ_{R∈𝓡_h}a_R^pw(R) ≤ CN^pΣ_j∫|T_j(σ′1_{G_h})|^pw ≤ CN^{2p}∫(σ′1_{G_h})^pw ≤ CN^{2p}σ(Q), since σ^pw = σ. (5.2)
Also a_R^pw(R) ≤ Kσ(R), so by (S3) and m_σ ≤ CN, Σ_{R∈𝓡_h}a_R^pw(R) ≤ CKN2^{−i}η^hσ(Q). (5.3)
By (S3) with δ = 1/p, with b = 2^{−i}KN^{1−2p},
 ∫(Σ_{R∈𝒮^i,type 2}a_R1_R)^pw ≤ CΣ_h2^hΣ_{R∈𝓡_h}a_R^pw(R) ≤ CN^{2p}σ(Q)Σ_h2^hmin(1,bη^h).
Let η ≤ ¼. If b ≤ 1, the last sum is ≤ 2b. If b > 1, it is ≤ Cb^{log 2/log(1/η)} ≤ Cb^{1/2}. In both cases it is ≤ Cb^κ for κ = p/(2p−1) ∈ (½,1), and N^{2p}b^κ = 2^{−iκ}(K^{1/(2p−1)}N)^p. Take p-th roots and sum over i. With 5.1 and 5.2 this proves (5.1). ∎

*Remark.* Only the range K ≈ N^{2p−1} is critical; there no logarithm is lost. For p = 2: K ≈ N³, as in Proposition 6.

---

## 6. The power of the norm: proof of Theorem 4

**6.1 Proposition 9.** *Let |Z| = 0 and let 𝒯 have property (D). Then ‖M‖_{L^p(w)} ≤ CN_p(w)² for all w ∈ A_p.*
Proof. Let 𝔐 = ‖M‖_{L^p(w)} < ∞. By Sawyer's theorem 𝔐 ≤ C sup_{𝒟,Q}σ(Q)^{−1/p}‖M^{𝒟}(σ1_Q)1_Q‖_{L^p(w)} over the 3ⁿ standard lattices, M^𝒟 the dyadic maximal function. Fix 𝒟, Q and consider the dyadic subcubes of Q with side ≥ 2^{−k}ℓ(Q) (k → ∞ at the end). Let ℱ be their principal cubes, as in (S3). Then M^𝒟(σ1_Q) ≤ 2 sup_{F∈ℱ}a_F1_F, the cubes F′ ∈ ℱ, F′ ⊊ F, have a_{F′} > 2a_F, and ℱ is 2-Carleson. Along ℱ the numbers a_F grow geometrically, so Σ_{F∈ℱ°}a_F1_{e(F)} ≤ 2 sup_{F∈ℱ°}a_F1_{e(F)} for all ℱ° ⊂ ℱ, e(F) ⊂ F. (6.1)
Let K_0, M_0 ≥ 1. The constants C_n, C_2 below do not depend on K_0, M_0. Let P_F be as in 5.1.
*Bad cubes* (⟨σ′⟩_{2^kP_F} > K_02^{k/2}a_F for some k): a_F1_F ≤ (C_n/K_0)Mσ′. So ‖sup_{bad}a_F1_F‖_{L^p(w)} ≤ (C_n/K_0)𝔐σ(Q)^{1/p}.
Take the numbers of Lemma 8 for K_0, M_0. For F not bad let 𝒬(F) be the set of the cubes q_0 of the grid of P_F with w(q_0∩F) ≥ ½γⁿw(F). They carry at least half of w(F). F is of *type 3* if for ν = σ′ and every q_0 ∈ 𝒬(F) neither (1) nor (2) holds.
*Type 3.* By (3), Mσ′ ≥ M_0a_F on e(F) := ∪_{q_0∈𝒬(F)}q_0∩F, and w(e(F)) ≥ ½w(F). For g ≥ 0, ∫Σa_F1_Fgw = Σa_Fw(F)⟨g⟩_F^w ≤ 2∫Σa_F1_{e(F)}(M_wg)w, M_w the dyadic maximal function of the measure w. So by (6.1)
 ‖Σ_{type 3}a_F1_F‖_{L^p(w)} ≤ C_2‖Σ_{type 3}a_F1_{e(F)}‖_{L^p(w)} ≤ (2C_2/M_0)‖Mσ′‖_{L^p(w)} ≤ (2C_2/M_0)𝔐σ(Q)^{1/p}.
*The other cubes.* Now constants may depend on K_0, M_0. For F neither bad nor of type 3 fix q_0 ∈ 𝒬(F) for which (1) or (2) holds, e(F) = q_0∩F, w(e(F)) ≥ ½γⁿw(F). As in 5.1 split ℱ into boundedly many subfamilies with (1.1) for a small η, also for {P_F\*}. The cubes with (1) satisfy the hypotheses of (S5), so with m_σ(ℱ) ≤ CN² (Lemma 4) their sum has norm ≤ CN·N σ(Q)^{1/p}. For the cubes with (2) we argue as in 5.3 with ν = σ′ (no set G_h) and get Σa_F^pw(F) ≤ CN^{2p}σ(Q).
Together 𝔐 ≤ C(K_0,M_0)N²+C_3(1/K_0+1/M_0)𝔐 with C_3 independent of K_0, M_0. Take K_0 = M_0 = 4C_3. ∎

**6.2 Lemma 10.** *For all w ∈ A_p and Λ-Carleson 𝒮:* ‖A_𝒮‖_{L^p(w)} ≤ C(‖M‖_{L^p(w)}+‖M‖_{L^{p′}(σ)})log(e+[w]_{A_p}).
Proof (as [SL2, 5.5]). Assume (1.1), η = ½. For fixed Q let 𝒮_{[l]} = {R ∈ 𝒮_Q: 2^l < a_R ≤ 2^{l+1}}, and let g(R) be the number of R′ ∈ 𝒮_{[l]}, R′ ⊋ R, if R ∈ 𝒮_{[l]}. For H ≥ 1, Σ_{g(R)<H}a_R1_R ≤ 4H sup a_R1_R ≤ 4HM(σ1_Q). For fixed g, Σ_{g(R)=g}a_R1_R ≤ 4 sup_{g(R)=g}a_R1_R; the cubes R ∈ 𝒮_{[l]} with g(R) = g in a maximal cube R_0 of 𝒮_{[l]} cover at most 2^{−g}|R_0|, so their σ-mass is ≤ 2^{1−g}σ(R_0). Hence ∫(Σ_{g(R)=g}a_R1_R)^pw ≤ CKΣ_{g(R)=g}σ(R) ≤ CK2^{−g}Σ_{R∈𝒮_Q}σ(R) ≤ CK^{1+1/(p−1)}2^{−g}σ(Q). For H = ⌈p′log₂(e+K)⌉ the p-th roots with g ≥ H have a sum ≤ Cσ(Q)^{1/p}. So τ_1 ≤ C(H‖M‖_{L^p(w)}+1), and ‖M‖_{L^p(w)} ≥ 1. The dual bound and (S2) finish the proof. ∎

**6.3 Lemma 11 (the plane).** *Let n = 2 and let all Ω_j be real-analytic. Then |Z| = 0 and 𝒯 has property (D).*
Proof. A real-analytic function ≢ 0 on S¹ has finitely many zeros; so Z is finite. m_j is real-analytic on S¹ (its Fourier coefficients are those of Ω_j times O(1/|l|)), and it has mean zero; so m_j is not constant if Ω_j ≢ 0. Let (z,ν) be a limit configuration, z = 0. Then ν lives on {0} and on finitely many open rays ρv_k, ρ > 0, |v_k| = 1, −v_k ∈ Z. Let ν_k be the part on the k-th ray, regarded as a measure h_k on (0,∞).
*Step 1: h_k is a polynomial on (0,∞), and near this ray T_jν = b_{jk}ν+const, b_{jk} = m_j(v_k^⊥) = m_j(−v_k^⊥) if h_k ≢ 0.* Let y_0 be a point of the ray. Take coordinates with y_0 = 0 and the ray along the x_1-axis. Let τ = χν, χ a smooth cut-off to a small disc around y_0, χ = 1 near y_0; τ = h⊗δ_0(x_2), h a finite measure on ℝ. By (4.1), for x off the axis and near y_0, T_jτ(x) = const+∫(K_j(x_0−y)−K_j(x−y))(1−χ(y))dν(y), a C^∞ function near y_0. So near y_0 the distribution T_jτ is the sum of a C^∞ function and a distribution supported on {x_2 = 0}. Let ψ_1 ∈ C_c^∞(ℝ) have a small support near 0. Then for fixed ξ_1 the distribution A(x_2) = ∫ψ_1(x_1)e^{−ix_1ξ_1}T_jτ(x_1,x_2)dx_1 is the sum of a C^∞ function all of whose derivatives are integrable (|∂^αT_jτ(x)| ≤ C|x|^{−2−|α|} far away) and of finitely many derivatives of δ_0. So Â(ξ_2) is a polynomial in ξ_2 plus O(|ξ_2|^{−L}) for every L, with the same polynomial for ξ_2 → ±∞. On the other hand (T_jτ)^ = m_j(ξ)ĥ(ξ_1), and m_j(η,ξ_2) = m_j(η/|ξ_2|,±1) ~ Σ_{l≥0}c_{j,l}^±(η/|ξ_2|)^l, ± = sgn ξ_2. Since ĥ is bounded and ψ̂_1 is rapidly decreasing,
 Â(ξ_2) = (2π)^{−1}∫ψ̂_1(ξ_1−η)m_j(η,ξ_2)ĥ(η)dη ~ Σ_{l≥0}c_{j,l}^±|ξ_2|^{−l}(ψ_1D^lh)^(ξ_1), D = −i d/dx_1.
Comparing the two expansions for all ξ_1: c_{j,l}^±ψ_1D^lh = 0 for l ≥ 1, and c_{j,0}^+ψ_1h = c_{j,0}^−ψ_1h; and the part of T_jτ on the axis is c_{j,0}^±h⊗δ_0 near y_0. Here c_{j,0}^± = m_j(0,±1). If Ω_j ≢ 0, then c_{j,l}^+ ≠ 0 for some l ≥ 1, because m_j is real-analytic and not constant. So h^{(l)} = 0 near y_0, and h_k is a polynomial on (0,∞).
*Step 2.* By the growth condition ∫_0^ϱh_k ≤ Cϱ^{5/2}; so h_k = α_k+β_kρ, and α_k, β_k ≥ 0. If ν({0}) > 0 or some α_k > 0, then ν(B(0,r)) ≥ cr for r < 1, and (D) holds for ν. Suppose that ν({0}) = 0 and all α_k = 0. Then ν = Σβ_kρdρ on the rays, not all β_k = 0; we drop the rays with β_k = 0.
*Step 3: T_jν = Σ_kb_{jk}ν_k+const on ℝ².* T_jν is defined on Schwartz functions with ∫φ = 0 by ∫T_j^tφ dν (T_j^tφ = O(|y|^{−3})), hence it is a tempered distribution modulo constants. By (4.1) and Step 1, D_j = T_jν−Σ_kb_{jk}ν_k is, modulo a constant, supported at 0. For λ > 0, ⟨D_j,φ(·/λ)⟩ = λ²⟨D_j,φ⟩, because ν and ν_k are homogeneous. A combination of derivatives of δ_0 with this homogeneity is 0.
*Step 4.* The Fourier transform of ρdρ on the ray v_k is −(ξ·v_k−i0)^{−2}. So for all ξ with ξ·v_k ≠ 0 for all k
 m_j(ξ)Σ_kβ_k(ξ·v_k)^{−2} = Σ_kb_{jk}β_k(ξ·v_k)^{−2}. (6.2)
Opposite rays have the same b_{jk}; we add their β_k and get lines ℝv_1,…,ℝv_r, pairwise different. Let M_k(ξ) = β_k(ξ·v_k)^{−2}/Σ_lβ_l(ξ·v_l)^{−2}. These functions extend continuously to S¹, 0 ≤ M_k ≤ 1, ΣM_k = 1, M_l(ξ) ≤ C(ξ·v_k)² for l ≠ k, and m_j = Σ_kb_{jk}M_k. In particular m_j is even, hence Ω_j is even, and Ω_j(v_k) = Ω_j(−v_k) = 0.
*Step 5.* For even m ∈ C^∞(S¹) with mean zero and its kernel Ω: 4π²Ω(v) = −f.p.∫_{S¹}m(φ)(φ·v)^{−2}dφ, where f.p. means that m(v^⊥)·4/ε is subtracted from the integral over |φ·v| > ε, ε → 0. (6.3)
Indeed for m = e^{ilφ}, l even, v = e_1, let F_l be the finite part. 4cos²φ = e^{2iφ}+2+e^{−2iφ} gives F_{l+2}+2F_l+F_{l−2} = 8π1[l=0]; F_0 = 0, F_l = F_{−l}, so F_l = −2π|l|(−1)^{l/2}; and the kernel with the multiplier e^{ilφ} has Ω = (2π)^{−1}|l|i^{|l|}e^{ilφ}.
The finite part of ∫(φ·v)^{−2} is 0. So for m = m_j, v = v_k we may subtract b_{jk} = m_j(v_k^⊥):
 0 = −4π²Ω_j(v_k) = Σ_{l≠k}(b_{jl}−b_{jk})g_{kl}, g_{kl} = ∫_{S¹}M_l(φ)(φ·v_k)^{−2}dφ ∈ (0,∞).
Take real parts and let k be such that Re b_{jk} is maximal: all terms are ≤ 0, so Re b_{jl} = Re b_{jk} for all l. The same holds for the imaginary parts. So m_j = Σ_kb_{jk}M_k is constant, for every j (this is trivial if r = 1). Then all Ω_j ≡ 0, a contradiction. ∎

**6.4 Proof of Theorem 4.** In the first case (D) holds because there are no limit configurations (Lemma 7), in the second case by Lemma 11. Proposition 9 gives ‖M‖_{L^p(w)} ≤ CN², and for 𝒯^t, ‖M‖_{L^{p′}(σ)} ≤ CN². By Lemma 4, [w]_{A_p} ≤ CN^{2p}. Lemma 10 gives the second inequality. The infimum in the plane: if (J) holds and Z = ∅, it is 3/2 by (S9). Otherwise the power 2 cannot be lowered, by (S9) if (J) fails and by Theorem 2(a) if Z ≠ ∅; and every β > 2 is allowed, since N ≥ c. ∎

---

## 7. Common zeros of positive measure: proof of Proposition 5

**7.1 The weights.** As in Section 3 it is enough to construct, for 1 < q ≤ 2 and large N, a weight w and a 2-Carleson 𝒮 with [w]_{A_q} ≤ CN^{qs−1}, max‖T_j‖_{L^q(w)} ≤ CN, ‖A_𝒮‖_{L^q(w)} ≥ cN^s. (For p ≤ 2, q = p: (N^{ps−1})^{μ_{p,s}} = N^{s−1}. For p ≥ 2, q = p′: [w̃]_{A_p} ≤ CN^{(p′s−1)(p−1)} = CN^{p(s−1)+1}. The hypothesis on 𝒯 and on 𝒯^t is the same.)
Let C_* = C(𝒯), an open cone, m = N, B = B(0,2^{−m}), and σ_0, w_0 as in 3.1. For a ≥ 1 let W_a = B+C_*+…+C_* (a summands C_*); W_a ⊂ W_{a+1}. Let k(x) = 0 for x ∈ B, and for x ∉ B let k(x) be the smallest a ∈ {1,…,s−1} with x ∈ W_a, and k(x) = s if there is none. Then
 K_j(x−y) ≠ 0 for some j ⟹ x−y ∈ C_* ⟹ k(x) ≤ k(y)+1. (7.1)
Let w = w_0 on B and w = w_0N^{q(k(x)−1)} off B. As w_0 ≤ w ≤ N^{q(s−1)}w_0, [w]_{A_q} ≤ N^{q(s−1)}[w_0]_{A_q} ≤ CN^{qs−1}.

**7.2 The sparse operator.** Let v_0 be an interior point of the set of unit vectors that are not sums of ≤ s−1 vectors of C_*. If |x| ≥ C2^{−m} and x/|x| is close to v_0, then x ∉ W_{s−1}: otherwise x−b, |b| ≤ 2^{−m}, would be such a sum. So k = s on a fixed proportion of the annulus A_i = {2^{−i−1} < |x| ≤ 2^{−i}} for i ≤ m−C, and w(A_i∩{k = s}) ≥ cN^{q−1}2^{−inq}N^{q(s−1)} = cN^{qs−1}2^{−inq}. With 𝒮 = {R_i} as in 3.4 and f = σ1_{B(0,1)}: ∫(A_𝒮f)^qw ≥ cΣ_{i≤m−C}2^{inq}N^{qs−1}2^{−inq} ≥ cN^{qs}, ∫f^qw = σ(B(0,1)) ≤ C.

**7.3 The norm.** Let T = T_j, f bounded with compact support, A_l and a_l as in 3.5. *On {k ≤ 1}:* w = w_0 there, w ≥ w_0 everywhere, and (3.2) gives CN‖f‖. *On {k = a}, a ≥ 2:* by (7.1) K(x−y) = 0 if k(x) = a, k(y) ≤ a−2, so Tf(x) = T(f1_{k≥a−1})(x) for almost every x with k(x) = a. Let f_l = f1_{A_l∩{k≥a−1}}, −1 ≤ l < m (B = A_m does not occur, since k = 0 there). By Hölder, σ ≤ σ_0N^{−q′(a−2)} on {k ≥ a−1}, so
 ∫|f_l| ≤ Ca_lN^{−1/q′}N^{−(a−2)} (l ≥ 0), ∫|f_{−1}||y|^{−n} ≤ Ca_{−1}N^{−1/q′}N^{−(a−2)}, w(A_i∩{k = a}) ≤ CN^{q−1}2^{−inq}N^{q(a−1)} (i ≥ 0). (7.2)
Let x ∈ A_i, k(x) = a.
– |l−i| ≤ 2: w_0 is comparable to a constant on these annuli, w = w_0N^{q(a−1)} at x and w ≥ w_0N^{q(a−2)} on supp f_l. By the boundedness of T on L^q(dx), ∫_{A_i∩{k=a}}|Tf_l|^qw ≤ CN^qa_l^q.
– l ≥ i+3: x ∉ W_1 ⊃ C_*, so Ω_j(x/|x|) = 0, K(x) = 0 and |K(x−y)| = |K(x−y)−K(x)| ≤ C|y||x|^{−n−1}. For i ≥ 0: |Tf_l(x)| ≤ C2^{in}2^{−(l−i)}∫|f_l|, and by (7.2) the q-th power of the norm of the sum over l is ≤ CN^{q−1+q(a−1)−(q−1)−q(a−2)}(Σ_l2^{−(l−i)}a_l)^q = CN^q(Σ_l2^{−(l−i)}a_l)^q. For i = −1 use ∫_{|x|>1}|x|^{−(n+1)q}dx < ∞ and w ≤ N^{q−1}N^{q(a−1)}.
– l ≤ i−3: |Tf_l(x)| ≤ C2^{l^+n}·(the integrals in (7.2)), and the contribution is ≤ CN^q(Σ_{l≤i−3}2^{−(i−l^+)n}a_l)^q.
Sum over i and over the finitely many a: ‖Tf‖_{L^q(w)} ≤ CN‖f‖_{L^q(w)}. ∎

**7.4 Families with s = n.** Let v_0,…,v_n be the vertices of a regular simplex on S^{n−1}, Σv_i = 0, and let χ_i ≥ 0 be C^∞ bumps with ∫χ_i = 1, {χ_i > 0} = the cap of radius ϱ around v_i. Let c_1,…,c_n be a basis of {c ∈ ℝ^{n+1}: Σ_ic(i) = 0} and Ω_j = Σ_ic_j(i)χ_i. These are real, smooth, of mean zero, and S^{n−1}∖Z is the union of the caps.
*(J).* m_j(ξ)−m_j(−ξ) is a non-zero multiple of ∫_{u·ξ>0}Ω_j = Σ_ic_j(i)t_i(ξ), t_i(ξ) = ∫_{u·ξ>0}χ_i. If it vanishes for all j, all t_i(ξ) are equal. But max_iv_i·ξ ≥ c_n and min_iv_i·ξ ≤ −c_n for |ξ| = 1, so for small ϱ some t_i(ξ) is 1 and some t_i(ξ) is 0.
*s = n.* The cones generated by the subsets {v_i: i ∈ I}, |I| ≤ n, form a complete simplicial fan, and −v_0 = v_1+…+v_n is in the interior of the cone of {1,…,n}. So −v_0 has a positive distance from the closed set ∪_{|I|≤n−1}cone{v_i: i ∈ I}. A sum of at most n−1 vectors of C(𝒯) is of the form Σ_{i∈I}t_iu_i, |I| ≤ n−1, t_i > 0, u_i in the i-th cap (the cone over a cap is convex). Since n−1 of the v_i are linearly independent, the t_i stay bounded if the sum is bounded, and for ϱ → 0 the limit points lie in the cones above. So for small ϱ a neighbourhood of −v_0 consists of vectors that are not such sums. This is the hypothesis with s = n. For p = 2, μ_{2,n} = (n−1)/(2n−1). ∎

---

## 8. Corollary 3, and the position of the examples

*Upper bounds:* Theorem 1; (S9); Theorem 2(b). *Sharpness:* (S9) if (J) fails or Z = ∅; Theorem 2(a) if Z ≠ ∅. If the Ω_j are real-analytic and not all ≡ 0, the zero set of one of them has measure zero. ∎
*Examples.* R_1, and single operators with real kernels (n ≥ 2) or any single operator for n ≥ 3: (J) fails, [SL2, Corollary 3(b)]. All Riesz transforms: Z = ∅, (J) holds. Ω_j = u_1²u_j, j ≤ n, n ≥ 2: these functions are odd, Z = {u_1 = 0}; the numbers m_j(ξ)−m_j(−ξ) are a common non-zero multiple of the coordinates of I(ξ) = ∫_{S^{n−1}}u_1²u sgn(u·ξ)du, and I(ξ)·ξ = ∫u_1²|u·ξ|du > 0; so (J) holds. In the plane: Ω = cos φ is R_1; for Ω = e^{iφ}, Z = ∅, m is a multiple of e^{iφ}, odd and without zeros; for Ω = cos²φe^{iφ} = cos³φ+i cos²φ sin φ, Z = {±e_2}, and (J) holds: the multipliers of cos³φ and cos²φ sin φ are real functions times one common constant ≠ 0, they are odd and have no common zero ([SL2], proof of Theorem 4(c)); so m is odd and has no zero. For n = 1, 𝒯 consists of multiples of H.

**Bearing on the question of the sheet.** The sheet asks what is lost when singular integrals are replaced by sparse operators. For one weight and a fixed finite family the answer is now: three things decide. *(i)* Does the family characterize H¹? If not, it controls the length of the chains of cubes that keep most of the mass only by CN² instead of CN, and [w]^{1/2} is lost (p = 2). *(ii)* If it does: is there a direction in which no kernel of the family sees anything? If there is none, the loss is [w]^{1/4}. *(iii)* If there is one, a part of the mass of w can be hidden in this direction from the mass of σ, and the loss is [w]^{1/3}, as long as these directions have measure zero. For smooth kernels that vanish on open sets of directions the number of steps that are needed to go from one point to another matters as well (Proposition 5).
On the question in the task "does R_1 give A_2-type information in all directions or only in some?": in all directions, but in the directions orthogonal to e_1 only in two steps. This is the inequality [w]_{A_2} ≤ C‖R_1‖⁴, in place of ‖R_1‖² ([SL2, Theorem 4]).

**Open.**
1. (J) holds and |Z| > 0. For p = 2 the exponent is at least max(1/3,(s−1)/(2s−1)) if the hypothesis of Proposition 5 holds, and at most ½−1/(4n) (2.3).
2. The power of the norm if (J) fails, Z ≠ ∅ and n ≥ 3. By Proposition 9 it is 2 (with a logarithm) if property (D) holds. For R_1 it is 2 by [SL2]. In general (p = 2) it lies in [2,3] if |Z| = 0.
3. The logarithm in Theorem 4.

## 9. Numerical sanity checks (not used)

`code_A/block_model.py`: p = 2, n = 2, the weight of 3.1 with point clouds in place of cells and without the diagonal part, N ≤ 48. For N = 8, 12, 16, 24, 32, 48 and Ω = cos²φe^{iφ} (common zeros ±e_2) the off-diagonal part of the norm divided by N is between 9.9 and 15.1, without a trend; for Ω = e^{iφ} (no zero) it grows from 64 to 666; the lower bound for ‖A_𝒮‖/N² is between 0.9 and 2.0. This agrees with Proposition 6 and shows that the zero is needed. (The diagonal part is not tested.) `code_A/laplacian_check.py`: the identity of Step 5 of Lemma 11, for random lines and weights, has relative error < 10^{−13}.

## 10. Literature

*Read or searched for this report (22 December 2026):* [SL2] and its literature section (searches of the same day in arXiv, zbMATH, DataCite and the postings of December 2026); ten further arXiv queries (one operator against sparse operators, necessity of A_p for one operator, non-degenerate kernels, zeros of kernels, one-sided kernels, singular measures and Riesz transforms, wave cone and multipliers, the rank condition), which gave nothing on the present statements; web searches on the same subjects. Statements read: Janson 1977 (Section 5), Brummelhuis 1989 (Sections 0, 1), Nieraeth, arXiv:2405.20907v3 (extracts of the introduction), Cruz-Uribe and MacLellan, arXiv:2004.08988 (Theorem 1.1: one operator that is non-degenerate in one direction and a directional doubling condition give A_p for two weights, without powers).
*Cited results.*
[SL2] `targets/sparse-information-loss-2/constructor_A.md`; its sources for (S2), (S8), (S9) are listed there. [LN] A. K. Lerner, F. Nazarov, Expo. Math. 37 (2019), 225–265, Lemma 6.3.
[Uch82] A. Uchiyama, Acta Math. 148 (1982), 215–241, Corollary 2. [Jan77] S. Janson, Math. Scand. 41 (1977), 140–152, Theorem 5 (necessity).
[Bru89] R. G. M. Brummelhuis, A microlocal F. and M. Riesz theorem with applications, Rev. Mat. Iberoamericana 5 (1989), no. 1, 21–36, DOI 10.4171/rmi/83.
[Saw82] E. T. Sawyer, Studia Math. 75 (1982), 1–11 (testing for the maximal function; dyadic version). [Hyt12] T. Hytönen, Ann. of Math. 175 (2012), 1473–1506 (used in (3.2)).
[Ler13] A. K. Lerner, Int. Math. Res. Not. IMRN 2013, no. 14, 3159–3170, Section 3.
Standard: weak type (1,1) for finite measures, maximal characterization of H¹ (Fefferman–Stein), Khinchine, Carathéodory.
*Verdicts and credit.*
– Theorem 1: the upper bound for non-degenerate families and the sharpness are in [SL2]; new here are the removal of the non-degeneracy and the converse (θ_p can be lowered if (J) holds). NEW AS FAR AS WE CAN TELL.
– Theorem 2, Corollary 3 (the exponent μ_p), Theorem 4, Proposition 5: NEW AS FAR AS WE CAN TELL.
– Lemma 7 is a theorem of F. and M. Riesz type. That Uchiyama's theorem and mollification give such theorems is due to Brummelhuis [Bru89]; new is only the setting (bounds off a closed null set in place of a condition on the Fourier transform). The method "compactness, then a rigid limit measure" is well known from the work on reflectionless measures (Eiderman, Nazarov, Tolsa, Volberg; Jaye, Nazarov).
– Lemma 10: a sparse operator is controlled by maximal functions up to a logarithm of the characteristic. We did not search for it; probably known.
– The inequality ‖M‖_{L^p(w)} ≤ C‖T‖² for one operator is a quantitative form of the known fact that one non-degenerate operator forces w ∈ A_p (Stein 1993, p. 210). On the relation to [Nie, Theorem A], which states sup‖A_𝒮‖ ≤ C‖T‖² for every non-degenerate T, see [SL2, Section 7]: in the plane and for real-analytic kernels Theorem 4 proves it for X = L^p(w) up to a logarithm.

## 11. The steps an auditor should attack first

1. Lemma 7, Step 1: T_j(ν1_{B_ϱ}) is bounded off Γ_z by (4.1); and Step 2, the choice of x\*. The point is that a bound *off a null set* gives a bound for the mollified functions in L¹.
2. Lemma 8: the order of the parameters in the contradiction argument (θ = 2^{−2mn}/m for a grid of 2^{2mn} cubes); the additive constants b_{j,m,ϱ}, which may tend to infinity a priori.
3. 5.3: Lemma 8 is applied to σ′1_{G_h}, not to σ′; the two bounds (5.2), (5.3) and the summation with 2^h. The logarithm disappears because the two bounds are compared inside the sum over h.
4. 3.5, the part |y| ≤ 2^{−i−4}: the only place where the common zero is used; the condition n < α < n+q; the last L_0 levels have no peaks.
5. Lemma 11: the comparison of the expansions in Step 1; Step 3 (homogeneity excludes a part at 0); the signs in Step 5. The identity (6.3) was also checked numerically.
6. Proposition 9: C_3 must not depend on K_0, M_0; cubes of type 3 are defined with all cubes q_0 ∈ 𝒬(F), not with one.
7. Proposition 5: (7.1), and the decay for l ≥ i+3, which uses x ∉ W_1.
8. The dependence on [SL2]: (S3), (S5), (S6), (S7).

## 12. Proposed text for the sheet

```latex
\begin{theorem}[one weight, a finite family of homogeneous singular integrals: classification]\label{t:class3}
Let $1<p<\infty$, let $T_1,\dots,T_M$ have the kernels $\Omega_j(x/|x|)|x|^{-n}$, $\Omega_j\in C^\infty(\mathbb S^{n-1})$ with mean zero, not all of them zero, let $m_j$ be the multipliers and
$N_p(w)=\max_j\|T_j\|_{L^p(w)}$. Let \textup{(J)} be the condition of Janson and Uchiyama: for every $\xi$ there is $j$ with $m_j(\xi)\ne m_j(-\xi)$. Let $Z$ be the set of the common zeros of the $\Omega_j$ on the sphere. Put
$\lambda_p=\frac1{p+2}$, $\mu_p=\frac1{p+1}$, $\theta_p=\frac12$ for $p\ge2$ and $\lambda_p=\frac1{3p-2}$, $\mu_p=\frac1{2p-1}$, $\theta_p=\frac1{2(p-1)}$ for $p\le2$.

$($a$)$ For every family, $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C[w]_{A_p}^{\theta_p}N_p(w)$ for all $w\in A_p$ and all $\Lambda$-Carleson $\mathcal S$. The exponent is sharp if and only if \textup{(J)} fails.

$($b$)$ Let \textup{(J)} hold. If $Z=\emptyset$, the sharp exponent is $\lambda_p$. If $Z\ne\emptyset$ has surface measure zero, it is $\mu_p$.

$($c$)$ If \textup{(J)} holds and $|Z|=0$, or if $n=2$ and the $\Omega_j$ are real-analytic, then $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le CN_p(w)^2\log(e+N_p(w))$. The power $2$ is sharp, except if \textup{(J)} holds and $Z=\emptyset$, when the sharp power is $\frac32$.

$($d$)$ If $|Z|>0$, other exponents occur: for every $n\ge3$ there is a family with \textup{(J)} for which at least $[w]_{A_2}^{(n-1)/(2n-1)}$ is lost.
\end{theorem}

\noindent For $p=2$ the three exponents are $\frac14$, $\frac13$, $\frac12$. For real-analytic kernels (a), (b) give the exact power of $[w]_{A_p}$ in all cases, and in the plane (c) gives the exact power of the norm. Examples:
the Hilbert transform and all Riesz transforms together ($\lambda_p$); the family $\Omega_j(u)=u_1^2u_j$, $j\le n$, $n\ge2$, or the single kernel $\Omega=\cos^2\varphi\,e^{i\varphi}$ in the plane ($\mu_p$); one Riesz transform for $n\ge2$, and
one-sided kernels ($\theta_p$).

\medskip\noindent\emph{Ideas of the proof.} \emph{Lower bound in $($b$)$.} Let $u\in Z$, $p\le2$. The weight $\sigma=w^{1-p'}$ has a core of mass one at $0$ and mass $1/N$ on each of $N$ dyadic annuli; $w$ has peaks at the points $2^{-i}u$. The kernels
vanish in the direction from the core to the peaks, so the norm is at most $CN$, while $[w]_{A_p}\approx N^{2p-1}$ and $\|\mathcal A_{\mathcal S}\|\ge cN^2$. \emph{Upper bound.} If in a cube the heavy parts of $w$ and $\sigma$ see each other, random signs give the bound
with $N^{3/2}$. If not, $\sigma$ is close to a measure on a null cone. By Uchiyama's theorem such a measure $\nu\ne0$ cannot have bounded $T_j\nu$ off the cone; so by compactness some $|T_j\sigma|$ is at least $c\langle\sigma\rangle_R$ on a set
$F(R)$ with $w(R)\le CN^pw(F(R))$, and these sets are disjoint. \emph{Plane.} If \textup{(J)} fails there are such measures, but for real-analytic kernels they have infinite density at the point that does not see them; this follows from an identity for
$\Omega_j$ on the lines that carry $\nu$, which has the form of a graph Laplacian with positive weights. Then smaller cubes with larger averages take over. $\square$

\noindent\emph{Credit.} The condition \textup{(J)}: Janson, Uchiyama \cite{Jan77,Uch82}. The derivation of F.\ and M.\ Riesz theorems from Uchiyama's theorem: Brummelhuis \cite{Bru89}. New as far as we can tell: the theorem, except the case $\lambda_p$ and the lower bound in (a),
which are in Theorem~\ref{t:dich}.
\emph{Open:} the exponent if \textup{(J)} holds and $|Z|>0$; the power of the norm for $n\ge3$ if \textup{(J)} fails and $Z\ne\emptyset$ (for one Riesz transform it is $2$); the logarithm in (c).

\bibitem{Bru89} R.~G.~M. Brummelhuis, \emph{A microlocal F. and M. Riesz theorem with applications}, Rev.\ Mat.\ Iberoamericana \textbf{5} (1989), 21--36; DOI 10.4171/rmi/83.
```

---

## Errata after the audit (22 December 2026; added by the recorder, the text above is unchanged)

No correction is required by the hostile audit or by the blind reconstruction. Remarks:

1. *The lemmas (S1)–(S9) of part 2* are now verified (`targets/sparse-information-loss-2/AUDIT.md`), so the results here are not conditional.
2. *Theorem 4, n = 2, real-analytic kernels without (J):* the blind reconstruction proves it under the condition that for every z ∈ Z some m_j satisfies m_j(z^⊥) ≠ m_j(−z^⊥), m_j′(z^⊥) ≠ 0 or m_j′(−z^⊥) ≠ 0. In the remaining, exceptional case the statement has been checked by the hostile audit only.
3. *"Sharp"* is defined with C_n-Carleson families. It holds for every Λ > 1, because a C_n-Carleson family is a union of boundedly many Λ-Carleson families [LN, Lemma 6.6].
4. *Theorem 4 for one Riesz transform:* R_1 has no limit configuration in any dimension, so ‖M‖_{L^p(w)} ≤ C‖R_1‖²_{L^p(w)} for all n ≥ 2 by the proof of Proposition 9. For the sparse operators the logarithm can be omitted (part 2, errata, item 5).
5. *5.3:* the set G_h is not needed; (5.2) with σ1_Q in place of σ1_{G_h} is enough.
6. *Lemma 10* is standard (compare Lerner and Moen, arXiv:1212.0571).
