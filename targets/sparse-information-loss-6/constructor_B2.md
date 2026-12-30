Curated by Paata Ivanisvili

# N028, different weights, second part: all components R_j^{(i)}, m ≥ 3 and p < 2

Problem: N028. Role: constructor B, folder `targets/sparse-information-loss-5`, question (M3). This file continues `constructor_B.md` (frozen version of 29 December 2026, 19:11 PT, md5 d783d3b0ce14e9d7b3d3c949bb4fdaab), which is quoted as [B]. Notation, lemmas and conventions are those of [B]; theorems, propositions and lemmas are numbered on. Started 29 December 2026, 22:50 PT.

**Status: PROVED** (Theorem 4 and Corollary 1: complete proofs, no computer; hostile audit VALID, blind reconstruction PROVED at level 1). *What is new:* for the family (F2) of all components, and all n ≥ 1, the exact exponent of the joint characteristic for all m ≥ 5 and all 1 < p_1,…,p_m < ∞ with p > 1; for m = 3, 4 it is found for a larger set of exponents than in [B]. This answers the open point (O2) of [B] for m ≥ 5. *Not claimed:* m = 2, n ≥ 2 (point (O1) of [B]); the remaining exponents for m = 3, 4.

**Changes after the audits (integrator, 30 December 2026).** The audited version has the md5 fc2e30835ea9d282f16297bebf7309fe. Changed: the status line; Theorem 4(a) (it is said that ε_m does not occur in 𝔢); Corollary 1(ii), (iii) and Section 4 (the exact condition for m = 4, found by the hostile auditor). Everything else is unchanged. Verdicts: `AUDIT.md`.

---

## 1. Claims

M = m+1, p_M = p′, β_k = 1−1/p_k, so Σ_{k≤M}1/p_k = 1, Σβ_k = m ([B, 2.1]). For a set ∅ ≠ L ⊊ {1,…,M} let I be its complement and
 S_L = Σ_{l∈L}1/p_l, B_L = Σ_{l∈L}β_l = |L|−S_L, s_L = min(S_L, ½), e(L) = |I|+B_L/s_L. (1.1)
So 0 < S_L < 1. Let q_1 ≤ q_2 ≤ … ≤ q_M be the numbers p′, p_1, …, p_m in increasing order, and for 1 ≤ k ≤ m
 S_k = 1/q_1+…+1/q_k, ε_k = m+1−k+(k−S_k)/min(S_k, ½). (1.2)
This is e(L) for the set L of the k smallest exponents. For fixed |L| = k the number e(L) is decreasing in S_L (if S_L ≤ ½, then e(L) = m−k+k/S_L; if S_L ≥ ½, then e(L) = m+1+k−2S_L). Hence e(L) ≥ ε_{|L|} for all L. Moreover
 ε_1 = m+2β_{min} if q_1 ≤ 2, ε_1 = m−1+q_1 if q_1 ≥ 2, ε_m = 2m−1+2/q_M. (1.3)
Let N_2(w⃗) be the largest norm of the operators R_j^{(i)}, 1 ≤ i ≤ m, 1 ≤ j ≤ n, as in [B, Section 1].

> **Theorem 4.** Let n ≥ 1, m ≥ 2, 1 < p_1,…,p_m < ∞, p > 1.
> (a) Let 𝔢 = min(ε_1, …, ε_{m−1}, 2m−2+2/q_M); the number ε_m does not occur here. For all w⃗ with [w⃗] < ∞ and all Λ_0-Carleson families 𝒮
> ‖A_{𝒮,m}‖ ≤ C(log(e+[w⃗]))^m[w⃗]^{1/(p𝔢)}N_2(w⃗) and ‖A_{𝒮,m}‖ ≤ CN_2(w⃗)^{1+1/𝔢}(log(e+N_2(w⃗)))^{m+1}.
> (b) For every k ∈ {1,…,m} there are w⃗_J, [w⃗_J] → ∞, and 2-Carleson families 𝒮_J with
> ‖A_{𝒮_J,m}‖ ≥ c(log(e+[w⃗_J]))^{−2}[w⃗_J]^{1/(pε_k)}N_2(w⃗_J).

> **Corollary 1.** Let γ_2 be the infimum of the γ with ‖A_{𝒮,m}‖ ≤ C[w⃗]^γN_2(w⃗) for all w⃗ and all Λ_0-Carleson 𝒮. Let n ≥ 1, p > 1.
> (i) If m ≥ 5, then γ_2 = 1/(p·min_{1≤k≤m}ε_k), for all exponents.
> (ii) If m = 3 or m = 4, the same formula holds if min(ε_1,…,ε_{m−1}) ≤ 2m−2+2/q_M. For m = 3 this condition is q_1 ≤ 2+2/q_4. For m = 4 it holds if and only if q_1 ≤ 3+2/q_5 or 1/q_1+1/q_2 ≥ (2+1/q_5)^{−1}.
> (iii) In all cases 1/(p·min_{1≤k≤m}ε_k) ≤ γ_2 ≤ 1/(p𝔢). If the condition in (ii) is not satisfied, and always for m = 2, the two bounds are different.

For q_1 ≤ 2 the minimum in (i) is ε_1 = m+2β_{min}; this is [B, Theorem 2(c)]. For m = 2 the formula with min(ε_1,ε_2) is [B, Theorem 3] (n = 1); for n ≥ 2 it is not proved. For q_1 > 2 (then p < 2) the minimum is often attained at an intermediate k, 2 ≤ k ≤ m−1; the examples for these k are new. *What they mean:* k of the M weights have a common core of mass, the M−k others have peaks at the nodes of the core.

| p_1 = … = p_m = p′ = m+1 (so p = (m+1)/m) | m = 3 | m = 4 | m = 5 | m = 6 | m = 7 |
|---|---|---|---|---|---|
| min_kε_k (attained at k) | 5 (k = 2) | 6.8 (k = 3) | 8 (k = 3) | 69/7 (k = 4) | 11 (k = 4) |
| 2m−2+2/q_M | 4.5 | 6.4 | 8⅓ | 72/7 | 12¼ |
| γ_2 | between 3/20 and 1/6 | between 2/17 and 1/8 | 5/48 | 2/23 | 7/88 |

---

## 2. The upper bound

**2.1 Families that are thin for one of the measures.**

**Lemma 17.** *Let σ be a weight, 𝓠 a finite set of cubes of a dyadic lattice, 0 < t ≤ 1, and let H_R ⊂ R, R ∈ 𝓠, be disjoint measurable sets with σ(H_R) ≥ tσ(R).*
 (i) *𝓠 is the union of at most 3/t families 𝓠_j such that for every R_0 ∈ 𝓠_j the cubes R ∈ 𝓠_j, R ⊊ R_0, cover a set of σ-measure ≤ ½σ(R_0).*
 (ii) *For such a family 𝓠_j, 1 < q < ∞ and numbers a_R ≥ 0: ‖Σ_{R∈𝓠_j}a_R1_R‖_{L^q(σ)} ≤ C_q(Σ_{R∈𝓠_j}a_R^qσ(R))^{1/q}.*
Proof. (i) Let Y = ⌈2/t⌉ ≤ 3/t, let n(R) be the number of the R′ ∈ 𝓠 with R ⊊ R′, and 𝓠_j = {R ∈ 𝓠: n(R) ≡ j mod Y}, 0 ≤ j < Y. Let R_0 ∈ 𝓠_j, let U be the union of the R ∈ 𝓠_j, R ⊊ R_0, and x ∈ U. Then x lies in some R ∈ 𝓠_j with n(R) ≥ n(R_0)+Y, so x lies in at least Y cubes R′ ∈ 𝓠, R′ ⊂ R_0. Hence
 Yσ(U) ≤ Σ_{R′∈𝓠,R′⊂R_0}σ(R′) ≤ t^{−1}Σ_{R′⊂R_0}σ(H_{R′}) ≤ t^{−1}σ(R_0), and σ(U) ≤ σ(R_0)/(tY) ≤ ½σ(R_0).
(ii) Let E_R′ be R without the smaller cubes of 𝓠_j. These sets are disjoint and σ(E_R′) ≥ ½σ(R). For h ≥ 0 with ‖h‖_{L^{q′}(σ)} ≤ 1
 ∫Σa_R1_Rh dσ = Σa_Rσ(R)⟨h⟩_R^σ ≤ 2Σa_Rσ(E_R′)inf_RM_σh ≤ 2(Σa_R^qσ(R))^{1/q}(∫(M_σh)^{q′}dσ)^{1/q′}. ∎

**2.2 The situation.** We use the proof of [B, Theorem 2(a)], that is [B, 5.2], and change only the estimate of type (β) for |I| ≥ 2. We recall: 𝒮 is a finite η-thin family of split cubes, f_k = g_kσ_k ≥ 0, ‖f_k‖_{X_k} = 1; ℱ_k, π_k, γ_k are the two-sided principal cubes and the corresponding averages of g_k, ½γ_k(R) ≤ ⟨g_k⟩_R ≤ 2γ_k(R). K = [w⃗]^{1/p}, N = N_2(w⃗). For ∅ ≠ I ⊂ {1,…,M} and a ≥ 1, a family 𝓡 ⊂ 𝒮 is an I-family if a ≤ x_R < 2a for R ∈ 𝓡 and 𝓡 is k-spread for every k ∈ I. Then by [B, (3.1), (3.2)]
 Σ_{R∈𝓡}γ_k(R)^{p_k}σ_k(R) ≤ C, ‖(Σ_{R∈𝓡}γ_k(R)²1_R)^{1/2}‖_{L^{p_k}(σ_k)} ≤ C for k ∈ I; (2.1)
 Σ_{R∈𝓡}γ_k(R)^{p_k}σ_k(H_R) ≤ C for all k ≤ M, if the sets H_R ⊂ R are disjoint. (2.2)
Let L = {1,…,M}∖I, let i ∈ I be the fixed index of [B, 5.2], and let 𝓡 be of type (β): i and l see each other in R, for all R ∈ 𝓡 and all l ∈ L. So for every l ∈ L there are a coordinate j, signs ς_R, and sets U_R^l, V_R^l ⊂ R with
 ς_R(y−z)_j ≥ c_0ℓ(R) for y ∈ U_R^l, z ∈ V_R^l, σ_l(U_R^l) ≥ c_0σ_l(R), σ_i(V_R^l) ≥ c_0σ_i(R). (2.3)
There are disjoint sets H_R ⊂ R, |H_R| ≥ c|R|, such that for t_k(R) = σ_k(H_R)/σ_k(R) ≤ 1 and |I| ≥ 2
 Σ_{R∈𝓡}t_l(R)^{1/2}λ_R ≤ CN (l ∈ L), Σ_{R∈𝓡}t_k(R)^{β_k}λ_R ≤ CN (k ∈ I), Π_{k≤M}t_k(R)^{β_k} ≥ c/a. (2.4)
All this is proved in [B, 5.2, type (β)].

**Lemma 18 (a second estimate for the functions with a common core).** *Let 𝓡 be an I-family of type (β), |I| ≥ 2, l_1 ∈ L, 0 < t ≤ 1, and 𝓠 = {R ∈ 𝓡: t ≤ t_{l_1}(R) < 2t}. Then Σ_{R∈𝓠}λ_R ≤ CNt^{−S_L}.*
Proof. We write l for l_1 and ρ_k(R) = γ_k(R)^{p_k}σ_k(R). By [B, (2.2)], λ_R is comparable to x_RΠ_{k≤M}ρ_k(R)^{1/p_k}, and ρ_k(R) > 0. By Lemma 17(i) for σ = σ_l, 𝓠 is the union of Y ≤ 3/t families 𝓠_j that are thin for σ_l. (A cube may be counted in one of them only.) Put I′ = I∖{i} ≠ ∅,
 ϑ = 1−Σ_{k∈I′}1/p_k = S_L+1/p_i ∈ (0,1), ν_R = λ_RΠ_{k∈I′}ρ_k(R)^{−1/p_k}.
*Step 1: one family.* Fix j, and let z_R ≥ 0, R ∈ 𝓠_j, Σz_R = 1. We apply [B, Lemma 1] to the finite set 𝓠_j, the places l and i, and
 u_R = γ_l(R)σ_l1_{U_R^l}, v_R = γ_i(R)σ_i1_{V_R^l}, f_k for k ∈ L∖{l}, F_k = σ_ksup_{R∈𝓠_j}(z_R/σ_k(R))^{1/p_k}1_R for k ∈ I′.
Here ⟨u_R⟩_R and ⟨v_R⟩_R are ≥ c⟨f_l⟩_R and ≥ c⟨f_i⟩_R, and ⟨F_k⟩_R ≥ (z_R/σ_k(R))^{1/p_k}σ_k(R)/|R| ≥ ½(z_R/ρ_k(R))^{1/p_k}⟨f_k⟩_R. The norms are, by Lemma 17(ii),
 ‖(Σu_R²)^{1/2}‖_{X_l} ≤ ‖Σ_{𝓠_j}γ_l(R)1_R‖_{L^{p_l}(σ_l)} ≤ CP_j^{1/p_l}, P_j = Σ_{R∈𝓠_j}ρ_l(R),
 ‖(Σv_R²)^{1/2}‖_{X_i} ≤ G_j^{1/p_i}, G_j = ∫(Σ_{R∈𝓠_j}γ_i(R)²1_R)^{p_i/2}dσ_i, ‖F_k‖_{X_k}^{p_k} ≤ Σ_{𝓠_j}(z_R/σ_k(R))σ_k(R) = 1.
So Σ_{R∈𝓠_j}ν_Rz_R^{1−ϑ} ≤ CNP_j^{1/p_l}G_j^{1/p_i}. For z_R = ν_R^{1/ϑ}/Σ_{𝓠_j}ν^{1/ϑ} the left side is (Σ_{𝓠_j}ν_R^{1/ϑ})^ϑ. Therefore
 Σ_{R∈𝓠_j}ν_R^{1/ϑ} ≤ (CN)^{1/ϑ}P_j^{b}G_j^{b′}, b = 1/(p_lϑ), b′ = 1/(p_iϑ), b+b′ ≤ 1 (because 1/p_l ≤ S_L). (2.5)
*Step 2: summation over j.* By (2.2) Σ_jP_j = Σ_{R∈𝓠}ρ_l(R) ≤ t^{−1}Σγ_l(R)^{p_l}σ_l(H_R) ≤ C/t. Moreover Σ_jG_j ≤ C: if p_i ≥ 2, then Σ_j(Σ_{𝓠_j}γ_i²1_R)^{p_i/2} ≤ (Σ_𝓠γ_i²1_R)^{p_i/2} at every point, and we use the second part of (2.1); if p_i < 2, then G_j ≤ Σ_{𝓠_j}ρ_i(R), and we use the first part. By Hölder's inequality with the exponents 1/b, 1/b′, 1/(1−b−b′)
 Σ_{R∈𝓠}ν_R^{1/ϑ} ≤ (CN)^{1/ϑ}(C/t)^{b}C^{b′}(3/t)^{1−b−b′} ≤ (CN)^{1/ϑ}t^{−(1−b′)}, and (1−b′)ϑ = ϑ−1/p_i = S_L.
*Step 3.* By Hölder's inequality (ϑ+Σ_{k∈I′}1/p_k = 1) and (2.1)
 Σ_{R∈𝓠}λ_R = Σν_RΠ_{k∈I′}ρ_k(R)^{1/p_k} ≤ (Σ_𝓠ν_R^{1/ϑ})^ϑΠ_{k∈I′}(Σ_𝓠ρ_k(R))^{1/p_k} ≤ CNt^{−S_L}. ∎

**Proposition 5.** *Let 𝓡 be an I-family of type (β), |I| ≥ 2, L ≠ ∅. Then Σ_{R∈𝓡}λ_R ≤ C log(e+a)·Na^{1/e(L)}, with e(L) from (1.1).*
Proof. Let e = e(L), τ = a^{−1/e} ≤ 1. For the R with t_k(R)^{β_k} ≥ τ for some k ∈ I, the second part of (2.4) gives the bound CNτ^{−1} = CNa^{1/e}. Let R be one of the other cubes, so t_k(R)^{β_k} < τ for all k ∈ I. Let l_1 = l_1(R) ∈ L be the smallest index with t_{l_1}(R) = max_{l∈L}t_l(R), and let t = 2^{−r} with t ≤ t_{l_1}(R) < 2t, r ≥ 0. The third part of (2.4) gives
 c/a ≤ τ^{|I|}(2t)^{B_L}, so t^{B_L} ≥ ca^{−1+|I|/e} and t^{−s_L} ≤ Ca^{(1−|I|/e)s_L/B_L} = Ca^{1/e},
because e−|I| = B_L/s_L. For fixed l_1 and t the sum of λ_R over these cubes is ≤ CNt^{−1/2} by the first part of (2.4), and ≤ CNt^{−S_L} by Lemma 18; so it is ≤ CNt^{−s_L} ≤ CNa^{1/e}. Since t ≥ ca^{−1/B_L}, there are at most C log(e+a) numbers t. ∎

**2.3 Proof of Theorem 4(a).** Let 𝔢 be as in the theorem. We show, as in [B, (5.1)], that for every I-family
 Σ_{R∈𝓡}λ_R ≤ C(log(e+K))^{M−|I|}(1+Na^{1/𝔢}). (2.6)
The proof is by induction on |L|, L = {1,…,M}∖I. As in [B, 5.2], 𝓡 is split into boundedly many families of the types (α), (β), (γ).
* Type (α): Σλ_R ≤ CN ([B, 5.2]). If L = ∅, only this type occurs.
* Type (β), L ≠ ∅, |I| ≥ 2: then 1 ≤ |L| ≤ m−1, e(L) ≥ ε_{|L|} ≥ 𝔢, and Proposition 5 gives (2.6).
* Type (β), I = {i}: the bound in [B, 5.2] is CNa^{1/(2(m−β_i))}, and 2(m−β_i) = 2m−2+2/p_i ≥ 𝔢.
* Type (γ): the proof in [B, 5.2] bounds the sum by C+C log(e+K)·max_{I′}(the bound (2.6) for I′-families), where I′ runs over the sets I∪{k}, k ∈ L. This is (2.6) by induction.
The end of the proof is that of [B, 5.2]: for the classes 𝒮^∗_{ν,i} (I = {i}, a = 2^ν ≤ K), [B, Lemma 9] and the sum over i and ν give Σ_{R∈𝒮}λ_R ≤ C(log(e+K))^mNK^{1/𝔢}, and [B, Lemma 11] gives the first inequality, since K = [w⃗]^{1/p}. For the second one: if a family of type (α) or (β) is not empty (and L ≠ ∅ or |I| ≥ 2), then a ≤ CN ([B, 5.2]). So a can be replaced by min(a,CN) in (2.6); there are at most C log(e+K) values of ν, and K ≤ CN^{(m+1)/m} ([B, Lemma 4]). ∎

*Remark 2.1.* In [B] the numbers t_l, l ∈ L, were used only through Σt_l^{1/2}λ_R ≤ CN, and for L = {l} also through Σt_l^{1/p_l}λ_R ≤ CN. Lemma 18 is the common generalization of the second estimate. It is better than the first one if S_L < ½.

*Remark 2.2 (n = 1).* For n = 1 and i = M the bound for type (β), I = {M}, can be improved to Na^{1/(2m−1+2/p′)} ([B, Lemma 13 and 6.4]; in [B, (6.11)] one uses (2.6) for |I| ≥ 2 in place of [B, (6.10)]). So for n = 1 the number 2m−2+2/q_M in 𝔢 can be replaced by min(2m−1+2/p′, 2m−2+2/max_{i≤m}p_i).

---

## 3. The examples

Fix L with 1 ≤ |L| ≤ m, I = {1,…,M}∖L. Since e(L) = ε_k for the set of the k smallest exponents, Theorem 4(b) follows from the next proposition. For |L| = 1 it is [B, Proposition 3] and the first example of [B, 6.5]; for |L| = m it is [B, Proposition 4]. The proof below covers all cases at once.

**3.1 Weights.** We use the tree and the nodes of [B, 5.3], with other letters, since I and L are already used. J is a large integer, Λ = ⌈C_2log₂J⌉ (there: L), λ = 2^{−Λ}, ℓ_κ = λ^κ; C_2 is large, depending on n, m, the p_k. The points of the tree are ι ∈ {+1,−1}^κ, |ι| = κ, 0 ≤ κ ≤ J (there: I); e is a unit vector, c_∅ = 0, c_{ις} = c_ι+ς(ℓ_κ/4)e for |ι| = κ, ς = ±1; D_ι = B(c_ι,ℓ_κ/2), so D_{ι±} ⊂ D_ι, dist(D_{ι+},D_{ι−}) ≥ ℓ_κ/4; Z_ι = D_ι∖(D_{ι+}∪D_{ι−}) for κ < J. Let σ_0 be the function that is called w_0 in [B, 5.3]: with d_ι(x) = min_±|x−c_{ι±}|,
 σ_0 = (JΛ)^{−1}2^{−κ}d_ι^{−n} on Z_ι, κ = |ι| ≤ J−2; σ_0 = 2^{−κ}max((JΛ)^{−1}d_ι^{−n},(½λℓ_κ)ⁿd_ι^{−2n}) on Z_ι, κ = J−1; σ_0 = 2^{−J+1}(ℓ_J/2)^{−n} on D_ι, |ι| = J; σ_0 = (JΛ)^{−1} off D_∅.
Put B_I = Σ_{i∈I}β_i = m−B_L > 0 and
 θ = B_L/B_I, ω_0 = σ_0^{−θ}, χ = J^{s_L}, δ = χ^{−4}, ρ = 1/100, 𝒫 = {ι: |ι| ≤ J−2}, B_ι = B(c_ι,ρℓ_{|ι|});
 for i ∈ I: g_i(z) = (max(|z|,δ)/ρ)^{−n−1/(4β_i)} for |z| ≤ ρ, g_i(z) = 1 for |z| > ρ; h = Π_{i∈I}g_i^{−β_i/B_L} ≤ 1.
On B_ι, ι ∈ 𝒫, let σ_i(x) = ω_0(x)g_i((x−c_ι)/ℓ_{|ι|}) for i ∈ I and σ_l(x) = σ(x) := σ_0(x)h((x−c_ι)/ℓ_{|ι|}) for l ∈ L; elsewhere σ_i = ω_0, σ_l = σ := σ_0. So all l ∈ L have the same weight σ ≤ σ_0, σ_i ≥ ω_0, and
 Π_{k≤M}σ_k^{β_k} = σ_0^{B_L}h^{B_L}ω_0^{B_I}Πg_i^{β_i} = 1, that is (2.1) of [B]. The w_k, k ≤ m, are σ_k^{1−p_k}, and v = σ_M.
Since |z|^{1/β_i}g_i(z) is integrable at 0,
 ∫_{|z|≤ρ}g_i ≈ δ^{−1/(4β_i)} = χ^{1/β_i}, ∫_{|z|≤ρ}|z|^{1/β_i}g_i ≤ C, h(z) = (max(|z|,δ)/ρ)^{(nB_I+|I|/4)/B_L} for |z| ≤ ρ. (3.1)
On B(c_ι,2ρℓ_κ), |ι| = κ ≤ J−2, σ_0 ≈ (JΛ)^{−1}2^{−κ}ℓ_κ^{−n}. Let e_i = θβ_i; then Σ_{i∈I}e_i = B_L, and (1+θ)β_i = mβ_i/B_I, Σ_{i∈I}mβ_i/B_I = m. By (3.1)
 σ_i(B_ι)^{β_i} ≈ (JΛ)^{e_i}2^{κe_i}ℓ_κ^{nmβ_i/B_I}χ, (∫_{B_ι}(|x−c_ι|/ℓ_κ)^{1/β_i}σ_i)^{β_i} ≤ C(JΛ)^{e_i}2^{κe_i}ℓ_κ^{nmβ_i/B_I} (i ∈ I). (3.2)

**3.2 Nodes.** The nodes are the balls D_ι, 0 ≤ |ι| ≤ J, and D_{ι,ς,b} = B(c_{ις},2^{−b}ℓ_κ), |ι| = κ < J, ς = ±1, 3 ≤ b ≤ Λ; D_ι ⊃ D_{ι,ς,3} ⊃ … ⊃ D_{ι,ς,Λ} ⊃ D_{ις}. D_ν is the ball of the node ν, ϱ_ν its radius, κ(ν) = |ι|; E_ν is D_ν without the balls of its children; E_ν^* is the union of E_ν and the sets E of its parent and its children. From [B, 5.3], (N1)–(N3) (they concern only σ_0):
(N1) The E_ν form a partition of D_∅. On E_ν^* σ_0 is comparable to a constant ≥ c(JΛ)^{−1}2^{−κ(ν)}ϱ_ν^{−n}. σ_0(D_ν) ≈ 2^{−κ(ν)}. For κ(ν) ≤ J−2, σ_0(E_ν) ≤ C2^{−κ(ν)}/(JΛ), and σ_0(Z_ι) ≤ C2^{−|ι|}/J for |ι| ≤ J−2. A point lies in at most 2JΛ nodes and in at most J+1 balls D_ι. The radii of a node and its parent differ at most by the factor 4.
(N2) B_ι ⊂ E_ι has distance ≥ ℓ_{|ι|}/16 from ℝⁿ∖E_ι. All B_{ι′} ⊂ D_ν lie in one ball D_{ι^♯}, ι^♯ = ι for ν = ι and ι^♯ = ις for ν = (ι,ς,b).
(N3) If x ∈ E_ν and y ∉ E_ν^*, then |x−y| ≥ cϱ_ν.
Since σ ≤ σ_0, σ = σ_0 off the peaks and on the balls D_ι, |ι| = J, which carry a fixed part of the mass of every D_ν, we also have
 σ(D_ν) ≈ 2^{−κ(ν)}, σ(E_ν) ≤ C2^{−κ(ν)}/(JΛ), σ(Z_ι) ≤ C2^{−|ι|}/J (κ(ν), |ι| ≤ J−2), σ(D_{ι+}) = σ(D_{ι−}) (|ι| < J), (3.3)
the last one by the symmetry of the construction.

**Proposition 6.** *Let 𝖪 = (JΛ)^{B_L}χ^{|I|}. For all large J:*
 (i) c𝖪 ≤ K = sup_QΠ_{k≤M}⟨σ_k⟩_Q^{β_k} ≤ C𝖪; (ii) N_2 ≤ CΛ𝖪J^{S_L−s_L}; (iii) *there is a 2-Carleson family 𝒮 with ‖A_{𝒮,m}‖ ≥ c𝖪J^{S_L}.*

*Theorem 4(b) follows.* J^{B_L} = χ^{B_L/s_L}, so K ≈ Λ^{B_L}χ^{e(L)} by (1.1), and
 ‖A_{𝒮,m}‖ ≥ cΛ^{−1}J^{s_L}N_2 = cΛ^{−1}χN_2 ≥ cΛ^{−1−B_L/e(L)}K^{1/e(L)}N_2 ≥ cΛ^{−2}K^{1/e(L)}N_2,
because B_L/e(L) ≤ s_L ≤ ½. Here K = [w⃗]^{1/p} and Λ ≤ C log(e+K). ∎

**3.3 The characteristic, (i).** For a cube Q with side s let k(Q) = Π_{k≤M}⟨σ_k⟩_Q^{β_k}. *First kind:* Q meets some B_ι, |ι| = κ, and s ≤ ρℓ_κ/√n. Then Q ⊂ B(c_ι,2ρℓ_κ), where σ_0 and ω_0 are comparable to constants; after a dilation and a translation we may replace σ_i by g_i, σ_l by h. If dist(0,Q) ≥ s or s ≤ δ, these are comparable to constants on Q, and k(Q) ≤ C. Otherwise ⟨g_i⟩_Q ≤ Cs^{−n}χ^{1/β_i} and ⟨h⟩_Q ≤ Cs^{(nB_I+|I|/4)/B_L} by (3.1), so k(Q) ≤ Cs^{−nB_I}χ^{|I|}s^{nB_I+|I|/4} ≤ Cχ^{|I|}. *Other cubes.* If Q ∩ D_∅ = ∅, all weights are constant on Q. Let Q ⊂ D_∅ and let ν be the smallest node with Q ⊂ D_ν. If s < c_0(n)ϱ_ν, then Q meets E_ν, Q ⊂ E_ν^*, and Q meets no peak (otherwise it would be of the first kind); so the weights are comparable to constants on Q. Let s ≥ c_0ϱ_ν. Then ⟨σ⟩_Q ≤ Cϱ_ν^{−n}σ_0(D_ν) ≤ C2^{−κ(ν)}ϱ_ν^{−n}. By (N1), and since 2^{−κ(ν′)}ϱ_{ν′}^{−n} ≥ c2^{−κ(ν)}ϱ_ν^{−n} for D_{ν′} ⊂ D_ν, ω_0 ≤ C((JΛ)2^{κ(ν)}ϱ_νⁿ)^θ on D_ν. By (3.2) and (N2), as there are 2^r points ι ⊃ ι^♯ with |ι| = |ι^♯|+r,
 Σ_{ι∈𝒫,B_ι⊂D_ν}σ_i(B_ι) ≤ Cχ^{1/β_i}(JΛ)^θΣ_ι2^{|ι|θ}ℓ_{|ι|}^{n(1+θ)} ≤ Cχ^{1/β_i}(JΛ)^θ2^{κ(ν)θ}ϱ_ν^{n(1+θ)}, because (2λⁿ)^{1+θ} ≤ ½. (3.4)
So ⟨σ_i⟩_Q ≤ Cχ^{1/β_i}((JΛ)2^{κ(ν)}ϱ_νⁿ)^θ, and k(Q) ≤ C(2^{−κ(ν)}ϱ_ν^{−n})^{B_L}χ^{|I|}((JΛ)2^{κ(ν)}ϱ_νⁿ)^{θB_I} = C𝖪, since θB_I = B_L. If Q meets D_∅ and its complement, then either s is small and the weights are comparable to constants on Q, or s ≥ c, ⟨σ⟩_Q ≤ C, ⟨σ_i⟩_Q ≤ Cχ^{1/β_i}(JΛ)^θ, and k(Q) ≤ C𝖪. For Q = [−1,1]ⁿ, σ(Q) ≥ c and σ_i(Q) ≥ σ_i(B_∅) ≥ c(JΛ)^θχ^{1/β_i}; so k(Q) ≥ c𝖪. (Notation: ι ⊃ ι^♯ means that ι^♯ is an initial segment of ι.) ∎

**3.4 The sparse operator, (iii).** For ι ∈ 𝒫 let Q_ι ⊃ D_ι be a cube of one of 3ⁿ dyadic lattices, ℓ_κ ≤ ℓ(Q_ι) ≤ 6ℓ_κ, κ = |ι|. As in [B, 5.3] the Q_ι that belong to one lattice form a 2-Carleson family. Let
 f_l = σ1_{D_∅} (l ∈ L), f_i = Σ_{ι∈𝒫}(2^{−|ι|}/(Jσ_i(B_ι)))^{1/p_i}σ_i1_{B_ι} (i ∈ I).
Then ‖f_l‖_{X_l}^{p_l} = σ(D_∅) ≤ C and ‖f_i‖_{X_i}^{p_i} = Σ_{ι∈𝒫}2^{−|ι|}/J ≤ 1. For |ι| = κ, by (3.2), (3.3),
 |Q_ι|Π_{k≤M}⟨f_k⟩_{Q_ι} ≥ cℓ_κ^{−mn}2^{−κ|L|}Π_{i∈I}(2^{−κ}/J)^{1/p_i}σ_i(B_ι)^{β_i} ≥ c(2^{−κ})^{|L|+(1−S_L)−B_L}J^{−(1−S_L)}(JΛ)^{B_L}χ^{|I|} = c𝖪J^{S_L−1}2^{−κ},
because Σ_{i∈I}1/p_i = 1−S_L and |L|−B_L = S_L. The sum over ι ∈ 𝒫 is ≥ c𝖪J^{S_L−1}(J−1). For one of the 3ⁿ families this gives (iii). ∎

**3.5 The operators, (ii): preparations.** For 1 ≤ k ≤ m, 1 ≤ j ≤ n let T = R_j^{(k)} and Λ_T(f⃗) = ∫T(f_1,…,f_m)f_Mdx; its kernel is 𝒦(y⃗) = (y_M−y_k)_j/B(y⃗), y⃗ = (y_1,…,y_M), y_M = x ([B, 2.2]). We use only: 𝒦 is a function of the differences of the y_k, smooth unless y_1 = … = y_M, homogeneous of degree −mn, and
 𝒦(−y⃗) = −𝒦(y⃗); (3.5)
for every o ∈ {1,…,M}, Λ_T(f⃗) = ∫f_oT_o(f_k: k ≠ o)dx, where T_o is an m-linear Calderón–Zygmund operator with the kernel 𝒦, x = y_o ([GT]). In particular |Λ_T(f⃗)| ≤ CΠ‖f_k‖_{L^{p_k}(dx)}. With ϱ(y⃗) = max|y_k−y_l| we have |𝒦| ≤ Cϱ^{−mn}, |∇𝒦| ≤ Cϱ^{−mn−1}. We fix o ∈ I. Let f_k be bounded with bounded support, ‖f_k‖_{X_k} = 1, X_k = L^{p_k}(σ_k^{1−p_k}). We have to show |Λ_T(f⃗)| ≤ CΛ𝖪J^{S_L−s_L}. Note that S_L ≥ s_L, 𝖪 ≥ χ^{|I|} ≥ 1, χ ≤ J^{1/2}.
*Local terms.* If the functions f_k are restricted to sets on which every σ_k is comparable to a constant c_k, then Πc_k^{β_k} ≈ 1 and ‖f_k‖_{L^{p_k}(dx)} ≈ c_k^{β_k}‖f_k‖_{X_k}; so |Λ_T| ≤ CΠ‖f_k‖_{X_k}. For l ∈ L it is enough that σ_l ≤ Cc_l there, since then ‖f_l‖_{L^{p_l}(dx)} ≤ Cc_l^{β_l}‖f_l‖_{X_l}.
*Far variables.* For |y| > 3/8 there are no peaks and σ_k is comparable to a constant c_k, c_l = (JΛ)^{−1}, c_i = (JΛ)^θ. Split f_k = f_k′+f_k″+f_k‴ by the sets |y| ≤ 3/8, 3/8 < |y| ≤ ½, |y| > ½. The terms without any f_k′ add up to a local term. Consider a term with f_k′ for k ∈ 𝒜, ∅ ≠ 𝒜, and with at least one f_k‴. There ϱ(y⃗) ≥ c(1+Σ_{k∉𝒜}|y_k|). Choose numbers s_k > β_k, k ∉ 𝒜, with Σ_{k∉𝒜}s_k = m; this is possible, because Σ_{k∉𝒜}β_k < m. By Hölder's inequality ∫_{|y|>3/8}|f_k||y|^{−ns_k}dy ≤ Cc_k^{β_k}, as ns_kp_k′ > n. By (3.8) below for ν = ∅, ∫|f_i′| ≤ C(JΛ)^{e_i}χ for i ∈ I, and ∫|f_l′| ≤ C for l ∈ L. So the term is at most
 CΠ_{i∈I∩𝒜}(JΛ)^{e_i}χ·Π_{i∈I∖𝒜}(JΛ)^{e_i}·Π_{l∈L∖𝒜}(JΛ)^{−β_l} = Cχ^{|I∩𝒜|}(JΛ)^{B_L−Σ_{l∈L∖𝒜}β_l}.
Since 𝒜 ≠ {1,…,M}, this is ≤ C𝖪/χ or ≤ C𝖪(JΛ)^{−β_l} for some l ∈ L; both are ≤ C𝖪. The sum of the remaining terms (some f_k′, no f_k‴) is Λ_T(f_k1_{D_∅}) minus the local term Λ_T(f_k″). *So we may assume that all f_k vanish off D_∅.*
*Masses.* For i ∈ I put f_i^1 = Σ_{ι∈𝒫}f_i1_{B_ι}, f_i^0 = f_i−f_i^1; a_ν^{(i)} = ‖f_i^01_{E_ν}‖_{X_i}; b_ν^{(i)} = ‖f_i1_{B_ι}‖_{X_i} for ν = ι ∈ 𝒫, b_ν^{(i)} = 0 for the other nodes. By (N1) ω_0 ≤ C((JΛ)2^{κ(ν)}ϱ_νⁿ)^θ on E_ν; so by Hölder's inequality and (3.2)
 ∫_{E_ν}|f_i^0| ≤ C(JΛ)^{e_i}2^{κ(ν)e_i}ϱ_ν^{nmβ_i/B_I}a_ν^{(i)}, ∫_{B_ι}|f_i| ≤ C(JΛ)^{e_i}2^{|ι|e_i}ℓ_{|ι|}^{nmβ_i/B_I}χb_ι^{(i)}. (3.6)
For numbers d_ν ≥ 0 let d̂_ν = Σ_{ν′:D_{ν′}⊂D_ν}(ϱ_{ν′}/ϱ_ν)^{nmβ_i/(2B_I)}2^{(κ(ν′)−κ(ν))e_i}d_{ν′}. As in [B, 5.3] (Schur's test; Λ is large)
 Σ_νd̂_ν^{p_i} ≤ CΣ_νd_ν^{p_i}. (3.7)
Hence, for τ_i ∈ {0,1}, with d^{(i)} = a^{(i)} if τ_i = 0 and d^{(i)} = b^{(i)} if τ_i = 1,
 ∫_{D_ν}|f_i^{τ_i}| ≤ C(JΛ)^{e_i}χ^{τ_i}2^{κ(ν)e_i}ϱ_ν^{nmβ_i/B_I}d̂_ν^{(i)}, Σ_ν(d̂_ν^{(i)})^{p_i} ≤ C. (3.8)
For l ∈ L let Φ_l(x) = sup{σ(D_ν)^{−1}∫_{D_ν}|f_l|: x ∈ D_ν}. The nodes are nested or disjoint, so ‖Φ_l‖_{L^{p_l}(σ)} ≤ C‖f_l/σ‖_{L^{p_l}(σ)} = C, and by (3.3)
 ∫_{D_ν}|f_l| ≤ C2^{−κ(ν)}inf_{D_ν}Φ_l, ∫_E|f_l| ≤ σ(E)^{β_l}‖f_l1_E‖_{X_l}. (3.9)
For G ≥ 0 and a set 𝒱 of nodes such that every point lies in at most Y of the D_ν, ν ∈ 𝒱, Σ_{ν∈𝒱}2^{−κ(ν)}inf_{D_ν}G ≤ CY∫_{D_∅}Gσ. (3.10)

*Absolute bounds.* Since Σ_{i∈I}e_i = B_L, Σ_{i∈I}mβ_i/B_I = m, and B_L−|L| = −S_L, (3.8) and (3.9) give for every node ν, |τ| = Σ_{i∈I}τ_i,
 ϱ_ν^{−mn}Π_{i∈I}∫_{D_ν}|f_i^{τ_i}|·Π_{l∈L}∫_{D_ν}|f_l| ≤ C(JΛ)^{B_L}χ^{|τ|}2^{−κ(ν)S_L}Π_{i∈I}d̂_ν^{(i)}·inf_{D_ν}Π_{l∈L}Φ_l. (3.11)
By Hölder's inequality (Σ_{i∈I}1/p_i+S_L = 1), (3.10) with Y = 2JΛ, and Hölder's inequality with the exponents p_lS_L (Σ_{l∈L}1/(p_lS_L) = 1),
 Σ_ν(3.11) ≤ C(JΛ)^{B_L}χ^{|τ|}(Σ_ν2^{−κ(ν)}inf_{D_ν}Π_lΦ_l^{1/S_L})^{S_L} ≤ C(JΛ)^{B_L+S_L}χ^{|τ|} = C(JΛ)^{|L|}χ^{|τ|}. (3.12)
We call y⃗ ∈ D_∅^M *separated* if x = y_o satisfies |x−y_k| ≥ cϱ_{ν(x)} for some k, where x ∈ E_{ν(x)}. Let ν be the smallest node that contains all y_k. For separated y⃗ we have ϱ(y⃗) ≥ cϱ_ν ([B, 5.3]). So the integral of |𝒦|Π|f_k^{(τ_k)}| over a set of separated y⃗ is at most C times the sum over ν of the left side of (3.11). In particular, all separated parts with |τ| ≤ |I|−1 contribute at most
 C(JΛ)^{|L|}χ^{|I|−1} = C𝖪(JΛ)^{S_L}χ^{−1} ≤ CΛ𝖪J^{S_L−s_L}. (3.13)

**3.6 The operators: reduction to one peak.** Let x = y_o ∈ E_ν.
(a) *x lies in no ball B(c_ι,2ρℓ_{|ι|}), ι ∈ 𝒫.* Then only f_o^0 is involved. For k ∈ I∖{o} write f_k = f_k^01_{E_ν^*}+f_k^01_{D_∅∖E_ν^*}+f_k^1, for l ∈ L write f_l = f_l1_{E_ν^*}+f_l1_{D_∅∖E_ν^*}. The term in which all functions are restricted to E_ν^* (and k ∈ I to the part f_k^0) is a local term, because σ_l ≤ σ_0; the sum over ν is ≤ CΣ_νΠ_k‖f_k1_{E_ν^*}‖_{X_k} ≤ C. In all other terms y⃗ is separated, by (N2), (N3), and |τ| ≤ |I|−1; so (3.13) applies.
(b) *x ∈ B(c_ι,2ρℓ_κ), ι ∈ 𝒫, |ι| = κ.* Let B_ι^* = B(c_ι,ℓ_κ/16) ⊂ E_ι. The term in which all functions with k ≠ o are restricted to B_ι^* is estimated by

**Lemma 19.** *Let h_o vanish off B(0,2ρ) and let h_k, k ≠ o, vanish off B(0,1/16). Then |Λ_T(h_1,…,h_M)| ≤ Cχ^{|I|}Π_{k≤M}‖h_k‖_{L^{p_k}(g_k^{1−p_k})}, where g_l := h for l ∈ L.*
Proof. Let the norms be 1, 2^{−r_0} ≈ δ, F_r = {2^{−r−1} < |z| ≤ 2^{−r}} for 4 ≤ r < r_0 and F_{r_0} = B(0,2^{−r_0}). On F_r we have g_i ≈ 2^{r(n+1/(4β_i))} and h ≈ 2^{−r(nB_I+|I|/4)/B_L}, by (3.1). The terms with z_o ∈ F_r and z_k ∈ F_{r_k}, |r_k−r| ≤ 2 for all k, are local; their sum over r is ≤ C by Hölder's inequality. In the other terms let r_* be the smallest index r_k, k ≤ M. One of the points has modulus > 2^{−r_*−1}, and another one has modulus ≤ 2^{−r_*−2}, because two of the indices differ by at least 3; so |𝒦| ≤ C2^{mnr_*}. As g_i(F_r)^{β_i} ≈ 2^{r/4}, 2^{r_0/4} ≈ χ, and h(F_r)^{β_l} ≈ 2^{−rβ_l(n+(nB_I+|I|/4)/B_L)} = 2^{−rβ_l(nm+|I|/4)/B_L},
 ∫_{|z|≤2^{−r}}|h_i| ≤ CΣ_{r′=r}^{r_0}2^{r′/4} ≤ Cχ (i ∈ I), Π_{l∈L}∫_{|z|≤2^{−r}}|h_l| ≤ C2^{−r(nm+|I|/4)}.
So these terms are at most CΣ_{r≥4}2^{mnr}χ^{|I|}2^{−r(nm+|I|/4)} ≤ Cχ^{|I|}. ∎

After a dilation and a translation (the constants cancel) the lemma bounds the term in question by Cχ^{|I|}Π_k‖f_k1_{B_ι^*}‖_{X_k}, and the sum over ι is ≤ Cχ^{|I|} ≤ C𝖪. In all other terms some y_k ∉ B_ι^*, so |x−y_k| ≥ (1/16−2ρ)ℓ_κ, and y⃗ is separated. If |τ| ≤ |I|−1, (3.13) applies. *There remain the separated y⃗ with |τ| = |I|, that is, y_i ∈ B_{ι_i}, ι_i ∈ 𝒫, for all i ∈ I.*
(c) *The ι_i, i ∈ I, are not all equal.* Let ν be the smallest node that contains all y_k. By (N2) all D_{ι_i} lie in D_{ι^♯}, and for some i_1 the inclusion is strict; so ℓ_{|ι_{i_1}|}/2 ≤ λϱ_{ι^♯} ≤ 2λϱ_ν. Hence in (3.8) for i = i_1 only nodes ν′ with ϱ_{ν′} ≤ 2λϱ_ν are needed, and since d̂ contains only the half of the decay, we gain the factor Cλ^{nmβ_{i_1}/(2B_I)}. By (3.12) all these terms together are ≤ Cλ^{c′}(JΛ)^{|L|}χ^{|I|} ≤ C, if C_2 is large.

**3.7 One peak.** Now all y_i, i ∈ I, lie in the same ball B_ι, ι ∈ 𝒫, |ι| = κ ≤ J−2, and not all y_l, l ∈ L, lie in B_ι^* (otherwise the term was treated in (b)). By (3.6), Σ_ι(b_ι^{(i)})^{p_i} ≤ 1 and
 ℓ_κ^{−mn}Π_{i∈I}∫_{B_ι}|f_i| ≤ C𝖪2^{κB_L}Π_{i∈I}b_ι^{(i)}. (3.14)
(d) *All y_l ∈ D_ι, but not all in D_{ι+}∪D_{ι−}.* Say y_{l_1} ∈ Z_ι. Since y⃗ is separated, |𝒦| ≤ Cℓ_κ^{−mn}. By (3.9) and (3.3), with c_ι = ‖f_{l_1}1_{Z_ι}‖_{X_{l_1}}, Σ_ιc_ι^{p_{l_1}} ≤ 1, and S′ = Σ_{l∈L∖{l_1}}1/p_l, this part is at most
 C𝖪Σ_ι2^{κB_L}Πb_ι^{(i)}·(2^{−κ}/J)^{β_{l_1}}c_ι·2^{−κ(|L|−1)}Π_{l≠l_1}inf_{D_ι}Φ_l = C𝖪J^{−β_{l_1}}Σ_ιΠb_ι^{(i)}·c_ι·2^{−κS′}Π_{l≠l_1}inf_{D_ι}Φ_l,
because B_L−β_{l_1}−(|L|−1) = −S′. As Σ_{i∈I}1/p_i+1/p_{l_1}+S′ = 1, Hölder's inequality and (3.10) with Y = J+1 (only the balls D_ι occur) give the bound C𝖪J^{−β_{l_1}}J^{S′} = C𝖪J^{S_L−1} ≤ C𝖪J^{S_L−s_L}. (If L = {l_1}, then S′ = 0 and the last factor is absent.)
(e) *Not all y_l ∈ D_ι.* Let ν be the smallest node that contains B_ι and all y_l; so D_ι ⊊ D_ν, and |𝒦| ≤ Cϱ_ν^{−mn}. Some y_{l_1} does not lie in the child of ν that contains D_ι.
 If y_{l_1} lies in another child of ν, then ν = D_{ι′} (all other nodes have only one child), and D_ι ⊂ D_{ι′ς}; so ℓ_κ ≤ λℓ_{|ι′|}, and as in (c) these terms together are ≤ Cλ^{c′}(JΛ)^{|L|}χ^{|I|} ≤ C.
 If y_{l_1} ∈ E_ν, then κ(ν) ≤ κ ≤ J−2. With c_ν = ‖f_{l_1}1_{E_ν}‖_{X_{l_1}}, Σ_νc_ν^{p_{l_1}} ≤ 1, (3.9) and (3.3) give ∫_{E_ν}|f_{l_1}| ≤ C(2^{−κ(ν)}/(JΛ))^{β_{l_1}}c_ν. For fixed ν the sum over the ι of Π_i∫_{B_ι}|f_i| is ≤ Π_i∫_{D_ν}|f_i^1|, and by (3.8) these terms are at most
 C𝖪(JΛ)^{−β_{l_1}}Σ_νΠb̂_ν^{(i)}·c_ν·2^{−κ(ν)S′}Π_{l≠l_1}inf_{D_ν}Φ_l ≤ C𝖪(JΛ)^{−β_{l_1}+S′} = C𝖪(JΛ)^{S_L−1} ≤ C𝖪,
by Hölder's inequality and (3.10) with Y = 2JΛ.
(f) *All y_l ∈ D_{ι+}∪D_{ι−}: the cancellation.* For ς⃗ = (ς_l)_{l∈L} ∈ {±1}^L let k(ς⃗) be the value of 𝒦 at the point with y_i = 0 for i ∈ I, y_l = ς_le/4 for l ∈ L. The y_k are not all equal, since I and L are not empty; so 𝒦 is smooth near this point. By (3.5) k(−ς⃗) = −k(ς⃗), hence
 Σ_{ς⃗}k(ς⃗) = 0. (3.15)
If y_i ∈ B_ι for i ∈ I and y_l ∈ D_{ις_l} for l ∈ L, then |y_l−c_ι−ς_l(ℓ_κ/4)e| ≤ λℓ_κ/2, and by homogeneity
 |𝒦(y⃗)−ℓ_κ^{−mn}k(ς⃗)| ≤ Cℓ_κ^{−mn}(λ+Σ_{i∈I}|y_i−c_ι|/ℓ_κ). (3.16)
*The errors.* The part with λ is ≤ Cλ𝖪Σ_ι2^{−κS_L}Πb_ι^{(i)}Π_linf_{D_ι}Φ_l ≤ Cλ𝖪(CJ)^{S_L} ≤ C𝖪 by (3.14), (3.9), Hölder's inequality and (3.10) with Y = J+1. For the part with |y_{i_1}−c_ι|/ℓ_κ we use the second bound in (3.2): ∫_{B_ι}(|y−c_ι|/ℓ_κ)|f_{i_1}|dy ≤ C(JΛ)^{e_{i_1}}2^{κe_{i_1}}ℓ_κ^{nmβ_{i_1}/B_I}b_ι^{(i_1)}, without the factor χ. So this part is ≤ C𝖪χ^{−1}(CJ)^{S_L} ≤ C𝖪J^{S_L−s_L}.
*The main part* is Σ_ιℓ_κ^{−mn}Π_{i∈I}∫_{B_ι}f_i·M_ι, M_ι = Σ_{ς⃗}k(ς⃗)Π_{l∈L}∫_{D_{ις_l}}f_l. Let S_l = ∫_{D_{ι+}∪D_{ι−}}f_l and Δ_l = ∫_{D_{ι+}}f_l−∫_{D_{ι−}}f_l; so ∫_{D_{ις}}f_l = ½(S_l+ςΔ_l). In the expansion of the products the term Π_lS_l has the coefficient 2^{−|L|}Σk(ς⃗) = 0. All other terms contain some Δ_{l_1}, and the other factors are ≤ ∫_{D_ι}|f_l| ≤ C2^{−κ}inf_{D_ι}Φ_l. On (D_∅,σdx) let 𝔉_r be the σ-field generated by the balls D_{ι′}, |ι′| ≤ r, φ_l = f_l/σ, and 𝒟_{r+1}φ_l = 𝔼(φ_l|𝔉_{r+1})−𝔼(φ_l|𝔉_r). Since σ(D_{ι+}) = σ(D_{ι−}) ≤ C2^{−κ}, |Δ_l| ≤ C2^{−κ}|d_{l,ι}|, where d_{l,ι} is the difference of the values of 𝒟_{κ+1}φ_l on D_{ι+} and on D_{ι−}. With (3.14) the main part is at most
 C𝖪Σ_{l_1∈L}Σ_ι2^{−κS_L}Πb_ι^{(i)}·|d_{l_1,ι}|Π_{l≠l_1}inf_{D_ι}Φ_l ≤ C𝖪Σ_{l_1}(Σ_ι2^{−κ}|d_{l_1,ι}|^{1/S_L}inf_{D_ι}Π_{l≠l_1}Φ_l^{1/S_L})^{S_L} ≤ C𝖪Σ_{l_1}(∫Σ_{r=1}^{J}|𝒟_rφ_{l_1}|^{1/S_L}Π_{l≠l_1}Φ_l^{1/S_L}σ)^{S_L}.
If S_L ≤ ½, then Σ_r|𝒟_rφ|^{1/S_L} ≤ (Σ_r|𝒟_rφ|²)^{1/(2S_L)}. If S_L ≥ ½, then Σ_{r≤J}|𝒟_rφ|^{1/S_L} ≤ J^{1−1/(2S_L)}(Σ_r|𝒟_rφ|²)^{1/(2S_L)}. By Hölder's inequality with the exponents p_lS_L and Burkholder's inequality in L^{p_{l_1}}(σ) the main part is ≤ C𝖪J^{max(0,S_L−½)} = C𝖪J^{S_L−s_L}.

*End of the proof of (ii).* All parts are bounded by CΛ𝖪J^{S_L−s_L}. Since N_2 is the largest of the norms of the R_j^{(k)}, (ii) follows by duality. ∎

---

## 4. Proof of Corollary 1

(iii) is Theorem 4: (b) gives γ_2 ≥ 1/(pε_k) for every k ≤ m, (a) gives γ_2 ≤ 1/(p𝔢). If min(ε_1,…,ε_{m−1}) ≤ 2m−2+2/q_M, then 𝔢 = min(ε_1,…,ε_{m−1}), and this is min(ε_1,…,ε_m), because ε_m = 2m−1+2/q_M is larger; so the two bounds agree. It remains to check this condition.

*Let q_1 ≤ 2 and m ≥ 3.* Then ε_1 = m+2−2/q_1 ≤ m+1 ≤ 2m−2. So for m ≥ 3 the condition holds.

*(i), q_1 > 2, m ≥ 5.* Let k be the smallest number with S_k ≥ ½; it exists, since S_m = 1−1/q_M > ½. Since S_{k−1} is the sum of the k−1 largest of the M numbers 1/q_j with the sum 1, (k−1)/M ≤ S_{k−1} < ½; hence k−1 < M/2 and k ≤ ⌈(m+1)/2⌉ ≤ m−2. By (1.2) ε_k = m+1+k−2S_k ≤ m+k ≤ 2m−2.

*(ii), m = 3, q_1 > 2.* ε_1 = 2+q_1. For ε_2: if S_2 ≥ ½, then ε_2 = 6−2S_2 = 4+2(1/q_3+1/q_4) > 4+2/q_4; if S_2 ≤ ½, then ε_2 = 1+2/S_2 ≥ 5 > 4+2/q_4. So the condition is ε_1 ≤ 4+2/q_4, that is q_1 ≤ 2+2/q_4.

*(ii), m = 4, q_1 > 2.* ε_1 = 3+q_1 ≤ 6+2/q_5 if and only if q_1 ≤ 3+2/q_5. If S_2 ≥ ½, then ε_2 = 7−2S_2 ≤ 6. If S_2 < ½, then ε_2 = 2+2/S_2, and this is ≤ 6+2/q_5 if and only if 1/S_2 ≤ 2+1/q_5. By Remark 4.1 ε_3 > 6+2/q_5. *(iii).* ε_m = 2m−1+2/q_M > 2m−2+2/q_M; so the bounds agree if and only if min(ε_1,…,ε_{m−1}) ≤ 2m−2+2/q_M. For m = 2 this is never so: ε_1 = 4−2/q_1 > 2+2/q_3 if q_1 ≤ 2, and ε_1 = 1+q_1 > 3 if q_1 > 2. ∎

*Remark 4.1.* For m = 4 and S_2 < ½ the other numbers do not help much: ε_3 = 8−2S_3 > 6+2/q_5 if S_3 ≥ ½ (because S_3+1/q_5 < 1), and S_3 ≥ 3/5 always.

*Remark 4.2 (which k is best).* If S_{k+1} ≤ ½, then ε_{k+1} < ε_k if and only if q_{k+1} < (k+S_k)/(S_k(1−S_k)); if S_k ≥ ½ and q_{k+1} > 2, then ε_{k+1} > ε_k. For equal exponents q_1 = … = q_M = M one gets ε_k = 2m+1−k for k ≤ M/2 and ε_k = M+k(M−2)/M for k ≥ M/2; so the best k is one of the two integers next to M/2, and min ε_k ≈ 3m/2 for large m.

---

## 5. What stays open

(O1) *Family (F2), m = 2, n ≥ 2.* Nothing new is claimed. The missing step is still the one of [B, 5.4 and Remark 6.4]: for one spread function (I = {i}) the vector field T(f_l: l ≠ i) must not be small on a fixed part of the intervals or cubes of the second kind. The same step is missing for m = 3, 4 if min(ε_1,…,ε_{m−1}) > 2m−2+2/q_M. Remark: this step is needed only with small losses. If in [B, 6.4 (c)] the field is ≥ ct^{κ_1}Π⟨f_l⟩_R on a set H_R ⊂ E_R with |H_R| ≥ ct^{κ_2}|R|, t = max_{l≠i}σ_l(H_R)/σ_l(R), then the exponent e = 2m−1+2/p_i there is replaced by e−2κ_1−2mκ_2; for m = 2 this is still ≥ min(ε_1,ε_2) for small κ_1, κ_2 > 0. [heuristic; the computation is the one after [B, (6.12)]; I did not work it out in detail.]

(O2) *m = 3, 4:* the exponents with min(ε_1,…,ε_{m−1}) > 2m−2+2/q_M; for instance p_1 = p_2 = p_3 = p′ = 4, where 5 ≥ 1/(pγ_2) ≥ 4.5.

(O3) *The power of the norm.* Theorem 4(a) gives 1+1/𝔢. The examples give ‖A_{𝒮,m}‖ ≥ cΛ^{−C}N_2^{1+1/(m+|L|)} if S_L ≥ ½ (then N_2 ≤ CΛ^Cχ^{m+|L|} by Proposition 6), and 1+1/e(L) if S_L ≤ ½. These powers agree with Theorem 4(a) only if the minimum in 𝔢 is attained at some k with S_k ≤ ½. (O4) p ≤ 1. (O5) The logarithms.

## 6. Bearing, ledger, literature, steps to attack

*Bearing on (M3).* For the family (F2) and different weights the exact exponent is now known in the following cases, all n ≥ 1 unless stated: p_{min} ≤ 2 and m ≥ 3 ([B]); m ≥ 5, all exponents (here); m = 3, 4 under the condition of Corollary 1(ii); m = 2 and n = 1 ([B]). In all these cases it is 1/(p·min_{1≤k≤m}ε_k), the largest loss that is produced by the examples "k functions with a common core, m+1−k functions with peaks". I expect this formula for all m ≥ 2, n ≥ 1, p > 1 [heuristic].

*Ledger.* Theorem 4, Corollary 1, Propositions 5, 6, Lemmas 17–19: [proved]. No statement of this file depends on a computer. The results quoted from [B] and used here are: Lemmas 1, 2, 4, 9, 11 and the types (α), (β), (γ) of [B, 5.2]; the tree, (N1)–(N3) and the remark on separated points in [B, 5.3]; so an error there would also concern this file. Theorem 3 and Section 6 of [B] are used only in Remark 2.2. The formulas for ε_k, the table and Corollary 1(ii) were also checked by a short program at random exponents. Not audited.

*Literature.* As in [B, Section 8]. [GT] L. Grafakos, R. H. Torres, Adv. Math. 165 (2002): m-linear Calderón–Zygmund operators, their transposes, boundedness without weights. Burkholder's square function inequality. I know of no earlier result on this question. The examples develop the ones of [B, 5.3, 6.5], which go back to `constructor_A.md`, Section 7.

*Steps an auditor should attack first.*
1. Lemma 17(i): the count of the cubes between R and R_0; the family 𝓠 is Carleson with respect to the measure σ_{l_1}, not with respect to Lebesgue measure.
2. Lemma 18, Step 1: Lemma 1 of [B] is used with random signs for the places l and i only; the functions F_k, k ∈ I′, are suprema, not sums, so no packing of 𝓠_j with respect to σ_k is needed; the functions f_k, k ∈ L∖{l}, are not changed. Step 2: Σ_jG_j ≤ C for p_i ≥ 2 and for p_i < 2; b+b′ ≤ 1. For |I| = 1 the set I′ is empty, and the lemma gives nothing new.
3. Proposition 5: the choice of l_1(R); all t_l(R), l ∈ L, are < 2t; e−|I| = B_L/s_L.
4. 2.3: for |I| ≥ 2 only sets L with |L| ≤ m−1 occur; for |I| = 1 the old bound 2m−2+2/p_i is used.
5. (3.2) and (3.8): the exponents, (1+θ)β_i = mβ_i/B_I. (3.12): Hölder's inequality with 1/S_L, and the maximal functions Φ_l with respect to the common measure σ.
6. 3.6(b): Lemma 19, the case that some points are at different scales; the exponent nm+|I|/4.
7. 3.7(d), (e): the factor J^{−β_{l_1}} (or (JΛ)^{−β_{l_1}}) and the loss J^{S′} for the other functions of L.
8. 3.7(f): (3.15) for all L and I ≠ ∅; the term without any Δ_l vanishes; σ(D_{ι+}) = σ(D_{ι−}) for the common weight σ (with the factor h on the peaks); the two cases S_L ≤ ½, S_L ≥ ½.
9. Corollary 1(i): k ≤ ⌈(m+1)/2⌉ ≤ m−2 for m ≥ 5.
