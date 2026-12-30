Curated by Paata Ivanisvili

# N028. All m functions carry the same weight: the exact power of the characteristic that m-linear sparse operators lose against the m-linear Riesz transforms

Problem: N028 (Lerner and Nazarov: how much information is lost when m-linear Calderón–Zygmund operators are replaced by the sparse operators A_{𝒮,m}?). Role: constructor A, folder `targets/sparse-information-loss-5`, questions (M1), (M2) of `BRIEF.md`. Started 29 December 2026, 12:13 PT.

**Status: PROVED** (complete proofs; not yet audited). Second version of 29 December 2026 (new: 7.8, a third example for p < 2; the claims of the first version are unchanged).
*(M1), one weight, family R_1^{(1)},…,R_1^{(m)}:* solved for all m ≥ 2, all 1 < p < ∞, n ≥ 2. The exact exponent of [w]_{A_{mp}} is 1/(mp+min(1,p−1)); for p = 2 it is 1/(2m+1), the lower value of the brief. For p > 2 it is larger than the lower value of the brief. The best power of the norm is 1+1/m.
*(M2), all components R_j^{(i)}:* solved for all m ≥ 2, all p ≥ 2, n ≥ 1. The exact exponent (infimum) is 1/(mp+2); for p = 2 it is 1/(2m+2). The best power of the norm is 1+1/(m+1). For 1 < p < 2 the exponent is 1/(mp+p′) if mp ≥ 2+p′; for the other pairs (m,p) there are bounds from both sides, and the smallest missing lemma is stated in Section 9.
*Not claimed:* different weights (M3); the remaining pairs in (M2), p < 2; that the logarithms are necessary or superfluous.

---

## 1. Claims

**Definitions.** n ≥ 1, m ≥ 2, 1 < p < ∞, r = mp, r′ = r/(r−1), p′ = p/(p−1). Cubes have sides parallel to the axes, ℓ(Q) is the side, ⟨f⟩_Q the Lebesgue mean. A weight is a locally integrable function w > 0 on ℝⁿ; σ = w^{−1/(r−1)}, and
 [w] = [w]_{A_r} = sup_Q⟨w⟩_Q⟨σ⟩_Q^{r−1}; w ∈ A_r means [w] < ∞.
A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟, and
 A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R.
The components of the m-linear Riesz transforms are, up to a constant factor,
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}f_1(y_1)…f_m(y_m)dy_1…dy_m, 1 ≤ i ≤ m, 1 ≤ j ≤ n
(Euclidean norm in ℝ^{mn}). All norms ‖·‖ of operators are norms L^{mp}(w)×…×L^{mp}(w) → L^p(w), taken over bounded functions with bounded support. (By monotone convergence this does not change the norm of A_{𝒮,m}.) C, c > 0 depend only on n, m, p, Λ, and in Theorem 3 on the kernels. Put
 N_1(w) = max_{1≤i≤m}‖R_1^{(i)}‖ (family (M1)), N_2(w) = max_{i,j}‖R_j^{(i)}‖ (family (M2)).

> **Theorem 1 (family (M1)).** Let m ≥ 2, 1 < p < ∞ and γ_1 = 1/(mp+min(1,p−1)).
> (a) Let n ≥ 1. For all w ∈ A_{mp} and all Λ-Carleson 𝒮: ‖A_{𝒮,m}‖ ≤ C[w]^{γ_1}max(‖R_1^{(1)}‖,‖R_1^{(2)}‖).
> (b) Let n ≥ 2. There are w_J ∈ A_{mp}, [w_J] → ∞, and 2-Carleson families 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{γ_1}N_1(w_J).
> (c) With N = max(‖R_1^{(1)}‖,‖R_1^{(2)}‖): ‖A_{𝒮,m}‖ ≤ CN^{1+1/m}(log(e+N))². For the w_J, 𝒮_J of (b): ‖A_{𝒮_J,m}‖ ≥ cN_1(w_J)^{1+1/m}.

So for (M1) the best exponent of the characteristic is exactly γ_1 and it is attained: γ_1 = 1/((m+1)p−1) for p ≤ 2, γ_1 = 1/(mp+1) for p ≥ 2; **for p = 2 it is 1/(2m+1)**. The best power of the norm (infimum) is 1+1/m for every p.

> **Theorem 2 (family (M2)).** Let n ≥ 1, m ≥ 2, 1 < p < ∞, s = max(2,p′).
> (a) For all w ∈ A_{mp} and all Λ-Carleson 𝒮: ‖A_{𝒮,m}‖ ≤ C[w]^{γ}N_2(w), where γ = 1/(mp+2) for p ≥ 2, and γ = max(1/(mp+p′),1/(2mp−2)) for p < 2.
> (b) There are w_J ∈ A_{mp}, [w_J] → ∞, and 2-Carleson 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/(mp+s)}(log(e+[w_J]))^{−1}N_2(w_J). If p < 2, there are also such w_J, 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/(2mp+p−2)}(log(e+[w_J]))^{−C}N_2(w_J).
> (c) ‖A_{𝒮,m}‖ ≤ CN_2(w)^{1+1/(m+1)}log(e+N_2(w)) for p ≥ 2, without the logarithm for p = 2. For the w_J, 𝒮_J of the first statement in (b), ‖A_{𝒮_J,m}‖ ≥ cN_2(w_J)^{1+1/(m−1+s)}(log(e+N_2(w_J)))^{−C}.

So for (M2) and p ≥ 2 the best exponent of the characteristic (infimum) is exactly 1/(mp+2); **for p = 2 it is 1/(2m+2)**, and the best power of the norm is 1+1/(m+1). For p < 2 the best exponent lies between max(1/(mp+p′),1/(2mp+p−2)) and max(1/(mp+p′),1/(2mp−2)). So it is 1/(mp+p′) if mp ≥ 2+p′. For the other pairs (m,p) see Section 9.

> **Theorem 3 (the examples, for general kernels).** Let m ≥ 2, n ≥ 1, 1 < p < ∞, and let T_1,…,T_M be m-linear Calderón–Zygmund operators with kernels K_i(x−y_1,…,x−y_m), K_i ∈ C¹(ℝ^{mn}∖{0}) homogeneous of degree −mn.
> (a) Suppose that K_i(s_1u,…,s_mu) = 0 for all i, all s_1,…,s_m > 0 and some unit vector u. Then there are w_J ∈ A_{mp}, [w_J] → ∞, and 2-Carleson 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/(mp+1)}max_i‖T_i‖ and ‖A_{𝒮_J,m}‖ ≥ c(max_i‖T_i‖)^{1+1/m}.
> (b) Suppose that K_i(−e,…,−e) = −K_i(e,…,e) for all i and some unit vector e; for instance, that all K_i are odd. Then there are w_J, 𝒮_J as in the first statement of Theorem 2(b) and in Theorem 2(c), with max_i‖T_i‖ in place of N_2.
> (c) Let p ≤ 2 and K_i(−ς_1e,…,−ς_me) = −K_i(ς_1e,…,ς_me) for all i, all signs ς_1,…,ς_m and some unit vector e; for instance, let all K_i be odd. Then there are w_J ∈ A_{mp}, [w_J] → ∞, and 2-Carleson 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/(2mp+p−2)}(log(e+[w_J]))^{−C}max_i‖T_i‖.

Theorem 3(a) applies to R_1^{(1)},…,R_1^{(m)} for n ≥ 2 (u = e_2). For p > 2 the exponent 1/(mp+1) is larger than the exponent 1/((m+1)p−1) of [SL4, Theorem 3(b)]. Theorem 3(b), (c) apply to all R_j^{(i)}, for every n ≥ 1.

| p = 2, all functions weighted | exponent of [w]_{A_{2m}} | power of the norm |
|---|---|---|
| (M1): R_1^{(1)},…,R_1^{(m)}, n ≥ 2 | 1/(2m+1) | 1+1/m |
| (M2): all R_j^{(i)}, n ≥ 1 | 1/(2m+2) | 1+1/(m+1) |

For m = 1 these formulas give 1/3, 2 and 1/4, 3/2. These are the known values for linear families that characterize H¹, with common zeros of the kernels and without them ([SL3, Corollary 3, Theorem 4]). The unchecked sketch in the brief (exponent 1/(4m) for (M2)) is not the truth for m ≥ 2: 1/(2m+2) is larger.

**Ledger.** Theorems 1, 2, 3: [proved] in Sections 2–7. Used from earlier parts of the project: Theorem 1(b) for p ≤ 2 is [SL4, Theorem 3(b)] (audited); thinning [SL2, Lemma 1]; the count of cubes in Section 5 follows [SL2, 5.4]. Theorem 2 for p < 2 and mp < 2+p′: only the bounds from both sides are [proved]; what we expect there is [heuristic], Section 9. Numerical checks, Section 10 [numerical, not used].

**Main idea.** (1) *Hölder's inequality on a hidden set.* Let f = φσ, g = ψw. Suppose that every cube R of the family contains a set H_R, |H_R| ≥ c|R|, the H_R being disjoint, such that the operators see from H_R both ⟨f⟩_R^m and, in the dual sense, ⟨g⟩_R⟨f⟩_R^{m−1}. Then the norm N controls Σ⟨f⟩_R^rw(H_R) and Σ(⟨g⟩_R⟨f⟩_R^{m−1})^{r′}σ(H_R), and |H_R| ≤ w(H_R)^{1/r}σ(H_R)^{1/r′} gives Σ⟨f⟩_R^m⟨g⟩_R|R| ≤ CN^{1+1/m}, whatever the positions of the masses of f and g in R are. (2) *Two random signs.* For m ≥ 2 the operator R_1^{(2)}−R_1^{(1)} has the kernel (y_1−y_2)_1|…|^{−mn−1}; its sign does not depend on x. With the same signs on two functions all terms are ≥ 0. This removes the cancellation between different scales that causes the loss for m = 1. (3) The remaining loss comes from chains of cubes; their length is controlled by the same inequalities.

---

## 2. Tools

**2.1 Conventions.** f = φσ has ‖f‖_{L^r(w)} = ‖φ‖_{L^r(σ)}, since σ^rw = σ. The dual space of L^r(w) with respect to dx is L^{r′}(σ), that of L^p(w) consists of the g = ψw with the norm ‖ψ‖_{L^{p′}(w)}. As w^{1/r}σ^{1/r′} = 1, Hölder's inequality gives
 |E| ≤ w(E)^{1/r}σ(E)^{1/r′} for measurable E. (2.1)
For a cube R let K_R = ⟨w⟩_R⟨σ⟩_R^{r−1}. So 1 ≤ K_R ≤ [w]. We shall often use
 ⟨σ⟩_R^rw(R) = K_Rσ(R), ⟨σ⟩_R^mw(R) = K_R^{1/p}σ(R)^{1/p}w(R)^{1/p′}. (2.2)
(The first is clear; the second follows from ⟨σ⟩_R^{mp}w(R)^p = K_Rσ(R)w(R)^{p−1}.) Operators bounded on bounded functions with bounded support are extended to L^r(w)×…×L^r(w) by continuity. Functions in L^r(w) with bounded support are integrable; if x has a positive distance from the support of one f_i, all with bounded support, T(f_1,…,f_m)(x) is given by the absolutely convergent integral, for almost every such x.

**2.2 Thin families.** A family is η-thin if the cubes R′ of the family with R′ ⊊ R cover at most η|R|, for each of its cubes R. A finite Λ-Carleson family is a union of at most Λ/η+1 η-thin families [SL2, Lemma 1]. Subfamilies of thin families are thin. So for upper bounds (and by monotone convergence) 𝒮 may be assumed to be finite and thin.

**2.3 Principal cubes and classes.** Let 𝒮_0 be a finite η-thin family, 0 < η ≤ ½, of cubes contained in Q ∈ 𝒟, and a_R = ⟨σ⟩_R. The principal cubes 𝒫 ⊂ 𝒮_0 are: the maximal cubes of 𝒮_0, and with P ∈ 𝒫 the maximal R ∈ 𝒮_0, R ⊂ P, with a_R > 2a_P. Let π(R) be the smallest P ∈ 𝒫 that contains R; so a_R ≤ 2a_{π(R)}, and P′ ⊊ P in 𝒫 implies a_{P′} > 2a_P. For i ≥ 0 let 𝒮_0^i = {R: 2^{−i}a_{π(R)} < a_R ≤ 2^{1−i}a_{π(R)}}, for R ∈ 𝒮_0^i let h(R) be the number of R′ ∈ 𝒮_0^i with π(R′) = π(R), R′ ⊋ R, and 𝒮_0^{i,h} = {R ∈ 𝒮_0^i: h(R) = h}.

**Lemma 1.** (i) *If e(R) ⊂ R, then Σ_{R∈𝒮_0^{i,h}}a_R^m1_{e(R)} ≤ 2^{m+1}sup_{R∈𝒮_0^{i,h}}a_R^m1_{e(R)} at every point.* (ii) *Σ_{R∈𝒮_0^{i,h}}σ(R) ≤ 2^{1−i}η^hΣ_{P∈𝒫}σ(P).* (iii) *Let Σ_{R∈𝒮_0,R⊂Q′}σ(R) ≤ Mσ(Q′) for all Q′ ∈ 𝒟. For 1 ≤ s < ∞ there are κ = κ(s) > 0, C = C(s) with ‖Σ_{R∈𝒮_0^{i,h}}1_R‖_{L^s(σ)} ≤ C(2^{−i}η^h)^κMσ(Q)^{1/s}. Also ‖Σ_{R∈𝒮_0}1_R‖_{L^s(σ)} ≤ CMσ(Q)^{1/s}.*
Proof. Different cubes of 𝒮_0^{i,h} with the same π(R) are disjoint, because R′ ⊋ R implies h(R′) < h(R). (i) Let R_1 ⊋ … ⊋ R_a be the cubes of 𝒮_0^{i,h} with x ∈ e(R_b), P_b = π(R_b). Then P_1 ⊋ … ⊋ P_a, so a_{P_b} ≤ 2^{−(a−b)}a_{P_a}, and Σ_ba_{R_b}^m ≤ 2^{(1−i)m}Σ_ba_{P_b}^m ≤ 2·2^{(1−i)m}a_{P_a}^m ≤ 2^{m+1}a_{R_a}^m. (ii) Let U_{P,h} be the union of the R ∈ 𝒮_0^{i,h} with π(R) = P. A cube R with h(R) = h+1 is strictly contained in one with h(R′) = h and the same i, π. So |U_{P,h}| ≤ η^h|P|, and σ(U_{P,h}) = Σa_R|R| ≤ 2^{1−i}a_Pη^h|P| = 2^{1−i}η^hσ(P). (iii) For s = 1 this is (ii). Let s > 1, v ≥ 0, ‖v‖_{L^{s′}(σ)} = 1, 1 < t < s′, M_σ the dyadic maximal function of the measure σ, G = (M_σ(v^t))^{1/t}. Then ∫_{U_{P,h}}vσ ≤ σ(U_{P,h})^{1/t′}(∫_Pv^tσ)^{1/t} ≤ (2^{1−i}η^h)^{1/t′}σ(P)inf_PG. The cubes P ∈ 𝒫 with inf_PG > λ have total σ-measure ≤ Mσ({G > λ}∩Q) (add the hypothesis over the maximal ones); so Σ_Pσ(P)inf_PG ≤ M∫_QGσ ≤ CMσ(Q)^{1/s}. The last statement is proved in the same way with ∫_Rvσ ≤ σ(R)inf_RM_σv. ∎

**2.4 Packing constants.** m_σ(𝒮) = max(1, sup_{Q∈𝒟}σ(Q)^{−1}Σ_{R∈𝒮,R⊂Q}σ(R)), and m_w(𝒮) in the same way. If 𝒮 is ½-thin, the sets E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R} are disjoint and |E_R| ≥ ½|R|. By (2.1) ½|R| ≤ w(R)^{1/r}σ(E_R)^{1/r′}, so σ(R) ≤ CK_R^{1/(r−1)}σ(E_R); in the same way w(R) ≤ CK_Rw(E_R). Hence
 m_σ(𝒮) ≤ C[w]^{1/(r−1)}, m_w(𝒮) ≤ C[w]. (2.3)

**2.5 Random signs.** ε = (ε_R) are independent random signs, 𝔼 the mean value. For numbers b_R and 0 < s < ∞, 𝔼|Σε_Rb_R|^s ≥ c_s(Σ|b_R|²)^{s/2} ≥ c_ssup_R|b_R|^s, and 𝔼|Σε_Rb_R|^s ≤ C_s(Σ|b_R|²)^{s/2} (Khinchine).

**2.6 What the operators see.** Let P be a cube, ℓ = ℓ(P), c_0 > 0, and let A, B ⊂ P be such that (x−y)_j has a constant sign and |(x−y)_j| ≥ c_0ℓ for x ∈ A, y ∈ B. Let f_1,…,f_m, g ≥ 0 have bounded support. The kernel of R_j^{(1)} is (x−y_1)_j|(x−y_1,…,x−y_m)|^{−mn−1}. Its sign depends only on (x−y_1)_j, and it is at least cℓ^{−mn} in absolute value if in addition all points lie in P. So, with c = c(c_0,n,m) and T^{*1} for the adjoint in the first function (∫gT(f_1,…,f_m) = ∫f_1T^{*1}(g,f_2,…,f_m)),
 |R_j^{(1)}(f_11_B,f_2,…,f_m)(x)| ≥ cℓ^{−mn}∫_Bf_1·Π_{i≥2}∫_Pf_i, x ∈ A; (2.4)
 |(R_j^{(1)})^{*1}(g1_B,f_2,…,f_m)(y)| ≥ cℓ^{−mn}∫_Bg·Π_{i≥2}∫_Pf_i, y ∈ A. (2.5)
Nothing is assumed about f_2,…,f_m outside P. Let D = R_1^{(2)}−R_1^{(1)}. Its kernel is (y_1−y_2)_1|(x−y_1,…,x−y_m)|^{−mn−1}. If j = 1 and ς = ±1 is the sign of (y_1−y_2)_1 for y_1 ∈ A, y_2 ∈ B, then
 ςD(f_11_A,f_21_B,f_3,…,f_m)(x) ≥ 0 for all x ∈ ℝⁿ, and ≥ cℓ^{−mn}∫_Af_1∫_Bf_2·Π_{i≥3}∫_Pf_i for x ∈ P. (2.6)

**2.7 The characteristic against the norm** ([SL4, 5.4]). *Let N = max(‖R_1^{(1)}‖,‖R_1^{(2)}‖). Then*
 1 ≤ [w] ≤ CN^{p(m+1)/m}; in particular N ≥ c. (2.7)
Proof. Let q be a cube, q^* = q−2ℓ(q)e_1. By (2.4) (for R_1^{(1)}, and for R_1^{(2)} after exchanging y_1, y_2) |R_1^{(1)}(σ1_q,…,σ1_q)| ≥ c⟨σ⟩_q^m on q^* and |R_1^{(2)}(σ1_q,1_{q^*},σ1_q,…,σ1_q)| ≥ c⟨σ⟩_q^{m−1} on q. As p/r = 1/m, the norm inequalities give ⟨σ⟩_q^{mp}w(q^*) ≤ CN^pσ(q) and ⟨σ⟩_q^{(m−1)p}w(q) ≤ CN^pσ(q)^{(m−1)/m}w(q^*)^{1/m}. Insert the first into the second: ⟨σ⟩_q^{mp−1}⟨w⟩_q ≤ CN^{p+p/m}. ∎

**2.8 Reduction to testing.** For a finite family 𝒮 ⊂ 𝒟 let τ_1(𝒮), τ_2(𝒮) be the best constants in the following inequalities.
(T1) For all Q ∈ 𝒟 and ψ ≥ 0: Σ_{R∈𝒮,R⊂Q}⟨σ⟩_R^m∫_Rψw ≤ τ_1σ(Q)^{1/p}‖ψ‖_{L^{p′}(w)}.
(T2) For all G ∈ 𝒟, all finite families ℱ ⊂ 𝒟 of cubes in G, all numbers c_F > 0 (F ∈ ℱ) with c_{F′} > 2c_F whenever F′ ⊊ F, and all pairwise disjoint subfamilies 𝒮_F ⊂ {R ∈ 𝒮: R ⊂ F}:
 Σ_{F∈ℱ}c_F^mΣ_{R∈𝒮_F}⟨σ⟩_R^mw(R) ≤ τ_2w(G)^{1/p′}X^m, X = (Σ_{F∈ℱ}c_F^rσ(F))^{1/r}. (2.8)

**Proposition 1.** *‖A_{𝒮,m}‖ ≤ C(τ_1(𝒮)+τ_2(𝒮)).*
Proof (as in [SL4, 5.3]). By duality and Hölder's inequality, Σ_RΠ_j⟨φ_jσ⟩_R∫_Rψw ≤ Π_j(Σ_R⟨φ_jσ⟩_R^m∫_Rψw)^{1/m}, it is enough to show Σ_R⟨φσ⟩_R^m∫_Rψw ≤ C(τ_1+τ_2)‖φ‖^m_{L^r(σ)}‖ψ‖_{L^{p′}(w)} for φ, ψ ≥ 0. Let ⟨φ⟩_R^σ = σ(R)^{−1}∫_Rφσ. Let ℱ ⊂ 𝒮 contain the maximal cubes of 𝒮 and with F the maximal R ∈ 𝒮, R ⊊ F, with ⟨φ⟩_R^σ > 2⟨φ⟩_F^σ; π(R) is the smallest F ∈ ℱ with R ⊂ F, and c_F = ⟨φ⟩_F^σ. So ⟨φσ⟩_R ≤ 2c_{π(R)}⟨σ⟩_R, and Σ_Fc_F^r1_F ≤ C(M_σφ)^r, hence Σ_Fc_F^rσ(F) ≤ C‖φ‖^r_{L^r(σ)}. (We drop the cubes on which φ = 0.) Let 𝒢, ϖ, d_G be the same objects for (ψ,w); Σ_Gd_G^{p′}w(G) ≤ C‖ψ‖^{p′}_{L^{p′}(w)}.
*Cubes with ϖ(R) ⊂ π(R) = F.* Let G = ϖ(R). A cube of ℱ that contains G contains R, hence F; so π(G) = F. With ψ_F = sup{d_G1_G: G ∈ 𝒢, π(G) = F} we get ∫_Rψw ≤ 2d_Gw(R) ≤ 2∫_Rψ_Fw, and Σ_F‖ψ_F‖^{p′}_{L^{p′}(w)} ≤ Σ_Gd_G^{p′}w(G). By (T1) for Q = F these cubes contribute at most Cτ_1Σ_Fc_F^mσ(F)^{1/p}‖ψ_F‖_{L^{p′}(w)} ≤ Cτ_1(Σ_Fc_F^rσ(F))^{1/p}(Σ_F‖ψ_F‖^{p′})^{1/p′} (mp = r).
*Cubes with π(R) = F ⊊ ϖ(R) = G.* In the same way ϖ(F) = G. For G ∈ 𝒢 let ℱ_G = {F ∈ ℱ: ϖ(F) = G, F ≠ G} and 𝒮_F = {R ∈ 𝒮: π(R) = F, ϖ(R) = G} for F ∈ ℱ_G. By (T2) these cubes contribute at most CΣ_Gd_GΣ_{F∈ℱ_G}c_F^mΣ_{R∈𝒮_F}⟨σ⟩_R^mw(R) ≤ Cτ_2Σ_Gd_Gw(G)^{1/p′}(Σ_{F∈ℱ_G}c_F^rσ(F))^{1/p}; use Hölder's inequality. ∎

**2.9 Dilated cubes.** Let 𝔸 = 𝔸(w) be the supremum of ‖A_{𝒮,m}‖ over all dyadic lattices and all finite ½-thin families 𝒮.

**Lemma 2.** *Let 𝒮 be finite and ½-thin, k ≥ 0, and for R ∈ 𝒮 let P_R ⊃ R be a cube with ℓ(P_R) ≤ 2^kℓ(R). Then ‖Σ_{R∈𝒮}⟨f⟩_{P_R}^m1_R‖_{L^p(w)} ≤ C(k+1)𝔸‖f‖^m_{L^r(w)} for f ≥ 0.*
Proof. There are 3ⁿ dyadic lattices such that every cube P lies in a cube of one of them with side ≤ 6ℓ(P). Split 𝒮 into 3ⁿ parts; so we may assume P_R ⊂ P_R′ ∈ 𝒟^β, ℓ(P_R′) ≤ 6·2^kℓ(R), with the same β for all R. Let 𝒵 be the set of the pairs (R,S), R ∈ 𝒮, S ∈ 𝒟^β, S∩R ≠ ∅, ½ℓ(R) < ℓ(S) ≤ ℓ(R). Then S ⊂ P_R′ (both are in 𝒟^β and S meets P_R′), and 1_R ≤ Σ_{S:(R,S)∈𝒵}1_S. A cube S belongs to at most C pairs, and Σ_{(R,S)∈𝒵,S⊂Q}|S| ≤ C|Q| for Q ∈ 𝒟^β, because 𝒮 is 2-Carleson.
Let P_0 be a maximal cube of {P_R′}. For S ∈ 𝒟^β, S ⊂ P_0 let n(S) be the number of (R,S_1) ∈ 𝒵 with P_R′ ⊂ P_0, S ⊂ S_1. Let ch(P_0) be the set of the maximal S ∈ 𝒟^β, S ⊊ P_0, with ⟨f⟩_S > 4⟨f⟩_{P_0} or n(S) > t. If t = t(n) is large, they cover at most ½|P_0|. Consider the pairs (R,S_1) with P_R′ ⊂ P_0 such that P_R′ is not contained in a cube of ch(P_0). For them ⟨f⟩_{P_R′} ≤ 4⟨f⟩_{P_0}. *For almost every x ∈ P_0 the number of these pairs with x ∈ S_1 is at most C(k+1).* If x lies in no cube of ch(P_0), it is ≤ t (take a small S ∋ x). Let x ∈ S ∈ ch(P_0), and let Ŝ be the parent of S. At most t+C pairs have S_1 ⊃ Ŝ. For the others S_1 ⊂ S, while P_R′ ⊋ S; so ℓ(S) < ℓ(P_R′) ≤ 6·2^kℓ(R) ≤ 12·2^kℓ(S_1) ≤ 12·2^kℓ(S). These are at most k+5 sizes, for each size one cube S_1 ∋ x, and at most C cubes R.
We repeat this with every S ∈ ch(P_0) that contains some P_R′ in place of P_0, for the pairs with P_R′ ⊂ S, and so on; the process ends since there are finitely many P_R′. The cubes P_0 of all steps form a finite ½-thin family 𝒮′ ⊂ 𝒟^β, and Σ_{R∈𝒮}⟨f⟩_{P_R}^m1_R ≤ C(k+1)Σ_{P∈𝒮′}⟨f⟩_P^m1_P almost everywhere. ∎

---

## 3. The testing condition (T2)

Let 𝒮 be finite and η-thin; η = η(n,m,p) ≤ 1/8 is chosen in Lemma 3. We fix G, ℱ, c_F, 𝒮_F as in (T2) and X from (2.8). Let φ° = Σ_{F∈ℱ}c_F1_F. At each point the numbers c_F grow geometrically, so φ° ≤ 2sup{c_F: F ∋ x} and ‖φ°‖_{L^r(σ)} ≤ 2X. N = max(‖R_1^{(1)}‖,‖R_1^{(2)}‖).

**3.1 Classes of K_R.** For l = 0, 1, … let 𝒮_{F,l} = {R ∈ 𝒮_F: 2^l ≤ K_R < 2^{l+1}}, a non-empty set only for 2^l ≤ [w]; ℳ_{F,l} is the set of the maximal cubes of 𝒮_{F,l}.

**Lemma 3.** *If η is small enough, depending on n, m, p, then Σ_{R∈𝒮_{F,l}}⟨σ⟩_R^mw(R) ≤ 2Σ_{R∈ℳ_{F,l}}⟨σ⟩_R^mw(R).*
Proof. Let R_0 ∈ 𝒮_{F,l} and let R_1, R_2, … be the maximal cubes of 𝒮_{F,l} that are strictly contained in R_0; Σ|R_i| ≤ η|R_0|. Put x_i = σ(R_i)/σ(R_0), y_i = w(R_i)/w(R_0). Then Σx_i ≤ 1, Σy_i ≤ 1, and x_i^{r−1}y_i = (K_{R_i}/K_{R_0})(|R_i|/|R_0|)^r, so
 x_i^{1/r′}y_i^{1/r} ≤ 2|R_i|/|R_0|, Σ_ix_i^{1/r′}y_i^{1/r} ≤ 2η.
By (2.2) the quotient of the terms ⟨σ⟩_R^mw(R) for R_i and R_0 is (K_{R_i}/K_{R_0})^{1/p}x_i^{1/p}y_i^{1/p′} ≤ 2x_i^{1/p}y_i^{1/p′}. If p ≥ r′ put κ = r′/p; then x^{1/p}y^{1/p′} = (x^{1/r′}y^{1/r})^κy^{1−κ}. If p < r′ put κ = r/p′ < 1; then x^{1/p}y^{1/p′} = (x^{1/r′}y^{1/r})^κx^{1−κ}. (Check of the second exponent of the first case: κ/r+1−κ = 1−κ/r′ = 1−1/p; of the second: κ/r′+1−κ = 1−κ/r = 1−1/p′.) By Hölder's inequality Σ_i2x_i^{1/p}y_i^{1/p′} ≤ 2(2η)^κ ≤ ½ if η is small. So the sums over the successive generations of 𝒮_{F,l} decrease at least by the factor ½. ∎

Let ℳ_l = ∪_Fℳ_{F,l}. For R ∈ ℳ_l let F(R) be the cube F with R ∈ 𝒮_F, and b_R = c_{F(R)}⟨σ⟩_R. By Lemma 3
 the left side of (2.8) is at most 2Σ_{0≤l≤log₂[w]}T_l, T_l = Σ_{R∈ℳ_l}b_R^mw(R). (3.1)
The cubes of ℳ_{F,l} are disjoint for fixed F and l. Hence for all signs
 |Σ_{R∈ℳ_l}ε_Rc_{F(R)}1_R| ≤ φ°, (3.2)
 Σ_{R∈ℳ_l}b_R^rw(R) = Σ_{R∈ℳ_l}c_{F(R)}^rK_Rσ(R) ≤ 2^{l+1}X^r. (3.3)

**3.2 Hidden sets.** For R ∈ ℳ_l let q_R be a cube of the grid of side ℓ(R)/8 in R with the largest σ(q_R), so σ(q_R) ≥ 8^{−n}σ(R), and let t_R be the first coordinate of its centre. Let E_R = R∖∪{R′ ∈ ℳ_l: R′ ⊊ R}; these sets are disjoint and |E_R| ≥ (1−η)|R|. The points of R with |y_1−t_R| < ℓ(R)/4 form a set of measure ≤ ½|R|. So for ς = 1 or for ς = −1 the set
 H_R = {y ∈ E_R: ς(y_1−t_R) ≥ ℓ(R)/4} satisfies |H_R| ≥ |R|/8. (3.4)
We fix such a sign ς_R. For y ∈ H_R and z ∈ q_R we have ς_R(y−z)_1 ≥ ℓ(R)/8. The sets H_R, R ∈ ℳ_l, are disjoint.

**Lemma 4.** (C1) Σ_{R∈ℳ_l}(⟨w⟩_Rb_R^{m−1})^{r′}σ(H_R) ≤ C(Nw(G)^{1/p′}X^{m−1})^{r′}. (C2) Σ_{R∈ℳ_l}b_R^rw(H_R) ≤ CN^pX^r.
Proof. (C2) Let f_ε = Σ_Rε_Rc_{F(R)}σ1_{q_R}. By (3.2) |f_ε| ≤ φ°σ, so ‖f_ε‖_{L^r(w)} ≤ 2X. For x ∈ H_R, (2.4) with j = 1, P = R, A = H_R, B = q_R and φ° ≥ c_{F(R)} on R give
 |R_1^{(1)}(c_{F(R)}σ1_{q_R},φ°σ,…,φ°σ)(x)| ≥ cℓ(R)^{−mn}(c_{F(R)}σ(R))^m = cb_R^m.
By 2.5, 𝔼|R_1^{(1)}(f_ε,φ°σ,…,φ°σ)|^p ≥ cb_R^{mp} on H_R. Integrate with respect to w over the disjoint sets H_R.
(C1) Let h_R ≥ 0 be numbers, f_1^ε = Σ_Rε_Rς_Rh_Rσ1_{H_R}, f_2^ε = Σ_Rε_Rc_{F(R)}σ1_{q_R}, f_3 = … = f_m = φ°σ, with the same signs ε_R in f_1^ε and f_2^ε. Then ‖f_1^ε‖_{L^r(w)}^r = Σh_R^rσ(H_R) and ‖f_2^ε‖_{L^r(w)} ≤ 2X. For every x, 𝔼D(f_1^ε,f_2^ε,f_3,…)(x) = Σ_Rh_Rc_{F(R)}ς_RD(σ1_{H_R},σ1_{q_R},f_3,…)(x). By (2.6) all terms are ≥ 0, and for x ∈ R the term with the index R is at least cℓ(R)^{−mn}h_Rσ(H_R)(c_{F(R)}σ(R))^{m−1}. We integrate over G with respect to w:
 cΣ_R⟨w⟩_Rb_R^{m−1}h_Rσ(H_R) ≤ 𝔼∫_GD(f_1^ε,f_2^ε,f_3,…)w ≤ w(G)^{1/p′}·2N·(Σ_Rh_R^rσ(H_R))^{1/r}(2X)^{m−1}.
This holds for all h_R ≥ 0; by duality in ℓ^r we get (C1). ∎

**3.3 Hölder's inequality on the hidden sets.** Let a_R = w(H_R)/w(R) ∈ (0,1]. By (2.1) and (3.4) σ(H_R) ≥ c|R|^{r′}w(H_R)^{−1/(r−1)}, so ⟨w⟩_R^{r′}σ(H_R) ≥ cw(R)a_R^{−1/(r−1)} (note r′ = 1+1/(r−1)), and (C1) gives
 Σ_{R∈ℳ_l}b_R^{(m−1)r′}a_R^{−1/(r−1)}w(R) ≤ C(Nw(G)^{1/p′}X^{m−1})^{r′}. (3.5)
Also, since the sets H_R ⊂ R are disjoint,
 Σ_{R∈ℳ_l,R⊂R_0}a_Rw(R) ≤ w(R_0) for every cube R_0. (3.6)

**Proposition 2.** *Let N = max(‖R_1^{(1)}‖,‖R_1^{(2)}‖), θ = 1/(mp+1). Then T_l ≤ CN min(2^{lθ},N^{1/m})w(G)^{1/p′}X^m. Hence τ_2(𝒮) ≤ CN[w]^{1/(mp+1)} and τ_2(𝒮) ≤ CN^{1+1/m}log(e+N).*
Proof. Let 0 < A ≤ 1. For every subfamily ℳ′ ⊂ ℳ_l, by |R| ≤ 8|H_R|, (2.1), Hölder's inequality and (C1),
 Σ_{R∈ℳ′}b_R^mw(R) = Σb_R^m⟨w⟩_R|R| ≤ 8Σ_{R∈ℳ′}b_R·b_R^{m−1}⟨w⟩_R·w(H_R)^{1/r}σ(H_R)^{1/r′} ≤ CNw(G)^{1/p′}X^{m−1}(Σ_{R∈ℳ′}b_R^rw(H_R))^{1/r}. (3.7)
(i) By (C2) the last factor is ≤ CN^{1/m}X; so T_l ≤ CN^{1+1/m}w(G)^{1/p′}X^m. (ii) Let ℳ′ = {R: a_R ≤ A}. By (3.3) Σ_{ℳ′}b_R^rw(H_R) ≤ A2^{l+1}X^r. So these cubes contribute at most CN(A2^l)^{1/r}w(G)^{1/p′}X^m to T_l. (iii) For the cubes with a_R > A, (3.6) gives Σw(R) ≤ A^{−1}w(G). By (2.2) and Hölder's inequality they contribute at most
 Σc_{F(R)}^mK_R^{1/p}σ(R)^{1/p}w(R)^{1/p′} ≤ 2^{(l+1)/p}(Σ_{R∈ℳ_l}c_{F(R)}^rσ(R))^{1/p}(A^{−1}w(G))^{1/p′} ≤ C2^{l/p}A^{−1/p′}X^mw(G)^{1/p′}.
Take A = 2^{−lθ}. Then (A2^l)^{1/r} = 2^{lθ}, because (1−θ)/r = θ, and 2^{l/p}A^{−1/p′} = 2^{l(1/p+θ/p′)} = 2^{lθ(m+1)}, because 1/p = θ(m+1/p). With v = 2^{lθ} we have T_l ≤ C(Nv+v^{m+1})w(G)^{1/p′}X^m. If v ≤ N^{1/m}, this is ≤ 2CNv(…); if v > N^{1/m}, use (i). The sum over 0 ≤ l ≤ log₂[w] gives the two bounds for τ_2; for the second one use log[w] ≤ C log(e+N), (2.7). ∎

**3.4 Cubes that split.** This is needed for the family (M2) only.

**Lemma 5.** *Let 0 < ε_1 ≤ ¼, γ = 1/32, θ_0 = ε_1γⁿ, w ∈ A_r. For every cube R there are an integer k = k(R) ≥ 0, a cube R^♯ ⊂ R with ℓ(R^♯) = 4^{−k}ℓ(R), cubes q(R), q′(R) of the grid of side γℓ(R^♯) in R^♯ and an index j(R) such that*
 w(q(R)) ≥ θ_0(1−ε_1)^kw(R), w(q(R)) ≥ θ_0w(R^♯), σ(q′(R)) ≥ θ_0σ(R^♯), ⟨σ⟩_{R^♯} ≥ 3^k⟨σ⟩_R, K_{R^♯} ≥ K_R,
*and (x−y)_{j(R)} has a constant sign and absolute value ≥ γℓ(R^♯) for x ∈ q(R), y ∈ q′(R).*
Proof ([SL2, Lemma 7, Step 1]). The cubes of the grid of a cube P of side ℓ are numbered by a ∈ {0,…,31}ⁿ; q_a, q_{a′} are called separated if |a_j−a_j′| ≥ 2 for some j; then |(x−y)_j| ≥ γℓ, with constant sign, for x ∈ q_a, y ∈ q_{a′}. If there are separated cubes q, q′ of the grid with w(q) ≥ θ_0w(P) and σ(q′) ≥ θ_0σ(P), put P^♯ = P, k = 0. Otherwise let q_1, q_2 be the cubes of the grid with the largest value of σ and of w. As γⁿ ≥ θ_0, q_1 and q_2 are not separated; every q that is separated from q_1 has w(q) < θ_0w(P), and every q′ that is separated from q_2 has σ(q′) < θ_0σ(P). The other cubes lie in 3q_1∪3q_2 ⊂ 5q_1. So there is a cube P_1 ⊂ P of side ℓ/4 (5γ ≤ ¼) with w(P_1) ≥ (1−ε_1)w(P), σ(P_1) ≥ (1−ε_1)σ(P). Then ⟨σ⟩_{P_1} ≥ 4ⁿ·¾⟨σ⟩_P ≥ 3⟨σ⟩_P and K_{P_1} ≥ 3^rK_P. Repeat this with P_1. The process stops, because K ≤ [w]. ∎

**Corollary.** *[w] ≤ CN_2(w)^p.* (3.8)
Proof. Apply Lemma 5 to a cube R (ε_1 = ¼). By (2.4) with P = R^♯ we have |R_{j(R)}^{(1)}(σ1_{q′(R)},σ1_{R^♯},…,σ1_{R^♯})| ≥ c⟨σ⟩_{R^♯}^m on q(R). So c⟨σ⟩_{R^♯}^{mp}w(R^♯) ≤ N_2^pσ(R^♯), that is K_R ≤ K_{R^♯} ≤ CN_2^p. ∎

**3.5 (T2) for the family (M2).**

**Proposition 3.** *Let N = N_2(w).* (a) *Let 1 < p < ∞, α = 1/(m(p−1)+1). Then T_l ≤ C2^{lα}N^{1−α}w(G)^{1/p′}X^m. Hence τ_2(𝒮) ≤ C[w]^αN^{1−α}, and this is ≤ CN[w]^{1/(mp+p′)} and ≤ CN^{1+1/(m−1+p′)}.*
(b) *Let p ≥ 2. Then T_l ≤ CN min(2^{l/(mp+2)},N^{1/(m+1)})w(G)^{1/p′}X^m. Hence τ_2(𝒮) ≤ CN[w]^{1/(mp+2)} and τ_2(𝒮) ≤ CN^{1+1/(m+1)}log(e+N).*
Proof. (a) Let t = 1−α. Then
 b_R^m = (b_R^r)^α·(b_R^{(m−1)r′}a_R^{−1/(r−1)})^{t/r′}·a_R^{t/r}.
(Exponent of b_R: αr+(m−1)(1−α) = α(r−m+1)+m−1 = m, because r−m+1 = 1/α. Exponent of a_R: −t/((r−1)r′)+t/r = 0.) Since α+t/r′+t/r = 1, Hölder's inequality for the sum over R ∈ ℳ_l with the weights w(R), (3.3), (3.5) and (3.6) (R_0 = G) give
 T_l ≤ C(2^lX^r)^α(Nw(G)^{1/p′}X^{m−1})^tw(G)^{t/r} = C2^{lα}N^{1−α}X^mw(G)^{t(1/p′+1/r)},
and t(1/p′+1/r) = 1/p′, because t = αm(p−1) and 1/p′+1/r = (r−m+1)/r = 1/(αmp). The sum over l is geometric. By (3.8) [w]^{1/p} ≤ CN, so ([w]/N)^α ≤ C[w]^{α/p′}, and p′/α = p′(m(p−1)+1) = mp+p′. Again by (3.8) [w]^αN^{1−α} ≤ CN^{1+(p−1)α}, and (p−1)α = 1/(m+1/(p−1)) = 1/(m−1+p′).
(b) We apply Lemma 5 to every R ∈ ℳ_l, with ε_1 = ε_1(m,p) such that (1−ε_1)^{−1} ≤ 3^{2m/(mp+2)}.
*Square function.* ∫_G(Σ_{R∈ℳ_l}9^{mk(R)}b_R^{2m}1_{q(R)})^{p/2}w ≤ CN^pX^{mp}. (3.9)
Let f_ε = Σ_Rε_Rc_{F(R)}σ1_{q′(R)}; by (3.2) |f_ε| ≤ φ°σ. For x ∈ q(R), (2.4) with P = R^♯ gives |R_{j(R)}^{(1)}(c_{F(R)}σ1_{q′(R)},φ°σ,…,φ°σ)(x)| ≥ c(c_{F(R)}⟨σ⟩_{R^♯})^m ≥ c3^{mk(R)}b_R^m. By Khinchine's inequality 𝔼∫|R_j^{(1)}(f_ε,φ°σ,…,φ°σ)|^pw is at least c times the integral in (3.9) with the sum restricted to j(R) = j; and it is ≤ CN^pX^{mp}. Add over j.
*First bound.* Let s = 2/(r+2), t = r/(r+2), so s+t = 1 and ms+(m−1)t+t = m. Then
 b_R^m = (b_R^{2m})^{s/2}(b_R^{(m−1)r′}a_R^{−1/(r−1)})^{t/r′}a_R^{t/r}(b_R^r)^{t/r}, s/2+t/r′+t/r+t/r = 1.
Let S_1 = Σ9^{mk(R)}b_R^{2m}1_{q(R)}, S_2 = Σb_R^{(m−1)r′}a_R^{−1/(r−1)}1_R, S_3 = Σa_R1_R, S_4 = Σb_R^r1_R, sums over R ∈ ℳ_l. By Lemma 5, w(R) ≤ C(1−ε_1)^{−k(R)}w(q(R)) and (1−ε_1)^{−k(R)} ≤ (9^{mk(R)})^{s/2}. So, by Hölder's inequality at each point,
 T_l ≤ C∫Σ_R(1−ε_1)^{−k(R)}b_R^m1_{q(R)}w ≤ C∫_GS_1^{s/2}S_2^{t/r′}S_3^{t/r}S_4^{t/r}w.
Hölder's inequality with the exponents s/p, t/r′, t/r and s/p′ (their sum is s+t = 1) for the factors S_1^{s/2}, S_2^{t/r′}, S_4^{t/r}, S_3^{t/r}, and (3.9), (3.5), (3.3) give
 T_l ≤ C(NX^m)^s(Nw(G)^{1/p′}X^{m−1})^t(2^lX^r)^{t/r}(∫_GS_3^{p′/2}w)^{s/p′}
(note (t/r)(p′/s) = p′/2). As p′/2 ≤ 1 and ∫_GS_3w ≤ w(G) by (3.6), the last integral is ≤ w(G). So T_l ≤ CN2^{l/(r+2)}X^mw(G)^{1/p′}.
*Second bound.* Let s = 2/(m+1), t = m/(m+1). Then b_R^m = (b_R^{2m})^{s/2}(b_R^{(m−1)r′}a_R^{−1/(r−1)})^{t/r′}a_R^{t/r}, s/2+t/r′+t/r = 1, and (1−ε_1)^{−k} ≤ 9^{mks/2} also for this s (it is larger). In the same way, with the exponents s/p, t/r′ and 1−s/p−t/r′ = 1/((m+1)p′) for S_1^{s/2}, S_2^{t/r′}, S_3^{t/r},
 T_l ≤ C(NX^m)^s(Nw(G)^{1/p′}X^{m−1})^t(∫_GS_3^{p′/p}w)^{1/((m+1)p′)} ≤ CN^{s+t}X^mw(G)^{1/p′},
because p′/p = 1/(p−1) ≤ 1, ms+(m−1)t = m and t+1/(m+1) = 1. Here s+t = 1+1/(m+1). The sum over 0 ≤ l ≤ log₂[w] gives the bounds for τ_2; log[w] ≤ C log(e+N). ∎

---

## 4. The testing condition (T1): what follows from random signs

**Proposition 4.** *Let 𝒮 be finite and η-thin, η ≤ 1/8, N = max(‖R_1^{(1)}‖,‖R_1^{(2)}‖). Then* (a) *τ_1(𝒮) ≤ C([w]m_σ(𝒮))^{1/p};* (b) *τ_1(𝒮) ≤ CN_2(w)m_σ(𝒮)^{1/2};* (c) *m_σ(𝒮) ≤ CN^{2/(2m−1)}.*
Proof. Fix Q ∈ 𝒟 and ψ ≥ 0, ‖ψ‖_{L^{p′}(w)} = 1. Let 𝒮_0 = {R ∈ 𝒮: R ⊂ Q}, a_R = ⟨σ⟩_R; we use the classes 𝒮_0^{i,h} of 2.3. Note Σ_{P∈𝒫}σ(P) ≤ m_σσ(Q), m_σ = m_σ(𝒮).
(a) For fixed i, h Lemma 1(i) gives Σ_{R∈𝒮_0^{i,h}}a_R^m1_R ≤ C(Σ_{R∈𝒮_0^{i,h}}a_R^{mp}1_R)^{1/p}. Hence, by (2.2) and Lemma 1(ii),
 Σ_{R∈𝒮_0^{i,h}}a_R^m∫_Rψw ≤ C(Σ_{R∈𝒮_0^{i,h}}a_R^rw(R))^{1/p} ≤ C([w]Σ_{R∈𝒮_0^{i,h}}σ(R))^{1/p} ≤ C([w]2^{−i}η^hm_σσ(Q))^{1/p}. (4.1)
Sum over i, h ≥ 0.
(b) Apply Lemma 5 with ε_1 = ¼ to every R ∈ 𝒮_0. Let ψ̃ = M_wψ (dyadic maximal function of the measure w); ‖ψ̃‖_{L^{p′}(w)} ≤ C. Then
 ∫_Rψw ≤ C(4/3)^{k(R)}w(q(R))·w(R)^{−1}∫_Rψw ≤ C(4/3)^{k(R)}∫_{q(R)}ψ̃w. (4.2)
Fix i, h, k, j and let 𝓡 = {R ∈ 𝒮_0^{i,h}: k(R) = k, j(R) = j}. By (2.4) with P = R^♯, |R_j^{(1)}(σ1_{q′(R)},σ1_Q,…,σ1_Q)| ≥ c⟨σ⟩_{R^♯}^m ≥ c3^{mk}a_R^m on q(R). By Lemma 1(i) with e(R) = q(R)
 Σ_{R∈𝓡}a_R^m1_{q(R)} ≤ C(Σ_{R∈𝓡}a_R^{2m}1_{q(R)})^{1/2} ≤ C3^{−mk}(Σ_{R∈𝓡}|R_j^{(1)}(σ1_{q′(R)},σ1_Q,…,σ1_Q)|²)^{1/2}.
By Khinchine's inequality (twice) and the definition of N_2 the L^p(w) norm of the right side is at most
 C3^{−mk}N_2(𝔼‖Σ_{R∈𝓡}ε_R1_{q′(R)}‖^r_{L^r(σ)})^{1/r}σ(Q)^{(m−1)/r} ≤ C3^{−mk}N_2‖Σ_{R∈𝒮_0^{i,h}}1_R‖^{1/2}_{L^{r/2}(σ)}σ(Q)^{(m−1)/r}.
As r/2 > 1, Lemma 1(iii) shows that this is ≤ C3^{−mk}(2^{−i}η^h)^{κ/2}N_2m_σ^{1/2}σ(Q)^{1/p}. Multiply by (4/3)^k, use (4.2) and Hölder's inequality with ψ̃, and sum over i, h, k and j.
(c) For R ∈ 𝒮_0 let q_R, ς_R, H_R be as in 3.2, with 𝒮_0 in place of ℳ_l: H_R ⊂ E_R = R∖∪{R′ ∈ 𝒮_0: R′ ⊊ R} are disjoint sets, |H_R| ≥ |R|/8. As in the proof of (C2), |R_1^{(1)}(σ1_{q_R},σ1_Q,…,σ1_Q)| ≥ ca_R^m on H_R. With f_ε = Σ_{R∈𝒮_0}ε_Rσ1_{q_R} we get from 2.5 and the last statement of Lemma 1(iii), since p/r = 1/m,
 cΣ_{R∈𝒮_0}a_R^rw(H_R) ≤ 𝔼∫|R_1^{(1)}(f_ε,σ1_Q,…,σ1_Q)|^pw ≤ N^p(𝔼‖f_ε‖^r_{L^r(w)})^{1/m}σ(Q)^{(m−1)/m} ≤ CN^pm_σ^{p/2}σ(Q). (4.3)
By |R| ≤ 8|H_R|, (2.1) and Hölder's inequality
 Σ_{R∈𝒮_0}σ(R) ≤ 8Σa_Rw(H_R)^{1/r}σ(H_R)^{1/r′} ≤ 8(Σa_R^rw(H_R))^{1/r}(Σσ(H_R))^{1/r′} ≤ CN^{1/m}m_σ^{1/(2m)}σ(Q). (4.4)
So m_σ ≤ C max(1,N^{1/m}m_σ^{1/(2m)}), and (c) follows, since N ≥ c. ∎

**Proof of Theorem 2(a) and of the upper bounds in Theorem 2(c).** By 2.2 let 𝒮 be finite and η-thin with the η of Lemma 3. Let N = N_2(w); it dominates the N of Propositions 2 and 4(c). By (2.3) and Proposition 4(b), τ_1(𝒮) ≤ CN[w]^{1/(2(r−1))} = CN[w]^{1/(2mp−2)}. With Propositions 1 and 3
 ‖A_{𝒮,m}‖ ≤ CN([w]^{1/(2mp−2)}+[w]^{1/(mp+2)}) (p ≥ 2), ‖A_{𝒮,m}‖ ≤ CN([w]^{1/(2mp−2)}+[w]^{1/(mp+p′)}) (p < 2).
For p ≥ 2 we have mp ≥ 4, so 2mp−2 ≥ mp+2. This is (a). By Proposition 4(b), (c), τ_1(𝒮) ≤ CN^{1+1/(2m−1)} ≤ CN^{1+1/(m+1)}, since 2m−1 ≥ m+1 and N ≥ c. For p > 2 Proposition 3(b), for p = 2 Proposition 3(a) (m−1+p′ = m+1) bounds τ_2(𝒮). ∎

**Remark.** The proof used only the operators R_j^{(1)}, 1 ≤ j ≤ n, and R_1^{(2)}. For p < 2 the same argument gives ‖A_{𝒮,m}‖ ≤ CN_2^{1+1/(m−1+p′)} if p′ ≤ m, and ≤ CN_2^{1+1/(2m−1)} otherwise.

---

## 5. The testing condition (T1) for the family (M1); proof of Theorem 1(a)

In this section T = R_1^{(1)} and N = max(‖R_1^{(1)}‖,‖R_1^{(2)}‖). 𝔸 is defined in 2.9.

**Proposition 5.** *There is C_1 = C_1(n,m,p) such that for every K_0 ≥ 1 and every finite ½-thin family 𝒮*
 τ_1(𝒮) ≤ C_1K_0^{−m}𝔸+C(K_0)N([w]^{1/(2mp−2)}+[w]^{1/(mp+p−1)}),
 τ_1(𝒮) ≤ C_1K_0^{−m}𝔸+C(K_0)N^{1+1/m}(log(e+N))².

Fix Q ∈ 𝒟, ψ ≥ 0 with ‖ψ‖_{L^{p′}(w)} = 1; 𝒮_0 = {R ∈ 𝒮: R ⊂ Q}, a_R = ⟨σ⟩_R, σ° = σ1_Q. So ‖σ°‖_{L^r(w)} = σ(Q)^{1/r}. We have to estimate Σ_{R∈𝒮_0}a_R^m∫_Rψw.

**5.1 Bad cubes.** For R ∈ 𝒮_0 let R̂ be a cube of one of 3ⁿ fixed dyadic lattices with 3R ⊂ R̂, ℓ(R̂) ≤ 18ℓ(R); 2^kR̂ is the concentric dilate. Call R bad if ⟨σ°⟩_{2^kR̂} > K_02^{k/(2m)}a_R for some k ≥ 0. Then a_R^m ≤ K_0^{−m}Σ_{k≥0}2^{−k/2}⟨σ°⟩^m_{2^kR̂}, and by Lemma 2 (ℓ(2^kR̂) ≤ 2^{k+5}ℓ(R))
 Σ_{R bad}a_R^m∫_Rψw ≤ K_0^{−m}Σ_k2^{−k/2}C(k+6)𝔸‖σ°‖^m_{L^r(w)} ≤ C_1K_0^{−m}𝔸σ(Q)^{1/p}.
For the other cubes
 ⟨σ°⟩_{2^kR̂} ≤ K_02^{k/(2m)}a_R for all k ≥ 0. (5.1)
From now on constants may depend on K_0.

**5.2 Two types.** Positive numbers are chosen in the order δ_1, δ_2, ε_0 = δ_2/100, γ = 2^{−s} ≤ ε_0/2, θ, η, each small enough depending on the previous ones and on n, m, p, K_0; δ_2 < δ_1 ≤ 1/200. We split the family of the cubes that are not bad into at most C(K_0) η-thin families for which all R̂ belong to the same lattice 𝒟^α, and consider one of them, 𝒮_1. For R ∈ 𝒮_1 let ℓ = ℓ(R̂), let q_0(R) be the cube of the grid of side γℓ(R) in R with the largest w-measure, so w(q_0(R)) ≥ γⁿw(R), and let t_R be the first coordinate of its centre. As in (4.2), with ψ̃ = M_wψ,
 ∫_Rψw ≤ C∫_{q_0(R)}ψ̃w. (5.2)
R is of *type A* if there is a cube q′(R) of the grid of side γℓ in R̂ with σ°(q′(R)) ≥ θσ(R) and |x_1−y_1| ≥ ε_0ℓ for all x ∈ q_0(R), y ∈ q′(R). Otherwise R is of *type B*. 𝒜, ℬ are the sets of the cubes of 𝒮_1 of type A, B.

**5.3 Type A.** *Σ_{R∈𝒜}a_R^m∫_Rψw ≤ CNm_σ(𝒮)^{1/2}σ(Q)^{1/p}.* (5.3)
We use the classes 𝒜^{i,h} of 2.3 for the family 𝒜. By (2.4) with P = R̂, |T(σ°1_{q′(R)},σ°,…,σ°)| ≥ ca_R^m on q_0(R). By Lemma 1(i) with e(R) = q_0(R) and Khinchine's inequality, as in the proof of Proposition 4(b),
 ‖Σ_{R∈𝒜^{i,h}}a_R^m1_{q_0(R)}‖_{L^p(w)} ≤ C‖(Σ_{R∈𝒜^{i,h}}|T(σ°1_{q′(R)},σ°,…,σ°)|²)^{1/2}‖_{L^p(w)} ≤ CN‖Σ_{R∈𝒜^{i,h}}1_{R̂}‖^{1/2}_{L^{r/2}(σ°)}σ(Q)^{(m−1)/r}.
Let M^α be the maximal function of the measure σ° for the lattice 𝒟^α. For v ≥ 0, (5.1) with k = 0 gives ∫_{R̂}vσ° ≤ σ°(R̂)inf_{R̂}M^αv ≤ C∫_R(M^αv)σ. By duality ‖Σ1_{R̂}‖_{L^{r/2}(σ°)} ≤ C‖Σ1_R‖_{L^{r/2}(σ)}, and by Lemma 1(iii) this is ≤ C(2^{−i}η^h)^κm_σ(𝒮)σ(Q)^{2/r}. Use (5.2), Hölder's inequality with ψ̃, and sum over i and h.

**5.4 Type B: σ sits in a slab, and T(σ°,…,σ°) is large beside it.**

**Lemma 6.** *If the parameters are chosen well, every R ∈ ℬ contains a set H_R ⊂ E_R = R∖∪{R′ ∈ ℬ: R′ ⊊ R} with |H_R| ≥ c|R| such that* (i) *|T(σ°,…,σ°)| ≥ ½a_R^m almost everywhere on H_R;* (ii) *(x−y)_1 has a constant sign and |(x−y)_1| ≥ cℓ(R) for x ∈ q_0(R), y ∈ H_R.*
Proof. Let S = {y ∈ R̂: |y_1−t_R| < 2ε_0ℓ}. A cube of the grid of side γℓ that meets R̂∖S has |x_1−y_1| ≥ 2ε_0ℓ−2γℓ ≥ ε_0ℓ for all its points y and all x ∈ q_0(R). As R is not of type A,
 σ°(R̂∖S) ≤ γ^{−n}θσ(R) ≤ ½σ(R), hence σ(S∩R) ≥ ½σ(R). (5.4)
*The sets G_d^±.* Let d = δℓ with δ = δ_1 or δ = δ_2; then 10d ≤ ℓ(R) and 2ε_0ℓ ≤ d/50. S∩R is covered by C(ℓ/d)^{n−1} cubes of side d. So there are a cube q_d of side d with σ(q_d∩S∩R) ≥ c(d/ℓ)^{n−1}σ(R) and a point z ∈ q_d∩S∩R. Let
 G_d^± = {y ∈ R: 4d ≤ ±(y_1−t_R) ≤ 5d, |y_i−z_i| ≤ d for 2 ≤ i ≤ n}.
The number t_R lies in the projection of R to the first axis, an interval of length ≥ 10d. So one of the intervals t_R+[4d,5d], t_R−[4d,5d] lies in this projection. In the other coordinates {|y_i−z_i| ≤ d} meets the projection of R in an interval of length ≥ d. So
 |G_d^+| ≥ dⁿ or |G_d^−| ≥ dⁿ. (5.5)
*Decomposition.* For x ∈ G_d^+∪G_d^− write T(σ°,…,σ°)(x) = I(x)+I′(x)+V(x), where the first variable y_1 is restricted to S, to R̂∖S and to ℝⁿ∖R̂, respectively; y_2,…,y_m are not restricted.
*I.* For x ∈ G_d^ς (ς = ±1) and y_1 ∈ S we have 3d ≤ ς(x−y_1)_1 ≤ 6d. So ςI(x) ≥ 0, and restricting all y_i to q_d∩S∩R, where |x−y_i| ≤ Cd, we get
 |I(x)| ≥ cd·d^{−mn−1}((d/ℓ)^{n−1}σ(R))^m ≥ c_2δ^{−m}a_R^m. (5.6)
On the other hand |(x−y_1,…,x−y_m)| ≥ 3d, and it is ≥ c2^kℓ if some y_i ∉ 2^kR̂, k ≥ 1. So by (5.1)
 |I(x)| ≤ Cd·d^{−mn−1}σ°(2R̂)^m+CdΣ_{k≥1}(2^kℓ)^{−mn−1}σ°(2^{k+1}R̂)^m ≤ C(δ^{−mn}+Σ_k2^{−k}2^{(k+1)/2})K_0^ma_R^m ≤ C_3δ^{−mn}a_R^m. (5.7)
*V.* Let x, x^* ∈ R. For y_1 ∉ R̂ ⊃ 3R and x in the segment between them |x−y_1| ≥ ℓ/18, and the gradient in x of the kernel is ≤ C|(x−y_1,…,x−y_m)|^{−mn−1}. So
 |V(x)−V(x^*)| ≤ CℓΣ_{k≥0}(2^kℓ)^{−mn−1}σ°(2^{k+1}R̂)^m ≤ CΣ_k2^{−k}2^{(k+1)/2}K_0^ma_R^m ≤ C_3a_R^m. (5.8)
*Choice of the distance.* We take C_3 ≥ max(1,c_2), then δ_1 with c_2δ_1^{−m} ≥ 16C_3, then δ_2 with c_2δ_2^{−m} ≥ 8C_3δ_1^{−mn}. Let v be the value of V at the centre of R and U = C_3δ_1^{−mn}a_R^m; so U ≥ c_2δ_1^{−m}a_R^m ≥ 16C_3a_R^m. If |v| ≥ 2U, then |I+V| ≥ 2U−C_3a_R^m−U ≥ ½U ≥ a_R^m on G_d^+∪G_d^− for d = δ_1ℓ. If |v| < 2U, then |I+V| ≥ 8U−2U−C_3a_R^m ≥ a_R^m on G_d^+∪G_d^− for d = δ_2ℓ. We fix this d and a sign ς with |G_d^ς| ≥ dⁿ.
*I′.* On R, I′ = T(σ°1_{R̂∖S},σ°1_{2R̂},…,σ°1_{2R̂})+E, where E collects the terms with some y_i ∉ 2R̂, i ≥ 2. By (5.4), (5.1)
 |E| ≤ CΣ_{k≥1}(2^kℓ)^{−mn}σ°(R̂∖S)σ°(2^{k+1}R̂)^{m−1} ≤ Cγ^{−n}θa_RΣ_k2^{−kn}(K_02^{(k+1)/(2m)}a_R)^{m−1} ≤ C_4γ^{−n}θa_R^m,
and by the weak type inequality L¹×…×L¹ → L^{1/m,∞} [GT] the set of the x ∈ R where the first term is > ¼a_R^m in absolute value has measure ≤ C(σ°(R̂∖S)σ°(2R̂)^{m−1}a_R^{−m})^{1/m} ≤ C_4(γ^{−n}θ)^{1/m}|R|. If θ is small, |I′| ≤ ½a_R^m on R outside a set of measure ≤ ¼(δ_2ℓ)ⁿ. If η is small, the cubes R′ ∈ ℬ, R′ ⊊ R, cover at most ¼(δ_2ℓ)ⁿ. We remove both sets from G_d^ς and get H_R with |H_R| ≥ ½(δ_2ℓ)ⁿ. This proves (i). For x ∈ q_0(R), y ∈ H_R: ς(y_1−x_1) ≥ 4d−γℓ ≥ 3d. ∎

**5.5 Type B: the estimate.** Lemma 6(i), the disjointness of the H_R ⊂ Q, and (2.1) as in (4.4) give
 Σ_{R∈ℬ}a_R^rw(H_R) ≤ C∫|T(σ°,…,σ°)|^pw ≤ CN^pσ(Q), Σ_{R∈ℬ}σ(R) ≤ CΣ_{R∈ℬ}a_Rw(H_R)^{1/r}σ(H_R)^{1/r′} ≤ CN^{1/m}σ(Q). (5.9)
We use the classes ℬ^{i,h} of 2.3 for the family ℬ; its principal cubes belong to ℬ, so by Lemma 1(ii) and (5.9)
 Σ_{R∈ℬ^{i,h}}σ(R) ≤ C2^{−i}η^hN^{1/m}σ(Q). (5.10)
Fix i, h. Let A_R, R ∈ ℬ^{i,h}, be disjoint sets, A_R ⊂ q_0(R), with sup_Ra_R^m1_{q_0(R)} = Σ_Ra_R^m1_{A_R}. Put g = ψ̃w. By (5.2) and Lemma 1(i) with e(R) = q_0(R),
 Σ_{R∈ℬ^{i,h}}a_R^m∫_Rψw ≤ C∫Σ_{R∈ℬ^{i,h}}a_R^m1_{q_0(R)}g ≤ CΣ_{R∈ℬ^{i,h}}a_R^m∫_{A_R}g =: CW_{i,h}. (5.11)
*First bound for W_{i,h}.* Let g_R = |R|^{−1}∫_{A_R}g and g_ε = Σ_Rε_Rg1_{A_R}; so |g_ε| ≤ g. The norm of T^{*1}(g_ε,σ°,…,σ°) in the dual space L^{r′}(σ) of L^r(w) is ≤ N‖ψ̃‖_{L^{p′}(w)}σ(Q)^{(m−1)/r}. By Lemma 6(ii) and (2.5), |T^{*1}(g1_{A_R},σ°,…,σ°)| ≥ cg_Ra_R^{m−1} on H_R. With 2.5 and the disjointness of the H_R
 Σ_{R∈ℬ^{i,h}}(g_Ra_R^{m−1})^{r′}σ(H_R) ≤ C(Nσ(Q)^{(m−1)/r})^{r′}. (5.12)
Now Hölder's inequality on the hidden sets, as in (3.7), with (5.12) and (5.9):
 W_{i,h} = Σa_R^mg_R|R| ≤ CΣa_R·a_R^{m−1}g_R·w(H_R)^{1/r}σ(H_R)^{1/r′} ≤ C(N^pσ(Q))^{1/r}Nσ(Q)^{(m−1)/r} = CN^{1+1/m}σ(Q)^{1/p}. (5.13)
*Second bound.* By Hölder's inequality, (2.2) and (5.10)
 W_{i,h} ≤ ∫sup_{R∈ℬ^{i,h}}a_R^m1_R·ψ̃w ≤ C(Σ_{R∈ℬ^{i,h}}a_R^rw(R))^{1/p} ≤ C([w]2^{−i}η^hN^{1/m}σ(Q))^{1/p}. (5.14)
Put X_1 = N^{1+1/m}, Y_1 = ([w]N^{1/m})^{1/p}, ζ_{i,h} = (2^{−i}η^h)^{1/p}. Then W_{i,h} ≤ C min(X_1,Y_1ζ_{i,h})σ(Q)^{1/p}. Let κ_1 = p/(mp+p−1) ∈ (0,1). As min(X_1,Y_1ζ) ≤ X_1^{1−κ_1}Y_1^{κ_1}ζ^{κ_1}, the sum over i, h ≥ 0 is
 Σ_{i,h}W_{i,h} ≤ CX_1^{1−κ_1}Y_1^{κ_1}σ(Q)^{1/p} = CN[w]^{1/(mp+p−1)}σ(Q)^{1/p}. (5.15)
(The exponent of N is 1+1/m−κ_1(1+1/m−1/(mp)) = 1+1/m−κ_1(mp+p−1)/(mp) = 1.) On the other hand Y_1/X_1 ≤ CN^C by (2.7); so Y_1ζ_{i,h} > X_1 for at most C(log(e+N))² pairs (i,h), and the sum over the other pairs is ≤ CX_1. Hence also
 Σ_{i,h}W_{i,h} ≤ CN^{1+1/m}(log(e+N))²σ(Q)^{1/p}. (5.16)

*Proof of Proposition 5.* Add 5.1, (5.3) and (5.11) with (5.15) or (5.16), for the at most C(K_0) families 𝒮_1. In (5.3) use m_σ(𝒮)^{1/2} ≤ C[w]^{1/(2(r−1))} by (2.3) for the first inequality, and m_σ(𝒮)^{1/2} ≤ CN^{1/(2m−1)} ≤ CN^{1/m} for the second one. The latter follows from Proposition 4(c), applied to the boundedly many 1/8-thin parts of 𝒮, and N ≥ c. ∎

**5.6 Proof of Theorem 1(a) and of the upper bound in Theorem 1(c).** We may assume N < ∞. Let 𝒮 be finite and ½-thin. It is a union of boundedly many families as in Lemma 3; so by Propositions 1, 2 and 5
 ‖A_{𝒮,m}‖ ≤ C_2(C_1K_0^{−m}𝔸+C(K_0)N([w]^{1/(2mp−2)}+[w]^{1/(mp+p−1)})+CN[w]^{1/(mp+1)}).
The constants C_1, C_2 do not depend on K_0, 𝒮 and w. 𝔸 is finite: by Proposition 4(a), (2.3), Proposition 2 and Proposition 1, ‖A_{𝒮,m}‖ ≤ C[w]^C(1+N) for all finite ½-thin families. Take the supremum over 𝒮 and choose K_0 with C_1C_2K_0^{−m} ≤ ½. Then
 𝔸 ≤ CN([w]^{1/(2mp−2)}+[w]^{1/(mp+p−1)}+[w]^{1/(mp+1)}).
As m ≥ 2, (m−1)p > 1, so 2mp−2 > mp+p−1. Hence 𝔸 ≤ CN[w]^{γ_1}, γ_1 = max(1/(mp+p−1),1/(mp+1)). Every Λ-Carleson family is, by 2.2 and monotone convergence, covered by this. This is Theorem 1(a). With the second bounds in Propositions 2 and 5 we get in the same way 𝔸 ≤ CN^{1+1/m}(log(e+N))². ∎

**Remark (where m ≥ 2 is used).** For m = 1 the bound (5.3) contains the loss [w]^{1/(2(p−1))}, and this is the true loss for one Riesz transform, n ≥ 2 ([SL2]). For m ≥ 2 the characteristic of A_{mp} grows faster with the length of the chains, and the loss in (5.3) is dominated by the one in (5.15). In (T2) the operator D, which exists only for m ≥ 2, removes the cancellation between the scales completely.

---

## 6. The first example: proof of Theorem 3(a) and Theorem 1(b)

*Theorem 1(b) and the lower bound in Theorem 1(c).* Let n ≥ 2. For p ≤ 2 this is [SL4, Theorem 3(b)], applied to R_1^{(1)},…,R_1^{(m)}, whose kernels vanish at (e_2,…,e_2): there ‖A_{𝒮_J,m}‖ ≥ c[w_J]^{1/((m+1)p−1)}N_1(w_J) and ≥ cN_1(w_J)^{1+1/m}, and (m+1)p−1 = mp+p−1. For p ≥ 2 it is Theorem 3(a) with u = e_2, since (s_iu)_1 = 0. In the example of [SL4] σ has a core and w has peaks. In the following one w has the core and σ has the peaks.

Let T_1,…,T_M and u be as in Theorem 3(a). For all large integers J we construct w and a 2-Carleson family 𝒮 with
 cJ^{r+1} ≤ [w] ≤ CJ^{r+1}, max_i‖T_i‖ ≤ CJ^m, ‖A_{𝒮,m}‖ ≥ cJ^{m+1}. (6.1)
Then ‖A_{𝒮,m}‖ ≥ cJmax_i‖T_i‖ ≥ c[w]^{1/(mp+1)}max_i‖T_i‖ and ‖A_{𝒮,m}‖ ≥ cJ^{m+1} ≥ c(max_i‖T_i‖)^{1+1/m}. This is Theorem 3(a).

**6.1 The weight.** |·| is the Euclidean norm, L_0 = ⌈C_2log₂J⌉ with C_2 = C_2(n,m,p) large, ρ = 1/100,
 w_0(x) = 2^{Jn} for |x| ≤ 2^{−J}, w_0(x) = max(J^{−1}|x|^{−n},2^{−Jn}|x|^{−2n}) for 2^{−J} < |x| ≤ 1, w_0(x) = J^{−1} for |x| > 1; σ_0 = w_0^{−1/(r−1)};
 p_i = −2^{−i}u, B_i = B(p_i,ρ2^{−i}), i ∈ I = {2,…,J−L_0};
 g(v) = (max(|v|,δ)/ρ)^{−(n+1/2)} for |v| ≤ ρ, g(v) = 1 for |v| > ρ, δ = J^{−2r′};
 σ(x) = σ_0(x)g(2^i(x−p_i)) on B_i, i ∈ I, σ = σ_0 elsewhere; w = σ^{1−r}.
As g ≥ 1, w ≤ w_0 and σ ≥ σ_0; both weights are bounded and bounded away from 0. Let A_l = {2^{−l−1} < |x| ≤ 2^{−l}} for 0 ≤ l < J, A_J = B(0,2^{−J}), A_{−1} = {|x| > 1}, and s_l = w_0(A_l) for l ≥ 0. The function w_0 is comparable to a constant on {2^{−l−4} ≤ |x| ≤ 2^{−l+3}}, to s_l2^{ln}, and
 s_l ≈ J^{−1}+2^{−(J−l)n}, Σ_{l=0}^Js_l ≤ C, s_l ≤ C/J for l ≤ J−L_0/2. (6.2)
The core of w is A_J, s_J ≈ 1. Since ∫_{|v|≤ρ}g ≈ δ^{−1/2} = J^{r′}, ∫_{|v|≤ρ}|v|^{r′}g ≤ C, and σ_0 ≈ (J^{−1}2^{in})^{−1/(r−1)} on B_i,
 σ(B_i) ≈ J^{(r+1)/(r−1)}2^{−inr′}, ∫_{B_i}(2^i|x−p_i|)^{r′}σ ≤ CJ^{1/(r−1)}2^{−inr′} (i ∈ I). (6.3)

**6.2 The characteristic.** Let Q be a cube with side q. *Case 1: Q meets no B_i.* Then w = w_0 on Q. If dist(0,Q) ≥ q or q ≤ 2^{−J}, w_0 is comparable to a constant on Q. Otherwise Q ⊂ B(0,Cq), ⟨w_0⟩_Q ≤ C min(q,1)^{−n}, and σ_0 ≤ J^{1/(r−1)}min(1,|x|)^{n/(r−1)} for |x| ≥ 2^{−J}, σ_0 ≤ 2^{−Jn/(r−1)} for |x| ≤ 2^{−J}; so ⟨σ_0⟩_Q^{r−1} ≤ CJmin(q,1)ⁿ and K_Q ≤ CJ. *Case 2: Q meets a B_i with q ≤ ρ2^{−i}/√n.* Then Q ⊂ B(p_i,2ρ2^{−i}), where σ and w are comparable to constants times g(2^i(·−p_i)) and g(2^i(·−p_i))^{1−r}. After a dilation we have a cube of side q ≤ ρ and the weight g. If dist(0,Q) ≥ q or q ≤ δ, g is comparable to a constant on Q. Otherwise ⟨g^{1−r}⟩_Q ≤ Cq^{(n+1/2)(r−1)}, ⟨g⟩_Q ≤ Cq^{−n}δ^{−1/2}, and the product ⟨g^{1−r}⟩_Q⟨g⟩_Q^{r−1} is ≤ Cδ^{−(r−1)/2} = CJ^r. *Case 3: q > ρ2^{−i}/√n for all i with Q∩B_i ≠ ∅, and there is such an i.* Let i_1 be the smallest one. Then 2^{−i_1} ≤ Cq, Q ⊂ B(0,Cq), ⟨w⟩_Q ≤ ⟨w_0⟩_Q ≤ C min(q,1)^{−n}, and by (6.3)
 σ(Q) ≤ σ_0(B(0,Cq))+Σ_{i≥i_1}σ(B_i) ≤ CJ^{(r+1)/(r−1)}min(q,1)^{n/(r−1)}qⁿ.
So K_Q ≤ CJ^{r+1} in all cases. For Q = [−1,1]ⁿ, w(Q) ≥ w(A_J) ≥ c and σ(Q) ≥ σ(B_2) ≥ cJ^{(r+1)/(r−1)}, so [w] ≥ cJ^{r+1}.

**6.3 The sparse operator.** As in [SL3, 3.4] there are cubes R_i, i ∈ I, of one dyadic lattice with 0 ∈ R_i, ℓ(R_i) = 2^{3−i}, such that 0 has distance ≥ ℓ(R_i)/3 from ∂R_i. So A_J ⊂ R_i, B_i ⊂ B(0,2·2^{−i}) ⊂ R_i, and 𝒮 = {R_i} is 2-Carleson. Let f = Σ_{i∈I}φ_iσ1_{B_i}, φ_i = (Jσ(B_i))^{−1/r}. Then ‖f‖^r_{L^r(w)} = Σφ_i^rσ(B_i) ≤ 1, and by (6.3)
 ⟨f⟩_{R_i} ≥ c2^{in}φ_iσ(B_i) = c2^{in}J^{−1/r}σ(B_i)^{1/r′} ≥ c2^{in}J^{−1/r}J^{(r+1)/r}2^{−in} = cJ.
Hence A_{𝒮,m}(f,…,f) ≥ c(J−L_0−1)J^m ≥ cJ^{m+1} on A_J, and w(A_J) ≥ c. So ‖A_{𝒮,m}‖ ≥ cJ^{m+1}.

**6.4 The operators.** Let T be one of the T_i, K its kernel, f_j bounded with bounded support, ‖f_j‖_{L^r(w)} = 1. Let 𝐁 = ∪_{i∈I}B_i, f_j^1 = f_j1_𝐁, f_j^0 = f_j−f_j^1, a_l^{(j)} = ‖f_j^01_{A_l}‖_{L^r(w)}, e_i^{(j)} = ‖f_j1_{B_i}‖_{L^r(w)} (e_i^{(j)} = 0 for i ∉ I). On supp f_j^0 the weight is w_0, and σ_0(A_l)^{1/r′} ≈ s_l^{−1/r}2^{−ln} ≤ CJ^{1/r}2^{−ln}. So Hölder's inequality and (6.3) give
 ∫_{A_l}|f_j^0| ≤ CJ^{1/r}2^{−ln}a_l^{(j)} (l ≥ 0), ∫_{|y|>1}|f_j||y|^{−n}dy ≤ CJ^{1/r}a_{−1}^{(j)}, (6.4)
 ∫_{B_i}|f_j| ≤ CJ^{1+1/r}2^{−in}e_i^{(j)}, ∫_{B_i}2^i|y−p_i||f_j|dy ≤ CJ^{1/r}2^{−in}e_i^{(j)}. (6.5)
For a sequence b ≥ 0 let b̂_μ = Σ_{l≥μ}2^{−n(l−μ)}b_l; so ‖b̂‖_{ℓ^r} ≤ C‖b‖_{ℓ^r}. Since m/r = 1/p, for sequences with ‖b^{(j)}‖_{ℓ^r} ≤ 1
 Σ_μ(Π_{j=1}^mb̂_μ^{(j)})^p ≤ C, Σ_{0≤μ≤J}Π_{j=1}^mb̂_μ^{(j)} ≤ CJ^{1−1/p}. (6.6)

**(α) Separated points.** Let x ∈ A_k, 0 ≤ k ≤ J, y_j ∈ A_{l_j}, l_j ≥ 0, and |x−y_j| ≥ c2^{−k} for at least one j. Then |(x−y_1,…,x−y_m)| ≥ c2^{−μ} with μ = min(k,l_1,…,l_m), so |K| ≤ C2^{μmn}. Let 𝒥 ⊂ {1,…,m}, F_j = f_j^1 for j ∈ 𝒥, F_j = f_j^0 for j ∉ 𝒥. By (6.4), (6.5) (B_i ⊂ A_{i−1}∪A_i) and (6.6)
 Σ_{l_1,…,l_m≥0}2^{μmn}Π_j∫_{A_{l_j}}|F_j| ≤ CJ^{|𝒥|+m/r}Σ_{l_1,…,l_m}Π_j2^{−n(l_j−μ)}b_{l_j}^{(j)} ≤ CJ^{|𝒥|+1/p}Σ_{0≤μ≤k}Π_jb̂_μ^{(j)} ≤ CJ^{|𝒥|+1}, (6.7)
where b^{(j)} is a^{(j)} or (e_i^{(j)}+e_{i+1}^{(j)})_i. If some |y_j| > 1, then |K| ≤ CΠ_jmax(1,|y_j|)^{−n}, and these terms are ≤ CJ^{|𝒥|+1/p}. As ∫_{|x|≤1}w ≤ C, all separated terms with |𝒥| ≤ m−1 contribute at most CJ^{mp} to ∫_{|x|≤1}|T(f_1,…,f_m)|^pw.

**(β) x ∈ A_k, 0 ≤ k ≤ J, x ∉ ∪_iB(p_i,2ρ2^{−i}).** Let A_k^* = {2^{−k−3} ≤ |y| ≤ 2^{−k+2}} (A_J^* = B(0,2^{−J+2})). Write f_j = f_j^01_{A_k^*}+f_j^01_{(A_k^*)^c}+f_j^1 and expand. The term with f_j^01_{A_k^*} for all j: w ≤ w_0 on A_k, and w_0 is comparable to a constant on A_k^*; by the boundedness of T without weights its contribution is ≤ CΣ_kΠ_j‖f_j^01_{A_k^*}‖^p_{L^r(w)} ≤ C. In all other terms (α) applies, since |x−y| ≥ c2^{−k} for y ∉ A_k^* and for y ∈ 𝐁. The terms with f_j^1 for all j are left to (δ).

**(γ) x ∈ B(p_i,2ρ2^{−i}), i ∈ I.** Let B_i^* = B(p_i,2^{−i−2}); these balls are disjoint. *The term T(f_11_{B_i^*},…,f_m1_{B_i^*}).* We claim
 ∫_{B(p_i,2ρ2^{−i})}|T(f_11_{B_i^*},…,f_m1_{B_i^*})|^pw ≤ CJ^{mp}Π_j‖f_j1_{B_i^*}‖^p_{L^r(w)}; (6.8)
the sum over i is ≤ CJ^{mp}. On B_i^* the weight w is comparable to a constant times g(2^i(·−p_i))^{1−r}. Both sides of (6.8) have the same homogeneity under dilations and multiples of w; so we may replace w by g^{1−r}, p_i by 0, 2^{−i} by 1, and consider h_j supported in B(0,¼) with ‖h_j‖_{L^r(g^{1−r})} = 1. Let E_l = {2^{−l−1} < |v| ≤ 2^{−l}} for 2 ≤ l < l_0, E_{l_0} = B(0,2^{−l_0}), δ ≤ 2^{−l_0} < 2δ; g ≈ 2^{l(n+1/2)} on E_l. Let β_l^{(j)} = ‖h_j1_{E_l}‖_{L^r(g^{1−r})}. Then ∫_{E_l}|h_j| ≤ Cβ_l^{(j)}(∫_{E_l}g)^{1/r′} ≤ C2^{l/(2r′)}β_l^{(j)}. For x ∈ E_k the term in which all functions are restricted to E_{k−1}∪E_k∪E_{k+1} is treated with the boundedness of T without weights; the sum over k is ≤ C. In the other terms |K| ≤ C2^{μmn}, μ = min(k,l_1,…,l_m), and they are at most
 CΣ_{μ≤k}2^{μmn}Π_jΣ_{l≥μ}2^{l/(2r′)}β_l^{(j)} ≤ C2^{kmn}δ^{−m/(2r′)}.
As ∫_{E_k}g^{1−r} ≤ C2^{−k(n+1/2)(r−1)−kn}, mp = r and r/r′ = r−1, their contribution is ≤ Cδ^{−(r−1)/2}Σ_k2^{k(nr−n−(n+1/2)(r−1))} = Cδ^{−(r−1)/2}Σ_k2^{−k(r−1)/2} ≤ Cδ^{−(r−1)/2} = CJ^r = CJ^{mp}. This is (6.8).
*The other terms.* At least one function is restricted to (B_i^*)^c, where |x−y| ≥ 2^{−i}/5. We split the functions into f_j^0 and f_j^1. The terms with |𝒥| ≤ m−1 are covered by (α), the others are left to (δ).

**(δ) All functions on the peaks.** Here the zero of K is used. Let x ∈ A_k, 0 ≤ k ≤ J, y_j = p_{i_j}+z_j ∈ B_{i_j}, |z_j| ≤ ρ2^{−i_j}, and i_0 = min_ji_j; we consider the terms that were left in (β), (γ): in them |x−y_j| ≥ c2^{−k} for at least one j.
*(δ1) i_0 ≥ k−5.* By (α) |K| ≤ C2^{kmn}, and the sum of these terms is ≤ CJ^{m+1/p}Π_jê^{(j)}_{k−5} (ê_μ = ê_0 for μ < 0). It is empty if k > J−L_0+5; for k ≤ J−L_0+5 we have w(A_k) ≤ s_k ≤ C/J by (6.2). So the contribution is ≤ CΣ_kJ^{−1}J^{mp+1}(Π_jê^{(j)}_{k−5})^p ≤ CJ^{mp} by (6.6).
*(δ2) i_0 < k−5.* Then |x| ≤ 2^{−k} < 2^{−i_0−5}. We have x−y_j = 2^{−i_j}u+(x−z_j), and K(2^{−i_1}u,…,2^{−i_m}u) = 0. On the segment {(2^{−i_j}u+τ(x−z_j))_{j=1}^m: 0 ≤ τ ≤ 1} the component with i_j = i_0 has length ≥ ½2^{−i_0}; so |∇K| ≤ C2^{i_0(mn+1)} there, and
 |K(x−y_1,…,x−y_m)| ≤ C2^{i_0mn}(2^{i_0}|x|+Σ_j2^{i_0}|z_j|), 2^{i_0}|x| ≤ 2^{−(k−i_0)}, 2^{i_0}|z_j| ≤ 2^{i_j}|z_j|. (6.9)
*The part with |x|.* By (6.5) it is at most CJ^{m+1/p}Σ_{i_0∈I,i_0<k−5}2^{−(k−i_0)}Π_jê^{(j)}_{i_0}. For k ≤ J−L_0/2 we have w(A_k) ≤ C/J, and by (6.6) these k contribute at most CJ^{−1}J^{mp+1}Σ_k(Σ_{i_0<k}2^{−(k−i_0)}Π_jê^{(j)}_{i_0})^p ≤ CJ^{mp}. For k > J−L_0/2 we have k−i_0 ≥ L_0/2 for all i_0 ∈ I, so 2^{−(k−i_0)} ≤ 2^{−L_0/4}2^{−(k−i_0)/2}; as Σ_ks_k ≤ C, the contribution is ≤ CJ^{mp+1}2^{−L_0p/4} ≤ CJ^{mp}, if C_2 ≥ 4/p.
*The part with |z_{j_0}|.* By the second inequality in (6.5), the factor with the index j_0 has J^{1/r} in place of J^{1+1/r}. So this part is at most CJ^{m−1+1/p}Σ_{0≤μ≤J}Π_jê^{(j)}_μ ≤ CJ^m by (6.6), and ∫_{|x|≤1}w ≤ C.

**(ε) |x| > 1.** Here w = J^{−1}, and w is comparable to J^{−1} for |y| > ½ (the peaks lie in |y| < ½). Write f_j = f_j1_{|y|>1/2}+f_j1_{|y|≤1/2}. The term with f_j1_{|y|>1/2} for all j is bounded by C (no weights). Let the functions with the indices j ∈ 𝒥′ ≠ ∅ be restricted to |y| ≤ ½. Then |(x−y_1,…,x−y_m)| ≥ c(|x|+Σ|y_j|), |K| ≤ CΠ_j(|x|+|y_j|)^{−n}, and the term is at most CΠ_{j∈𝒥′}|x|^{−n}∫_{|y|≤1/2}|f_j|·Π_{j∉𝒥′}V_j(x), V_j(x) = ∫_{|y|>1/2}|f_j(y)|(|x|+|y|)^{−n}dy. By (6.4), (6.5) ∫_{|y|≤1/2}|f_j| ≤ CJ^{1+1/r}; by Hardy's inequality ‖V_j‖_{L^r(dx)} ≤ C‖f_j1_{|y|>1/2}‖_{L^r(dy)} ≤ CJ^{1/r}; and |x|^{−nr} is integrable on |x| > 1. By Hölder's inequality ∫_{|x|>1}|·|^pw ≤ CJ^{−1}J^{(1+1/r)mp} = CJ^{mp}.

(β)–(ε) prove ‖T‖ ≤ CJ^m, the second claim in (6.1). ∎

*Where p ≥ 2 enters.* The example works for all 1 < p < ∞. For p < 2 the example of [SL4] is better, since then mp+p−1 < mp+1.

---

## 7. The second and the third example: proof of Theorem 3(b), (c), of Theorem 2(b) and of the lower bound in Theorem 2(c)

The kernels of all R_j^{(i)} are odd. So Theorem 2(b), (c) (lower bounds) follow from Theorem 3(b), (c). Let T_1,…,T_M, K_i and e be as in Theorem 3(b), s = max(2,p′). For all large integers J put
 L = ⌈C_2log₂J⌉, λ = 2^{−L}, χ = J^{1/s} (C_2 = C_2(n,m,p) large).
We construct w and a 2-Carleson family 𝒮 with
 cJLχ^{mp} ≤ [w] ≤ CJLχ^{mp}, max_i‖T_i‖ ≤ CJLχ^{m−1}, ‖A_{𝒮,m}‖ ≥ cJL^{1/p}χ^m. (7.1)
*This implies Theorem 3(b).* J = χ^s, so [w] ≤ CLχ^{mp+s}, χ ≥ c([w]/L)^{1/(mp+s)}, L ≤ C log(e+[w]), and
 ‖A_{𝒮,m}‖ ≥ cχL^{−1/p′}max_i‖T_i‖ ≥ c[w]^{1/(mp+s)}L^{−1/p′−1/(mp+s)}max_i‖T_i‖, 1/p′+1/(mp+s) ≤ 1.
Also, with t = max_i‖T_i‖ ≤ CLχ^{s+m−1} and ‖A_{𝒮,m}‖ ≥ cχ^{s+m}: if t ≥ χ^{(s+m−1)/2}, then L ≤ C log(e+t) and ‖A_{𝒮,m}‖ ≥ c(t/L)^{(s+m)/(s+m−1)}; otherwise t^{(s+m)/(s+m−1)} ≤ χ^{(s+m)/2} ≤ C‖A_{𝒮,m}‖. So ‖A_{𝒮,m}‖ ≥ ct^{1+1/(m−1+s)}(log(e+t))^{−C}.

*Idea.* The core of w is a Cantor measure; the two children of an interval carry the same mass and lie symmetrically. The peaks of σ sit at the centres. Seen from a peak, the two halves of the core cancel, because the kernels are odd. Only a martingale of J steps with bounded L^p norm can break this symmetry, and this costs the factor J^{1/2} (p ≥ 2). The ratio λ is so small that two different peaks do not interact.

**7.1 The tree and the weight.** Let 𝒞_k = {+1,−1}^k, 0 ≤ k ≤ J, 𝒞_0 = {∅}, |I| = k for I ∈ 𝒞_k, ℓ_k = λ^k; c_∅ = 0, c_{Iς} = c_I+ς(ℓ_k/4)e for I ∈ 𝒞_k, ς = ±1, D_I = B(c_I,ℓ_k/2). So D_{I±} ⊂ D_I, dist(D_{I+},D_{I−}) ≥ ℓ_k/4. For k < J let Z_I = D_I∖(D_{I+}∪D_{I−}) and d_I(x) = min(|x−c_{I+}|,|x−c_{I−}|); on Z_I, ½λℓ_k ≤ d_I ≤ ℓ_k. Let
 w_0 = (JL)^{−1}2^{−k}d_I^{−n} on Z_I, k = |I| ≤ J−2;
 w_0 = 2^{−k}max((JL)^{−1}d_I^{−n},(½λℓ_k)ⁿd_I^{−2n}) on Z_I, k = |I| = J−1;
 w_0 = 2^{−J+1}(ℓ_J/2)^{−n} on D_I, |I| = J (the core); w_0 = (JL)^{−1} on ℝⁿ∖D_∅.
Let 𝒫 be the set of all I with |I| ≤ J−2, ρ = 1/100, B_I = B(c_I,ρℓ_k) for I ∈ 𝒫, |I| = k, σ_0 = w_0^{−1/(r−1)}, g as in 6.1 but with δ = χ^{−2r′}, and
 σ = σ_0(x)g((x−c_I)/ℓ_k) on B_I, I ∈ 𝒫, σ = σ_0 elsewhere, w = σ^{1−r} ≤ w_0.
Both weights are bounded and bounded away from 0. By construction w(c_{I+}+v) = w(c_{I−}+v) for |v| ≤ ℓ_{k+1}/2, so
 w(D_{I+}) = w(D_{I−}) for |I| < J. (7.2)
As ∫_{½λℓ_k≤|v|≤ℓ_k}|v|^{−n}dv ≤ CL, we have w_0(Z_I) ≤ C2^{−|I|}/J for |I| ≤ J−2 and w_0(Z_I) ≤ C2^{−J} for |I| = J−1; the core has w-mass ≈ 1, equally distributed. So w_0(D_I) ≈ w(D_I) ≈ 2^{−|I|}.
On B(c_I,2ρℓ_k), I ∈ 𝒫, w_0 ≈ (JL)^{−1}2^{−k}ℓ_k^{−n}. Since ∫_{|v|≤ρ}g ≈ δ^{−1/2} = χ^{r′} and ∫_{|v|≤ρ}|v|^{r′}g ≤ C,
 σ(B_I)^{1/r′} ≈ (JL)^{1/r}2^{k/r}ℓ_kⁿχ, (∫_{B_I}(|y−c_I|/ℓ_k)^{r′}σ(y)dy)^{1/r′} ≤ C(JL)^{1/r}2^{k/r}ℓ_kⁿ. (7.3)
(Indeed ((JL)2^kℓ_kⁿ)^{1/((r−1)r′)}ℓ_k^{n/r′} = (JL)^{1/r}2^{k/r}ℓ_kⁿ.)

**7.2 Nodes.** The nodes are the balls D_I, 0 ≤ |I| ≤ J, and for |I| = k < J, ς = ±1, 3 ≤ a ≤ L the balls D_{I,ς,a} = B(c_{Iς},2^{−a}ℓ_k). So D_I ⊃ D_{I,ς,3} ⊃ … ⊃ D_{I,ς,L} ⊃ D_{Iς}, and D_{I,+,3}, D_{I,−,3} are disjoint. The nodes ν form a tree; D_ν is the ball, ϱ_ν its radius, k(ν) = |I| for ν = I and for ν = (I,ς,a); E_ν is D_ν without the balls of its children; E_ν^* is the union of E_ν and the sets E of the parent and of the children of ν (for ν = ∅ the parent is replaced by {½ ≤ |y| ≤ 1}). The following is clear from the construction.
(N1) The sets E_ν form a partition of D_∅. On E_ν^* the weight w_0 is comparable to a constant κ_ν ≥ c(JL)^{−1}2^{−k(ν)}ϱ_ν^{−n}. Moreover w_0(D_ν) ≈ 2^{−k(ν)}, and w_0(E_ν) ≤ C2^{−k(ν)}/(JL) if k(ν) ≤ J−2. Every point lies in at most 2JL nodes. The radii of a node and of its parent differ at most by the factor 4.
(N2) B_I ⊂ E_I, and the distance of B_I from ℝⁿ∖E_I is ≥ ℓ_k/16 (|c_I−c_{I±}| = ℓ_k/4). All peaks B_{I′} ⊂ D_ν lie in D_{I^♯}, where I^♯ = I for ν = I and I^♯ = Iς for ν = (I,ς,a).
(N3) If x ∈ E_ν and y ∉ E_ν^*, then |x−y| ≥ cϱ_ν. If x ∈ D_{ν″}, ν″ a child of a child ν′ of ν, then dist(x,ℝⁿ∖D_{ν′}) ≥ cϱ_ν.
*Separated points.* Let x ∈ E_{ν(x)}, y_1,…,y_m ∈ D_∅, and let |x−y_j| ≥ cϱ_{ν(x)} for at least one j. Let ν be the smallest node with x, y_1,…,y_m ∈ D_ν. Then |(x−y_1,…,x−y_m)| ≥ cϱ_ν. (If ν = ν(x), this is the assumption. Otherwise some y_i is not in the child ν′ of ν that contains x. If ν′ = ν(x), use the assumption and ϱ_{ν′} ≥ ϱ_ν/4; if not, use (N3).) So |K| ≤ Cϱ_ν^{−mn}, and for functions F_j with supports in D_∅
 the separated part of |T(F_1,…,F_m)(x)| is ≤ CΣ_{ν: x∈D_ν}ϱ_ν^{−mn}Π_j∫_{D_ν}|F_j|. (7.4)

**7.3 The masses.** Let ‖f_j‖_{L^r(w)} = 1, f_j^1 = Σ_{I∈𝒫}f_j1_{B_I}, f_j^0 = f_j−f_j^1, a_ν^{(j)} = ‖f_j^01_{E_ν}‖_{L^r(w)}, e_ν^{(j)} = ‖f_j1_{B_I}‖_{L^r(w)} for ν = I ∈ 𝒫 and e_ν^{(j)} = 0 for the other nodes. As σ_0(E_ν)^{1/r′} ≤ Cκ_ν^{−1/r}ϱ_ν^{n/r′} ≤ C(JL)^{1/r}2^{k(ν)/r}ϱ_νⁿ, Hölder's inequality and (7.3) give
 ∫_{E_ν}|f_j^0| ≤ C(JL)^{1/r}2^{k(ν)/r}ϱ_νⁿa_ν^{(j)}, ∫_{B_I}|f_j| ≤ C(JL)^{1/r}2^{k/r}ℓ_kⁿχe_I^{(j)}, (7.5)
 ∫_{B_I}(|y−c_I|/ℓ_k)|f_j|dy ≤ C(JL)^{1/r}2^{k/r}ℓ_kⁿe_I^{(j)}. (7.6)
For b ≥ 0 on the nodes let b̂_ν = Σ_{ν′:D_{ν′}⊂D_ν}(ϱ_{ν′}/ϱ_ν)^{n/2}2^{(k(ν′)−k(ν))/r}b_{ν′}. *Then Σ_νb̂_ν^r ≤ CΣ_νb_ν^r* (Schur's test): for given ν and i ≥ 0 there are at most C2^{i/L} nodes ν′ in D_ν with 2^{−i−1}ϱ_ν < ϱ_{ν′} ≤ 2^{−i}ϱ_ν, and for them k(ν′)−k(ν) ≤ i/L+2; for given ν′ there are at most C nodes ν ⊃ ν′ with this property; and 2^{−in/2+3i/L} is summable in i with a bounded sum if L ≥ 12.
Let F_j = f_j^1 for j ∈ 𝒥, F_j = f_j^0 for j ∉ 𝒥, and b^{(j)} = e^{(j)} or a^{(j)}. By (7.5), adding over the ν′ ⊂ ν,
 ϱ_ν^{−n}∫_{D_ν}|F_j| ≤ C(JL)^{1/r}χ^{[j∈𝒥]}2^{k(ν)/r}Σ_{ν′⊂ν}(ϱ_{ν′}/ϱ_ν)ⁿ2^{(k(ν′)−k(ν))/r}b^{(j)}_{ν′} ≤ C(JL)^{1/r}χ^{[j∈𝒥]}2^{k(ν)/r}b̂_ν^{(j)}. (7.7)
*Consequence:*
 ‖Σ_{ν: x∈D_ν}ϱ_ν^{−mn}Π_j∫_{D_ν}|F_j|‖_{L^p(D_∅,w_0)} ≤ CJLχ^{|𝒥|}. (7.8)
Indeed by (7.7) and m/r = 1/p the function is ≤ C(JL)^{1/p}χ^{|𝒥|}Σ_{ν∋x}2^{k(ν)/p}Π_jb̂_ν^{(j)}. The sum has at most 2JL terms, so its p-th power is ≤ (2JL)^{p−1}Σ_{ν∋x}2^{k(ν)}(Π_jb̂_ν^{(j)})^p; integrate, use w_0(D_ν) ≈ 2^{−k(ν)} and Σ_ν(Π_jb̂_ν^{(j)})^p ≤ Π_j(Σ_ν(b̂_ν^{(j)})^r)^{1/m} ≤ C. ∎

**7.4 The operators: everything except the peaks against the core.** Let T be one of the T_i with the kernel K, f_j as in 7.3, bounded with bounded support. We show ‖T(f_1,…,f_m)‖_{L^p(w)} ≤ CJLχ^{m−1}. Recall w ≤ w_0, and w = w_0 off the peaks; χ ≤ J.
*(a) x ∈ E_ν, x ∉ B(c_I,2ρℓ_{|I|}) for all I ∈ 𝒫.* We expand f_j = f_j^01_{E_ν^*}+f_j^01_{ℝⁿ∖E_ν^*}+f_j^1. *The term with f_j^01_{E_ν^*} for all j:* w_0 ≈ κ_ν on E_ν^*; by the boundedness of T without weights its contribution to ∫|T(f⃗)|^pw is ≤ CΣ_νΠ_j‖f_j^01_{E_ν^*}‖^p_{L^r(w)} ≤ C. *In the other terms* there is a function whose variable satisfies |x−y_j| ≥ cϱ_ν (N2, N3). If f_j^1 does not occur for all j, (7.4) and (7.8) with |𝒥| ≤ m−1 bound the part with all y_j ∈ D_∅ by CJLχ^{m−1}. If some y_j ∉ D_∅ (then this function is f_j^0), |K| ≤ CΠ_jmax(1,|y_j|)^{−n}, and since ∫_{|y|>1/2}|f_j||y|^{−n} ≤ C(JL)^{1/r}, these parts are ≤ C(JL)^{1/p}χ^{m−1} on D_∅, where w(D_∅) ≤ C. The terms with f_j^1 for all j are treated in (c), (d) and 7.5.
*(b) x ∈ B(c_I,2ρℓ_k), I ∈ 𝒫, |I| = k.* Let B_I^* = B(c_I,ℓ_k/16) ⊂ E_I. The term T(f_11_{B_I^*},…,f_m1_{B_I^*}) is treated as in (6.8): w is comparable to a constant times g((·−c_I)/ℓ_k)^{1−r} on B_I^*, and the proof of (6.8) gives the bound Cδ^{−(r−1)/2}Π_j‖f_j1_{B_I^*}‖^p_{L^r(w)} = Cχ^{mp}Π_j‖f_j1_{B_I^*}‖^p_{L^r(w)} for the integral over B(c_I,2ρℓ_k). The sum over I is ≤ Cχ^{mp} ≤ C(JLχ^{m−1})^p. In all other terms one variable has |x−y_j| ≥ cℓ_k; they are treated as in (a), up to the terms with f_j^1 for all j.
*(c) Different peaks.* There remain the terms T(f_11_{B_{I_1}},…,f_m1_{B_{I_m}})(x), I_j ∈ 𝒫, all of them separated at x (for x ∈ B(c_I,2ρℓ_k) the term with I_1 = … = I_m = I was treated in (b)). First let I_1,…,I_m be not all equal. Let ν be the smallest node with x ∈ D_ν and all B_{I_j} ⊂ D_ν. By (N2) all D_{I_j} ⊂ D_{I^♯}, and for at least one j_0 the inclusion is strict; then ϱ_{I_{j_0}} ≤ λϱ_{I^♯} ≤ λϱ_ν. So in (7.7) for j = j_0 only nodes ν′ with ϱ_{ν′} ≤ λϱ_ν occur, and there (ϱ_{ν′}/ϱ_ν)ⁿ ≤ λ^{n/2}(ϱ_{ν′}/ϱ_ν)^{n/2}. By (7.4) and (7.8) the sum of all these terms has the norm ≤ Cλ^{n/2}JLχ^m ≤ C, if C_2 is large.
*(d) One peak, x not in the two halves of its core.* Let Ψ_I = T(f_11_{B_I},…,f_m1_{B_I}), x ∈ D_∅∖(D_{I+}∪D_{I−}). If x ∈ Z_I, then |Ψ_I(x)| ≤ Cℓ_k^{−mn}Π_j∫_{B_I}|f_j| ≤ C(JL)^{1/p}2^{k/p}χ^mΠ_je_I^{(j)} by (7.4), (7.5). The sets Z_I are disjoint and w_0(Z_I) ≤ C2^{−k}/J; so these contributions have the norm ≤ C(LΣ_I(Π_je_I^{(j)})^p)^{1/p}χ^m ≤ CL^{1/p}χ^m ≤ CJLχ^{m−1}.
Let x ∉ D_I, and let ν be the smallest node with x ∈ D_ν, D_I ⊂ D_ν; so x and D_I are not in the same child of ν. If x ∉ E_ν, then ν has two children, ν = I′, and D_I lies in one of them; so ϱ_I ≤ λϱ_ν, and as in (c) the sum of these terms is ≤ C in norm. If x ∈ E_ν, then by (7.4), (7.7) the sum over I is ≤ C(JL)^{1/p}χ^m2^{k(ν)/p}Π_jê_ν^{(j)}. It is empty if k(ν) ≥ J−1, because I ∈ 𝒫 and D_I ⊊ D_ν. For k(ν) ≤ J−2, w_0(E_ν) ≤ C2^{−k(ν)}/(JL). So these contributions have the norm ≤ Cχ^m(Σ_ν(Π_jê_ν^{(j)})^p)^{1/p} ≤ Cχ^m ≤ CJLχ^{m−1}.
*(e) x ∉ D_∅.* There w = (JL)^{−1}. We split f_j at |y| = 3/8; for |y| > 3/8 there are no peaks and w ≈ (JL)^{−1}. As in 6.4 (ε), with ∫_{|y|≤3/8}|f_j| ≤ C(JL)^{1/r}χ from (7.7) (ν = ∅), the contribution to ∫|T(f⃗)|^pw is ≤ C+C(JL)^{−1}(JL)^{mp/r}χ^{mp} ≤ Cχ^{mp}.

**7.5 One peak against its core: the cancellation.** Let I ∈ 𝒫, |I| = k, x ∈ D_{Iς}, ς = ±1. Then x = c_I+ς(ℓ_k/4)e+ξ, |ξ| ≤ λℓ_k/2, and y_j = c_I+z_j, |z_j| ≤ ρℓ_k. By homogeneity and the hypothesis on K,
 K(ς(ℓ_k/4)e,…,ς(ℓ_k/4)e) = ςκ_0ℓ_k^{−mn}, κ_0 = 4^{mn}K(e,…,e),
and |K(x−y_1,…,x−y_m)−ςκ_0ℓ_k^{−mn}| ≤ Cℓ_k^{−mn}(λ+Σ_j|z_j|/ℓ_k). Let q_I = κ_0ℓ_k^{−mn}Π_j∫_{B_I}f_j. By (7.5), (7.6), for x ∈ D_{Iς}
 |Ψ_I(x)−ςq_I| ≤ C(JL)^{1/p}2^{k/p}(λχ^m+χ^{m−1})Π_je_I^{(j)}, |q_I| ≤ C(JL)^{1/p}2^{k/p}χ^mΠ_je_I^{(j)}. (7.9)
*The remainders.* λχ ≤ 1. For each x at most J sets I occur. So the sum over I of the remainders has a norm ≤ CJ^{1−1/p}(JL)^{1/p}χ^{m−1}(Σ_I2^kw(D_I)(Π_je_I^{(j)})^p)^{1/p} ≤ CJL^{1/p}χ^{m−1}.
*The main part* is M = Σ_{I∈𝒫}q_I(1_{D_{I+}}−1_{D_{I−}}). On the finite measure space (D_∅,w dx) let 𝔉_k be the σ-algebra generated by the sets D_I, |I| ≤ k. The function Σ_{|I|=k}q_I(1_{D_{I+}}−1_{D_{I−}}) is 𝔉_{k+1}-measurable, and its conditional expectation with respect to 𝔉_k is 0 by (7.2). So M is a sum of martingale differences, and by Burkholder's inequality
 ‖M‖_{L^p(w)} ≤ C‖(Σ_{I∈𝒫}|q_I|²1_{D_I})^{1/2}‖_{L^p(w)}.
Let p ≥ 2. Since at most J sets D_I contain a point, Hölder's inequality and (7.9) give
 ‖M‖_{L^p(w)} ≤ CJ^{1/2−1/p}(Σ_I|q_I|^pw(D_I))^{1/p} ≤ CJ^{1/2−1/p}(JL)^{1/p}χ^m = CL^{1/p}J^{1/2}χ^m = CL^{1/p}Jχ^{m−1}, because χ = J^{1/2}.
Let p < 2. Then (Σ|q_I|²)^{p/2} ≤ Σ|q_I|^p, and ‖M‖_{L^p(w)} ≤ C(JL)^{1/p}χ^m = CL^{1/p}Jχ^{m−1}, because χ = J^{1/p′}.
With 7.4 this proves ‖T‖ ≤ CJLχ^{m−1}, the second claim in (7.1). ∎

**7.6 The characteristic.** Let Q be a cube with side q. If Q meets a B_I, I ∈ 𝒫, with q ≤ ρℓ_{|I|}/√n, then K_Q ≤ Cδ^{−(r−1)/2} = Cχ^r, as in 6.2, Case 2. Let this be not so. If Q ⊂ ℝⁿ∖D_∅, w is constant on Q. *Let Q ⊂ D_∅*, and let ν be the smallest node with Q ⊂ D_ν. Let c_0 = c_0(n) be small. If q < c_0ϱ_ν, then Q meets E_ν (otherwise Q would lie in one child of ν), Q ⊂ E_ν^*, and by (N2) and since Q is not of the first kind, Q meets no peak; so w = w_0 is comparable to a constant on Q. Let q ≥ c_0ϱ_ν. Then ⟨w⟩_Q ≤ Cϱ_ν^{−n}w_0(D_ν) ≤ C2^{−k(ν)}ϱ_ν^{−n}. The numbers 2^{−k(ν)}ϱ_ν^{−n} increase, up to a constant factor, if we go to smaller nodes; so w_0 ≥ c(JL)^{−1}2^{−k(ν)}ϱ_ν^{−n} on D_ν, and ⟨σ_0⟩_Q^{r−1} ≤ CJL2^{k(ν)}ϱ_νⁿ. By (7.3) and (N2)
 Σ_{I∈𝒫,B_I⊂D_ν}σ(B_I) ≤ C(JL)^{1/(r−1)}χ^{r′}Σ_{I:D_I⊂D_{I^♯}}2^{|I|/(r−1)}ℓ_{|I|}^{nr′} ≤ C(JL)^{1/(r−1)}χ^{r′}2^{k(ν)/(r−1)}ϱ_ν^{nr′}, (7.10)
because there are 2^i sets I with |I| = |I^♯|+i, and (2λⁿ)^{r′} ≤ ½. Hence the peaks contribute at most CJLχ^r2^{k(ν)}ϱ_νⁿ to ⟨σ⟩_Q^{r−1}, and K_Q ≤ CJLχ^r. *Let Q meet D_∅ and its complement.* If q is small, w is comparable to a constant on Q. If q ≥ c, then ⟨w⟩_Q ≤ C, w_0 ≥ c(JL)^{−1} everywhere, and by (7.10) for ν = ∅, ⟨σ⟩_Q^{r−1} ≤ CJLχ^r. So [w] ≤ CJLχ^r = CJLχ^{mp}. For Q = [−1,1]ⁿ, w(Q) ≥ c and σ(Q) ≥ σ(B_∅) ≥ c(JL)^{1/(r−1)}χ^{r′}, so K_Q ≥ cJLχ^r.

**7.7 The sparse operator.** For I ∈ 𝒫 let Q_I ⊃ D_I be a cube of one of the 3ⁿ lattices of 2.9 with ℓ_k ≤ ℓ(Q_I) ≤ 6ℓ_k, k = |I|. If neither D_I ⊂ D_{I′} nor D_{I′} ⊂ D_I, the distance of D_I and D_{I′} is ≥ ¼max(ℓ_{|I|−1},ℓ_{|I′|−1}), which is much larger than the sides of Q_I and Q_{I′}; so Q_I∩Q_{I′} = ∅. Moreover Σ_{I′:D_{I′}⊊D_I}|Q_{I′}| ≤ Σ_{i≥1}2^i6ⁿλ^{in}|Q_I| ≤ |Q_I|. Hence the family 𝒮^β of the cubes Q_I that belong to the lattice 𝒟^β is 2-Carleson (for Q ∈ 𝒟^β add over the maximal I with Q_I ⊂ Q). Let f = Σ_{I∈𝒫}φ_Iσ1_{B_I}, φ_I = (2^{−|I|}/(Jσ(B_I)))^{1/r}. Then ‖f‖^r_{L^r(w)} = Σ_{I∈𝒫}2^{−|I|}/J ≤ 1, and by (7.3)
 ⟨f⟩_{Q_I} ≥ cℓ_k^{−n}(2^{−k}/J)^{1/r}σ(B_I)^{1/r′} ≥ cL^{1/r}χ.
So Σ_βA_{𝒮^β,m}(f,…,f) ≥ cL^{1/p}χ^mΣ_{I∈𝒫}1_{D_I} = c(J−1)L^{1/p}χ^m on the core, which has w-mass ≥ c. For one β this gives ‖A_{𝒮^β,m}‖ ≥ cJL^{1/p}χ^m. This is the last claim in (7.1). ∎

**7.8 A third example, for p < 2: proof of Theorem 3(c) and of the last statement in Theorem 2(b).** Let 1 < p ≤ 2 and let K_i(−ς_1e,…,−ς_me) = −K_i(ς_1e,…,ς_me) for all i and all signs ς_1,…,ς_m. Now σ has the core and w has the peaks. We use the tree, the nodes and the numbers J, L, λ of 7.1, 7.2. Let σ_0 be the function that was called w_0 in 7.1, w_0 = σ_0^{1−r}, g as in 6.1 with δ = J^{−p}, so ∫_{|v|≤ρ}g ≈ J^{p/2} and ∫_{|v|≤ρ}|v|^pg ≤ C; let
 w = w_0(x)g((x−c_I)/ℓ_k) on B_I, I ∈ 𝒫, |I| = k, w = w_0 elsewhere, σ = w^{−1/(r−1)} ≤ σ_0.
We show
 [w] ≈ (JL)^{r−1}J^{p/2}, max_i‖T_i‖ ≤ C(JL)^m, ‖A_{𝒮,m}‖ ≥ cJ^{m+1/2}L^{m−1/p} for one 2-Carleson family 𝒮. (7.11)
As r−1+p/2 = ½(2mp+p−2), this gives ‖A_{𝒮,m}‖ ≥ cJ^{1/2}L^{−1/p}max_i‖T_i‖ ≥ c[w]^{1/(2mp+p−2)}(log(e+[w]))^{−C}max_i‖T_i‖ and, as after (7.1), ‖A_{𝒮,m}‖ ≥ ct^{1+1/(2m)}(log(e+t))^{−C}, t = max_i‖T_i‖.
*The masses.* By (N1) σ(D_ν) ≈ σ_0(D_ν) ≈ 2^{−k(ν)}, σ(D_{I+}) = σ(D_{I−}), σ(Z_I) ≤ C2^{−k}/J and σ(E_ν) ≤ C2^{−k(ν)}/(JL) for k(ν) ≤ J−2; w_0 is comparable to a constant on E_ν^*, and
 w_0 ≤ C((JL)2^{k(ν)}ϱ_νⁿ)^{r−1} on D_ν, w_0(E_ν) ≤ C(JL)^{r−1}2^{k(ν)(r−1)}ϱ_ν^{nr}, (7.12)
 w(B_I) ≈ (JL)^{r−1}2^{k(r−1)}ℓ_k^{nr}J^{p/2}, ∫_{B_I}(|x−c_I|/ℓ_k)^pw ≤ C(JL)^{r−1}2^{k(r−1)}ℓ_k^{nr}, I ∈ 𝒫. (7.13)
*The characteristic.* As in 7.6. If Q meets a B_I with q ≤ ρℓ_{|I|}/√n, then K_Q ≤ C sup_{Q′}⟨g⟩_{Q′}⟨g^{−1/(r−1)}⟩_{Q′}^{r−1} ≤ CJ^{p/2}, since for δ < q′ ≤ ρ and dist(0,Q′) < q′ the product is ≤ C(q′)^{−n}J^{p/2}(q′)^{n+1/2}. If Q ⊂ D_∅, ν is the smallest node with Q ⊂ D_ν and q ≥ c_0ϱ_ν, then ⟨σ⟩_Q ≤ C2^{−k(ν)}ϱ_ν^{−n}, and by (7.12), (7.13) ⟨w⟩_Q ≤ C(JL)^{r−1}J^{p/2}2^{k(ν)(r−1)}ϱ_ν^{n(r−1)}, because Σ_{I:D_I⊂D_{I^♯}}2^{|I|(r−1)}ℓ_{|I|}^{nr} ≤ C2^{k(ν)(r−1)}ϱ_ν^{nr} ((2λⁿ)^r ≤ ½). The other cubes are treated as in 7.6. The lower bound follows from Q = [−1,1]ⁿ and w(B_∅).
*The sparse operator.* Let f = σ1_{D_∅}, ‖f‖^r_{L^r(w)} = σ(D_∅) ≤ C. With the families of 7.7, Σ_βA_{𝒮^β,m}(f,…,f) ≥ c(2^{−k}ℓ_k^{−n})^m on B_I, and by (7.13) the p-th power of its norm is ≥ cΣ_{I∈𝒫}2^{−kr}ℓ_k^{−nr}w(B_I) ≥ c(JL)^{r−1}J^{p/2}Σ_{I∈𝒫}2^{−|I|} ≥ cJ^{r+p/2}L^{r−1}.
*The operators.* Let T be one of the T_i, f_j = φ_jσ, ‖φ_j‖_{L^r(σ)} = 1, bounded with bounded support. For x ∈ D_∅ let Φ_j(x) = sup{σ(D_ν)^{−1}∫_{D_ν}|φ_j|σ: x ∈ D_ν}. The nodes are nested or disjoint; so ‖Φ_j‖_{L^r(σ)} ≤ C. We have
 ∫_{D_ν}|f_j| ≤ C2^{−k(ν)}inf_{D_ν}Φ_j, ∫_{E_ν}|f_j| ≤ σ(E_ν)^{1/r′}α_ν^{(j)}, α_ν^{(j)} = ‖φ_j1_{E_ν}‖_{L^r(σ)}, ∫_{|y|>1/2}|f_j||y|^{−n}dy ≤ C(JL)^{−1/r′}. (7.14)
For a function G ≥ 0, Σ_ν2^{−k(ν)}inf_{D_ν}G ≤ CJL∫Gσ (all nodes) and Σ_{I}2^{−|I|}inf_{D_I}G ≤ CJ∫Gσ. By Hölder's inequality ∫Π_jΦ_j^pσ ≤ C, and Π_{j≠j_0}Φ_j^p has a bounded norm in L^{m′}(σ), m′ = m/(m−1).
*(a) x ∈ E_ν, off the balls B(c_I,2ρℓ_{|I|}).* Here w = w_0, and w ≥ w_0 everywhere. The term with f_j1_{E_ν^*} for all j is treated without weights; the sum is ≤ C. In the other terms the points are separated, and by (7.4), (7.14) they are at most CΣ_{ν′:D_ν⊂D_{ν′}}(2^{−k(ν′)}ϱ_{ν′}^{−n})^minf_{D_ν}Π_jΦ_j ≤ C(2^{−k(ν)}ϱ_ν^{−n})^minf_{D_ν}Π_jΦ_j, because 2^{−k(ν′)}ϱ_{ν′}^{−n} increases at least by the factor 2 with every step to a smaller node, except from (I,ς,L) to Iς, where it does not decrease. (Terms with some |y_j| > ½ are smaller, by (7.14).) By (7.12) the contribution to ∫|T(f⃗)|^pw is ≤ C(JL)^{r−1}Σ_ν2^{−k(ν)}inf_{D_ν}Π_jΦ_j^p ≤ C(JL)^r.
*(b) x ∈ B(c_I,2ρℓ_k), |I| = k, I ∈ 𝒫: the main term.* Let all y_j ∈ D_{I+}∪D_{I−}. For y_j ∈ D_{Iς_j}, x−y_j = −ς_j(ℓ_k/4)e+O(λℓ_k+|x−c_I|). So up to an error ≤ Cℓ_k^{−mn}(λ+|x−c_I|/ℓ_k)Π_j∫_{D_I}|f_j| the term is
 Σ_{ς_1,…,ς_m}(ℓ_k/4)^{−mn}K(−ς_1e,…,−ς_me)Π_jF_{j,ς_j}, F_{j,ς} = ∫_{D_{Iς}}f_j = ½(S_j+ςΔ_j), S_j = F_{j,+}+F_{j,−}, Δ_j = F_{j,+}−F_{j,−}.
Expand the products. By the hypothesis Σ_{ς⃗}K(−ς_1e,…,−ς_me) = 0, so the product S_1⋯S_m does not occur. Hence the term is ≤ Cℓ_k^{−mn}Σ_{j_0}|Δ_{j_0}|Π_{j≠j_0}2^{−k}inf_{D_I}Φ_j. As σ(D_{I+}) = σ(D_{I−}), |Δ_j| ≤ C2^{−k}|d_{j,I}|, d_{j,I} = ⟨φ_j⟩_{D_{I+}}^σ−⟨φ_j⟩_{D_{I−}}^σ. Let 𝔉_k be as in 7.5, now on (D_∅,σdx), and D_kφ_j the martingale differences of φ_j. Then |d_{j,I}|^p ≤ C(|D_{k+1}φ_j|^p on D_{I+} + |D_{k+1}φ_j|^p on D_{I−}). With (7.13) and w(B(c_I,2ρℓ_k)) ≤ Cw(B_I) these terms contribute at most
 C(JL)^{r−1}J^{p/2}Σ_{j_0}Σ_{I∈𝒫}2^{−|I|}|d_{j_0,I}|^pinf_{D_I}Π_{j≠j_0}Φ_j^p ≤ C(JL)^{r−1}J^{p/2}Σ_{j_0}∫Σ_{1≤k<J}|D_kφ_{j_0}|^pΠ_{j≠j_0}Φ_j^pσ
 ≤ C(JL)^{r−1}J^{p/2}J^{1−p/2}Σ_{j_0}∫(Σ_k|D_kφ_{j_0}|²)^{p/2}Π_{j≠j_0}Φ_j^pσ ≤ CJ^rL^{r−1}
by Hölder's inequality (p ≤ 2; then exponents m, m′) and Burkholder's inequality in L^r(σ). By (7.13) the errors contribute at most C(JL)^{r−1}(λ^pJ^{p/2}+1)Σ_I2^{−|I|}inf_{D_I}Π_jΦ_j^p ≤ C(JL)^r.
*(c) x as in (b), the other terms.* The term with f_j1_{B(c_I,ℓ_k/16)} for all j: after a dilation the weight is g, and by [SL4, 6.4, B1] (the same proof as for (6.8)) the contribution is ≤ C∫g·Π_j‖f_j1_{B(c_I,ℓ_k/16)}‖^p_{L^r(w)}; the sum over I is ≤ CJ^{p/2}. In the remaining terms the points are separated. *If all y_j ∈ D_I and y_{j_0} ∈ Z_I,* then |K| ≤ Cℓ_k^{−mn}, and by (7.13), (7.14), σ(Z_I) ≤ C2^{−k}/J and p/r′ = p−1/m the contribution is at most
 C(JL)^{r−1}J^{p/2}J^{−p+1/m}Σ_I(α_{Z_I}^{(j_0)})^p2^{−k(1−1/m)}inf_{D_I}Π_{j≠j_0}Φ_j^p ≤ C(JL)^{r−1}J^{−p/2+1/m}·1·J^{1−1/m} ≤ C(JL)^r, α_{Z_I}^{(j)} = ‖φ_j1_{Z_I}‖_{L^r(σ)},
by Hölder's inequality with m and m′ for the sum over I. *If some y_j ∉ D_I,* let ν ⊋ I be the smallest node that contains x, y_1,…,y_m. For ν = (I^−,ς,a), I = I^−ς, one y_{j_0} lies in E_ν; then ϱ_ν = 2^{L−a}ℓ_k, |K| ≤ Cϱ_ν^{−mn}, σ(E_ν) ≤ C2^{−k}/(JL), and the same estimate with the additional factor 2^{−(L−a)mnp}, summed over a, applies. For the larger nodes 2^{−k(ν)}ϱ_ν^{−n} ≤ λ^{1/2}2^{−k}ℓ_k^{−n}, and with a large C_2 these terms contribute at most C. Terms with some |y_j| > ½ are treated in the same way with the last part of (7.14).
*(d) x ∉ D_∅.* There w = (JL)^{r−1}, ∫_{|y|≤3/8}|f_j| ≤ C, and as in 6.4 (ε) the contribution is ≤ C(JL)^{r−1}.
Altogether ‖T(f_1,…,f_m)‖^p_{L^p(w)} ≤ C(JL)^r = C(JL)^{mp}. This is the second claim in (7.11). ∎

---

## 8. Bearing on the question

Lerner and Nazarov ask how much information is lost when m-linear Calderón–Zygmund operators are replaced by the operators A_{𝒮,m}. The sheet names one missing case as the main one: all m functions carry weights. In the one-weight (diagonal) case and for the two natural families the answer is now, for p = 2 and every m ≥ 2:

* against R_1^{(1)},…,R_1^{(m)} (n ≥ 2) the largest loss is exactly [w]_{A_{2m}}^{1/(2m+1)}; in terms of the norm N of the family, sparse operators can be as large as N^{1+1/m} and not larger (up to a logarithm);
* against all components R_j^{(i)} (n ≥ 1) the exponent is 1/(2m+2), and the power of the norm is 1+1/(m+1).

For p ≥ 2 the exponents are 1/(mp+1) and 1/(mp+2). For p < 2 the exponent for (M1) is 1/((m+1)p−1); for (M2) see Section 9. For m = 1 the same formulas give the values known for linear families that characterize H¹. For m ≥ 2 the condition of Janson and Uchiyama plays no role if p ≥ 2, or in (M1). For a linear family such as R_1 alone, chains of cubes that keep their mass cost [w]^{1/2}; for m ≥ 2 the difference of two components has a kernel whose sign does not depend on x, and the chains cost less than the hidden positions of the masses.

*Where the loss comes from.* In (M1) one of the two masses (σ or w) is a core, and the other one sits at points from which the core is seen only in directions orthogonal to e_1. Each of the operators can still see the pair through the background between them, and this gives the exponent. In (M2) no direction is invisible, but the peaks can be put at the centres of symmetry of the core, where the kernels, being odd, cancel.

*Different weights* (M3) are treated in `constructor_B.md`; nothing is claimed about them here.

## 9. What stays open

1. **(M2) for 1 < p < 2 and mp < 2+p′** (for m = 2: all p < 2; for m = 3: p < 1+3^{−1/2}; for m = 4: p < 1.39…). Theorem 2 gives
 max(1/(mp+p′),1/(2mp+p−2)) ≤ (best exponent) ≤ 1/(2mp−2).
We expect [heuristic] that the left side is the truth; for m = 1 it is the known value 1/(3p−2). The upper bound comes from (T1), Proposition 4(b), (c). It would be enough to improve the packing constant from m_σ ≤ CN_2^{2/(2m−1)} to m_σ ≤ CN_2^{1/m}, at least for families of good cubes as in [SL2, Lemma 9]: then Proposition 4(a), (b) give in (T1) the loss min(m_σ^{1/2},([w]m_σ)^{1/p}/N_2) ≤ C[w]^{1/(2mp+p−2)}. *The smallest missing lemma* is an m-linear version of the characterization of H¹ by the Riesz transforms: is, for f ≥ 0 with support in a cube Q,
 ‖Mf‖_{L¹(Q)} ≤ C(Σ_{j=1}^n‖R_j^{(1)}(f,…,f)‖^{1/m}_{L^{1/m}(2Q)}+‖f‖_{L¹})? (9.1)
For m = 1 this is a theorem of Stein. With f = σ1_Q and Hölder's inequality ∫_{2Q}|R_j^{(1)}(f,…,f)|^{1/m} ≤ (∫|R_j^{(1)}(f,…,f)|^pw)^{1/r}σ(2Q)^{1/r′} it would give the packing bound. An equivalent form: with the heat semigroup, R_j^{(1)}(f,…,f) = c∂_j∫_0^∞(e^{τΔ}f)^mτ^{−1/2}dτ, because |z|^{−mn+1} = c∫_0^∞e^{−|z|²/(4τ)}τ^{−(mn+1)/2}dτ, z ∈ ℝ^{mn}. We have no proof and no counterexample.
 *Evidence for m = 2, n = 1 (sketch, not used).* If ν ≥ 0 is a measure on ℝ with ν((a,b)) = 0 and at most the growth ϱ^{5/4}, and if R^{(1)}(ν,ν) is constant on (a,b), then ν = 0. Indeed the potential ∫∫((x−y_1)²+(x−y_2)²)^{−1/2}dν(y_1)dν(y_2) is the restriction to the axis of an axially symmetric Newtonian potential in ℝ³. If it is affine on the interval, then it is affine on the connected component of the complement of the charges that contains the interval. This component surrounds the charges with y_1, y_2 ≤ a. They lie in a cone of half-angle 45°, on which the harmonic function |X|^{−3}P_2(cos θ) with pole in (a,b) is positive (its zero is at 54.7°); Green's formula shows that they vanish. For m ≥ 3 the charges with one y_i ≥ b can enter the cone, and this argument breaks down.
2. The logarithms: in the upper bound N^{1+1/m}(log(e+N))² of Theorem 1(c), in Theorem 2(c) for p > 2, and in the lower bounds of Theorem 2(b), (c). In (M2) two peaks of σ at comparable scales always see each other through some R_j^{(2)}−R_j^{(1)}; so a logarithm in the example may be unavoidable, and then the upper bound in Theorem 2(a) could be improved by a power of the logarithm. This does not affect the exponents.
3. Common zeros of other types: Theorem 3(a) needs K_i(s_1u,…,s_mu) = 0 for all s_j > 0. If only K_i(u,…,u) = 0 is known, [SL4, Theorem 3(b)] gives the exponent 1/((m+1)p−1) for every p.

## 10. Numerical checks of the examples (not used)

`code_A/peaks_check.py`, p = 2, m = 2: point masses in place of the blocks, no diagonal part; the norms are estimated from below by alternating maximization.
*Model 1* (Section 6, n = 2, peaks at −2^{−i}e_2), J = 6, 9, 12, 16, 22, 30, 40. For the operators R_1^{(i)}, which vanish in the direction of the peaks, the norm divided by J² is 2.41, 2.80, 2.91, 2.95, 2.98, 2.99, 2.99. For R_2^{(i)}, which do not vanish there, the norm divided by J³ is between 0.56 and 0.62. The sparse form for the test function of 6.3 divided by J³ is 1.01, 1.31, 1.44, 1.53, 1.60, 1.65, 1.68. This agrees with (6.1): the loss is of order J, and the zero is needed.
*Model 2* (Section 7, n = 1, λ = 1/64, core and peaks only), J = 2, …, 7. The norm of R^{(i)} divided by J^{3/2} is 5.88, 5.96, 6.02, 6.06, 6.10, 6.14; the sparse form divided by J² is 1.00; the quotient sparse/norm grows from 0.24 to 0.43, like J^{1/2}. This agrees with the main term in 7.5.

---

## 11. Literature

*Internal.* [SL2] `targets/sparse-information-loss-2/constructor_A.md`: Lemma 1 (thin families); Lemma 7, Step 1 (cubes that split); 5.4 (one Riesz transform beside a slab). [SL3] `targets/sparse-information-loss-3/constructor_A.md`: Corollary 3, Theorem 4 (the values for m = 1); 3.4 (cubes around a point). [SL4] `targets/sparse-information-loss-4/constructor_A.md`: Theorem 3 (the earlier bounds 1/((m+1)p−1) ≤ γ ≤ 1/(mp−1) for (M1), used here for p ≤ 2 as the lower bound), 5.3 (reduction to testing), 5.4 (the characteristic against the norm). All three are audited (`AUDIT.md` in the folders).

*External.*
[LN] A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), 225–265: the question (Section 14), the operators A_{𝒮,m}, the 3ⁿ lattices, Carleson families.
[GT] L. Grafakos, R. H. Torres, *Multilinear Calderón–Zygmund theory*, Adv. Math. 165 (2002), 124–164: boundedness L^{s_1}×…×L^{s_m} → L^s without weights, and the weak type inequality L¹×…×L¹ → L^{1/m,∞} (used in Lemma 6).
[LOPTT] A. K. Lerner, S. Ombrosi, C. Pérez, R. H. Torres, R. Trujillo-González, Adv. Math. 220 (2009), 1222–1264: multiple weights; that all m-linear Riesz transforms together force the condition for the weights (Theorem 3.11; without powers).
[LMS] K. Li, K. Moen, W. Sun, J. Fourier Anal. Appl. 20 (2014), 751–765: the sharp power max(1,p_1′/p,…) of the characteristic for A_{𝒮,m}. It compares A_{𝒮,m} with the characteristic, not with the norms of given operators.
[KN] S. Kakaroumpas, Z. Nieraeth, *Multilinear matrix weights*, arXiv:2412.15026, Theorem 6.13, Example 6.19 (read in the online version on 29 December 2026): for a non-degenerate m-linear operator, in particular the m-linear Riesz transform Σ_iR_1^{(i)}, [w⃗] ≤ C‖T‖² in their normalization; in the diagonal case this is [w] ≤ C‖T‖^{2p}. The estimate (2.7), [w] ≤ CN^{p(m+1)/m}, from [SL4] uses two components and is better for m ≥ 2.
[Cao] *Multilinear extrapolation on Banach function spaces*, arXiv:2610.35364v2 (November 2026), Theorem 1.4 (statement read): for products of Banach function spaces the uniform boundedness of the sparse forms, the boundedness of all m-linear Calderón–Zygmund operators and that of all R_j^{(i)} are equivalent. This is the qualitative form of the comparison studied here; no dependence of the constants is given there.
[Nie] Z. Nieraeth, *The Muckenhoupt condition*, J. Funct. Anal. 290 (2026), 111209 (arXiv:2405.20907): the case m = 1, sup‖A_𝒮‖ ≤ C‖T‖².
Standard facts: Khinchine's inequality, Burkholder's inequality for martingale differences, dyadic maximal functions of a measure, Hardy's inequality for the kernel (|x|+|y|)^{−n}.

| Statement | Verdict |
|---|---|
| Theorem 1(a), (c) (upper bounds) | NEW AS FAR AS WE CAN TELL |
| Theorem 1(b) | p ≤ 2: [SL4]; p > 2: NEW AS FAR AS WE CAN TELL |
| Theorem 2, Theorem 3 | NEW AS FAR AS WE CAN TELL |
| Lemma 2 (dilated cubes) | known in substance (Lerner 2013 for m = 1; Damián, Lerner, Pérez, J. Fourier Anal. Appl. 21 (2015), 161–181, and Conde-Alonso, Rey, Math. Ann. 365 (2016), 1111–1135, for m ≥ 1); the short proof is included for completeness |
| Lemma 5 (cubes that split) | [SL2] |

*Search* (29 December 2026): web searches for lower bounds of norms of multilinear Riesz transforms by sparse operators, quantitative multilinear Muckenhoupt conditions, non-degenerate multilinear operators; the results of the search of 22 December in [SL4, Section 10]. The query interface of arXiv returned no data today, so this search is weaker than the earlier ones.

---

## 12. The steps an auditor should attack first

1. Lemma 3 (Section 3.1): the decay of ⟨σ⟩_R^mw(R) from generation to generation inside one class of K_R; the two cases p ≥ r′ and p < r′. This is what makes the random signs in (3.2) free.
2. (C1) in Lemma 4: the same signs ε_R in the two functions f_1^ε and f_2^ε; that *all* terms ς_RD(σ1_{H_R},σ1_{q_R},f_3,…)(x) are ≥ 0 at every x, also for x far from R and with the full functions f_3, …, f_m; the function on H_R costs only Σh_R^rσ(H_R).
3. (3.7): Hölder's inequality on H_R with the exponents r and r′, and the count of the powers in Proposition 2 (θ = 1/(mp+1)).
4. Proposition 3(b): the four exponents s/2, t/r′, t/r, t/r at a point and s/p, t/r′, t/r, s/p′ in the integral; that p ≥ 2 is used for ∫S_3^{p′/2}w ≤ w(G).
5. Lemma 6: the choice between the two distances δ_1ℓ and δ_2ℓ; (5.7), (5.8) use only that R is not bad; the set H_R lies in R (not only in R̂); the weak type inequality with one small function.
6. Section 5.1 and 5.6: the bad cubes are removed before the family is thinned; C_1, C_2 do not depend on K_0; 𝔸 < ∞.
7. (5.10): the principal cubes are taken inside ℬ, so that the packing constant of ℬ, not that of 𝒮, enters.
8. The comparison 2mp−2 ≥ mp+p−1 (m ≥ 2) and 2mp−2 ≥ mp+2 (mp ≥ 4).
9. Section 6: K(s_1u,…,s_mu) = 0 is used for peaks at different scales, (6.9); the levels k > J−L_0/2; Case 3 of the characteristic.
10. Section 7: (7.2), which makes M a martingale; the claim (c) that different peaks are always separated by a factor λ in scale, and that this gives the small factor λ^{n/2}; (7.8); the case x ∈ E_ν, ν = (I′,ς,a), in (d).
11. Section 7.8 (p < 2): the hypothesis on K kills the product S_1⋯S_m, so every main term contains a difference Δ_j; the use of p ≤ 2 in J^{1−p/2}; Hölder's inequality with m and m′; the terms with one variable in the background.
12. (7.10) and the numbers 2^{−k(ν)}ϱ_ν^{−n}; the last two levels carry no peaks.
13. Lemma 2: the count of the pairs (R,S_1) with x ∈ S_1 inside a stopping cube.

## 13. Proposed text for the sheet

```latex
\begin{theorem}[all functions weighted, one weight]\label{t:diag}
Let $m\ge2$, $1<p<\infty$, $w\in A_{mp}$, norms $L^{mp}(w)\times\dots\times L^{mp}(w)\to L^p(w)$, and let $\mathcal S$ be $\Lambda$-Carleson.

$($a$)$ Let $\gamma_1=1/(mp+\min(1,p-1))$. Then $\|\mathcal A_{\mathcal S,m}\|\le C[w]_{A_{mp}}^{\gamma_1}\max(\|R_1^{(1)}\|,\|R_1^{(2)}\|)$. For $n\ge2$ the exponent is sharp, even if the maximum is taken over $R_1^{(1)},\dots,R_1^{(m)}$. With $N$ the norm of this family, $\|\mathcal A_{\mathcal S,m}\|\le CN^{1+1/m}(\log(e+N))^2$, and the power $1+\frac1m$ is sharp.

$($b$)$ Let $N$ be the largest norm of all components $R_j^{(i)}$, and $p\ge2$. Then $\|\mathcal A_{\mathcal S,m}\|\le C[w]_{A_{mp}}^{1/(mp+2)}N$ and $\|\mathcal A_{\mathcal S,m}\|\le CN^{1+1/(m+1)}\log(e+N)$. For every $n\ge1$ no smaller exponents are possible. For $1<p<2$ the first inequality holds with the exponent $\max(\frac1{mp+p'},\frac1{2mp-2})$, and the best exponent is at least $\max(\frac1{mp+p'},\frac1{2mp+p-2})$.
\end{theorem}

\noindent For $p=2$ the largest losses are $[w]_{A_{2m}}^{1/(2m+1)}$ against $R_1^{(1)},\dots,R_1^{(m)}$ and $[w]_{A_{2m}}^{1/(2m+2)}$ against all components.

\medskip\noindent\emph{Ideas of the proof.} Put $r=mp$, $\sigma=w^{-1/(r-1)}$, $f=\varphi\sigma$, $g=\psi w$. \emph{Hidden sets.} Suppose that the cubes $R\in\mathcal S$ contain disjoint sets $H_R$ with $|H_R|\ge c|R|$ on which the operators see the averages, so that
$\sum\langle f\rangle_R^{r}w(H_R)\le CN^p$ and $\sum(\langle g\rangle_R\langle f\rangle_R^{m-1})^{r'}\sigma(H_R)\le CN^{r'}$ for normalized $f$, $g$. Since $|H_R|\le w(H_R)^{1/r}\sigma(H_R)^{1/r'}$, H\"older's inequality gives $\sum\langle f\rangle_R^m\langle g\rangle_R|R|\le CN^{1+1/m}$.
\emph{Two signs.} The kernel of $R_1^{(2)}-R_1^{(1)}$ is $(y_1-y_2)_1|(x-y_1,\dots,x-y_m)|^{-mn-1}$; its sign does not depend on $x$. With the same random signs on a function supported on the sets $H_R$ and on the heavy parts of $f$ all terms are nonnegative, so there is no cancellation between scales.
Inside one principal cube the cubes with $\langle w\rangle_R\langle\sigma\rangle_R^{r-1}\approx2^l$ contribute sums that decay geometrically from generation to generation; so only disjoint cubes matter and the signs cost nothing. If $f=\sigma\mathbf 1_Q$ and the masses of $\sigma$ and $w$ in $R$ lie in one thin slab $\{x_1\approx t\}$, then $R_1^{(1)}(\sigma\mathbf 1_Q,\dots,\sigma\mathbf 1_Q)$ is large beside the slab, and one can take $H_R$ there; the other cubes cost at most $[w]^{1/(2mp-2)}$. \emph{Sharpness.} In (a) one of the weights $w$, $\sigma$ has a core with $J$ dyadic annuli around it, the other one has peaks in a direction orthogonal to $e_1$. In (b) the core of $w$ is a symmetric Cantor measure and the peaks of $\sigma$ sit at the centres of symmetry, where the odd kernels cancel; only a martingale with $J$ steps can break the symmetry. $\square$

\noindent\emph{Credit.} Multiple weights: \cite{LOPTT}. The qualitative equivalence of the boundedness of the sparse operators and of all $R_j^{(i)}$ is known, also for products of Banach function spaces (arXiv:2610.35364, Theorem 1.4). New as far as we can tell: the theorem.
\emph{Open:} the exponent in (b) for $p<2$ and $mp<2+p'$; the logarithms; different weights, if not settled elsewhere on this sheet.
```
