Curated by Paata Ivanisvili

# N028. Different weights for the m functions: how much m-linear sparse operators lose against the m-linear Riesz transforms

Problem: N028 (Lerner and Nazarov: how much information is lost when m-linear Calderón–Zygmund operators are replaced by the sparse operators A_{𝒮,m}?). Role: constructor B, folder `targets/sparse-information-loss-5`, question (M3) of `BRIEF.md`. Started 29 December 2026, 12:13 PT.

**Status: PROVED** (Theorems 1 and 2: complete proofs; Theorem 3: complete proof in which two explicit inequalities were checked by a program; nothing is audited yet). *Family (F1) = {R_1^{(1)},…,R_1^{(m)}}, n ≥ 2:* the exact exponent of the joint characteristic for all m ≥ 2, all 1 < p_i < ∞ with p > 1, attained; for m = 2, p_1 = p_2 = 4, p = 2 it is **2/9** (equal weights: 1/5). *Family (F2) = all R_j^{(i)}:* the exact exponent (infimum) for m ≥ 3, n ≥ 1, if min(p′,p_1,…,p_m) ≤ 2 (in particular for all p ≥ 2), and for m = 2, n = 1 and all p_1, p_2 with p > 1; for p ≥ 2 it is 1/(mp+2), as for equal weights. For m = 2, p_1 = p_2 = 4, p = 2: **1/6** if n = 1; between 1/6 and 1/5 if n ≥ 2. *Not claimed:* (F2) for m = 2, n ≥ 2; (F2) for m ≥ 3 and min(p′,p_1,…,p_m) > 2; p ≤ 1; that logarithms are necessary.

---

## 1. Claims

**Definitions.** n ≥ 1, m ≥ 2, 1 < p_1,…,p_m < ∞, 1/p = 1/p_1+…+1/p_m, and always **p > 1**; p′ = p/(p−1). Cubes have sides parallel to the axes, ℓ(Q) is the side, tQ the concentric cube with side tℓ(Q), ⟨f⟩_Q the Lebesgue mean. A weight is a measurable function with values in (0,∞). For weights w_1,…,w_m let
 v = Π_{i≤m}w_i^{p/p_i}, σ_i = w_i^{1−p_i′} (1 ≤ i ≤ m), [w⃗] = sup_Q⟨v⟩_QΠ_{i≤m}⟨σ_i⟩_Q^{p/p_i′};
we assume [w⃗] < ∞; then v and all σ_i are locally integrable. (The w_i need not be.) A family 𝒮 of cubes of a dyadic lattice 𝒟 is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟, and
 A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R.
The components of the m-linear Riesz transforms are, up to a constant factor, for 1 ≤ i ≤ m, 1 ≤ j ≤ n,
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫(x−y_i)_j|(x−y_1,…,x−y_m)|^{−mn−1}f_1(y_1)…f_m(y_m)dy_1…dy_m
(Euclidean norm in ℝ^{mn}). ‖·‖ is the norm of an operator from L^{p_1}(w_1)×…×L^{p_m}(w_m) to L^p(v), taken over bounded functions with bounded support (and finite norms). C, c > 0 depend only on n, m, p_1,…,p_m, Λ. Put
 N_1(w⃗) = max_{1≤i≤m}‖R_1^{(i)}‖ (family (F1)), N_2(w⃗) = max_{i,j}‖R_j^{(i)}‖ (family (F2)).

> **Theorem 1 (family (F1): the exact exponent for different weights).** Let μ = min(1/p′, 1/p_1, …, 1/p_m) and
> γ_1 = 1/(p(m+μ)) = 1/(mp+min(p−1, p/p_1, …, p/p_m)).
> (a) Let n ≥ 1. For all w⃗ with [w⃗] < ∞ and all Λ-Carleson 𝒮: ‖A_{𝒮,m}‖ ≤ C[w⃗]^{γ_1}N_1(w⃗).
> (b) Let n ≥ 2. There are w⃗_J with [w⃗_J] → ∞ and 2-Carleson families 𝒮_J with ‖A_{𝒮_J,m}‖ ≥ c[w⃗_J]^{γ_1}N_1(w⃗_J).
> (c) ‖A_{𝒮,m}‖ ≤ CN_1^{1+1/m}(log(e+N_1))², N_1 = N_1(w⃗). For the w⃗_J, 𝒮_J of (b): ‖A_{𝒮_J,m}‖ ≥ cN_1(w⃗_J)^{1+1/m}.
> (d) [w⃗] ≤ CN_1(w⃗)^{p(m+1)/m}.

So for n ≥ 2 the best power of the joint characteristic in ‖A_{𝒮,m}‖ ≤ C[w⃗]^γN_1(w⃗) is exactly γ_1, and it is attained. The best power of the norm (infimum) is 1+1/m for all exponents p_i.

| (F1), n ≥ 2 | different weights | one weight, p_i = mp ([A, Theorem 1]) |
|---|---|---|
| m = 2, p_1 = p_2 = 4, p = 2 | 2/9 | 1/5 |
| p = 2, p_1 = … = p_m = 2m | 1/(2m+1/m) | 1/(2m+1) |
| general | 1/(mp+min(p−1, p/max p_i)) | 1/(mp+min(p−1, 1)) |
| p fixed, max p_i → ∞ | → 1/(mp) | – |

So more is lost with different weights than with equal weights, if p−1 > p/max p_i. The reason: in the worst case one of the M = m+1 weights v, σ_1,…,σ_m has high peaks and the other m have a common core of mass; it is best to give the peaks to the function with the largest exponent. With equal weights the peaks can only be given to v, or to all σ_i together.

For the family (F2) see Theorem 2 (Section 5) and Theorem 3 (Section 6: n = 1, m = 2, all p_1, p_2). For p ≥ 2:

| (F2) | m ≥ 3, n ≥ 1 | m = 2, n = 1 | m = 2, n ≥ 2 |
|---|---|---|---|
| p ≥ 2 | 1/(mp+2) | 1/(2p+2) | between 1/(2p+2) and 1/(2p+2p/max p_i) |
| p = 2, all p_i = 2m | 1/(2m+2) | 1/6 | between 1/6 and 1/5 |

---

## 2. Symmetric form of the problem, and tools

**2.1 Notation.** Put M = m+1, p_M = p′, σ_M = v, and for 1 ≤ i ≤ M
 β_i = 1−1/p_i = 1/p_i′. So Σ_{i=1}^M1/p_i = 1, Σ_{i=1}^Mβ_i = m, Π_{i=1}^Mσ_i^{β_i} = 1 a.e. (2.1)
(Indeed w_i = σ_i^{1−p_i}, so v^{1/p} = Πw_i^{1/p_i} = Π_{i≤m}σ_i^{−1/p_i′}, and β_M = 1/p.) For a cube Q let
 x_Q = Π_{i=1}^M⟨σ_i⟩_Q^{β_i}, K = sup_Qx_Q; so K = [w⃗]^{1/p}.
X_i = L^{p_i}(σ_i^{1−p_i}dx). For i ≤ m this is L^{p_i}(w_i); X_M is the dual space of L^p(v), and the dual space of X_i is L^{p_i′}(σ_i), always with respect to ∫fg dx. If f = gσ_i, then ‖f‖_{X_i} = ‖g‖_{L^{p_i}(σ_i)}. For f_1,…,f_M ≥ 0 let λ_R = |R|Π_{l=1}^M⟨f_l⟩_R and Λ_𝒮(f⃗) = Σ_{R∈𝒮}λ_R = ∫A_{𝒮,m}(f_1,…,f_m)f_M. So ‖A_{𝒮,m}‖ is the best constant in Λ_𝒮(f⃗) ≤ ‖A_{𝒮,m}‖Π_{l=1}^M‖f_l‖_{X_l}, and the problem is symmetric in the M functions. For f_l = g_lσ_l and ⟨g⟩_R^σ = σ(R)^{−1}∫_Rg dσ we have, since |R|Π⟨σ_l⟩_R = x_RΠσ_l(R)^{1/p_l},
 λ_R = x_RΠ_{l=1}^M⟨g_l⟩_R^{σ_l}σ_l(R)^{1/p_l}. (2.2)
*Hölder's inequality.* By (2.1), |E| = ∫_EΠσ_i^{β_i/m} ≤ Πσ_i(E)^{β_i/m}, that is
 |E|^m ≤ Π_{i=1}^Mσ_i(E)^{β_i} for measurable E. (2.3)
So x_Q ≥ 1. If E ⊂ R and |E| ≥ c_0|R|, then Π_i(σ_i(E)/σ_i(R))^{β_i} ≥ c_0^m/x_R, in particular σ_i(R) ≤ (c_0^{−m}x_R)^{1/β_i}σ_i(E) for every i. (2.4)
M_σ is the dyadic maximal function (of the lattice in question) with respect to the measure σdx; it is bounded on L^q(σ), 1 < q ≤ ∞, with a constant that depends only on q.

**2.2 The operators.** Let y⃗ = (y_1,…,y_M), where y_M stands for x, ϱ(y⃗) = max_{k,l}|y_k−y_l| and B(y⃗) = (Σ_{l≤m}|y_M−y_l|²)^{(mn+1)/2}. Then cϱ^{mn+1} ≤ B ≤ Cϱ^{mn+1}. For i ≠ k let
 𝒦^{ik}_j(y⃗) = (y_i−y_k)_j/B(y⃗); |𝒦^{ik}_j| ≤ Cϱ^{−mn}, |∇_{y_i}𝒦^{ik}_j| ≤ Cϱ^{−mn−1}. (2.5)
𝒦^{Mk}_j is the kernel of R_j^{(k)}, 𝒦_j^{kM} = −𝒦_j^{Mk}, and 𝒦^{ik}_j is the kernel of R_j^{(k)}−R_j^{(i)} for i, k ≤ m. Let Λ^{ik}_j(f⃗) = ∫T(f_1,…,f_m)f_Mdx for the corresponding operator T. If N ≥ max_{l≤m}‖R_j^{(l)}‖, then
 |Λ_j^{ik}(f⃗)| ≤ 2NΠ_{l=1}^M‖f_l‖_{X_l}. (2.6)
If f_1,…,f_M are bounded with bounded support and the supports of f_i and f_k have a positive distance, then Λ_j^{ik}(f⃗) = ∫𝒦_j^{ik}(y⃗)Πf_l(y_l)dy⃗, an absolutely convergent integral: every x has a positive distance from one of the two supports (for k = M: x ∈ supp f_M has a positive distance from supp f_i), and off the common support of its functions an m-linear Calderón–Zygmund operator is given by its kernel [GT].

**Lemma 1 (random signs).** *Let i ≠ k, 1 ≤ j ≤ n, N ≥ max_{l≤m}‖R_j^{(l)}‖, let 𝓡 be a finite set of cubes, and for R ∈ 𝓡 let u_R, v_R ≥ 0 vanish off R and let ς_R(y−z)_j ≥ c_0ℓ(R) whenever u_R(y) ≠ 0, v_R(z) ≠ 0, with a sign ς_R = ±1. Then for f_l ≥ 0 (l ≠ i, k)*
 Σ_{R∈𝓡}|R|⟨u_R⟩_R⟨v_R⟩_RΠ_{l≠i,k}⟨f_l⟩_R ≤ C(c_0)N‖(Σu_R²)^{1/2}‖_{X_i}‖(Σv_R²)^{1/2}‖_{X_k}Π_{l≠i,k}‖f_l‖_{X_l}.
Proof. By monotone convergence all functions may be assumed to be bounded with bounded support. Let ε_R be independent random signs, F_i = Σε_Rς_Ru_R, F_k = Σε_Rv_R. Since 𝔼ε_Rε_{R′} = 0 for R ≠ R′, 𝔼Λ_j^{ik}(F_i,F_k,f_l) = Σ_Rς_RΛ_j^{ik}(u_R,v_R,f_l), where F_i, u_R stand in the place i and F_k, v_R in the place k. The numerator ς_R(y_i−y_k)_j of the integrand is ≥ c_0ℓ(R), whatever the other variables are. So every term is ≥ 0, and restricting the other variables to R, where B ≤ Cℓ(R)^{mn+1}, we see that it is at least cℓ(R)^{−mn}∫u_R∫v_RΠ_{l≠i,k}∫_Rf_l, the term on the left side times a constant. On the other hand, by (2.6), Hölder's inequality (1/p_i+1/p_k ≤ 1) and Khinchine's inequality
 𝔼|Λ_j^{ik}(F_i,F_k,f_l)| ≤ 2N(𝔼‖F_i‖^{p_i}_{X_i})^{1/p_i}(𝔼‖F_k‖^{p_k}_{X_k})^{1/p_k}Π‖f_l‖_{X_l} ≤ CN‖(Σu_R²)^{1/2}‖_{X_i}‖(Σv_R²)^{1/2}‖_{X_k}Π‖f_l‖_{X_l}. ∎

**2.3 Thin families.** A family of cubes of a dyadic lattice is η-thin if the cubes R′ of the family with R′ ⊊ R cover at most η|R|, for each of its cubes R. A finite Λ-Carleson family is a union of at most Λ/η+1 η-thin families ([SL2, Lemma 1]; sort the cubes R by the number of cubes of the family that strictly contain R, modulo an integer ≥ Λ/η). ½-thin families are 2-Carleson, and subfamilies of thin families are thin. If 𝒮 is η-thin, the sets E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R}, R ∈ 𝒮, are disjoint and |E_R| ≥ (1−η)|R|.

**Lemma 2 (two-sided principal cubes).** *Let σ be a weight, 1 < q < ∞, g ≥ 0, g ∈ L^q(σ), and let 𝒮 be a finite set of cubes of a dyadic lattice with ⟨g⟩_R := ⟨g⟩_R^σ > 0 for R ∈ 𝒮. Let ℱ ⊂ 𝒮 contain the maximal cubes of 𝒮 and, with F ∈ ℱ, the maximal cubes R ∈ 𝒮, R ⊊ F, for which ⟨g⟩_R > 2⟨g⟩_F or ⟨g⟩_R < ½⟨g⟩_F (the children of F). Let π(R) be the smallest F ∈ ℱ with R ⊂ F. Then*
 (i) ½⟨g⟩_{π(R)} ≤ ⟨g⟩_R ≤ 2⟨g⟩_{π(R)} *for R ∈ 𝒮;* (ii) Σ_{F∈ℱ}⟨g⟩_F^qσ(F) ≤ C_q‖g‖^q_{L^q(σ)}; (iii) ‖(Σ_{F∈ℱ}⟨g⟩_F²1_F)^{1/2}‖_{L^q(σ)} ≤ C_q‖g‖_{L^q(σ)}.
Proof. (i) is clear: a cube R that violates it lies in a child of π(R). For (ii), (iii) we may assume that 𝒮 has one maximal cube Q (sum over the maximal cubes). Let ℱ_0 = {Q}, and let ℱ_{k+1} consist of the children of the F ∈ ℱ_k. Let 𝒫_0 = {Q}, and let the partition 𝒫_{k+1} of Q arise from 𝒫_k if every F ∈ ℱ_k is replaced by its children and by F^− = F∖∪{children of F} (sets of measure 0 are left out). Let g_k be the conditional expectation of g with respect to 𝒫_k and the measure σ on Q; this is a martingale, and g_k = ⟨g⟩_F on F ∈ ℱ_k. Let F_0 ⊋ … ⊋ F_J be the cubes of ℱ that contain x. For k < J the numbers g_k(x), g_{k+1}(x) differ at least by the factor 2, so g_{k+1}(x) ≤ 2|g_{k+1}(x)−g_k(x)|. Hence Σ_{F∋x}⟨g⟩_F² ≤ g_0²+4Σ_k|g_{k+1}(x)−g_k(x)|², and Burkholder's square function inequality gives (iii).
(ii) The function ψ(s) = s^q−1−q(s−1) is ≥ 0 for s ≥ 0, strictly convex, and ψ(1) = 0; so ψ(s) ≥ c_q > 0 if s ∈ [0,½]∪[2,∞). As ∫_F(g_{k+1}−g_k)dσ = 0 for F ∈ ℱ_k,
 ∫_F(g_{k+1}^q−g_k^q)dσ = ⟨g⟩_F^q∫_Fψ(g_{k+1}/⟨g⟩_F)dσ ≥ c_q⟨g⟩_F^qσ(F∖F^−).
Off ∪ℱ_k we have g_{k+1} = g_k. We add over F ∈ ℱ_k and k: c_qΣ_F⟨g⟩_F^qσ(F∖F^−) ≤ ∫_Qg^qdσ. The sets F^− are disjoint, so Σ_F⟨g⟩_F^qσ(F^−) ≤ ∫(M_σg)^qdσ ≤ C_q∫g^qdσ. ∎

**Lemma 3 (geometric decay).** *Let 𝒞 be a finite ½-thin family, a > 0 and a ≤ x_R < 2a for all R ∈ 𝒞. Then Σ_{R∈𝒞,R⊂R_0}Π_{l=1}^Mσ_l(R)^{1/p_l} ≤ CΠ_{l=1}^Mσ_l(R_0)^{1/p_l} for every R_0 ∈ 𝒞.*
Proof. Let 𝒞_g, g = 0, 1, …, be the set of the R ∈ 𝒞, R ⊂ R_0, for which exactly g cubes R′ ∈ 𝒞 satisfy R ⊊ R′ ⊂ R_0. The cubes of 𝒞_g are disjoint and cover at most 2^{−g}|R_0|. Put z_l(R) = σ_l(R)/σ_l(R_0); so Σ_{R∈𝒞_g}z_l(R) ≤ 1. Since Π_lσ_l(R)^{β_l} = x_R|R|^m, we have Πz_l(R)^{β_l/m} = (x_R/x_{R_0})^{1/m}|R|/|R_0| ≤ 2|R|/|R_0|, and Σ_{R∈𝒞_g}Π_lz_l(R)^{β_l/m} ≤ 2·2^{−g}. Choose t ∈ (0,1), depending on the p_l, with tβ_l/m ≤ 1/p_l for all l, and let κ_l = (1/p_l−tβ_l/m)/(1−t) ≥ 0. As Σ1/p_l = Σβ_l/m = 1, also Σκ_l = 1. By Hölder's inequality
 Σ_{𝒞_g}Πz_l^{1/p_l} = Σ_{𝒞_g}(Πz_l^{κ_l})^{1−t}(Πz_l^{β_l/m})^t ≤ (Σ_{𝒞_g}Πz_l^{κ_l})^{1−t}(Σ_{𝒞_g}Πz_l^{β_l/m})^t ≤ (2·2^{−g})^t. Sum over g. ∎

**Lemma 4 (the characteristic against the norm).** K ≤ CN_1^{(m+1)/m}; *in particular N_1 ≥ c.*
Proof. Let q be a cube, q^* = q−2ℓ(q)e_1, and let R ⊃ q∪q^* be a cube with side 3ℓ(q). Fix k and some i ≠ k. By Lemma 1 for the one cube R, j = 1, u_R = σ_i1_q, v_R = σ_k1_{q^*}, f_l = σ_l1_q (l ≠ i, k),
 |q|^{−m}σ_k(q^*)Π_{l≠k}σ_l(q) ≤ CN_1σ_k(q^*)^{1/p_k}Π_{l≠k}σ_l(q)^{1/p_l}, that is ⟨σ_k⟩_{q^*}^{β_k}Π_{l≠k}⟨σ_l⟩_q^{β_l} ≤ CN_1.
We multiply these inequalities for k = 1,…,M: x_{q^*}x_q^m ≤ (CN_1)^{m+1}. As x_{q^*} ≥ 1, the claim follows. ∎ (That the boundedness of all m-linear Riesz transforms implies [w⃗] < ∞ is due to [LOPTT, Theorem 3.11]; for equal weights see [SL4, 5.4].)

**2.4 Dilated cubes, good cubes.** Let 𝔸 be the supremum of the norms ‖Λ_𝒮‖ = ‖A_{𝒮,m}‖ over all dyadic lattices and all finite ½-thin families 𝒮. *𝔸 is finite:* by (2.2), Hölder's inequality, and (2.4) with E = E_R, c_0 = ½,
 Λ_𝒮(f⃗) ≤ KΠ_l(Σ_{R∈𝒮}(⟨g_l⟩_R^{σ_l})^{p_l}σ_l(R))^{1/p_l}, Σ_{R∈𝒮}(⟨g_l⟩_R^{σ_l})^{p_l}σ_l(R) ≤ (2^mK)^{1/β_l}∫(M_{σ_l}g_l)^{p_l}dσ_l ≤ CK^{1/β_l}‖f_l‖_{X_l}^{p_l}. (2.7)

**Lemma 5 (dilated cubes).** *Let 1 ≤ i ≤ M, let 𝒮 ⊂ 𝒟 be finite and ½-thin, k ≥ 0, and for R ∈ 𝒮 let P_R ⊃ R be a cube with ℓ(P_R) ≤ 2^kℓ(R). Then for f_1,…,f_M ≥ 0*
 Σ_{R∈𝒮}|R|⟨f_i⟩_RΠ_{l≠i}⟨f_l⟩_{P_R} ≤ C(k+1)𝔸Π_{l=1}^M‖f_l‖_{X_l}.
Proof. (This is `constructor_A.md`, Lemma 2, for M−1 different functions; pointwise bounds of this kind go back to [Ler13], [CR].) There are 3ⁿ dyadic lattices such that every cube P lies in a cube P′ of one of them with ℓ(P′) ≤ 6ℓ(P). We split 𝒮 into 3ⁿ parts and may assume that all cubes P_R′ belong to one lattice 𝒟^β; ℓ(P_R′) ≤ 6·2^kℓ(R). Cubes of lattices are half-open. Let 𝒵 be the set of the pairs (R,U) with R ∈ 𝒮, U ∈ 𝒟^β, U∩R ≠ ∅, ½ℓ(R) < ℓ(U) ≤ ℓ(R). Then U meets P_R′ and is not larger, so U ⊂ P_R′; the U with (R,U) ∈ 𝒵 cover R; a cube U belongs to at most C pairs; and
 Σ_{(R,U)∈𝒵,U⊂Q}|U| ≤ C|Q| for Q ∈ 𝒟^β, (2.8)
because the cubes R in question lie in 5Q and 𝒮 is 2-Carleson.
*Stopping cubes.* Let P_0 ∈ 𝒟^β; we consider the pairs (R,U_1) ∈ 𝒵 with P_R′ ⊂ P_0. For U ∈ 𝒟^β, U ⊂ P_0, let n(U) be the number of those with U ⊂ U_1. Let ch(P_0) be the set of the maximal U ∈ 𝒟^β, U ⊊ P_0, such that ⟨f_l⟩_U > 4m⟨f_l⟩_{P_0} for some l ≠ i, or n(U) > t. The cubes of the first kind cover at most m|P_0|/(4m), those of the second kind at most C|P_0|/t by (2.8). We fix t = t(n) so large that the cubes of ch(P_0) cover at most ½|P_0|.
*Claim. For almost every x ∈ P_0 there are at most C(k+1) pairs (R,U_1) with P_R′ ⊂ P_0, x ∈ U_1, for which P_R′ lies in no cube of ch(P_0).* If x lies in no cube of ch(P_0), take U ∋ x smaller than all cubes U_1: there are n(U) ≤ t pairs. Let x ∈ U ∈ ch(P_0), and let Û be the parent of U. If Û ≠ P_0, then n(Û) ≤ t by the maximality of U; if Û = P_0, then U_1 ⊃ Û and U_1 ⊂ P_R′ ⊂ P_0 give U_1 = P_0. So at most t+C pairs have U_1 ⊃ Û. For all others U_1 ⊂ U, while P_R′ ⊋ U, since P_R′ meets U and is not contained in U. So ℓ(U) < ℓ(P_R′) ≤ 6·2^kℓ(R) ≤ 12·2^kℓ(U_1) ≤ 12·2^kℓ(U). For U_1 there are at most k+4 sizes, for each size one cube that contains x, and at most C cubes R. This proves the claim. For these pairs also ⟨f_l⟩_{P_R′} ≤ 4m⟨f_l⟩_{P_0}, l ≠ i.
We begin with the maximal cubes P_0 of {P_R′}, and continue with those cubes of ch(P_0) that contain some P_R′ in the place of P_0, and so on. The process ends, since there are finitely many P_R′. The cubes P_0 of all steps form a finite ½-thin family 𝒮′ ⊂ 𝒟^β, and every pair is counted for exactly one P_0. So, since ⟨f_l⟩_{P_R} ≤ 6ⁿ⟨f_l⟩_{P_R′}, almost everywhere
 Σ_{R∈𝒮}Π_{l≠i}⟨f_l⟩_{P_R}1_R ≤ CΣ_{(R,U)∈𝒵}Π_{l≠i}⟨f_l⟩_{P_R′}1_U ≤ C(k+1)Σ_{P∈𝒮′}Π_{l≠i}⟨f_l⟩_P1_P.
Multiply by f_i and integrate; the right side becomes C(k+1)Λ_{𝒮′}(f⃗). ∎

**Good cubes.** Let R^∘ be the cube concentric with R with side (8/9)ℓ(R); so R^∘ is the set of the points of R with distance_∞ ≥ ℓ(R)/18 from ℝⁿ∖R (up to the boundary). Let 0 < κ_1 < 1 ≤ K_0. A cube R is *good for f⃗* = (f_1,…,f_M), f_l ≥ 0, if
 (G1) ∫_{R^∘}f_l ≥ κ_1∫_Rf_l > 0 for 1 ≤ l ≤ M; (G2) Π_{l≠i}⟨f_l⟩_{2^kR} ≤ K_02^{k/2}Π_{l≠i}⟨f_l⟩_R for all k ≥ 1, 1 ≤ i ≤ M.

**Lemma 6 (only good cubes matter).** *There are κ_1, K_0 that depend only on n and the p_l with the following property. Let 0 < η ≤ ½, 𝓑 > 0, and suppose that Σ_{R∈𝒮}λ_R ≤ 𝓑Π‖f_l‖_{X_l} for all bounded f_l ≥ 0 with bounded support and all finite η-thin families 𝒮 (of cubes of any dyadic lattice) of cubes that are good for f⃗. Then 𝔸 ≤ C(η)𝓑, and ‖A_{𝒮,m}‖ ≤ C(η)𝓑 for all Λ-Carleson 𝒮.*
Proof. Let 𝒮 ⊂ 𝒟 be finite and ½-thin, f_l ≥ 0 bounded with bounded support, ‖f_l‖_{X_l} = 1. For R ∈ 𝒮 choose R̃ ⊃ 3R in one of the 3ⁿ lattices, ℓ(R̃) ≤ 18ℓ(R). Then R has distance_∞ ≥ ℓ(R) ≥ ℓ(R̃)/18 from ℝⁿ∖R̃; so R ⊂ R̃^∘ up to the boundary, and ⟨f_l⟩_R ≤ 18ⁿ⟨f_l1_{R̃^∘}⟩_{R̃}. A cube P is R̃ for at most C cubes R, and for each lattice 𝒟^β the family 𝒮^β = {R̃ ∈ 𝒟^β} is C-Carleson. So Λ_𝒮(f⃗) is at most C times the sum of |P|Π_l⟨f_l1_{P^∘}⟩_P over the cubes P of at most C(n) ½-thin families 𝒮′. For the P ∈ 𝒮′ for which (G1) fails these terms are ≤ κ_1λ_P (they are 0 if some ∫_Pf_l = 0); their sum is ≤ κ_1𝔸. If (G2) fails for some i, then λ_P ≤ K_0^{−1}Σ_{k≥1}2^{−k/2}|P|⟨f_i⟩_PΠ_{l≠i}⟨f_l⟩_{2^kP}; by Lemma 5 the sum of these λ_P is ≤ CK_0^{−1}Σ_k2^{−k/2}(k+1)𝔸 ≤ CK_0^{−1}𝔸. The remaining cubes of 𝒮′ are good for f⃗ and form at most 2/η+1 η-thin families. Together Λ_𝒮(f⃗) ≤ C_1(κ_1+K_0^{−1})𝔸+C(η)𝓑, C_1 = C_1(n,p_1,…,p_m). Take κ_1 = 1/(4C_1), K_0 = 4C_1 (≥ 1), and the supremum over 𝒮 and f⃗. As 𝔸 < ∞, 𝔸 ≤ 2C(η)𝓑. The last statement follows by 2.3 and monotone convergence. ∎

---

## 3. Upper bounds for the family (F1)

N = N_1(w⃗) and μ = min_{1≤i≤M}1/p_i. We fix κ_1, K_0 from Lemma 6. By Lemma 6, Theorem 1(a), (c) follow from

**Proposition 1.** *There is η = η(n,m,p_1,…,p_m) such that for all bounded f_l ≥ 0 with bounded support, ‖f_l‖_{X_l} = 1, and all finite η-thin families 𝒮 ⊂ 𝒟 of cubes that are good for f⃗*
 Σ_{R∈𝒮}λ_R ≤ CNK^{1/(m+μ)} *and* Σ_{R∈𝒮}λ_R ≤ CN^{1+1/m}(log(e+N))².

(K^{1/(m+μ)} = [w⃗]^{1/(p(m+μ))} and p(m+μ) = mp+min(p−1,p/p_1,…,p/p_m), because p/p_M = p−1.)

**3.1 Spread families.** Let 𝒮 and f_l = g_lσ_l be as in Proposition 1, ⟨g_l⟩_R = ⟨g_l⟩_R^{σ_l} > 0. For every l let ℱ_l, π_l(R) be the two-sided principal cubes of Lemma 2 for (σ_l,p_l,g_l,𝒮), and γ_l(R) = ⟨g_l⟩_{π_l(R)}; so ½γ_l(R) ≤ ⟨g_l⟩_R ≤ 2γ_l(R). We call 𝓡 ⊂ 𝒮 *k-spread* if for every F ∈ ℱ_k the cubes R ∈ 𝓡 with π_k(R) = F are pairwise disjoint. Then Lemma 2 gives
 Σ_{R∈𝓡}γ_k(R)^{p_k}σ_k(R) ≤ C, ‖(Σ_{R∈𝓡}γ_k(R)²1_R)^{1/2}‖_{L^{p_k}(σ_k)} ≤ C (𝓡 k-spread), (3.1)
because both sums can be compared with the sums over F ∈ ℱ_k. If H_R ⊂ R, R ∈ 𝓡, are disjoint measurable sets, then for every 𝓡 ⊂ 𝒮 and every k
 Σ_{R∈𝓡}⟨g_k⟩_R^{p_k}σ_k(H_R) ≤ ∫(M_{σ_k}g_k)^{p_k}dσ_k ≤ C. (3.2)
*Grids.* Let γ = 2^{−s} ≤ 1/32 be a number that will be fixed in 3.6. 𝒢(R) is the grid of the γ^{−n} dyadic subcubes of R with side γℓ(R), and q_k(R) is a cube of 𝒢(R) with the largest σ_k-measure; so σ_k(q_k(R)) ≥ γⁿσ_k(R). We always assume η ≤ γⁿ; then every R′ ∈ 𝒮, R′ ⊊ R, lies in a cube of 𝒢(R).

**Lemma 7.** *Let 𝓡 ⊂ 𝒮 be i-spread, and let H_R ⊂ R, R ∈ 𝓡, be disjoint measurable sets such that ς_R(y−z)_1 ≥ c_0ℓ(R) for y ∈ H_R, z ∈ q_i(R), ς_R = ±1. Then for every k ≠ i*
 (A_k) Σ_{R∈𝓡}(Π_{l≠k}⟨f_l⟩_R)^{p_k′}σ_k(H_R) ≤ (CN)^{p_k′}, C = C(c_0,γ,…).
Proof. Let b_R ≥ 0, u_R = b_Rσ_k1_{H_R}, v_R = γ_i(R)σ_i1_{q_i(R)}. By (3.1) ‖(Σv_R²)^{1/2}‖_{X_i} ≤ C, and since the H_R are disjoint, ‖(Σu_R²)^{1/2}‖_{X_k} = (Σb_R^{p_k}σ_k(H_R))^{1/p_k}. As γ_i(R)σ_i(q_i(R)) ≥ ½γⁿ∫_Rf_i, Lemma 1 (j = 1, places k and i) gives
 Σ_Rb_Rσ_k(H_R)Π_{l≠k}⟨f_l⟩_R ≤ CN(Σ_Rb_R^{p_k}σ_k(H_R))^{1/p_k}.
Take b_R = (Π_{l≠k}⟨f_l⟩_R)^{p_k′−1}. ∎

**Lemma 8 (Hölder's inequality on hidden sets).** *Let 𝓡 ⊂ 𝒮, a ≥ 1, x_R < 2a for R ∈ 𝓡, let H_R ⊂ R be disjoint with |H_R| ≥ c_1|R|, and suppose that (A_k) holds for all k = 1,…,M. Then* (i) Σ_{R∈𝓡}λ_R ≤ CN^{1+1/m}. (ii) *If 𝓡 is k-spread for all k in a non-empty set I ⊂ {1,…,M}, then* Σ_{R∈𝓡}λ_R ≤ CNa^{1/(m+Σ_{k∈I}1/p_k)}.
Proof. (i) By (2.3), and since every ⟨f_l⟩_R occurs m times in Π_kΠ_{l≠k}⟨f_l⟩_R,
 λ_R ≤ c_1^{−1}|H_R|Π_l⟨f_l⟩_R ≤ c_1^{−1}Π_{k=1}^M(σ_k(H_R)(Π_{l≠k}⟨f_l⟩_R)^{p_k′})^{β_k/m}.
As Σβ_k/m = 1, Hölder's inequality and (A_k) give Σλ_R ≤ CΠ_k(CN)^{p_k′β_k/m} = CN^{M/m}.
(ii) Let t_k(R) = σ_k(H_R)/σ_k(R) ≤ 1. We have λ_R = σ_k(R)⟨g_k⟩_RΠ_{l≠k}⟨f_l⟩_R for every k. So by Hölder's inequality, (A_k), and (3.2) or (3.1)
 Σt_k(R)λ_R = Σ⟨g_k⟩_Rσ_k(H_R)^{1/p_k}·σ_k(H_R)^{β_k}Π_{l≠k}⟨f_l⟩_R ≤ CN for every k,
 Σt_k(R)^{β_k}λ_R = Σ⟨g_k⟩_Rσ_k(R)^{1/p_k}·σ_k(H_R)^{β_k}Π_{l≠k}⟨f_l⟩_R ≤ CN for k ∈ I.
Hence Στ_Rλ_R ≤ CN, where τ_R is the largest of the numbers t_k(R)^{β_k}, k ∈ I, and t_k(R), k ∉ I. By (2.4) for E = H_R, c_1^m/(2a) ≤ Π_kt_k(R)^{β_k} ≤ τ_R^e with e = |I|+Σ_{k∉I}β_k = |I|+m−Σ_{k∈I}β_k = m+Σ_{k∈I}1/p_k. So τ_R ≥ ca^{−1/e}. ∎

**3.2 Classes.** For R ∈ 𝒮 let i(R) be the smallest i for which π_i(R) is the smallest one of the cubes π_1(R),…,π_M(R) (they are nested, since all contain R). For ν = 0, 1, … and 1 ≤ i ≤ M let 𝒮_{ν,i} = {R ∈ 𝒮: 2^ν ≤ x_R < 2^{ν+1}, i(R) = i}; it is empty if 2^ν > K. Let 𝒮^∗_{ν,i} be the set of the R ∈ 𝒮_{ν,i} that are not strictly contained in an R′ ∈ 𝒮_{ν,i} with π_i(R′) = π_i(R). So 𝒮^∗_{ν,i} is i-spread, and so are its subfamilies.

**Lemma 9.** Σ_{R∈𝒮_{ν,i}}λ_R ≤ CΣ_{R∈𝒮^∗_{ν,i}}λ_R.
Proof. Let F ∈ ℱ_i and 𝒞 = {R ∈ 𝒮_{ν,i}: π_i(R) = F}. For R ∈ 𝒞 and every l we have R ⊂ F ⊂ π_l(R); so π_l(R) is the smallest cube of ℱ_l that contains F, and γ_l(R) =: γ_l depends only on F. By (2.2), λ_R is equal to 2^νΠ_lγ_l·Π_lσ_l(R)^{1/p_l} up to a factor between 2^{−M} and 2^{M+1}. By Lemma 3 (𝒞 is ½-thin, a = 2^ν) the sum of λ_R over the R ∈ 𝒞 inside a maximal cube R_0 of 𝒞 is ≤ Cλ_{R_0}. ∎

We fix ν, i and put a = 2^ν ≤ K, 𝓡 = 𝒮^∗_{ν,i}, L = {1,…,M}∖{i}; |L| = m. E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R}.

**3.3 Three types of cubes.** For R ∈ 𝓡 and l ∈ L let P_l(q) = ∫_qf_l/∫_Rf_l and P_l^σ(q) = σ_l(q)/σ_l(R), q ∈ 𝒢(R). These are 2m probability vectors on 𝒢(R). Let t_R be the first coordinate of the centre of q_i(R), and let 𝒢_{out}(R) be the set of the q ∈ 𝒢(R) that contain a point y with |y_1−t_R| ≥ ε_0ℓ(R). The numbers ε_0, γ, θ, κ_0, η ∈ (0,1) are fixed in 3.6 with 4γ ≤ ε_0 and κ_0 ≤ θ/2.
* R is *unbalanced* if two of the 2m vectors have a distance ≥ κ_0 in ℓ¹; otherwise R is balanced.
* R is *hidden* if it is balanced and Σ_{q∈𝒢_{out}(R)}P_l(q) ≤ θ for all l ∈ L; it is *visible* if it is balanced and not hidden.
𝒰, 𝒱, ℋ are the sets of the unbalanced, visible, hidden R ∈ 𝓡. We shall prove, with γ_2 = max_{k≠i}1/(m+1/p_i+1/p_k) and with constants that do not depend on ν,
 Σ_{R∈𝒰}λ_R ≤ C+CN min(a^{γ_2},N^{1/m})log(e+K), (3.3)
 Σ_{R∈𝒱}λ_R ≤ CNa^{1/(2(m−β_i))}, and a ≤ CN if 𝒱 ≠ ∅, (3.4)
 Σ_{R∈ℋ}λ_R ≤ CN min(a^{1/(m+1/p_i)},N^{1/m}). (3.5)

**3.4 Unbalanced cubes: a second function is spread.** For R ∈ 𝒰 let Π(R) be the smallest cube of ∪_{l∈L}ℱ_l that contains R, and k(R) the smallest k ∈ L with Π(R) ∈ ℱ_k. For Q ∈ ∪_{l∈L}ℱ_l let 𝒰(Q) = {R ∈ 𝒰: Π(R) = Q}, and let 𝒰_g(Q) be the set of the R ∈ 𝒰(Q) that are strictly contained in exactly g cubes of 𝒰(Q); its cubes are disjoint. For R ∈ 𝒰(Q) and l ∈ L, π_l(R) is the smallest cube of ℱ_l that contains Q; so γ_l(R) = γ_l(Q).

*Decay.* There are ϱ < 1 and C, depending only on n, m, the p_l, γ and κ_0, with
 (Σ_{R∈𝒰_g(Q)}Π_{l∈L}(σ_l(R)/σ_l(Q))^{p_i′/p_l})^{1/p_i′} ≤ Cϱ^g. (3.6)
Proof. Let Ξ(R) = Π_{l∈L}(∫_Rf_l)^{1/(2m)}σ_l(R)^{1/(2m)}. Since ∫_Rf_l = ⟨g_l⟩_Rσ_l(R), Ξ(R) is comparable to Π_{l∈L}γ_l(Q)^{1/(2m)}·Π_{l∈L}σ_l(R)^{1/m} for R = Q and for all R ∈ 𝒰(Q), with factors in [½,2]. For disjoint cubes R in a set A Hölder's inequality with 2m factors gives ΣΞ(R) ≤ Ξ(A). Let R_0 ∈ 𝒰_g(Q). The cubes R ∈ 𝒰_{g+1}(Q), R ⊂ R_0, lie in cubes of 𝒢(R_0), so
 Σ_{R∈𝒰_{g+1}(Q),R⊂R_0}Ξ(R) ≤ Σ_{q∈𝒢(R_0)}Ξ(q) = Ξ(R_0)Σ_qΠ_{l∈L}(P_l(q)P_l^σ(q))^{1/(2m)} ≤ (1−κ_0²/8)^{1/m}Ξ(R_0).
For the last inequality let P, P′ be two of the vectors with ‖P−P′‖_1 ≥ κ_0. By Hölder's inequality the sum is at most (Σ_q(P(q)P′(q))^{1/2})^{1/m}, and Σ(PP′)^{1/2} = 1−½Σ(P^{1/2}−P′^{1/2})² ≤ 1−κ_0²/8, because κ_0 ≤ Σ|P−P′| ≤ (Σ(P^{1/2}−P′^{1/2})²)^{1/2}(Σ(P^{1/2}+P′^{1/2})²)^{1/2} and the last factor is ≤ 2. By induction Σ_{R∈𝒰_g(Q)}Ξ(R) ≤ (1−κ_0²/8)^{g/m}Ξ(Q), hence Σ_{R∈𝒰_g(Q)}Π_{l∈L}(σ_l(R)/σ_l(Q))^{1/m} ≤ 4(1−κ_0²/8)^{g/m}. The exponents p_i′/p_l, l ∈ L, are positive with sum p_i′(1−1/p_i) = 1; as in the proof of Lemma 3 (with the exponents 1/m in place of β_l/m) this gives (3.6). ∎

*Proof of (3.3).* For g ≥ 0 and k ∈ L let 𝒰_{g,k} = {R ∈ 𝒰: R ∈ 𝒰_g(Π(R)), k(R) = k}. This family is k-spread: if π_k(R) = π_k(R′) = Q ∈ ℱ_k for two of its cubes, then Q ⊃ Π(R) ∈ ℱ_k, so Q = Π(R) = Π(R′), and different cubes of 𝒰_g(Q) are disjoint. It is also i-spread. For R ∈ 𝒰_{g,k} let t, t′ be the first coordinates of the centres of q_i(R), q_k(R). The points y ∈ E_R with |y_1−t| ≥ ℓ(R)/16 and |y_1−t′| ≥ ℓ(R)/16 form a set of measure ≥ (1−η−¼)|R| ≥ ½|R|. So for some choice of the two signs the subset H_R where the signs of y_1−t, y_1−t′ are prescribed has measure ≥ ⅛|R|. As γ ≤ 1/32, |y_1−z_1| ≥ ℓ(R)/32 for y ∈ H_R and z ∈ q_i(R)∪q_k(R), with constant signs on q_i(R) and on q_k(R). The H_R are disjoint. Lemma 7 gives (A_l) for all l ≠ i, because 𝒰_{g,k} is i-spread; Lemma 7 with k in the place of i gives (A_i), because 𝒰_{g,k} is k-spread. By Lemma 8 with I = {i,k}
 Σ_{R∈𝒰_{g,k}}λ_R ≤ CN min(a^{1/(m+1/p_i+1/p_k)},N^{1/m}), with C independent of g. (3.7)
For large g we use the decay. By (2.2), Hölder's inequality for the sum over 𝒰_g(Q) and (3.6),
 Σ_{R∈𝒰_g(Q)}λ_R ≤ CaΣ_{R∈𝒰_g(Q)}γ_i(R)σ_i(R)^{1/p_i}Π_{l∈L}γ_l(Q)σ_l(R)^{1/p_l} ≤ Caϱ^gG_QΠ_{l∈L}γ_l(Q)σ_l(Q)^{1/p_l}, G_Q^{p_i} = Σ_{R∈𝒰(Q)}γ_i(R)^{p_i}σ_i(R).
By (3.1) Σ_QG_Q^{p_i} ≤ C, and by (2.7) Σ_{Q∈𝒮}γ_l(Q)^{p_l}σ_l(Q) ≤ CK^{1/β_l}. Hölder's inequality for the sum over Q yields Σ_{Q}Σ_{R∈𝒰_g(Q)}λ_R ≤ CK^{C_5}ϱ^g, C_5 = 1+Σ_l1/(p_lβ_l). For g > C_6log(e+K) the sum of these bounds is ≤ C; for the other g use (3.7). ∎

**3.5 Visible cubes.** Let R ∈ 𝒱 and k ∈ L. For some l ∈ L Σ_{𝒢_{out}(R)}P_l > θ, and R is balanced; so σ_k(∪𝒢_{out}(R)) ≥ (θ−κ_0)σ_k(R) ≥ ½θσ_k(R). A cube q ∈ 𝒢_{out}(R) lies in {|y_1−t_R| ≥ (ε_0−γ)ℓ(R)}. So there are a sign ς and a union V_k(R) of cubes of 𝒢_{out}(R) with σ_k(V_k(R)) ≥ ¼θσ_k(R) and ς(y−z)_1 ≥ ½ε_0ℓ(R) for y ∈ V_k(R), z ∈ q_i(R).
Let t_k(R) = σ_k(E_R)/σ_k(R) ∈ (0,1]. We claim
 ‖(Σ_{R∈𝒱}t_k(R)γ_k(R)²1_R)^{1/2}‖_{L^{p_k}(σ_k)} ≤ C. (3.8)
Let Φ = 2M_{σ_k}g_k; then γ_k(R) ≤ Φ on R. For every measurable Ψ ≥ 0, since the sets E_R are disjoint, Σ_Rt_k(R)σ_k(R)inf_RΨ = Σ_Rσ_k(E_R)inf_RΨ ≤ ∫Ψdσ_k. (3.9)
If p_k ≥ 2 let u ≥ 0 have norm 1 in the dual space of L^{p_k/2}(σ_k). Then ∫Σt_kγ_k(R)²1_Ru dσ_k ≤ Σt_k(R)σ_k(R)inf_R(Φ²M_{σ_k}u) ≤ ∫Φ²M_{σ_k}u dσ_k ≤ C. (For p_k = 2: u ≤ 1.) If p_k < 2, then Σt_kγ_k(R)²1_R ≤ Φ^{2−p_k}Σt_k(R)(inf_RΦ)^{p_k}1_R; by Hölder's inequality with the exponents 2/(2−p_k), 2/p_k and (3.9) the p_k-th power of the left side of (3.8) is ≤ (∫Φ^{p_k}dσ_k)^{(2−p_k)/2}(∫Φ^{p_k}dσ_k)^{p_k/2} ≤ C. This proves (3.8).
Now Lemma 1 (places k, i) with u_R = t_k(R)^{1/2}γ_k(R)σ_k1_{V_k(R)}, v_R = γ_i(R)σ_i1_{q_i(R)} and (3.8), (3.1) give
 Σ_{R∈𝒱}t_k(R)^{1/2}λ_R ≤ CN for every k ∈ L. (3.10)
By (2.4) for E = E_R and t_i(R) ≤ 1, max_{k∈L}t_k(R)^{m−β_i} ≥ Π_{k∈L}t_k(R)^{β_k} ≥ c/a. So Σ_{R∈𝒱}λ_R ≤ Ca^{1/(2(m−β_i))}Σ_{k∈L}Σ_{R∈𝒱}t_k(R)^{1/2}λ_R, and (3.10) gives the first part of (3.4). For the second part take one R ∈ 𝒱, k ∈ L, and in Lemma 1 (one cube) u_R = σ_k1_{V_k(R)}, v_R = σ_i1_{q_i(R)}, f_l = σ_l1_R: |R|Π_l⟨σ_l⟩_R ≤ CNΠ_lσ_l(R)^{1/p_l}, that is a ≤ x_R ≤ CN. ∎

**3.6 Hidden cubes: the operator is large beside the slab.** Let k = M if i ≤ m, and k = 1 if i = M. Let T be the m-linear operator acting on the functions f_l, l ∈ L, for which ∫f_iT(f_l: l ∈ L) = Λ_1^{ik}(f⃗); so T = R_1^{(1)} if i = M, and −T is the adjoint of R_1^{(i)} in its i-th function if i ≤ m. Its kernel is 𝒦 = 𝒦_1^{ik}, with y = y_i as the variable of T(f_l: l ∈ L)(y). T is an m-linear Calderón–Zygmund operator, so it is bounded from L¹×…×L¹ to L^{1/m,∞} [GT, Theorem 1 and Section 2], and by duality
 ‖T(f_l: l ∈ L)‖_{L^{p_i′}(σ_i)} ≤ NΠ_{l∈L}‖f_l‖_{X_l}. (3.11)

**Lemma 10.** *The numbers ε_0, γ, θ, κ_0, η can be chosen, depending only on n, m, the p_l, κ_1, K_0, such that for every R ∈ ℋ there is a set H_R ⊂ E_R with |H_R| ≥ c|R|, y_1−z_1 ≥ cℓ(R) for y ∈ H_R, z ∈ q_i(R), and*
 |T(f_l: l ∈ L)| ≥ ½Π_{l∈L}⟨f_l⟩_R a.e. on H_R.
Proof. (The two distances d in this proof are taken from `constructor_A.md`, Lemma 6.) Let ℓ = ℓ(R), A = Π_{l∈L}⟨f_l⟩_R, S = {y ∈ R: |y_1−t_R| < ε_0ℓ}. The constants c_2, C_3, C_4 below depend only on n, m, κ_1, K_0. The parameters are chosen in the order δ_1, δ_2 (powers of 2), ε_0 ≤ δ_2/100, γ ≤ ε_0/4 (a power of 2), θ, κ_0, η; each is small enough depending on the previous ones. In particular 8δ_1 ≤ 1/36, δ_2 ≤ δ_1, θ ≤ κ_1δ_2^{n−1}/100, κ_0 ≤ θ/(2m), η ≤ γⁿ.
*A place where all f_l, l ∈ L, have mass.* Let d = δℓ, δ ∈ {δ_1,δ_2}. For a dyadic subcube Q ⊂ R of side d let W_l(Q) = ∫_Qf_l/∫_Rf_l. By (G1) the Q that meet R^∘ satisfy ΣW_l(Q) ≥ κ_1. Those Q that do not meet S are unions of cubes of 𝒢_{out}(R), so for them ΣW_l(Q) ≤ θ. As R is balanced, Σ_Q|W_l(Q)−W_{l′}(Q)| ≤ κ_0. Hence the sum of min_{l∈L}W_l(Q) over the Q that meet R^∘ and S is ≥ κ_1−θ−mκ_0 ≥ ½κ_1. There are at most 3δ^{−(n−1)} cubes Q that meet S. So there is one, Q_d, that meets R^∘ and S and has W_l(Q_d) ≥ κ_1δ^{n−1}/6 for all l ∈ L. As R∖S is covered by 𝒢_{out}(R),
 ∫_{Q_d∩S}f_l ≥ (κ_1δ^{n−1}/6−θ)∫_Rf_l ≥ (κ_1/12)δ^{n−1}∫_Rf_l for all l ∈ L. (3.12)
Let z be the centre of Q_d and G_d = {y: 4d ≤ y_1−t_R ≤ 5d, |y_j−z_j| ≤ d/2 for 2 ≤ j ≤ n}, |G_d| = dⁿ. Since |z_1−t_R| ≤ d, every y ∈ G_d has distance_∞ ≤ 8d from R^∘. So G_d ⊂ R^{∘∘} := {y ∈ R: dist_∞(y,ℝⁿ∖R) ≥ ℓ/36}, a cube.
*Decomposition.* For almost every y ∈ G_d we have T(f_l: l ∈ L)(y) = I(y)+I′(y)+V(y), where
 I = T(f_k1_S,f_l1_R (l ∈ L∖{k})), I′ = T(f_k1_{R∖S},f_l1_R (l ∈ L∖{k})), V(y) = ∫𝒦Π_{l∈L}f_l(y_l)dy_l over the set where at least one y_l ∉ R.
*I.* For y ∈ G_d and y_k ∈ S we have 3d ≤ (y−y_k)_1 ≤ 6d. So the integral I(y) = ∫𝒦… converges absolutely and I ≥ 0. Restrict all y_l to Q_d∩S, where ϱ ≤ Cd, and use (3.12): I(y) ≥ cd·d^{−mn−1}Π_{l∈L}(κ_1δ^{n−1}∫_Rf_l) ≥ c_2δ^{−m}A. On the other hand ϱ ≥ 3d, so I(y) ≤ Cd·d^{−mn−1}Π_{l∈L}∫_Rf_l ≤ C_3δ^{−mn}A.
*V.* Let y, y^∗ ∈ R^{∘∘}. If all y_l ∈ 2^{r+1}R and some y_l ∉ 2^rR, r ≥ 0, then ϱ ≥ c2^rℓ for all points between y and y^∗. By (2.5) and (G2) for the index i
 |V(y)−V(y^∗)| ≤ CℓΣ_{r≥0}(2^rℓ)^{−mn−1}Π_{l∈L}∫_{2^{r+1}R}f_l ≤ CΣ_r2^{−r}K_02^{(r+1)/2}A ≤ C_3A.
*Choice of the distance.* We may take C_3 ≥ max(1,c_2). Let c_2δ_1^{−m} ≥ 16C_3 and c_2δ_2^{−m} ≥ 8C_3δ_1^{−mn}. Let v be the value of V at the centre of R and U = C_3δ_1^{−mn}A ≥ 16C_3A. If |v| ≥ 2U, then on G_d, d = δ_1ℓ, |I+V| ≥ 2U−C_3A−U ≥ A. If |v| < 2U, then on G_d, d = δ_2ℓ, |I+V| ≥ 8U−2U−C_3A ≥ A. We fix this d.
*I′.* As R is hidden, ∫_{R∖S}f_k ≤ θ∫_Rf_k. By the weak type inequality |{y: |I′(y)| > ½A}| ≤ C(θΠ_{l∈L}∫_Rf_l/A)^{1/m} = C_4θ^{1/m}|R|.
Let H_R = {y ∈ G_d∩E_R: |I′(y)| ≤ ½A}. Then |H_R| ≥ (δ_2^n−C_4θ^{1/m}−η)|R| ≥ ½δ_2^n|R| for small θ, η, and |T(f_l: l ∈ L)| ≥ ½A a.e. on H_R. For y ∈ H_R, z ∈ q_i(R) we have y_1−z_1 ≥ 4d−γℓ ≥ 3d. ∎

*Proof of (3.5).* With the disjoint sets H_R of Lemma 10, (3.11) gives Σ_{R∈ℋ}(Π_{l∈L}⟨f_l⟩_R)^{p_i′}σ_i(H_R) ≤ 2^{p_i′}∫|T(f_l: l ∈ L)|^{p_i′}σ_i ≤ (2N)^{p_i′}. This is (A_i). (A_k) for k ≠ i follows from Lemma 7. Lemma 8 with I = {i} is (3.5). ∎

**3.7 End of the proof of Proposition 1.** By Lemma 9 and (3.3)–(3.5) for all ν with 2^ν ≤ K and all i,
 Σ_{R∈𝒮}λ_R ≤ CΣ_iΣ_{2^ν≤K}(1+N2^{νγ_2(i)}log(e+K)+N2^{ν/(2(m−β_i))}+N2^{ν/(m+1/p_i)}).
Here m+1/p_i ≥ m+μ; 2(m−β_i) = 2m−2+2/p_i ≥ m+1/p_i, because m ≥ 2; and γ_2(i) = max_{k≠i}1/(m+1/p_i+1/p_k) ≤ 1/(m+2μ) < 1/(m+μ), so K^{γ_2(i)}log(e+K) ≤ CK^{1/(m+μ)}. The sums over ν are geometric, N ≥ c (Lemma 4) and K ≥ 1. This gives the first inequality.
For the second one we use the bounds with N^{1/m} in (3.3), (3.5), and (3.4) with 2^ν ≤ CN; here N^{1/(2(m−β_i))} ≤ CN^{1/m}, because 2(m−β_i) ≥ m for m ≥ 2 and N ≥ c. There are at most C log(e+K) values of ν, and K ≤ CN^{(m+1)/m} by Lemma 4. ∎

By Lemma 6 (with 𝓑 the right sides, η fixed) Theorem 1(a) and the first part of (c) are proved; (d) is Lemma 4.

**Remark 3.1 (what was used).** Only the operators R_1^{(i)}, 1 ≤ i ≤ m, were used, in every dimension n ≥ 1. The loss K^{1/(m+μ)} comes from the hidden cubes alone; all other cubes give a smaller power of K.

---

## 4. Examples for the family (F1)

**Proposition 2.** *Let m ≥ 1, 1 < q_1,…,q_m < ∞, 1/P = Σ1/q_l < 1, r = mP. Let T_1,…,T_s be m-linear Calderón–Zygmund operators with the kernels K_a(y−y_1,…,y−y_m), K_a ∈ C¹(ℝ^{mn}∖{0}) homogeneous of degree −mn, and let K_a(u,…,u) = 0 for all a and some unit vector u ∈ ℝⁿ. For all large integers J there are weights w, σ_1,…,σ_m on ℝⁿ with w^{1/P}Πσ_l^{1/q_l′} = 1 and a 2-Carleson family 𝒮 such that*
 (i) cJ^{(m+1)−1/P} ≤ sup_Q⟨w⟩_Q^{1/P}Π_l⟨σ_l⟩_Q^{1/q_l′} ≤ CJ^{(m+1)−1/P};
 (ii) *the norms of T_1,…,T_s from ΠL^{q_l}(σ_l^{1−q_l}) to L^P(w) are ≤ CJ^m;* (iii) *the norm of A_{𝒮,m} between these spaces is ≥ cJ^{m+1}.*

*Proof of Theorem 1(b) and of the second part of (c).* Let n ≥ 2, let 1/p_{i_0} = μ, 1 ≤ i_0 ≤ M, and P = p_{i_0}′. The numbers p_l, l ≠ i_0, play the role of the q_l: Σ_{l≠i_0}1/p_l = 1−1/p_{i_0} = 1/P. The form Λ_1^{Mk}(f⃗) = ∫R_1^{(k)}(f_1,…,f_m)f_M is equal to ∫f_{i_0}T(f_l: l ≠ i_0), where T has the kernel 𝒦_1^{Mk}(y⃗), y = y_{i_0}. This is a C^∞ function, off 0, of the m differences y_{i_0}−y_l, l ≠ i_0, homogeneous of degree −mn. If all these differences are equal to e_2, then (y_M−y_k)_1 = 0, so the kernel vanishes. T is an m-linear Calderón–Zygmund operator [GT]. We apply Proposition 2 to these operators, k = 1,…,m, u = e_2, and put σ_{i_0} = w and σ_l (l ≠ i_0) as in the proposition. By duality ‖R_1^{(k)}‖ ≤ CJ^m and ‖A_{𝒮,m}‖ ≥ cJ^{m+1}, while K ≈ J^{m+1−1/P} = J^{m+μ}. So ‖A_{𝒮,m}‖ ≥ cJN_1 ≥ cK^{1/(m+μ)}N_1 and ‖A_{𝒮,m}‖ ≥ cN_1^{1+1/m}. ∎ (The original weights are w_l = σ_l^{1−p_l}, l ≤ m.)

For equal exponents and i_0 = M this is the example of [SL4, Section 6]. If p_{i_0} is one of p_1,…,p_m, the mass of v is concentrated in the core, and one of the σ_l has the peaks.

**4.1 The weights.** Let L_0 = ⌈C_2log₂J⌉ (C_2 large), ρ = 1/100, α = n+P/2, δ = J^{−2}, |·| the Euclidean norm, and
 σ_0 = 2^{Jn} for |x| ≤ 2^{−J}; σ_0 = max(J^{−1}|x|^{−n}, 2^{−Jn}|x|^{−2n}) for 2^{−J} < |x| ≤ 1; σ_0 = J^{−1} for |x| > 1; w_0 = σ_0^{1−r};
 a_i = 2^{−i}u, B_i = B(a_i,ρ2^{−i}), i ∈ 𝓘 = {2,…,J−L_0}; g(z) = (max(|z|,δ)/ρ)^{−α} for |z| ≤ ρ, g = 1 for |z| > ρ;
 on B_i, i ∈ 𝓘: w = w_0(x)g(2^i(x−a_i)), σ_l = σ_0(x)g(2^i(x−a_i))^{−1/(q_l−1)}; elsewhere w = w_0, σ_l = σ_0.
As Σ1/q_l′ = m−1/P = (r−1)/P and Σ_l(q_l′(q_l−1))^{−1} = Σ1/q_l = 1/P, we have w^{1/P}Πσ_l^{1/q_l′} = 1. Also σ_l ≤ σ_0.
Let A_l = {2^{−l−1} < |x| ≤ 2^{−l}} for 0 ≤ l < J, A_J = B(0,2^{−J}), A_{−1} = {|x| > 1}. σ_0 is radial, nonincreasing, and comparable to a constant on {2^{−l−4} ≤ |x| ≤ 2^{−l+3}}. For 0 ≤ l ≤ J let s_l = σ_0(A_l). Then
 s_l ≈ J^{−1}+2^{−(J−l)n}, Σ_{l=0}^Js_l ≤ C, w_0(A_l) ≈ s_l^{1−r}2^{−lnr}, s_l ≤ C/J for l ≤ J−L_0+5. (4.1)
∫_{|z|≤ρ}g ≈ δ^{n−α} = J^P and ∫_{|z|≤ρ}|z|^Pg ≤ C, because n < α < n+P. On B(a_i,2^{−i−1}), i ∈ 𝓘, w_0 ≈ J^{r−1}2^{−in(r−1)}. So
 w(B_i) ≈ J^{P+r−1}2^{−inr}, ∫_{B_i}(2^i|x−a_i|)^Pw ≤ CJ^{r−1}2^{−inr}. (4.2)

**4.2 The characteristic.** For a cube Q with side s let k(Q) = ⟨w⟩_QΠ⟨σ_l⟩_Q^{P/q_l′}. (a) *w_0, σ_0 in place of w, σ_l:* k(Q) ≤ CJ^{r−1}. If dist(0,Q) ≥ s or s ≤ 2^{−J}, σ_0 is comparable to a constant on Q. Otherwise Q ⊂ B(0,Cs), ⟨σ_0⟩_Q ≤ C min(s,1)^{−n}, and since σ_0 ≥ cJ^{−1}max(1,|x|^{−n}) for |x| ≥ 2^{−J}, ⟨w_0⟩_Q ≤ CJ^{r−1}min(s,1)^{n(r−1)}. (b) *g, g^{−1/(q_l−1)} in place of w, σ_l:* k(Q) ≤ CJ^P. If dist(0,Q) ≥ s or s ≤ δ, g is comparable to a constant on Q. Otherwise ⟨g⟩_Q ≤ C(1+J^Ps^{−n}), Π_l⟨g^{−1/(q_l−1)}⟩_Q^{P/q_l′} ≤ sup_Qg^{−1} ≤ C min(1,s^α), and α > n. (c) *Generally.* If Q meets no B_i, use (a). If Q meets some B_i with s ≤ ρ2^{−i}/√n, then Q ⊂ B(a_i,2^{−i−1}) meets no other B_{i′}, σ_0 is comparable to a constant on Q, and (b) gives k(Q) ≤ CJ^P. Otherwise let i_1 be the smallest i with Q∩B_i ≠ ∅. Then 2^{−i_1} ≤ Cs, Q ⊂ B(0,Cs), and by (4.2)
 w(Q) ≤ w_0(B(0,Cs))+Σ_{i≥i_1}w(B_i) ≤ CJ^{P+r−1}min(s,1)^{n(r−1)}sⁿ, ⟨σ_l⟩_Q ≤ ⟨σ_0⟩_Q ≤ C min(s,1)^{−n}.
So k(Q) ≤ CJ^{P+r−1} for all Q. For Q = [−1,1]ⁿ, k(Q) ≥ cw(B_2)Πσ_l(A_J)^{P/q_l′} ≥ cJ^{P+r−1}. As (P+r−1)/P = m+1−1/P, this is (i).

**4.3 The sparse operator.** The dyadic lattice 𝒟 = {standard dyadic cubes}−x_0, all coordinates of x_0 equal to 2^{10}/3, has the property that in every cube of 𝒟 with side ≤ 2^{10} that contains 0 the distance of 0 from the boundary is at least a third of the side (the fractional part of 2^{10+k}/3 is ⅓ or ⅔ for k ≥ −10; [SL3, 3.4]). Let R_i ∈ 𝒟, 0 ∈ R_i, ℓ(R_i) = 2^{3−i}, i ∈ 𝓘; then B_i ⊂ B(0,2·2^{−i}) ⊂ R_i. 𝒮 = {R_i} is 2-Carleson. For f_l = σ_l1_{B(0,1)} the norm in L^{q_l}(σ_l^{1−q_l}) is σ_l(B(0,1))^{1/q_l} ≤ C, and ⟨f_l⟩_{R_i} ≥ |R_i|^{−1}σ_l(A_J) ≥ c2^{in}. So A_{𝒮,m}(f_1,…,f_m) ≥ c2^{imn} on B_i, and by (4.2) (mnP = nr) ∫A_{𝒮,m}(f_1,…,f_m)^Pw ≥ cΣ_{i∈𝓘}2^{inr}J^{P+r−1}2^{−inr} ≥ cJ^{P+r} = cJ^{(m+1)P}. This is (iii).

**4.4 The operators.** Let T be one of the T_a, K its kernel, Y_j = L^{q_j}(σ_j^{1−q_j}), ‖f_j‖_{Y_j} = 1, f_j bounded with bounded support, a_l^{(j)} = ‖f_j1_{A_l}‖_{Y_j}. Hölder's inequality and σ_j ≤ σ_0 give, with ∫_{|x|>1}σ_0|x|^{−nq_j′}dx ≤ C/J,
 ∫_{A_l}|f_j| ≤ Cs_l^{1/q_j′}a_l^{(j)} (0 ≤ l ≤ J), ∫_{B(0,1)}|f_j| ≤ C, ∫_{|x|>1}|f_j||x|^{−n}dx ≤ CJ^{−1/q_j′}a_{−1}^{(j)}. (4.3)
We show ∫|T(f_1,…,f_m)|^Pw ≤ CJ^{mP}. In all estimates below we use: if y and the y_j are such that |y−y_j| ≥ c max(2^{−k},|y_j|) for at least one j, |y| ≈ 2^{−k}, then |(y−y_1,…,y−y_m)| ≥ c max(2^{−k},|y_1|,…,|y_m|) and |K| ≤ CΠ_jmax(2^{−k},|y_j|)^{−n}.
*A. Output off the peaks.* There w = w_0. Since σ_j ≤ σ_0, ‖f_j‖_{L^{q_j}(σ_0^{1−q_j})} ≤ 1.
Let y ∈ A_k, 0 ≤ k ≤ J, A_k^∗ = {2^{−k−3} ≤ |x| ≤ 2^{−k+2}} for k < J, A_J^∗ = B(0,2^{−J+2}). On A_k^∗ σ_0 is comparable to a constant. So the boundedness of T from ΠL^{q_j}(dx) to L^P(dx) bounds the contribution of the functions f_j1_{A_k^∗} to ∫_{A_k}|T(f⃗)|^Pw_0 by CΠ_j‖f_j1_{A_k^∗}‖^P (norms in L^{q_j}(σ_0^{1−q_j}); the constants cancel because Σ1/q_j′ = (r−1)/P). By Hölder's inequality with the exponents q_j/P the sum over k is ≤ C. In all other terms some y_j ∉ A_k^∗, so they are at most CΠ_jU_k^{(j)} with
 U_k^{(j)} = 2^{kn}∫_{|x|≤2^{−k+2}}|f_j|+∫_{|x|>2^{−k+2}}|f_j||x|^{−n}dx ≤ C2^{kn}
by (4.3). By (4.1) they contribute at most CΣ_{k=0}^Jw_0(A_k)2^{knmP} ≤ CΣ_ks_k^{1−r} ≤ CJ·J^{r−1} = CJ^{mP}.
Let |y| > 1; w_0 = J^{r−1} there. The functions f_j1_{|x|>1/2} are treated as before (σ_0 ≈ J^{−1} for |x| > ½). In the other terms the functions with j ∈ 𝒜 ≠ ∅ are restricted to |x| ≤ ½. Then |K| ≤ C(|y|+Σ|y_j|)^{−mn}, and the term is ≤ CΠ_{j∈𝒜}|y|^{−n}·Π_{j∉𝒜}V_j(y), V_j(y) = ∫_{|x|>1/2}|f_j(x)|(|y|+|x|)^{−n}dx. By Hardy's inequality ‖V_j‖_{L^{q_j}(dy)} ≤ C‖f_j1_{|x|>1/2}‖_{L^{q_j}(dx)} ≤ CJ^{−1/q_j′} ≤ C, and |y|^{−n} ∈ L^{q_j}(|y| > 1). By Hölder's inequality the contribution is ≤ CJ^{r−1} ≤ CJ^{mP}.
*B. Output on B_i, i ∈ 𝓘.* Let B_i^∗ = B(a_i,2^{−i−2}); these balls are disjoint, and B_i^∗ meets no other B_{i′}. Split f_j = f_j′+f_j″+f_j‴, f_j′ = f_j1_{B_i^∗}, f_j″ = f_j1_{|x|≤2^{−i−4}}.
*B1. All functions f_j′.* On B_i^∗ the weights w and σ_j are comparable to constant multiples of G = g(2^i(·−a_i)) and G^{−1/(q_j−1)}, and the constants cancel as in A. We claim ∫_{B_i}|T(f_1′,…,f_m′)|^Pw ≤ CJ^PΠ_j‖f_j′‖_{Y_j}^P. By dilation and translation we may replace B_i^∗, B_i, w, Y_j by B(0,¼), B(0,ρ), g, L^{q_j}(g). Let 2^{−l_0} ≈ δ, F_l = {2^{−l−1} < |z| ≤ 2^{−l}} for 2 ≤ l < l_0, F_{l_0} = B(0,2^{−l_0}); so g ≈ 2^{lα} on F_l. By Hölder's inequality ∫_{F_l}|h| ≤ C2^{−l(n/q_j′+α/q_j)}‖h1_{F_l}‖_{L^{q_j}(g)}. For the output on F_k the terms in which all functions are restricted to the F_l, |l−k| ≤ 2, are estimated without weights, as in A. The others are ≤ CΠ_jU_k(h_j), where for ‖h‖_{L^{q_j}(g)} ≤ 1
 U_k(h) = Σ_l min(2^{kn},2^{ln})∫_{F_l}|h| ≤ CΣ_{l≤k}2^{−l(α−n)/q_j}+C2^{kn}Σ_{l>k}2^{−l(n/q_j′+α/q_j)} ≤ C,
because α > n; and ∫_{B(0,ρ)}g ≤ CJ^P. This proves the claim. By Hölder's inequality the sum over i is ≤ CJ^P ≤ CJ^{mP}.
*B2. Terms with f_j′ or f_j‴ for j ∈ 𝒜 ≠ ∅, f_j″ for j ∉ 𝒜, not all of them f_j′.* For y ∈ B_i at least one y_j satisfies |y−y_j| ≥ c2^{−i}, so |K| ≤ CΠ_jmax(2^{−i},|y_j|)^{−n}. For j ∈ 𝒜 only |y_j| > 2^{−i−4} matters; by (4.3) and s_l ≤ C/J for l ≤ i+4 the j-th factor is at most C2^{in}J^{−1/q_j′}ã_i^{(j)}, ã_i^{(j)} = Σ_{−1≤l≤i+4}2^{−n(i−max(l,0))}a_l^{(j)}, and ‖ã^{(j)}‖_{ℓ^{q_j}} ≤ C. For j ∉ 𝒜 it is ≤ C2^{in}. By (4.2) and Hölder's inequality (at most J values of i) the sum over i of the P-th powers of the norms is at most
 CJ^{P+r−1}Π_{j∈𝒜}J^{−P/q_j′}·Σ_{i∈𝓘}Π_{j∈𝒜}(ã_i^{(j)})^P ≤ CJ^{P+r−1−Σ_𝒜P/q_j′+1−Σ_𝒜P/q_j} = CJ^{P+r−|𝒜|P} ≤ CJ^{mP}.
*B3. All functions f_j″.* Here K(a_i,…,a_i) = 2^{imn}K(u,…,u) = 0 is used: for y ∈ B_i, |y_j| ≤ 2^{−i−4} we have |K(y−y_1,…,y−y_m)| ≤ C2^{i(mn+1)}(|y−a_i|+Σ_j|y_j|), because the segment between the two arguments has distance ≥ c2^{−i} from 0. So
 |T(f_1″,…,f_m″)(y)| ≤ C2^{imn}(2^i|y−a_i|+Σ_kG_{k,i}), G_{k,i} = 2^i∫_{|x|≤2^{−i−4}}|x||f_k|dx ≤ CΣ_{l≥i+4}2^{−(l−i)}s_l^{1/q_k′}a_l^{(k)}.
First term: by (4.2) Σ_i∫_{B_i}2^{inr}(2^i|y−a_i|)^Pw ≤ CJ·J^{r−1} = CJ^{mP}. Second term: by (4.1) s_l^{1/q_k′} ≤ C(J^{−1/q_k′}+2^{−(J−l)n/q_k′}); so G_{k,i} ≤ CJ^{−1/q_k′}â_i+C2^{−κ(J−i)} with â_i = Σ_{l≥i}2^{−(l−i)}a_l^{(k)}, ‖â‖_{ℓ^{q_k}} ≤ C, and some κ > 0 that depends on n and the q_l. Hence Σ_{i∈𝓘}w(B_i)2^{inr}G_{k,i}^P is at most
 CJ^{P+r−1}(J^{−P/q_k′}Σ_iâ_i^P+Σ_{i≤J−L_0}2^{−κP(J−i)}) ≤ CJ^{P+r−1−P/q_k′+1−P/q_k}+CJ^{P+r−1}2^{−κPL_0} ≤ CJ^{mP}, if C_2 ≥ 1/κ.
A and B prove (ii). ∎

---

## 5. All components R_j^{(i)} (family (F2))

Let p_{min} = min(p′,p_1,…,p_m), β_{min} = 1−1/p_{min}, μ as before, N = N_2(w⃗), and
 ψ = min(m+2β_{min}, 2(m−1+μ)).

**5.1 Split cubes.** Let 0 < θ_1 < ½ and let ς be a negative power of 2. A cube R is *concentrated* if there is a cube Q with ℓ(Q) = ςℓ(R) and σ_l(R∩Q) ≥ (1−θ_1)σ_l(R) for all l = 1,…,M; otherwise it is *split*.

**Lemma 11.** *For θ_1 = ¼ there is ς, depending only on n and the p_l, with the following property. Let 0 < η ≤ ½, 𝓑 > 0, and suppose that Σ_{R∈𝒮}λ_R ≤ 𝓑Π‖f_l‖_{X_l} for all bounded f_l ≥ 0 with bounded support and all finite η-thin families 𝒮 of split cubes on which all ∫_Rf_l > 0. Then ‖A_{𝒮,m}‖ ≤ C(η)𝓑 for all Λ-Carleson 𝒮.*
Proof. Let 𝒮 ⊂ 𝒟 be finite and ½-thin, f_l = g_lσ_l ≥ 0, ‖f_l‖_{X_l} = 1, ∫_Rf_l > 0 for R ∈ 𝒮 (other cubes do not matter). Let ℱ_l, γ_l(R) be as in 3.1 for this 𝒮, and φ_l = (Σ_{F∈ℱ_l}⟨g_l⟩_F²1_F)^{1/2}, f̄_l = φ_lσ_l. By Lemma 2, ‖f̄_l‖_{X_l} ≤ C, and φ_l ≥ γ_l(R) on R. Let R ∈ 𝒮 be concentrated in Q = Q_R, and let Q_R′ ⊃ Q_R be a cube of one of 3ⁿ lattices, ℓ(Q_R′) ≤ 6ςℓ(R). Then
 λ_R ≤ 2^M|R|^{−m}Πγ_l(R)σ_l(R) ≤ C|R|^{−m}Π_l∫_{Q_R′}f̄_l ≤ Cς^{nm}|Q_R′|Π_l⟨f̄_l⟩_{Q_R′}.
A cube P is Q_R′ for at most C cubes R. The cubes Q_R′ of one lattice 𝒟^β form a C-Carleson family, with C independent of ς: let P_0 ∈ 𝒟^β. The R with Q_R′ ⊂ P_0 and ℓ(R) ≤ ℓ(P_0) lie in 5P_0, so their Q_R′ have total measure ≤ C|P_0|. If ℓ(R) > ℓ(P_0), then R meets P_0; there are at most C such R of each size, |Q_R′| ≤ (6ςℓ(R))ⁿ, and ςℓ(R) ≤ ℓ(Q_R′) ≤ ℓ(P_0); the sum of these |Q_R′| is a geometric sum ≤ C|P_0|. So the sum of λ_R over the concentrated R is ≤ C_1ς^{nm}𝔸, C_1 independent of ς. The split cubes of 𝒮 form at most 2/η+1 η-thin families. Hence 𝔸 ≤ C_1ς^{nm}𝔸+C(η)𝓑. Take ς with C_1ς^{nm} ≤ ½; 𝔸 < ∞. ∎

> **Theorem 2 (family (F2)).** (a) Let n ≥ 1. For all w⃗ with [w⃗] < ∞ and all Λ-Carleson 𝒮
> ‖A_{𝒮,m}‖ ≤ C(log(e+[w⃗]))^m[w⃗]^{1/(pψ)}N_2(w⃗).
> (b) Let n ≥ 1 and p_{min} ≤ 2. There are w⃗_J, [w⃗_J] → ∞, and 2-Carleson 𝒮_J with
> ‖A_{𝒮_J,m}‖ ≥ c(log(e+[w⃗_J]))^{−1}[w⃗_J]^{1/(p(m+2β_{min}))}N_2(w⃗_J) and ‖A_{𝒮_J,m}‖ ≥ cN_2(w⃗_J)^{1+1/(m+1)}(log(e+N_2(w⃗_J)))^{−C}.
> (c) So if p_{min} ≤ 2 and m ≥ 2(β_{min}+1−μ), in particular if p_{min} ≤ 2 and m ≥ 3, the infimum γ_2 of the γ with ‖A_{𝒮,m}‖ ≤ C[w⃗]^γN_2(w⃗) (all w⃗, all Λ-Carleson 𝒮) is
> γ_2 = 1/(p(m+2β_{min})). For p ≥ 2 this is 1/(mp+2).

If p ≥ 2, then p_i > p ≥ 2 ≥ p′, so p_{min} = p′, β_{min} = 1/p. If p_{min} ≤ 2 and m ≥ 3, then β_{min} ≤ ½ and 2(β_{min}+1−μ) < 3 ≤ m. So for m ≥ 3 and p ≥ 2 different weights lose exactly the same power as equal weights ([A, Theorem 2]: 1/(mp+2)). For m = 2 the condition in (c) is never satisfied (β_{min}+β_{max} = 2−β_{mid} > 1), and there is a gap: for m = 2, p_1 = p_2 = 4, p = 2 Theorem 2 gives 1/6 ≤ γ_2 ≤ 1/5. For m = 2 and n = 1 the exact exponent is found in Section 6 for all p_1, p_2; in this case it is 1/6. For p_{min} > 2 and all n, m examples are given in 6.5.

**5.2 Proof of Theorem 2(a).** By Lemma 11 we may consider a finite η-thin family 𝒮 of split cubes (θ_1 = ¼, ς fixed) and f_l = g_lσ_l ≥ 0 with ‖f_l‖_{X_l} = 1. We use ℱ_l, π_l, γ_l, k-spread families, (3.1), (3.2), the classes 𝒮_{ν,i}, 𝒮^∗_{ν,i} and Lemma 9 of Section 3; they do not depend on the family of operators. 𝒢(R) is the grid of side γℓ(R), γ = 2^{−s}, q_k(R) as in 3.1, η ≤ γⁿ. Lemma 1 will be used for all coordinates j = 1,…,n.

*What will be shown.* Let a = 2^ν ≤ K. For ∅ ≠ I ⊂ {1,…,M} we call 𝓡 ⊂ 𝒮 an I-family if a ≤ x_R < 2a for R ∈ 𝓡 and 𝓡 is k-spread for every k ∈ I. *For every I-family 𝓡*
 Σ_{R∈𝓡}λ_R ≤ C(log(e+K))^{M−|I|}(1+Na^{1/ψ}). (5.1)
For 𝓡 = 𝒮^∗_{ν,i}, I = {i}, Lemma 9 and the sum over i and over 2^ν ≤ K give Σ_{R∈𝒮}λ_R ≤ C(log(e+K))^mNK^{1/ψ}(the terms 1 are absorbed by N ≥ c, Lemma 4). This is (a), because K = [w⃗]^{1/p}. (5.1) is proved by induction on |L|, L = {1,…,M}∖I, beginning with L = ∅.

*Types.* Fix I, 𝓡 and i ∈ I. For R ∈ 𝓡 let c_R be the centre of q_i(R), let Q_R be the cube with centre c_R and side ςℓ(R)/2, and Q_R^1 the concentric cube whose side is the largest odd multiple of γℓ(R) that is ≤ ςℓ(R)/8 (γ ≤ ς/100). So R∩Q_R^1 is a union of cubes of 𝒢(R). For l ≠ i let o_l(R) = σ_l(R∖Q_R^1)/σ_l(R). Choose numbers ¼ = θ^{(0)} > θ^{(1)} > … > θ^{(M)} > 0, θ^{(h)} = ½θ^{(h−1)}. Since there are only m numbers o_l(R), l ≠ i, for some h = h(R) ∈ {1,…,M} none of them lies in (θ^{(h)},θ^{(h−1)}]. We split 𝓡 according to h and call l ≠ i *near* (for R) if o_l(R) ≤ θ^{(h)}, and *far* if o_l(R) > θ^{(h−1)}.
We say that k and k′ *see each other* in R if there are a coordinate j, a sign ς′ and sets U, U′ ⊂ R with ς′(y−z)_j ≥ c_0ℓ(R) for y ∈ U, z ∈ U′ and σ_k(U) ≥ c_0σ_k(R), σ_{k′}(U′) ≥ c_0σ_{k′}(R); c_0 = c_0(n,m,ς,γ) > 0.
(i) *If l is far, then i and l see each other:* every point of R∖Q_R^1 has distance_∞ ≥ ςℓ(R)/20 from c_R; so a part of R∖Q_R^1 with at least the (2n)-th part of its σ_l-mass lies in {ς′(y−c_R)_j ≥ ςℓ(R)/20} for some j, ς′; take U′ = q_i(R) and γ small.
(ii) *If all l ≠ i are near, then i and l see each other for every l ≠ i:* if σ_i(R∖Q_R) ≤ ¼σ_i(R), then R would be concentrated, since all other σ_l(R∖Q_R) ≤ o_l(R)σ_l(R) ≤ ¼σ_l(R). So σ_i(R∖Q_R) > ¼σ_i(R), while σ_l(R∩Q_R^1) ≥ ¾σ_l(R), and points of R∖Q_R and of Q_R^1 have distance_∞ ≥ ςℓ(R)/8 in some coordinate.
Hence one of the following holds for R.
 (α) Some k ∈ I∖{i} and i see each other. (By (i), (ii) this is so if some k ∈ I∖{i} is far, or if all l ≠ i are near and |I| ≥ 2.)
 (β) (α) does not hold, and i and l see each other for all l ∈ L. (This is so if all l ∈ L are far, or all l ≠ i are near and I = {i}.)
 (γ) Neither (α) nor (β). Then all k ∈ I∖{i} are near, some l ∈ L is far, and some l′ ∈ L is near.
By splitting 𝓡 into boundedly many parts we may assume that all R ∈ 𝓡 have the same type, with the same k in (α), the same l, l′ in (γ), and the same coordinates j. If 𝓡 ≠ ∅ is of type (α) or (β) and L ≠ ∅ or |I| ≥ 2, Lemma 1 for one cube with u_R = σ_k1_U, v_R = σ_{k′}1_{U′}, f_l = σ_l1_R gives a ≤ x_R ≤ CN, as in 3.5.

*Type (α).* Lemma 1 (places k, i) with u_R = γ_k(R)σ_k1_U, v_R = γ_i(R)σ_i1_{U′} and (3.1) for k and for i give Σλ_R ≤ CN. This settles the case L = ∅: then every R is of type (α) (|I| = M ≥ 2; types (β), (γ) need L ≠ ∅).

*Type (β).* Let H_R ⊂ E_R consist of the points y with |y_1−(z_k)_1| ≥ ℓ(R)/(8M) for all k ∈ I, z_k the centre of q_k(R), and with fixed signs of y_1−(z_k)_1, k ∈ I. For a suitable choice of the signs |H_R| ≥ 2^{−M−1}|R| (η ≤ ¼). Let t_k(R) = σ_k(H_R)/σ_k(R).
For l ∈ L: Σ_Rt_l(R)^{1/2}λ_R ≤ CN. This is proved as (3.10): (3.8) holds with H_R in place of E_R (only the disjointness of these subsets of R was used), and Lemma 1 is applied to the places l, i with u_R = t_l(R)^{1/2}γ_l(R)σ_l1_U, v_R = γ_i(R)σ_i1_{U′}.
For k ∈ I, if |I| ≥ 2: Σ_Rt_k(R)^{β_k}λ_R ≤ CN. Indeed let k′ ∈ I∖{k}; Lemma 7 with k′ in the place of i gives (A_k), and the claim follows as in the proof of Lemma 8(ii).
Let τ_R be the largest of the numbers t_l^{1/2}, l ∈ L, and (if |I| ≥ 2) t_k^{β_k}, k ∈ I. By (2.4) c/a ≤ Πt_k(R)^{β_k} ≤ τ_R^e with e = |I|+2Σ_{l∈L}β_l if |I| ≥ 2 and e = 2Σ_{l∈L}β_l = 2(m−β_i) if I = {i} (then we use t_i ≤ 1). So Σλ_R ≤ CNa^{1/e}. In the first case e = M+Σ_{l∈L}(2β_l−1) = m+1+Σ_{l∈L}(1−2/p_l). As Σ1/p_l = 1 and L ≠ ∅, this is ≥ m+2−2/p_{min} = m+2β_{min}: if p_{min} ≥ 2 all terms are ≥ 0; if p_{min} < 2 only one of the p_l is < 2, all other terms are ≥ 0. In the second case 2(m−β_i) = 2(m−1+1/p_i) ≥ 2(m−1+μ). So e ≥ ψ.

*Type (γ).* As l is far and l′ is near, |o_l(R)−o_{l′}(R)| ≥ θ^{(h−1)}−θ^{(h)} ≥ θ^{(M)}. R∩Q_R^1 is a union of cubes of 𝒢(R); so the probability vectors (σ_l(q)/σ_l(R))_q and (σ_{l′}(q)/σ_{l′}(R))_q on 𝒢(R) have a distance ≥ κ_0 := θ^{(M)} in ℓ¹. Here |L| ≥ 2. For R ∈ 𝓡 let Π(R) be the smallest cube of ∪_{k∈L}ℱ_k that contains R; 𝓡(Q) = {R ∈ 𝓡: Π(R) = Q}, and 𝓡_g(Q) is the set of the R ∈ 𝓡(Q) that are strictly contained in exactly g cubes of 𝓡(Q). With Ξ(R) = Π_{k∈L}σ_k(R)^{1/|L|} we get as in 3.4
 Σ_{R∈𝓡_{g+1}(Q),R⊂R_0}Ξ(R) ≤ Σ_{q∈𝒢(R_0)}Ξ(q) ≤ (1−κ_0²/8)^{2/|L|}Ξ(R_0) for R_0 ∈ 𝓡_g(Q)
(Hölder's inequality with (P_lP_{l′})^{1/2} to the power 2/|L| and the other |L|−2 vectors to the power 1/|L|), hence Σ_{R∈𝓡_g(Q)}Ξ(R) ≤ ϱ_0^gΞ(Q) with ϱ_0 < 1. Let κ_L = Σ_{k∈L}1/p_k. As in the proof of Lemma 3,
 (Σ_{R∈𝓡_g(Q)}Π_{k∈L}(σ_k(R)/σ_k(Q))^{1/(κ_Lp_k)})^{κ_L} ≤ Cϱ_1^g, ϱ_1 < 1.
*Small g.* For k ∈ L let 𝓡_{g,k} be the set of the R ∈ 𝓡 with R ∈ 𝓡_g(Π(R)) for which k is the smallest index in L with Π(R) ∈ ℱ_k. As in 3.4, 𝓡_{g,k} is k-spread, so it is an (I∪{k})-family. By the induction hypothesis Σ_{R∈𝓡_{g,k}}λ_R ≤ C(log(e+K))^{M−|I|−1}(1+Na^{1/ψ}).
*Large g.* For R ∈ 𝓡(Q) and k ∈ L, γ_k(R) = γ_k(Q). By (2.2) and Hölder's inequality (Σ_{k∈I}1/p_k+κ_L = 1)
 Σ_{R∈𝓡_g(Q)}λ_R ≤ CaΠ_{k∈I}(Σ_{R∈𝓡(Q)}γ_k(R)^{p_k}σ_k(R))^{1/p_k}·ϱ_1^gΠ_{k∈L}γ_k(Q)σ_k(Q)^{1/p_k}.
We sum over Q with Hölder's inequality, (3.1) for k ∈ I and (2.7) for k ∈ L: the result is ≤ CK^{C_5}ϱ_1^g, C_5 = 1+Σ_k1/(p_kβ_k). So the g > C_6log(e+K) contribute at most C, and there are at most C log(e+K) other values of g. This proves (5.1) for 𝓡. ∎

*Remark.* For the norm of A_{𝒮,m} as a power of N_2 the proof gives ‖A_{𝒮,m}‖ ≤ CN_2^{1+1/ψ}(log(e+N_2))^{m+1}, since a ≤ CN in the types (α), (β). This is not sharp in general; for equal weights and p ≥ 2 the power is 1+1/(m+1) ([A, Theorem 2]).

**5.3 The example for Theorem 2(b).** (The tree, the weight w_0 and the cancellation are those of [A, Section 7]; new are the different exponents and the different peaks.)

**Proposition 3.** *Let m ≥ 1, 1 < q_1,…,q_m < ∞, 1/P = Σ1/q_l, P ≥ 2, r = mP. Let T_1,…,T_s be m-linear Calderón–Zygmund operators with the kernels K_a(y−y_1,…,y−y_m), K_a ∈ C¹(ℝ^{mn}∖{0}) homogeneous of degree −mn, and K_a(−e,…,−e) = −K_a(e,…,e) for all a and some unit vector e. For all large integers J there are weights w, σ_1,…,σ_m with w^{1/P}Πσ_j^{1/q_j′} = 1 and a 2-Carleson family 𝒮 such that, with L = ⌈C_2log₂J⌉ and χ = J^{1/2},*
 (i) c(JL)^{1/P}χ^m ≤ sup_Q⟨w⟩_Q^{1/P}Π⟨σ_j⟩_Q^{1/q_j′} ≤ C(JL)^{1/P}χ^m; (ii) *the norms of T_1,…,T_s from ΠL^{q_j}(σ_j^{1−q_j}) to L^P(w) are ≤ CJLχ^{m−1};* (iii) *the norm of A_{𝒮,m} is ≥ cJL^{1/P}χ^m.*

*Proof of Theorem 2(b).* Let 1/p_{j_0} = 1/p_{min} ≥ ½ and P = p_{j_0}′ ≥ 2, so 1/P = β_{min}. As in Section 4 we regard the forms Λ_j^{Mk}, 1 ≤ k ≤ m, 1 ≤ j ≤ n, as m-linear operators acting on the f_l, l ≠ j_0, with the variable y = y_{j_0}. Their kernels are functions of the differences y_{j_0}−y_l, homogeneous of degree −mn, C^∞ off 0, and odd: the numerator (y_M−y_k)_j is odd and B is even. We apply Proposition 3 with {q_l} = {p_l: l ≠ j_0}, σ_{j_0} = w and an arbitrary e. Then N_2 ≤ CJLχ^{m−1}, K ≈ (JL)^{1/P}χ^m = L^{1/P}χ^{m+2/P}, and
 ‖A_{𝒮,m}‖ ≥ cJL^{1/P}χ^m ≥ cL^{1/P−1}χN_2 ≥ cL^{1/P−1}(K/L^{1/P})^{1/(m+2/P)}N_2 ≥ cL^{−1}K^{1/(m+2β_{min})}N_2,
because (1/P)/(m+2/P) ≤ 1/P. As L ≤ C log(e+K), this is the first inequality. Also ‖A_{𝒮,m}‖ ≥ cL^{1/P}χ^{m+2} ≥ c(N_2/L)^{(m+2)/(m+1)}; if N_2 ≥ χ, then L ≤ C log(e+N_2), and if N_2 < χ, then N_2^{(m+2)/(m+1)} ≤ χ² ≤ C‖A_{𝒮,m}‖. This is the second inequality. ∎

*The tree.* λ = 2^{−L}, ℓ_k = λ^k; 𝒞_k = {+1,−1}^k, |I| = k for I ∈ 𝒞_k, 0 ≤ k ≤ J; c_∅ = 0, c_{Iς} = c_I+ς(ℓ_k/4)e for I ∈ 𝒞_k, ς = ±1; D_I = B(c_I,ℓ_k/2). So D_{I±} ⊂ D_I, dist(D_{I+},D_{I−}) ≥ ℓ_k/4. For k < J let Z_I = D_I∖(D_{I+}∪D_{I−}), d_I(x) = min_±|x−c_{I±}|; ½λℓ_k ≤ d_I ≤ ℓ_k on Z_I. Let
 w_0 = (JL)^{−1}2^{−k}d_I^{−n} on Z_I, k = |I| ≤ J−2; w_0 = 2^{−k}max((JL)^{−1}d_I^{−n},(½λℓ_k)ⁿd_I^{−2n}) on Z_I, k = |I| = J−1;
 w_0 = 2^{−J+1}(ℓ_J/2)^{−n} on D_I, |I| = J (the core); w_0 = (JL)^{−1} off D_∅; σ_0 = w_0^{−1/(r−1)}.
*The peaks.* 𝒫 = {I: |I| ≤ J−2}, ρ = 1/100, B_I = B(c_I,ρℓ_k), k = |I|; δ = χ^{−4}, g_j(z) = (max(|z|,δ)/ρ)^{−n−q_j′/4} for |z| ≤ ρ, g_j = 1 for |z| > ρ, h = Π_jg_j^{−P/q_j′}. On B_I, I ∈ 𝒫, let σ_j = σ_0(x)g_j((x−c_I)/ℓ_k), w = w_0(x)h((x−c_I)/ℓ_k); elsewhere σ_j = σ_0, w = w_0. Since Σ1/q_j′ = m−1/P = (r−1)/P, w^{1/P}Πσ_j^{1/q_j′} = 1. Moreover w ≤ w_0, σ_j ≥ σ_0, and for |z| ≤ ρ
 h(z) = (max(|z|,δ)/ρ)^{n(r−1)+r/4}, ∫_{|z|≤ρ}g_j ≈ δ^{−q_j′/4} = χ^{q_j′}, ∫_{|z|≤ρ}|z|^{q_j′}g_j ≤ C. (5.2)
By construction w(c_{I+}+v) = w(c_{I−}+v) for |v| ≤ ℓ_{k+1}/2, so w(D_{I+}) = w(D_{I−}) for |I| < J. As ∫_{½λℓ_k≤|v|≤ℓ_k}|v|^{−n}dv ≤ CL, w_0(Z_I) ≤ C2^{−|I|}/J for |I| ≤ J−2, w_0(Z_I) ≤ C2^{−J} for |I| = J−1; w = w_0 on the core, and the core has mass ≈ 1, equally distributed. So w(D_I) ≈ w_0(D_I) ≈ 2^{−|I|}.
Let e_j = 1/((r−1)q_j′); so Σ_je_j = 1/P. On B(c_I,2ρℓ_k), I ∈ 𝒫, σ_0 ≈ ((JL)2^kℓ_kⁿ)^{1/(r−1)}; as n/(r−1)+n = nr/(r−1), (5.2) gives
 σ_j(B_I)^{1/q_j′} ≈ (JL)^{e_j}2^{ke_j}ℓ_k^{nre_j}χ, (∫_{B_I}(|x−c_I|/ℓ_k)^{q_j′}σ_j)^{1/q_j′} ≤ C(JL)^{e_j}2^{ke_j}ℓ_k^{nre_j}. (5.3)
Note Σ_jnre_j = nr/P = mn.
*Nodes.* The nodes are the balls D_I, 0 ≤ |I| ≤ J, and D_{I,ς,b} = B(c_{Iς},2^{−b}ℓ_k), |I| = k < J, ς = ±1, 3 ≤ b ≤ L. So D_I ⊃ D_{I,ς,3} ⊃ … ⊃ D_{I,ς,L} ⊃ D_{Iς}. D_ν is the ball of the node ν, ϱ_ν its radius, k(ν) = |I|; E_ν is D_ν without the balls of its children, and E_ν^* is the union of E_ν and the sets E of the parent and the children of ν (for ν = ∅ the parent is replaced by {½ ≤ |x| ≤ 1}).
(N1) The E_ν form a partition of D_∅. On E_ν^* w_0 is comparable to a constant ω_ν ≥ c(JL)^{−1}2^{−k(ν)}ϱ_ν^{−n}; w_0(D_ν) ≈ 2^{−k(ν)}; w_0(E_ν) ≤ C2^{−k(ν)}/(JL) if k(ν) ≤ J−2. A point lies in at most 2JL nodes; the radii of a node and its parent differ at most by the factor 4.
(N2) B_I ⊂ E_I has distance ≥ ℓ_k/16 from ℝⁿ∖E_I. All B_{I′} ⊂ D_ν lie in D_{I^♯}, I^♯ = I for ν = I, I^♯ = Iς for ν = (I,ς,b).
(N3) If x ∈ E_ν and y ∉ E_ν^*, then |x−y| ≥ cϱ_ν. If ν″ is a child of a child ν′ of ν and x ∈ D_{ν″}, then dist(x,ℝⁿ∖D_{ν′}) ≥ cϱ_ν.

*Separated points.* Let x ∈ E_{ν(x)}, y_1,…,y_m ∈ D_∅ and |x−y_j| ≥ cϱ_{ν(x)} for at least one j. Let ν be the smallest node with x, y_1,…,y_m ∈ D_ν. Then |(x−y_1,…,x−y_m)| ≥ cϱ_ν: if ν = ν(x), this is the assumption. Otherwise some y_i is not in the child ν′ of ν that contains x; if ν′ = ν(x), use the assumption and ϱ_{ν′} ≥ ϱ_ν/4, if not, use (N3). So for |K| ≤ C|·|^{−mn} and functions F_j with supports in D_∅ the part of ∫KΠF_j over the separated y⃗ is at most
 CΣ_{ν: x∈D_ν}ϱ_ν^{−mn}Π_j∫_{D_ν}|F_j|. (5.4)
*Masses.* Let Y_j = L^{q_j}(σ_j^{1−q_j}), ‖f_j‖_{Y_j} = 1, f_j bounded with bounded support, f_j^1 = Σ_{I∈𝒫}f_j1_{B_I}, f_j^0 = f_j−f_j^1; a_ν^{(j)} = ‖f_j^01_{E_ν}‖_{Y_j}; b_ν^{(j)} = ‖f_j1_{B_I}‖_{Y_j} for ν = I ∈ 𝒫, b_ν^{(j)} = 0 for the other nodes. By (N1) σ_0(E_ν) ≤ C((JL)2^{k(ν)}ϱ_νⁿ)^{1/(r−1)}ϱ_νⁿ. Hölder's inequality and (5.3) give
 ∫_{E_ν}|f_j^0| ≤ C(JL)^{e_j}2^{k(ν)e_j}ϱ_ν^{nre_j}a_ν^{(j)}, ∫_{B_I}|f_j| ≤ C(JL)^{e_j}2^{ke_j}ℓ_k^{nre_j}χb_I^{(j)}, (5.5)
 ∫_{B_I}(|x−c_I|/ℓ_k)|f_j|dx ≤ C(JL)^{e_j}2^{ke_j}ℓ_k^{nre_j}b_I^{(j)}, ∫_{|x|>3/8}|f_j|(1+|x|)^{−n}dx ≤ C(JL)^{e_j}. (5.6)
For b ≥ 0 on the nodes let b̂_ν^{(j)} = Σ_{ν′:D_{ν′}⊂D_ν}(ϱ_{ν′}/ϱ_ν)^{nre_j/2}2^{(k(ν′)−k(ν))e_j}b_{ν′}. *Then Σ_ν(b̂_ν^{(j)})^{q_j} ≤ CΣ_νb_ν^{q_j}* (Schur's test): for given ν and i ≥ 0 at most C2^{i/L} nodes ν′ in D_ν have 2^{−i−1}ϱ_ν < ϱ_{ν′} ≤ 2^{−i}ϱ_ν, and for them k(ν′)−k(ν) ≤ i/L+2; for given ν′ at most C nodes ν ⊃ ν′ have this property; and 2^{−inre_j/2+i(1+e_j)/L} is summable in i, with a bounded sum, for large L. Let 𝒥 ⊂ {1,…,m}, F_j = f_j^1 for j ∈ 𝒥 and F_j = f_j^0 for j ∉ 𝒥, and let d^{(j)} be b^{(j)} or a^{(j)}. By (5.5)
 ∫_{D_ν}|F_j| ≤ C(JL)^{e_j}χ^{[j∈𝒥]}2^{k(ν)e_j}ϱ_ν^{nre_j}d̂_ν^{(j)}; hence ϱ_ν^{−mn}Π_j∫_{D_ν}|F_j| ≤ C(JL)^{1/P}χ^{|𝒥|}2^{k(ν)/P}Π_jd̂_ν^{(j)}, (5.7)
 ‖Σ_{ν:x∈D_ν}ϱ_ν^{−mn}Π_j∫_{D_ν}|F_j|‖_{L^P(D_∅,w_0)} ≤ CJLχ^{|𝒥|}. (5.8)
(5.8): the sum over ν ∋ x has at most 2JL terms, so its P-th power is ≤ (2JL)^{P−1}Σ_{ν∋x}(…)^P; integrate, use w_0(D_ν) ≤ C2^{−k(ν)} and Σ_ν(Π_jd̂_ν^{(j)})^P ≤ Π_j(Σ_ν(d̂_ν^{(j)})^{q_j})^{P/q_j} ≤ C.

*The operators: everything except the peaks against the core.* Let T be one of the T_a, K its kernel. We show ‖T(f_1,…,f_m)‖_{L^P(w)} ≤ CJLχ^{m−1}. Recall w ≤ w_0 and χ ≤ J.
(a) *x ∈ E_ν, x ∉ B(c_I,2ρℓ_{|I|}) for all I ∈ 𝒫.* Expand f_j = f_j^01_{E_ν^*}+f_j^01_{ℝⁿ∖E_ν^*}+f_j^1. The term with f_j^01_{E_ν^*} for all j: w_0, σ_0 are comparable to constants on E_ν^*, and σ_j ≥ σ_0 with equality off the peaks; by the boundedness of T without weights its contribution to ∫|T(f⃗)|^Pw is ≤ CΣ_νΠ_j‖f_j^01_{E_ν^*}‖_{Y_j}^P ≤ C. In all other terms the points are separated ((N2), (N3)). If not all functions are f_j^1, (5.4) and (5.8) with |𝒥| ≤ m−1 bound the part with all y_j ∈ D_∅ by CJLχ^{m−1}. If some y_j ∉ D_∅ (this function is an f_j^0), then |K| ≤ CΠ_jmax(1,|y_j|)^{−n}, and by (5.6), (5.7) for ν = ∅ these parts are ≤ C(JL)^{1/P}χ^{m−1} on D_∅, w(D_∅) ≤ C. The terms with f_j^1 for all j are treated in (c), (d), (f).
(b) *x ∈ B(c_I,2ρℓ_k), I ∈ 𝒫, |I| = k.* Let B_I^* = B(c_I,ℓ_k/16) ⊂ E_I. First the term T(f_11_{B_I^*},…,f_m1_{B_I^*}). After a dilation and a translation, and since the constants cancel, the weights are h and g_j, the functions h_j live in B(0,1/16), ‖h_j‖_{L^{q_j}(g_j^{1−q_j})} ≤ 1. Let 2^{−l_0} ≈ δ, F_l = {2^{−l−1} < |z| ≤ 2^{−l}} for 4 ≤ l < l_0, F_{l_0} = B(0,2^{−l_0}). Then g_j ≈ 2^{l(n+q_j′/4)}, h ≈ 2^{−l(n(r−1)+r/4)} on F_l, so ∫_{F_l}|h_j| ≤ C2^{l/4}, and 2^{l_0/4} ≈ χ. For the output on F_k the terms with all functions restricted to the F_l, |l−k| ≤ 2, are bounded without weights, and their sum over k is ≤ C. The others are ≤ CΠ_jΣ_lmin(2^{kn},2^{ln})∫_{F_l}|h_j|; if we sum over l, using Σ_l‖h_j1_{F_l}‖^{q_j} ≤ 1 only as ≤ 1 for each l, this is ≤ CΠ_j(2^{k(n+1/4)}+2^{kn}χ) ≤ C2^{kmn}χ^m, and ∫_{F_k}h ≤ C2^{−k(nr+r/4)}; so they contribute ≤ Cχ^{mP}Σ_k2^{−kr/4}. Altogether the P-th power of the norm of this term on B(c_I,2ρℓ_k) is ≤ Cχ^{mP}Π_j‖f_j1_{B_I^*}‖^P, and the sum over I is ≤ Cχ^{mP} ≤ C(JLχ^{m−1})^P. In all other terms the points are separated, and they are treated as in (a), up to the terms with f_j^1 for all j.
(c) *Different peaks.* There remain the terms T(f_11_{B_{I_1}},…,f_m1_{B_{I_m}})(x), separated at x. Let I_1,…,I_m be not all equal, and let ν be the smallest node with x ∈ D_ν and all B_{I_j} ⊂ D_ν. By (N2) all D_{I_j} ⊂ D_{I^♯}, and for some j_0 the inclusion is strict; so ϱ_{I_{j_0}} ≤ λϱ_{I^♯} ≤ 2λϱ_ν, and in (5.7) for j = j_0 only nodes ν′ with ϱ_{ν′} ≤ 2λϱ_ν occur, which gives the additional factor Cλ^{nre_{j_0}/2}. By (5.8) all these terms together have the norm ≤ Cλ^{c′}JLχ^m ≤ C, c′ = c′(n,q_j) > 0, if C_2 is large.

(d) *One peak, x ∈ D_∅ not in the two halves of its core.* Let Ψ_I = T(f_11_{B_I},…,f_m1_{B_I}), x ∈ D_∅∖(D_{I+}∪D_{I−}), and x ∉ B(c_I,2ρℓ_k) (see (b)). If x ∈ Z_I, then by (5.5) |Ψ_I(x)| ≤ Cℓ_k^{−mn}Π_j∫_{B_I}|f_j| ≤ C(JL)^{1/P}2^{k/P}χ^mΠ_jb_I^{(j)}. The sets Z_I are disjoint and w_0(Z_I) ≤ C2^{−k}/J; so these contributions have the norm ≤ C(LΣ_I(Π_jb_I^{(j)})^P)^{1/P}χ^m ≤ CL^{1/P}χ^m ≤ CJLχ^{m−1}.
Let x ∉ D_I, and let ν be the smallest node with x ∈ D_ν, D_I ⊂ D_ν. If x ∉ E_ν, then ν has two children, ν = D_{I′}, and D_I lies in one of them; so ϱ_I ≤ λϱ_ν, and as in (c) the sum of these terms is ≤ C in norm. If x ∈ E_ν, then by (5.4), (5.7) the sum over these I is ≤ C(JL)^{1/P}χ^m2^{k(ν)/P}Π_jb̂_ν^{(j)}; it is empty if k(ν) ≥ J−1, because I ∈ 𝒫 and D_I ⊊ D_ν. For k(ν) ≤ J−2, w_0(E_ν) ≤ C2^{−k(ν)}/(JL). So these contributions have the norm ≤ Cχ^m ≤ CJLχ^{m−1}.
(e) *x ∉ D_∅.* There w = (JL)^{−1}. For |x| > 3/8 there are no peaks and w_0, σ_0 are comparable to (JL)^{−1}, (JL)^{1/(r−1)}. The term with the functions f_j1_{|y|>3/8} is bounded without weights. In the other terms the functions with j ∈ 𝒜 ≠ ∅ are restricted to |y| ≤ 3/8; then |K| ≤ C(|x|+Σ|y_j|)^{−mn}, ∫_{|y|≤3/8}|f_j| ≤ C(JL)^{e_j}χ by (5.7), and as in 4.4, A, Hardy's inequality gives for the P-th power of the norm the bound C(JL)^{−1}(JL)^{PΣe_j}χ^{mP} = Cχ^{mP}.
(f) *One peak against its core: the cancellation.* Let I ∈ 𝒫, |I| = k, x ∈ D_{Iς}, ς = ±1; so x = c_I+ς(ℓ_k/4)e+ξ, |ξ| ≤ λℓ_k/2, and y_j = c_I+z_j, |z_j| ≤ ρℓ_k. By the homogeneity and the hypothesis on K, K(ς(ℓ_k/4)e,…,ς(ℓ_k/4)e) = ςκ_0ℓ_k^{−mn}, κ_0 = 4^{mn}K(e,…,e), and
 |K(x−y_1,…,x−y_m)−ςκ_0ℓ_k^{−mn}| ≤ Cℓ_k^{−mn}(λ+Σ_j|z_j|/ℓ_k).
Let v_I = κ_0ℓ_k^{−mn}Π_j∫_{B_I}f_j. By (5.5), (5.6), for x ∈ D_{Iς}
 |Ψ_I(x)−ςv_I| ≤ C(JL)^{1/P}2^{k/P}(λχ^m+χ^{m−1})Π_jb_I^{(j)}, |v_I| ≤ C(JL)^{1/P}2^{k/P}χ^mΠ_jb_I^{(j)}. (5.9)
*The remainders.* λχ ≤ 1. For each x at most J sets I occur; so the sum of the remainders over I has a norm ≤ CJ^{1−1/P}(JL)^{1/P}χ^{m−1}(Σ_I2^kw(D_I)(Π_jb_I^{(j)})^P)^{1/P} ≤ CJL^{1/P}χ^{m−1}.
*The main part* is 𝔐 = Σ_{I∈𝒫}v_I(1_{D_{I+}}−1_{D_{I−}}). On (D_∅,w dx) let 𝔉_k be generated by the sets D_I, |I| ≤ k. The function Σ_{|I|=k}v_I(1_{D_{I+}}−1_{D_{I−}}) is 𝔉_{k+1}-measurable, and its conditional expectation with respect to 𝔉_k is 0, because w(D_{I+}) = w(D_{I−}). So 𝔐 is a sum of at most J martingale differences; by Burkholder's inequality, Hölder's inequality (P ≥ 2) and (5.9)
 ‖𝔐‖_{L^P(w)} ≤ C‖(Σ_{I∈𝒫}|v_I|²1_{D_I})^{1/2}‖_{L^P(w)} ≤ CJ^{1/2−1/P}(Σ_I|v_I|^Pw(D_I))^{1/P} ≤ CJ^{1/2−1/P}(JL)^{1/P}χ^m = CL^{1/P}Jχ^{m−1},
because χ = J^{1/2}. (a)–(f) prove (ii).

*The characteristic.* For a cube Q with side s let k(Q) = ⟨w⟩_QΠ⟨σ_j⟩_Q^{P/q_j′}. *First kind:* Q meets some B_I, I ∈ 𝒫, |I| = k, and s ≤ ρℓ_k/√n. Then Q ⊂ B(c_I,2ρℓ_k), where w_0, σ_0 are comparable to constants; after a dilation we may replace w, σ_j by h, g_j. If dist(0,Q) ≥ s or s ≤ δ, these are comparable to constants on Q. Otherwise ⟨h⟩_Q ≤ Cs^{n(r−1)+r/4}, ⟨g_j⟩_Q ≤ Cs^{−n}χ^{q_j′}, and since ΣP/q_j′ = r−1, k(Q) ≤ Cχ^{mP}s^{r/4} ≤ Cχ^{mP}. *Other cubes.* If Q ⊂ ℝⁿ∖D_∅, all weights are constant on Q. Let Q ⊂ D_∅, and let ν be the smallest node with Q ⊂ D_ν. Let c_0 = c_0(n) be small. If s < c_0ϱ_ν, then Q meets E_ν (otherwise it would lie in one child of ν) and Q ⊂ E_ν^*. If Q met a B_I, then E_I would be one of the sets of which E_ν^* consists, ϱ_ν ≤ 2ℓ_{|I|}, and Q would be of the first kind. So Q meets no peak and the weights are comparable to constants on Q. Let s ≥ c_0ϱ_ν. Then ⟨w⟩_Q ≤ Cϱ_ν^{−n}w_0(D_ν) ≤ C2^{−k(ν)}ϱ_ν^{−n}. The numbers 2^{−k(ν′)}ϱ_{ν′}^{−n} are ≥ c2^{−k(ν)}ϱ_ν^{−n} for ν′ ⊂ ν; so by (N1) σ_0 ≤ C((JL)2^{k(ν)}ϱ_νⁿ)^{1/(r−1)} on D_ν. By (5.3) and (N2), as there are 2^i sets I ⊂ I^♯ with |I| = |I^♯|+i,
 Σ_{I∈𝒫,B_I⊂D_ν}σ_j(B_I) ≤ Cχ^{q_j′}(JL)^{1/(r−1)}Σ_I2^{|I|/(r−1)}ℓ_{|I|}^{nr/(r−1)} ≤ Cχ^{q_j′}(JL)^{1/(r−1)}2^{k(ν)/(r−1)}ϱ_ν^{nr/(r−1)}, (5.10)
because (2λⁿ)^{r/(r−1)} ≤ ½. So ⟨σ_j⟩_Q ≤ Cχ^{q_j′}((JL)2^{k(ν)}ϱ_νⁿ)^{1/(r−1)}, and since ΣP/((r−1)q_j′) = 1, k(Q) ≤ CJLχ^{mP}. Let finally Q meet D_∅ and its complement. If s is small, the weights are comparable to constants on Q. If s ≥ c, then ⟨w⟩_Q ≤ C and by (5.10) for ν = ∅ ⟨σ_j⟩_Q ≤ Cχ^{q_j′}(JL)^{1/(r−1)}; again k(Q) ≤ CJLχ^{mP}. For Q = [−1,1]ⁿ, w(Q) ≥ c, σ_j(Q) ≥ σ_j(B_∅) ≥ c(JL)^{1/(r−1)}χ^{q_j′}, so k(Q) ≥ cJLχ^{mP}. This is (i).

*The sparse operator.* For I ∈ 𝒫 let Q_I ⊃ D_I be a cube of one of 3ⁿ dyadic lattices with ℓ_k ≤ ℓ(Q_I) ≤ 6ℓ_k, k = |I|. If neither D_I ⊂ D_{I′} nor D_{I′} ⊂ D_I, the distance of D_I and D_{I′} is ≥ ¼max(ℓ_{|I|−1},ℓ_{|I′|−1}), much larger than the sides of Q_I, Q_{I′}, so Q_I∩Q_{I′} = ∅. Moreover Σ_{I′:D_{I′}⊊D_I}|Q_{I′}| ≤ Σ_{i≥1}2^i6ⁿλ^{in}|Q_I| ≤ ½|Q_I|. So the Q_I that belong to one lattice form a 2-Carleson family. Let f_j = Σ_{I∈𝒫}(2^{−|I|}/(Jσ_j(B_I)))^{1/q_j}σ_j1_{B_I}. Then ‖f_j‖^{q_j}_{Y_j} = Σ_{I∈𝒫}2^{−|I|}/J ≤ 1, and by (5.3)
 Π_j⟨f_j⟩_{Q_I} ≥ cℓ_k^{−mn}Π_j(2^{−k}/J)^{1/q_j}σ_j(B_I)^{1/q_j′} ≥ cℓ_k^{−mn}(2^{−k}/J)^{1/P}(JL)^{1/P}2^{k/P}ℓ_k^{mn}χ^m = cL^{1/P}χ^m.
So the sum of the A_{𝒮,m}(f_1,…,f_m) over the 3ⁿ families is ≥ cL^{1/P}χ^mΣ_{I∈𝒫}1_{D_I} = c(J−1)L^{1/P}χ^m on the core, which has w-mass ≥ c. For one of the families this gives (iii). ∎

**5.4 What is missing for m = 2.** In the proof of Theorem 2(a) the exponent 2(m−1+μ) comes only from the families in which exactly one function is spread (I = {i}, type (β)): then all other m functions have a common core of mass, and all of them see the function i. There the proof uses only t_i(R) ≤ 1. If one had in addition
 (A_i) Σ_R(Π_{l≠i}⟨f_l⟩_R)^{p_i′}σ_i(H_R) ≤ C(N_2)^{p_i′} for these families,
then also Σ_Rt_i(R)^{β_i}λ_R ≤ CN_2, the exponent e would be 1+2(m−β_i) = 2m−1+2/p_i ≥ m+2β_{min}, and Theorem 2(c) would hold for all m ≥ 2, p_{min} ≤ 2. (Already (A_i) with the additional factor t^{−1/4}, t = max_{l≠i}t_l(R), is enough.) (A_i) says that the vector (R_j^{(1)}(f_l: l ≠ i))_j, or its analogue for i ≤ m, is not much smaller than Π_{l≠i}⟨f_l⟩_R on a fixed part of E_R, for most R. For m = 1 this is the bound of the A_∞ constant by the norms of all Riesz transforms (Fujii; [SL2, Lemma 8]); it is proved with the Hardy space H¹. For n = 1 a substitute for m ≥ 2 is given in Section 6. For n ≥ 2 I do not know one (Remark 6.4). [open for n ≥ 2]

---

## 6. Dimension one: the exact exponent for m = 2 and all components

In this section n = 1; "cube" means interval, and the index j = 1 is omitted. N = N_2(w⃗).

> **Theorem 3.** Let n = 1, m = 2, 1 < p_1, p_2, p < ∞, 1/p = 1/p_1+1/p_2, p_{min} = min(p′,p_1,p_2), p_{max} = max(p′,p_1,p_2), and
> ψ_2 = 2+2β_{min} = 4−2/p_{min} if p_{min} ≤ 2, ψ_2 = min(1+p_{min}, 3+2/p_{max}) if p_{min} > 2.
> (a) For all w⃗ with [w⃗] < ∞ and all Λ-Carleson 𝒮
> ‖A_{𝒮,2}‖ ≤ C(log(e+[w⃗]))²[w⃗]^{1/(pψ_2)}N_2(w⃗) and ‖A_{𝒮,2}‖ ≤ CN_2(w⃗)^{1+1/ψ_2}(log(e+N_2(w⃗)))³.
> (b) There are w⃗_J, [w⃗_J] → ∞, and 2-Carleson 𝒮_J with ‖A_{𝒮_J,2}‖ ≥ c(log(e+[w⃗_J]))^{−C}[w⃗_J]^{1/(pψ_2)}N_2(w⃗_J).
> So the infimum γ_2 of the γ with ‖A_{𝒮,2}‖ ≤ C[w⃗]^γN_2(w⃗) (all w⃗, all Λ-Carleson 𝒮) is γ_2 = 1/(pψ_2), for all p_1, p_2 with p > 1. For p ≥ 2 this is 1/(2p+2). For p_1 = p_2 = 4, p = 2: γ_2 = 1/6, and the best power of the norm is 4/3.

If p ≥ 2, then p_{min} = p′ ≤ 2 and pψ_2 = 2p+2. For p = 2, 1+1/ψ_2 = 4/3 = 1+1/(m+1), the power in Theorem 2(b). For p_{min} ≤ 2 (b) is Theorem 2(b); for p_{min} > 2 the examples are in 6.5; they work for all n ≥ 1, m ≥ 2. The proof of (a) gives the step (A_i) that is missing in 5.4. It uses one complex variable (Lemma 12). For the index i = M the function that is needed is explicit (Lemma 13). For i ≤ 2 it is given by a table of numbers, and two inequalities for functions of one and of two real variables have been checked by a program (Lemma 14).

**6.1 A logarithmic inequality.** Let 1 ≤ i ≤ M and L = {1,…,M}∖{i}. For k ∈ L let 𝒯_i^k be the m-linear operator with ∫f_i𝒯_i^k(f_l: l ∈ L)dx = Λ^{ik}(f⃗); its kernel is 𝒦^{ik}(y⃗) with y_i = x. By (2.6) and duality
 ‖𝒯_i^k(f_l: l ∈ L)‖_{L^{p_i′}(σ_i)} ≤ 2NΠ_{l∈L}‖f_l‖_{X_l}. (6.1)
The 𝒯_i^k are m-linear Calderón–Zygmund operators, so they are bounded from L¹×…×L¹ to L^{1/m,∞} [GT]. In this section ν ≥ 0 always denotes a bounded function with compact support on ℝ, and 𝒯_i^kν = 𝒯_i^k(ν,…,ν).

*Property (E_i).* There are numbers γ_k (k ∈ L), c_1 > 0 and C_2 ≥ 0 such that for every ν ≠ 0 there is a function w ∈ C^∞(ℝ×(0,∞)) for which s = −w_t and V = −w_x satisfy
 (E1) s(x,t) ≥ c_1t∫(t²+Σ_{l∈L}(x−y_l)²)^{−(m+1)/2}Π_{l∈L}ν(y_l)dy_l,
 (E2) w_{xx}+w_{tt} ≥ 0,
 (E3) s(·,t) → C_2ν^m and V(·,t) → 𝒯ν := Σ_{k∈L}γ_k𝒯_i^kν in L²(J) as t → 0, for every bounded interval J.

**Lemma 12.** *Let (E_i) hold. Then for all ν ≠ 0, v_0 ∈ ℝ, x_− < x_+ and h > 0*
 ∫_{x_−}^{x_+}log(C_2ν^m+|𝒯ν+v_0|)dx ≥ ∫_{x_−}^{x_+}log s(x,h)dx−πh. (6.2)
Proof. Let Φ = s+i(V+v_0) and ∂̄ = ½(∂_x+i∂_t). Since s_x = V_t (= −w_{xt}),
 ∂̄Φ = ½(s_x−V_t)+(i/2)(s_t+V_x) = −(i/2)(w_{xx}+w_{tt}) =: −iD, D ≥ 0.
By (E1) Re Φ = s > 0. So log Φ = log|Φ|+i arg Φ is a smooth function, |arg Φ| < π/2, and ∂̄log Φ = −iD/Φ. Let 0 < ε < h. Green's formula ∮_{∂Ω}g dz = 2i∬_Ω∂̄g dxdt for Ω = (x_−,x_+)×(ε,h), z = x+it, g = log Φ gives, after taking real parts,
 ∫_{x_−}^{x_+}log|Φ(x,ε)|dx = ∫_{x_−}^{x_+}log|Φ(x,h)|dx+∫_ε^h(arg Φ(x_+,t)−arg Φ(x_−,t))dt+2∬_ΩD Re(1/Φ)dxdt.
(On the vertical sides dz = ±i dt and Re(i log Φ) = −arg Φ.) Here Re(1/Φ) = s/|Φ|² > 0; so the right side is ≥ ∫_{x_−}^{x_+}log s(x,h)dx−π(h−ε). Now let ε → 0 along a sequence for which Φ(x,ε) → C_2ν^m+i(𝒯ν+v_0) almost everywhere on (x_−,x_+). By (E3) |Φ(·,ε)| converges in L², so the functions log^+|Φ(·,ε)| ≤ |Φ(·,ε)| are uniformly integrable, and Fatou's lemma gives limsup∫log|Φ(x,ε)|dx ≤ ∫log|C_2ν^m+i(𝒯ν+v_0)|dx. ∎

(For m = 1, D = 0 and Φ analytic this is the usual inequality for log|Φ|.)

**Lemma 13.** *(E_M) holds for every m ≥ 2, with γ_k = c_m for all k ∈ L and C_2 > 0.*
Proof. Let u(x,τ) = (4πτ)^{−1/2}∫e^{−(x−y)²/(4τ)}ν(y)dy, g_t(τ) = τ^{−1/2}e^{−t²/(4τ)} and w(x,t) = ∫_0^∞u(x,τ)^mg_t(τ)dτ. For t > 0 the integral and its derivatives converge, because g_t is flat at τ = 0 and u^mg_t ≤ Cτ^{−(m+1)/2} for large τ. As u_τ = u_{xx},
 (u^m)_{xx} = m(m−1)u^{m−2}u_x²+(u^m)_τ,
and ∂_t²g_t = ∂_τg_t; so w_{tt} = −∫(u^m)_τg_tdτ and w_{xx}+w_{tt} = m(m−1)∫_0^∞u^{m−2}u_x²g_tdτ ≥ 0. This is (E2). Further s = −w_t = ∫u^m(t/(2τ))g_tdτ. Writing u^m as an integral over y_1,…,y_m and integrating over τ first, we get, with S = Σ_{l≤m}(x−y_l)²,
 s(x,t) = c_mt∫(S+t²)^{−(m+1)/2}Πν(y_l)dy, V(x,t) = −w_x = c_m∫Σ_l(x−y_l)(S+t²)^{−(m+1)/2}Πν(y_l)dy, c_m = ½(4π)^{−m/2}4^{(m+1)/2}Γ((m+1)/2).
The first formula is (E1) with equality, and s(·,t) → C_2ν^m. V(·,t) is a smooth truncation of c_mΣ_{k≤m}𝒯_M^kν; it converges a.e. and is dominated by a maximal truncation of an m-linear Calderón–Zygmund operator and Mν^m, which are in L² [GT2]. This is (E3). ∎

**6.2 The adjoint fields for m = 2.** 

**Lemma 14.** *(E_1) and (E_2) hold for m = 2.* (The proof uses the inequalities (C1)–(C3) below; they were checked by the program `code_B/verify_cert.py`.)
Proof. *The field.* B is symmetric in y_1 and y_2; so let i = 1, x = y_1. For given x, y_2, y_3 put a = x−y_3, b = x−y_2, d = b−a = y_3−y_2. Then B = (a²+d²)^{3/2}, 𝒦^{13} = a(a²+d²)^{−3/2}, 𝒦^{12}−𝒦^{13} = d(a²+d²)^{−3/2}. Let
 α = 7/5, β = 2√2−(1+√2)α, 𝒯 = (2√π)^{−1}(α𝒯_1^3+β(𝒯_1^2−𝒯_1^3)).
In 𝒯ν we integrate against ν(y_2)ν(y_3), so the kernel αa(a²+d²)^{−3/2}+βd(a²+d²)^{−3/2} may be replaced by its symmetrization in (a,b) (exchange of a and b changes d into −d), and this is −(∂_a+∂_b)G with
 G(a,b) = (α/2)((a²+d²)^{−1/2}+(b²+d²)^{−1/2})+(β/(2d))(b(b²+d²)^{−1/2}−a(a²+d²)^{−1/2}).
(d is constant in the direction (1,1), and (∂_a+∂_b)(b(b²+d²)^{−1/2}) = d²(b²+d²)^{−3/2}.) G is even, symmetric, homogeneous of degree −1 and real-analytic off 0. So on a²+b² = 1 it is a function of y = 2ab. As then d² = 1−y, (a²+d²)(b²+d²) = Π := (5y²−12y+8)/4 and (a²+d²)^{1/2}+(b²+d²)^{1/2} = Σ := (3−2y+2√Π)^{1/2}, we find
 G = Θ(y) := αΣ/(2√Π)+β(2−3y+2√Π)/(4√ΠΣ) (a²+b² = 1, y = 2ab). (6.3)
The zeros of Π are (6±2i)/5, and (3−2y)²−4Π = 1−y², so Σ has no zeros; Θ is analytic in |y| < (8/5)^{1/2} = 1.26…. Define b_n by
 Θ(y) = Σ_{n≥0}θ_nb_ny^n, θ_n = (½)_n/n!, that is Σθ_nz^n = (1−z)^{−1/2}.
β was chosen so that b_0 = 1. On |y| = 6/5 one has |√Π| ≥ 0.18, |Π| ≤ 7.4, |Σ| ≤ 3.3, |Σ|^{−2} = |3−2y−2√Π|/|1−y²| ≤ 24.7, hence |Θ| ≤ 55; and θ_n ≥ 1/(2√n). So |b_n| ≤ 110√n(5/6)^n for n ≥ 1.

*The numbers.* Let (λ_1,λ_2,λ_3,λ_4) = (¼,1,3,9), L_0 = 1, L_j = 1+4λ_j, that is (L_1,…,L_4) = (2,5,13,37). For 1 ≤ n ≤ 24 let c_{nj} = (9/10)^nγ_{nj} with the γ_{nj} of the table at the end of this subsection, and c_{n1} = (9/10)^n, c_{n2} = c_{n3} = c_{n4} = 0 for n ≥ 25. Let p_0 = 1 and, for n ≥ 1, v ≥ 0,
 p_n(v) = b_n+Σ_{j=1}^4c_{nj}(1−e^{−λ_jv}), R_n(v) = 4vp_n″+(2−v)p_n′+n(p_{n−1}−p_n).
For −1 ≤ y ≤ 1, 0 ≤ q ≤ 1 let F_j(ρ) = (1−ρ²)L_j((1−q)(1−ρy)+qL_j(1−ρ²))^{−3/2}, 0 ≤ j ≤ 4, let [ρ^n]F be the n-th Taylor coefficient at ρ = 0, and
 W(y,q) = Σ_{n≥0}b_n[ρ^n]F_0+Σ_{n≥1}Σ_{j=1}^4c_{nj}([ρ^n]F_0−[ρ^n]F_j). (6.4)
Claims:
 (C1) R_n(v) ≥ 0 for all v ≥ 0 and 1 ≤ n ≤ 25;
 (C2) W(y,q) ≥ 1/200 on [−1,1]×[0,1];
 (C3) n|b_{n−1}−b_n| ≤ ½(9/10)^n for 26 ≤ n ≤ 200.
(C3) also holds for n > 200, since then n|b_{n−1}−b_n| ≤ 264n^{3/2}(5/6)^n and 528n^{3/2} ≤ (27/25)^n. For n ≥ 26
 R_n(v) = n(b_{n−1}−b_n)+(9/10)^n((n/9)(1−e^{−v/4})+½(1−v)e^{−v/4}) ≥ 0, (6.5)
because the last bracket is increasing in v (its derivative is e^{−v/4}(n/36−5/8+v/8) > 0) and equal to ½ at v = 0. So R_n ≥ 0 for all n ≥ 1.

*The function w.* Let u, g_t be as in the proof of Lemma 13 and J_n(x,τ) = ((2τ)^n/n!)(∂_x^nu(x,τ))². For |ρ| < 1
 Σ_nρ^nJ_n(x,τ) = ∬𝔤_τ^ρ(x−y,x−z)ν(y)ν(z)dydz, 𝔤_τ^ρ(a,b) = (4πτ)^{−1}(1−ρ²)^{−1/2}exp(−(a²−2ρab+b²)/(4τ(1−ρ²))) (6.6)
(Mehler's formula: the Fourier multiplier of both sides is exp(−τ(ξ²+η²+2ρξη))). So Σr^nJ_n ≤ C_rmin(‖ν‖_∞²,‖ν‖_1²/τ) for r < 1. As |p_n(v)| ≤ C(9/10)^n,
 w(x,t) = Σ_{n≥0}∫_0^∞p_n(t²/τ)J_n(x,τ)g_t(τ)dτ
converges for t > 0, together with all derivatives (use (6.6) and its derivatives for some ρ ∈ (9/10,1); g_t is flat at τ = 0).

*(E2).* From u_τ = u_{xx} we get ∂_x²(∂_x^nu)² = 2(∂_x^{n+1}u)²+∂_τ(∂_x^nu)², that is ∂_x²J_n = ∂_τJ_n−(n/τ)J_n+((n+1)/τ)J_{n+1}. Let k_n = p_n(t²/τ)g_t(τ). Integration by parts in τ gives
 w_{xx}+w_{tt} = Σ_n∫J_n(∂_t²k_n−∂_τk_n−(n/τ)k_n+(n/τ)k_{n−1})dτ = Σ_{n≥1}∫_0^∞R_n(t²/τ)J_n(x,τ)g_t(τ)τ^{−1}dτ ≥ 0.
(With v = t²/τ and q_n = p_ne^{−v/4} the bracket is τ^{−3/2}(4vq_n″+(2+v)q_n′+½q_n−nq_n+nq_{n−1}) = τ^{−3/2}e^{−v/4}(4vp_n″+(2−v)p_n′+n(p_{n−1}−p_n)), for n = 0 it is 0.)

*(E1).* For λ ≥ 0, L = 1+4λ and |ρ| < 1, ∫_0^∞e^{−λt²/τ}𝔤_τ^ρ(a,b)g_t(τ)dτ = (2√π)^{−1}(a²−2ρab+b²+(1−ρ²)Lt²)^{−1/2}. (6.7)
We apply −∂_t and take the coefficients of ρ^n. With r² = a²+b², y = 2ab/r², q = t²/(r²+t²) this gives
 s(x,t) = (2√π)^{−1}∬𝒮_t(x−y,x−z)ν(y)ν(z)dydz, 𝒮_t(a,b) = t(a²+b²+t²)^{−3/2}W(y,q),
and (C2) gives (E1) with c_1 = (400√π)^{−1}. (The variables y_2, y_3 are the variables z, y here.)

*(E3).* The kernels are 𝒮_t(a,b) = t^{−2}𝒮_1(a/t,b/t), |𝒮_1(a,b)| ≤ C(1+a²+b²)^{−3/2}, so s(·,t) → C_2ν² a.e. and boundedly; C_2 = √π, since for constant ν only n = 0 contributes. By (6.7) with t = 0, λ = 0 the kernel of w(·,0) is (2√π)^{−1}Σ_nb_n[ρ^n](a²−2ρab+b²)^{−1/2} = (2√π)^{−1}(a²+b²)^{−1/2}Σb_nθ_ny^n = (2√π)^{−1}G(a,b). So the kernel of V(·,t) is t^{−2}𝒱(a/t,b/t) with an odd smooth function 𝒱 that differs from the kernel −(2√π)^{−1}(∂_a+∂_b)G of 𝒯 by O(|(a,b)|^{−3}) at infinity; it is a smooth truncation of the kernel of 𝒯, and (E3) follows as in Lemma 13. ∎

*Table of the γ_{nj}* (file `code_B/cert_i1.json`).

| n | γ_{n1} | γ_{n2} | γ_{n3} | γ_{n4} | n | γ_{n1} | γ_{n2} | γ_{n3} | γ_{n4} |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 0.03327 | 0.02109 | 0.01443 | −0.00619 | 13 | 1.70404 | 0.15660 | 0.07014 | 0.02424 |
| 2 | 0.24205 | −0.03136 | 0.05153 | −0.01754 | 14 | 1.76119 | 0.13316 | 0.03986 | 0.01030 |
| 3 | 0.33632 | 0.19974 | 0.00558 | −0.04503 | 15 | 1.84063 | 0.08851 | 0.02298 | 0.00119 |
| 4 | 0.60666 | 0.62720 | −0.40306 | −0.01614 | 16 | 1.21893 | 0.28442 | −0.01538 | 0.00099 |
| 5 | 0.96516 | 0.85972 | −0.71888 | 0.03607 | 17 | 1.14610 | 0.11419 | 0.00000 | 0.00840 |
| 6 | 1.30220 | 0.64391 | −0.56027 | 0.05412 | 18 | 1.83563 | −0.86834 | 0.26433 | −0.01205 |
| 7 | 1.54201 | 0.22605 | −0.11153 | 0.02476 | 19 | 1.32403 | −0.36633 | 0.01546 | 0.01449 |
| 8 | 1.61308 | 0.07148 | 0.05734 | 0.08981 | 20 | 1.17554 | −0.08053 | −0.18018 | 0.03423 |
| 9 | 1.61601 | 0.06455 | 0.14500 | 0.09078 | 21 | 0.86873 | 0.26976 | −0.36380 | 0.05316 |
| 10 | 1.60566 | 0.11253 | 0.15577 | 0.08063 | 22 | 0.87363 | 0.25616 | −0.29018 | 0.01655 |
| 11 | 1.61875 | 0.14924 | 0.13774 | 0.06209 | 23 | 1.03400 | 0.07245 | −0.17296 | 0.03023 |
| 12 | 1.65371 | 0.16401 | 0.10515 | 0.04230 | 24 | 1.22403 | −0.14709 | 0.06289 | −0.05783 |

*How the claims were checked.* The program `verify_cert.py` computes the b_n, n ≤ 200, by power series arithmetic with 60 digits. (C3): the largest value of n|b_{n−1}−b_n|(10/9)^n, 26 ≤ n ≤ 200, is 0.4782. (C1): R_n(v) = A_{n0}+Σ_je^{−λ_jv}(A_{nj}+B_{nj}v); [0,120] is divided into cells, on each cell R_n is evaluated at the centre and an explicit Lipschitz bound is subtracted; for v ≥ 120 the exponentials are negligible. Result: R_n ≥ 0.0004(9/10)^n for n ≤ 25. (C2): [ρ^n]D^{−s}, D = P(1−ρξ_1−ρ²ξ_2), is computed by the recursion ng_n = (n−1+s)ξ_1g_{n−1}+(n−2+2s)ξ_2g_{n−2}; the rectangle is divided into about 6·10⁶ cells; on each cell W, W_y, W_q are evaluated at the centre, and the second derivatives are bounded by |[ρ^n]D^{−s}| ≤ P^{−s}(s)_n/n! (here |ξ_1|+ξ_2 ≤ 1). Result: W ≥ 0.0154. The arithmetic is double precision; its errors are smaller than 10^{−9}, far below the margins. The output of the run is in `verify_cert.log`. I did not use interval arithmetic. The second program `verify_second.py`, written from the statements (C1)–(C3) only, evaluates R_n, b_n and W at random points with 30 digits; its values agree with those of the first one (at (y,q) = (0.42,10^{−5}) to 10^{−12}). As an independent test of all formulas, `cert_sanity.py` computes w for sums of Gaussians by quadrature: −w_x at t = 0 agrees with 𝒯ν (computed as a double integral) to 7 digits, and w_{xx}+w_{tt} > 0, w_t < 0 at all test points. The table was found by linear programming (`lp6_i1.py`); how it was found plays no role in the proof.

**6.3 The field on balanced intervals.** For an interval R let R^∘, R^{∘∘} be as in 2.4 and 3.6: the points of R with distance ≥ |R|/18, ≥ |R|/36 from ℝ∖R.

**Lemma 15.** *Let 1 ≤ i ≤ M, suppose that (E_i) holds, and let 0 < κ_1 < 1 ≤ K_0. There are numbers κ_0, θ_3, η_0, c_5 > 0 that depend only on m, κ_1, K_0 and the constants in (E_i), with the following property. Let R be an interval, let f_l ≥ 0 (l ∈ L) be bounded with bounded support, A = Π_{l∈L}⟨f_l⟩_R > 0, let R_1,…,R_J ⊂ R be disjoint intervals with Σ|R_j| ≤ η_0|R| and E = R∖∪R_j. Suppose that*
 (1) ∫_{R^∘}f_l ≥ κ_1∫_Rf_l for l ∈ L, and Π_{l∈L}⟨f_l⟩_{2^kR} ≤ K_02^{k/2}A for k ≥ 1;
 (2) ∫_Ef_l ≤ θ_3∫_Rf_l for l ∈ L;
 (3) Σ_j|∫_{R_j}f_l/∫_Rf_l−∫_{R_j}f_{l′}/∫_Rf_{l′}| ≤ κ_0 for l, l′ ∈ L.
*Then the set of the x ∈ E with max_{k∈L}|𝒯_i^k(f_l: l ∈ L)(x)| ≥ c_5A has measure ≥ c_5|R|.*
Proof. Let ℓ = |R|, and let C, C_7, C_8 depend only on m, κ_1, K_0 and the constants in (E_i). Fix l_0 ∈ L; put f̂_l = 1_Rf_l/⟨f_l⟩_R and ν = f̂_{l_0}. So all f̂_l have the integral ℓ. We write 𝒯(μ_l) = Σ_kγ_k𝒯_i^k(μ_l: l ∈ L).

*(i) The far part.* For almost every x ∈ R^{∘∘} we have 𝒯(f_l)(x) = A𝒯(f̂_l)(x)+F(x), F being the integral of the kernel against Πf_l(y_l) over the set where some y_l ∉ R. As in the proof of Lemma 10 (there V), (2.5) and (1) give |F(x)−F(x′)| ≤ C_8A|x−x′|/ℓ for x, x′ ∈ R^{∘∘}.

*(ii) A short interval.* Let ϑ < 1/36 be a power of 2, to be fixed in (iv). Divide R into intervals of length ϑℓ. Those that meet R^∘ lie in R^{∘∘}, and together they have ν-mass ≥ κ_1ℓ. So one of them, I, satisfies ∫_Iν ≥ κ_1h, h = |I| = ϑℓ. Restricting all y_l in (E1) to I we get for x ∈ I
 s(x,h) ≥ c_1h((m+1)h²)^{−(m+1)/2}(κ_1h)^m = c_6 := c_1(m+1)^{−(m+1)/2}κ_1^m; *this does not depend on ϑ.*
Let v_0 = F(x_I)/A, x_I the centre of I, and Ψ = C_2ν^m+|𝒯ν+v_0|. By Lemma 12 for the interval I and the height h
 ∫_Ilog Ψ dx ≥ h(log c_6−π). (6.8)

*(iii) Ψ is not small on a part of I.* We may assume c_6 ≤ 1. Let c_7 = c_6e^{−π−2}. We claim that |{x ∈ I: Ψ ≥ c_7}| ≥ μh with μ = μ(ϑ) > 0. By the weak type inequality and by Chebyshev's inequality for ν
 |{x ∈ I: C_2ν^m+|𝒯ν| > λ}| ≤ Cλ^{−1/m}ℓ = Cϑ^{−1}λ^{−1/m}h for λ > 0. (6.9)
Let λ_ϑ ≥ 1 be such that for λ = λ_ϑ the right side is ≤ h/4. If |v_0| ≥ λ_ϑ+1, then Ψ ≥ |v_0|−|𝒯ν| ≥ 1 on at least three quarters of I. If |v_0| < λ_ϑ+1, then (6.9) gives |{x ∈ I: Ψ > λ}| ≤ C_ϑλ^{−1/m}h for all λ > 0, with C_ϑ ≥ 1. Let e = {x ∈ I: Ψ ≥ c_7} and |e| = μh. Then
 ∫_{I∖e}log Ψ dx ≤ (1−μ)h log c_7 ≤ h log c_7+μh|log c_7|,
 ∫_elog Ψ dx ≤ ∫_0^∞|{x ∈ e: Ψ > e^r}|dr ≤ h∫_0^∞min(μ,C_ϑe^{−r/m})dr = mμh(1+log(C_ϑ/μ)).
With (6.8) and log c_7 = log c_6−π−2 we get 2 ≤ μ(|log c_7|+m+m log(C_ϑ/μ)). The right side tends to 0 for μ → 0; so μ is bounded from below by a number that depends only on ϑ (and on m, κ_1, K_0, (E_i)).

*(iv) Back to the f_l.* Now fix ϑ with C_8ϑ ≤ c_7/8; this is possible because c_7 and C_8 do not depend on ϑ. Then |F/A−v_0| ≤ c_7/8 on I. So on e: C_2ν^m+|𝒯ν+F/A| ≥ (7/8)c_7. We remove from e
 – the intervals R_j, of total measure ≤ η_0ℓ;
 – the points of E with C_2ν^m > c_7/8; by (2) their measure is ≤ Cθ_3ℓ;
 – the points of E with |𝒯(f̂_l)−𝒯ν| > c_7/8; by (v) their measure is ≤ ¼μϑℓ if κ_0, θ_3, η_0 are small.
For small η_0, θ_3 at least ½μϑℓ is left. There A^{−1}|𝒯(f_l)| = |𝒯(f̂_l)+F/A| ≥ (7/8−1/8−1/8)c_7 ≥ c_7/2, hence max_k|𝒯_i^k(f_l)| ≥ c_7A/(2Σ|γ_k|). This is the assertion.

*(v) One function instead of m functions.* Claim: for every ε > 0 and k ∈ L, |{x ∈ E: |𝒯_i^k(f̂_l: l ∈ L)−𝒯_i^kν| > ε}| ≤ εℓ if κ_0, θ_3, η_0 are small enough, depending on ε and m. The difference is a sum of at most m terms 𝒯_i^k(μ_l: l ∈ L) in which one entry is D = f̂_{l′}−ν and the other entries are f̂_l or ν. Let D = D^♯+Σ_jD_j, D_j = (D−|R_j|^{−1}∫_{R_j}D)1_{R_j}, so D^♯ = D1_E+Σ_j|R_j|^{−1}(∫_{R_j}D)1_{R_j}. By (2) and (3) ‖D^♯‖_1 ≤ (2θ_3+κ_0)ℓ, and by the weak type inequality the terms with D^♯ are > ε/(2m) on a set of measure ≤ C((2θ_3+κ_0)/ε)^{1/m}ℓ. The D_j have mean 0, and ‖D_j‖_1 ≤ 2m_j, m_j = ∫_{R_j}(f̂_{l′}+ν), Σm_j ≤ 2ℓ. Let z_j be the centre of R_j, let Γ ≥ 4, and let x ∈ E satisfy |x−z_j| ≥ Γ|R_j| for all j; this excludes a set of measure ≤ 2Γη_0ℓ. For such x we may replace the kernel by its difference to the value at y_{l′} = z_j. The bound (2.5) for the gradient holds with respect to every variable, so, with the Hardy–Littlewood maximal functions μ_l^∗,
 |𝒯_i^k(…,D_j,…)(x)| ≤ C|R_j|m_jsup_{y∈R_j}∫(|x−y|+max_l|x−y_l|)^{−m−1}Πμ_l(y_l)dy_l ≤ C|R_j|m_j|x−z_j|^{−2}Π_lμ_l^∗(x),
the products being over the m−1 other indices; for the last step divide into the shells where the bracket is ≈ 2^r|x−z_j|, r ≥ 0. So the sum over j is ≤ C𝓜(x)Π_lμ_l^∗(x), 𝓜(x) = Σ_j|R_j|m_j|x−z_j|^{−2}, and ∫𝓜 over the admitted x is ≤ Σ_j2m_j/Γ ≤ 4ℓ/Γ. Since |{μ_l^∗ > Γ^{1/(2m)}}| ≤ CΓ^{−1/(2m)}ℓ and 𝓜 ≤ Γ^{−1/2} off a set of measure 4Γ^{−1/2}ℓ, the sum is ≤ CΓ^{−1/(2m)} off a set of measure ≤ CΓ^{−1/(2m)}ℓ. First choose Γ large, then κ_0, θ_3, η_0 small. ∎

**6.4 Proof of Theorem 3(a).** We use the notation of Sections 2, 3 and 5.

**Lemma 16 (good and split intervals).** *There are κ_1, K_0 (depending only on n, m, the p_l) and then ς > 0 (θ_1 = ¼ in 5.1) with the following property. Let 0 < η ≤ ½, 𝓑 > 0, and suppose that Σ_{R∈𝒮}λ_R ≤ 𝓑Π‖f_l‖_{X_l} for all bounded f_l ≥ 0 with bounded support and all finite η-thin families 𝒮 of cubes that are good for f⃗ and split. Then ‖A_{𝒮,m}‖ ≤ C(η)𝓑 for all Λ-Carleson 𝒮.*
Proof. Let 𝒮 be ½-thin and let the f_l be normalized. By the proof of Lemma 6, Λ_𝒮(f⃗) is at most C_1 times the sum of λ_P over the cubes P of at most C(n) ½-thin families 𝒮′, up to an error C_1(κ_1+K_0^{−1})𝔸 for the cubes that are not good. By the proof of Lemma 11, applied to 𝒮′, the sum of λ_P over the concentrated P ∈ 𝒮′ is ≤ C_1′ς^{nm}𝔸 with C_1′ independent of ς. The good split cubes of 𝒮′ form at most 2/η+1 η-thin families. So Λ_𝒮(f⃗) ≤ C_2′(κ_1+K_0^{−1}+ς^{nm})𝔸+C(η)𝓑. Choose κ_1, K_0 and then ς such that C_2′(κ_1+K_0^{−1}+ς^{nm}) ≤ ½, take the supremum, and use 𝔸 < ∞ and 2.3. ∎

Now let n = 1, and let m ≥ 2 be such that (E_i) holds for the index i that is considered. κ_1, K_0, ς are fixed; γ = 2^{−s} is fixed as in 5.2 (γ ≤ ς/100). Let 𝒮 be a finite η-thin family of good split intervals, η ≤ γ, ‖f_l‖_{X_l} = 1. For R ∈ 𝒮 let ch(R) be the set of the maximal R′ ∈ 𝒮 with R′ ⊊ R, and E_R = R∖∪ch(R). Every R′ ∈ ch(R) lies in an interval of the grid 𝒢(R).

*Several spread functions.* For I-families with |I| ≥ 2 the proof of (5.1) uses only the types (α), (γ), and (β) with e = |I|+2Σ_{l∈L}β_l ≥ m+2β_{min}. If L = {l} and p_l > 2, the exponent e of type (β) can be improved. By (2.2), Hölder's inequality, (3.1) for k ∈ I and (3.2) for l, Σ_Rt_l(R)^{1/p_l}λ_R ≤ Ca ≤ CN (a ≤ CN holds in type (β)). We use this in place of Σ_Rt_l(R)^{1/2}λ_R ≤ CN; then c/a ≤ Π_kt_k(R)^{β_k} ≤ τ_R^{m+p_lβ_l}, and p_lβ_l = p_l−1. Let h(q) = 2−2/q for q ≤ 2 and h(q) = q−1 for q ≥ 2; h is increasing. If m = 2 and |I| ≥ 2, then |L| ≤ 1. So we have proved:
 Σ_{R∈𝓡}λ_R ≤ C(log(e+K))^{M−|I|}(1+Na^{1/ψ_0}) for every I-family 𝓡 with |I| ≥ 2, (6.10)
with ψ_0 = m+2β_{min} for every m ≥ 2, and with ψ_0 = 2+h(p_{min}) if m = 2.

*One spread function.* Let 𝓡 be an {i}-family, that is, a ≤ x_R < 2a for R ∈ 𝓡 and 𝓡 is i-spread. L = {1,…,M}∖{i}. We claim
 Σ_{R∈𝓡}λ_R ≤ C(log(e+K))^m(1+Na^{1/ψ_0})+CNa^{1/(2m−1+2/p_i)}. (6.11)
For R ∈ 𝓡 and l ∈ L let P_l and P_l^σ be the vectors with the coordinates ∫_{R′}f_l/∫_Rf_l and σ_l(R′)/σ_l(R), R′ ∈ ch(R)∪{E_R}. These are 2m probability vectors. R is *unbalanced* if two of them have a distance ≥ κ_0 in ℓ¹, otherwise *balanced*.

(a) *Unbalanced intervals.* We repeat 3.4 with these vectors: if R_0 ∈ 𝒰_g(Q), then every R ∈ 𝒰_{g+1}(Q), R ⊂ R_0, lies in some R′ ∈ ch(R_0), and the same use of Hölder's inequality gives ΣΞ(R) ≤ Σ_{R′∈ch(R_0)}Ξ(R′) ≤ (1−κ_0²/8)^{1/m}Ξ(R_0), so (3.6) holds. The families 𝒰_{g,k} are {i,k}-families; instead of (3.7) we use (6.10) for them. The sum over the g ≤ C_6log(e+K) is ≤ C(log(e+K))^m(1+Na^{1/ψ_0}), and the other g contribute at most C.

(b) *Balanced intervals: which functions see each other.* Let o_l(R) = σ_l(R∖Q_R^1)/σ_l(R) as in 5.2. Every R is split. By (i) of 5.2, i and l see each other if o_l(R) is not smaller than a fixed positive number (c_0 depends on it); by (ii) of 5.2 i sees every l ∈ L if o_l(R) ≤ ¼ for all l ∈ L. So in every case i sees at least one l ∈ L.
*First kind:* σ_l(E_R) ≥ θ_3σ_l(R) for some l ∈ L. Since R is balanced, σ_l(E_R) ≥ ½θ_3σ_l(R) for all l ∈ L (κ_0 ≤ ½θ_3). For an l that sees i, (3.8) and Lemma 1 give, as in (3.10), Σ(σ_l(E_R)/σ_l(R))^{1/2}λ_R ≤ CN. So these R contribute at most Cθ_3^{−1/2}N.
*Second kind:* σ_l(E_R) < θ_3σ_l(R), hence ∫_{E_R}f_l < (θ_3+κ_0)∫_Rf_l, for all l ∈ L. The interval Q_R^1 is a union of intervals of 𝒢(R); so R∖Q_R^1 is, up to a part of E_R, a union of intervals of ch(R), and the numbers o_l(R), l ∈ L, differ at most by κ_0+2θ_3 ≤ 1/16. So either all o_l(R) ≤ ¼ or all o_l(R) ≥ 3/16, and in both cases i sees every l ∈ L. Let 𝓡′ be the family of the R of the second kind.

(c) *Balanced intervals: the field.* Let R ∈ 𝓡′. Lemma 15 applies with R_j = the intervals of ch(R): (1) is the goodness of R, (2) and (3) hold with θ_3+κ_0 and κ_0 in place of θ_3 and κ_0, and Σ|R_j| ≤ η|R|. We fix κ_0, θ_3 and then η so small that Lemma 15 can be used. So there is H_R ⊂ E_R with |H_R| ≥ c_5|R| and max_k|𝒯_i^k(f_l: l ∈ L)| ≥ c_5Π_{l∈L}⟨f_l⟩_R on H_R. The sets H_R are disjoint. With (6.1)
 Σ_{R∈𝓡′}(Π_{l∈L}⟨f_l⟩_R)^{p_i′}σ_i(H_R) ≤ CΣ_{k∈L}∫|𝒯_i^k(f_l: l ∈ L)|^{p_i′}σ_i ≤ (CN)^{p_i′}. (6.12)
This is the statement (A_i) of 5.4. Let t_l(R) = σ_l(H_R)/σ_l(R), 1 ≤ l ≤ M. As 𝓡 is i-spread, (3.1), (6.12) and Hölder's inequality give Σ_{𝓡′}t_i(R)^{β_i}λ_R ≤ CN (as in the proof of Lemma 8(ii)); and (3.8) with H_R in place of E_R and Lemma 1 for the places l, i give Σ_{𝓡′}t_l(R)^{1/2}λ_R ≤ CN for l ∈ L. By (2.4), c/a ≤ Π_lt_l(R)^{β_l} ≤ τ_R^e, where τ_R is the largest of the numbers t_i^{β_i} and t_l^{1/2} (l ∈ L), and
 e = 1+2Σ_{l∈L}β_l = 1+2(m−β_i) = 2m−1+2/p_i.
So Σ_{R∈𝓡′}λ_R ≤ CNa^{1/e}. This proves (6.11).

*End of the proof.* Let m = 2, ψ_0 = 2+h(p_{min}). By Lemmas 13 and 14 (E_i) holds for i = 1, 2, 3. In (6.11) 2m−1+2/p_i = 3+2/p_i ≥ ψ_2. For p_{min} > 2 this is clear. For p_{min} ≤ 2 it says 1/p_i+1/p_{min} ≥ ½: this is clear if p_i = p_{min}, since then 1/p_i ≥ 1/3; otherwise let q be the third exponent; 1/q ≤ 1/p_{min} and 1/q+1/p_{min} < 1 give 1/q < ½, and 1/p_i+1/p_{min} = 1−1/q. Also ψ_0 ≥ ψ_2. So for all {i}-families Σλ_R ≤ C(log(e+K))²(1+Na^{1/ψ_2}). By Lemma 9 for the families 𝒮^∗_{ν,i} and summation over i and over 2^ν ≤ K we get Σ_{R∈𝒮}λ_R ≤ C(log(e+K))²NK^{1/ψ_2} (N ≥ c; the terms 1 are absorbed). Lemma 16 gives the first inequality of (a), since K = [w⃗]^{1/p}. For the second one note that a ≤ CN whenever a family of type (α) or (β), or the family of the R of the first or of the second kind in (b), is not empty (Lemma 1 for one interval, as in 3.5). So a may be replaced by min(a,CN) in (6.10) and (6.11); there are at most C log(e+K) values of ν, and K ≤ CN^{3/2} by Lemma 4. ∎

**6.5 The examples for p_{min} > 2 (all n ≥ 1, m ≥ 2).** Let p_{min} = min(p′,p_1,…,p_m) > 2 and p_{max} = max(p′,p_1,…,p_m). We show that there are w⃗_J, [w⃗_J] → ∞, and 2-Carleson 𝒮_J with
 ‖A_{𝒮_J,m}‖ ≥ c(log(e+[w⃗_J]))^{−C}[w⃗_J]^{1/(pe)}N_2(w⃗_J), once with e = m−1+p_{min} and once with e = 2m−1+2/p_{max}. (6.13)
For m = 2 this is Theorem 3(b) for p_{min} > 2.

*First example: one core, all other functions with peaks.* Take the construction of 5.3 with p_{j_0} = p_{min}, P = p_{j_0}′ < 2, and now
 χ = J^{1−1/P} (≤ J^{1/2}).
All steps of the proof of Proposition 3 remain valid, except the estimate of the main part 𝔐 in (f); only there P ≥ 2 and the value of χ were used (everywhere else χ ≤ J, λχ ≤ 1 and δ = χ^{−4} are enough). For P ≤ 2 we have (Σ_I|v_I|²1_{D_I})^{P/2} ≤ Σ_I|v_I|^P1_{D_I}, so by Burkholder's inequality and (5.9)
 ‖𝔐‖_{L^P(w)} ≤ C(Σ_I|v_I|^Pw(D_I))^{1/P} ≤ C(JL)^{1/P}χ^m.
All other parts are ≤ CJLχ^{m−1} = CLJ^{1/P}χ^m. So N_2 ≤ CLJ^{1/P}χ^m, while (i) and (iii) of Proposition 3 hold as before: K ≈ (JL)^{1/P}χ^m and ‖A_{𝒮,m}‖ ≥ cJL^{1/P}χ^m. Hence ‖A_{𝒮,m}‖ ≥ cL^{−1}J^{1−1/P}N_2 = cL^{−1}χN_2. As J^{1/P} = χ^{1/(P−1)} and 1/(P−1) = p_{min}−1, K ≈ L^{1/P}χ^{m−1+p_{min}}. This is (6.13) with e = m−1+p_{min}.

*Second example: one function with peaks, all others with a common core.* (This is the third example of [A, 7.8] with different exponents.) Let p_{i_0} = p_{max}, P = p_{i_0}′ < 2, {q_1,…,q_m} = {p_l: l ≠ i_0}, 1/P = Σ1/q_j, r = mP. As in 5.3 we regard the forms Λ_j^{Mk}, 1 ≤ k ≤ m, 1 ≤ j ≤ n, as m-linear operators T with the variable y = y_{i_0}, acting on the f_l, l ≠ i_0. Their kernels are functions of the m differences y_{i_0}−y_l, homogeneous of degree −mn, smooth off 0, and odd.

**Proposition 4.** *Let m ≥ 2, 1 < q_1,…,q_m < ∞, 1/P = Σ1/q_j, 1 < P ≤ 2, r = mP. Let T_1,…,T_s be m-linear Calderón–Zygmund operators with kernels K_a ∈ C¹(ℝ^{mn}∖{0}), homogeneous of degree −mn, such that for some unit vector e and all signs ς_j, K_a(−ς_1e,…,−ς_me) = −K_a(ς_1e,…,ς_me). For all large J there are weights w, σ with w^{1/P}σ^{m−1/P} = 1 and a 2-Carleson family 𝒮 such that, with L = ⌈C_2log₂J⌉,*
 (i) sup_Q⟨w⟩_Q⟨σ⟩_Q^{r−1} ≈ (JL)^{r−1}J^{P/2}; (ii) *the norms of T_1,…,T_s from ΠL^{q_j}(σ^{1−q_j}) to L^P(w) are ≤ C(JL)^m;* (iii) *the norm of A_{𝒮,m} is ≥ cJ^{m+1/2}L^{m−1/P}.*

*(6.13) follows.* Let σ_l = σ for l ≠ i_0 and σ_{i_0} = w; as Σ_{l≠i_0}β_l = m−1/P, (2.1) holds, and K = sup(⟨w⟩⟨σ⟩^{r−1})^{1/P} ≈ (JL)^{m−1/P}J^{1/2}. Moreover ‖A_{𝒮,m}‖ ≥ cL^{−1/P}J^{1/2}N_2, and J^{m−1/P+1/2} = (J^{1/2})^{2m+1−2/P} with 2m+1−2/P = 2m−1+2/p_{i_0}. ∎

*Proof of Proposition 4.* We use the tree, the nodes and the function called w_0 in 5.3; this function is now called σ_0, and w_0 := σ_0^{1−r}. (r there and here is mP; the proof of (N1)–(N3) does not use P ≥ 2.) Let δ = J^{−P}, g(z) = (max(|z|,δ)/ρ)^{−n−1/2} for |z| ≤ ρ, g = 1 for |z| > ρ; so ∫_{|z|≤ρ}g ≈ J^{P/2} and ∫_{|z|≤ρ}|z|^Pg ≤ C. Let w = w_0(x)g((x−c_I)/ℓ_k) on B_I, I ∈ 𝒫, |I| = k, w = w_0 elsewhere, and σ = w^{−1/(r−1)} ≤ σ_0.
*Masses.* σ = σ_0 off the peaks. By (N1) σ(D_ν) ≈ σ_0(D_ν) ≈ 2^{−k(ν)}, σ(Z_I) ≤ C2^{−|I|}/J, σ(E_ν) ≤ C2^{−k(ν)}/(JL) for k(ν) ≤ J−2, and σ(D_{I+}) = σ(D_{I−}) by symmetry. As σ_0 ≥ c(JL)^{−1}2^{−k(ν)}ϱ_ν^{−n} on D_ν,
 w_0 ≤ C((JL)2^{k(ν)}ϱ_νⁿ)^{r−1} on D_ν, w_0(E_ν) ≤ C(JL)^{r−1}2^{k(ν)(r−1)}ϱ_ν^{nr}, (6.14)
 w(B_I) ≈ (JL)^{r−1}2^{k(r−1)}ℓ_k^{nr}J^{P/2}, ∫_{B_I}(|x−c_I|/ℓ_k)^Pw ≤ C(JL)^{r−1}2^{k(r−1)}ℓ_k^{nr}. (6.15)
*(i)* is proved as the corresponding statement in 5.3. For cubes of the first kind of side s ≥ dist(0,Q), s ≥ δ (after a dilation), ⟨g⟩_Q⟨g^{−1/(r−1)}⟩_Q^{r−1} ≤ Cs^{−n}J^{P/2}s^{n+1/2} ≤ CJ^{P/2}. For the other cubes that do not lie in a set where the weights are comparable to constants, ⟨σ⟩_Q ≤ C2^{−k(ν)}ϱ_ν^{−n} and ⟨w⟩_Q ≤ C(JL)^{r−1}J^{P/2}2^{k(ν)(r−1)}ϱ_ν^{n(r−1)}, since Σ_{I:D_I⊂D_{I^♯}}2^{|I|(r−1)}ℓ_{|I|}^{nr} ≤ C2^{k(ν)(r−1)}ϱ_ν^{nr} because (2λⁿ)^r ≤ ½. Lower bound: Q = [−1,1]ⁿ.
*(iii)* Let f_j = σ1_{D_∅}, ‖f_j‖_{L^{q_j}(σ^{1−q_j})}^{q_j} = σ(D_∅) ≤ C. With the cubes Q_I of 5.3 the sum of the A_{𝒮,m}(f_1,…,f_m) over the 3ⁿ families is ≥ c(2^{−k}ℓ_k^{−n})^m on B_I, |I| = k. By (6.15) the P-th power of its norm in L^P(w) is ≥ cΣ_{I∈𝒫}2^{−kr}ℓ_k^{−nr}w(B_I) ≥ c(JL)^{r−1}J^{P/2}Σ_{I∈𝒫}2^{−|I|} ≥ cJ^{r+P/2}L^{r−1}.
*(ii)* Let T be one of the T_a with the kernel K, and f_j = φ_jσ, ‖φ_j‖_{L^{q_j}(σ)} = ‖f_j‖_{L^{q_j}(σ^{1−q_j})} = 1, bounded with bounded support. We show ∫|T(f⃗)|^Pw ≤ C(JL)^r. For x ∈ D_∅ let Φ_j(x) = sup{σ(D_ν)^{−1}∫_{D_ν}|f_j|: x ∈ D_ν}. The nodes are nested or disjoint; so ‖Φ_j‖_{L^{q_j}(σ)} ≤ C, and
 ∫_{D_ν}|f_j| ≤ C2^{−k(ν)}inf_{D_ν}Φ_j, ∫_E|f_j| ≤ σ(E)^{1/q_j′}‖φ_j1_E‖_{L^{q_j}(σ)}, ∫_{|y|>1/2}|f_j||y|^{−n}dy ≤ C(JL)^{−1/q_j′}. (6.16)
A point lies in at most 2JL nodes and in at most J+1 sets D_I. So for G ≥ 0
 Σ_ν2^{−k(ν)}inf_{D_ν}G ≤ CJL∫_{D_∅}Gσ, Σ_I2^{−|I|}inf_{D_I}G ≤ CJ∫_{D_∅}Gσ. (6.17)
Let s_j = q_j/P, so Σ1/s_j = 1, ∫Π_jΦ_j^Pσ ≤ C, and Π_{j≠j_0}Φ_j^P has a norm ≤ C in L^{s_{j_0}′}(σ).
*Variables far away.* For x ∈ D_∅ the part of T(f⃗)(x) with some |y_j| > ½ is ≤ C by (6.16), since there |K| ≤ CΠmax(1,|y_j|)^{−n} (for x close to the boundary of D_∅ and all |y_j| > 3/8 use the bound without weights, as σ_0 ≈ (JL)^{−1} for |y| > 3/8). By (6.14), (6.15) w(D_∅) ≤ C(JL)^{r−1}J^{P/2} ≤ C(JL)^r, because P ≤ 2. So these parts are harmless, and we may assume y_j ∈ D_∅.
(a) *x ∈ E_ν, x ∉ B(c_I,2ρℓ_{|I|}) for all I ∈ 𝒫.* There w = w_0. The term with f_j1_{E_ν^*} for all j: w_0 and σ_0 are comparable to constants on E_ν^*, σ^{1−q_j} ≥ σ_0^{1−q_j}, and w_0^{1/P}σ_0^{m−1/P} = 1; by the bound without weights the contribution is ≤ CΣ_νΠ_j‖φ_j1_{E_ν^*}‖^P ≤ C. In the other terms the points are separated, and by (5.4), (6.16) they are at most CΣ_{ν′:D_ν⊂D_{ν′}}(2^{−k(ν′)}ϱ_{ν′}^{−n})^minf_{D_ν}Π_jΦ_j ≤ C(2^{−k(ν)}ϱ_ν^{−n})^minf_{D_ν}Π_jΦ_j, because 2^{−k(ν′)}ϱ_{ν′}^{−n} grows at least by the factor 2 with every step to a smaller node, except from (I,ς,L) to Iς, where it does not decrease. By (6.14), (6.17) the contribution is ≤ C(JL)^{r−1}Σ_ν2^{−k(ν)}inf_{D_ν}Π_jΦ_j^P ≤ C(JL)^r.
(b) *x ∈ B(c_I,2ρℓ_k), I ∈ 𝒫, |I| = k, and all y_j ∈ D_{I+}∪D_{I−}.* For y_j ∈ D_{Iς_j} we have x−y_j = −ς_j(ℓ_k/4)e+O(λℓ_k+|x−c_I|). So up to an error ≤ Cℓ_k^{−mn}(λ+|x−c_I|/ℓ_k)Π_j∫_{D_I}|f_j| this term is
 Σ_{ς_1,…,ς_m}(ℓ_k/4)^{−mn}K(−ς_1e,…,−ς_me)Π_jF_{j,ς_j}, F_{j,ς} = ∫_{D_{Iς}}f_j = ½(S_j+ςΔ_j), S_j = F_{j,+}+F_{j,−}, Δ_j = F_{j,+}−F_{j,−}.
We expand the products. By hypothesis Σ_{ς⃗}K(−ς_1e,…,−ς_me) = 0, so S_1⋯S_m does not occur, and the term is ≤ Cℓ_k^{−mn}Σ_{j_0}|Δ_{j_0}|Π_{j≠j_0}2^{−k}inf_{D_I}Φ_j. Let 𝔉_k be the σ-field on (D_∅,σdx) generated by the D_{I′}, |I′| ≤ k, and 𝒟_kφ the martingale differences. As σ(D_{I+}) = σ(D_{I−}), |Δ_j| ≤ C2^{−k}|d_{j,I}|, where d_{j,I} is the difference of the values of 𝒟_{k+1}φ_j on D_{I+} and D_{I−}. With (6.15), w(B(c_I,2ρℓ_k)) ≤ Cw(B_I), and P ≤ 2 these terms contribute at most
 C(JL)^{r−1}J^{P/2}Σ_{j_0}Σ_{I∈𝒫}2^{−|I|}|d_{j_0,I}|^Pinf_{D_I}Π_{j≠j_0}Φ_j^P ≤ C(JL)^{r−1}J^{P/2}Σ_{j_0}∫Σ_{1≤k<J}|𝒟_kφ_{j_0}|^PΠ_{j≠j_0}Φ_j^Pσ
 ≤ C(JL)^{r−1}J^{P/2}J^{1−P/2}Σ_{j_0}∫(Σ_k|𝒟_kφ_{j_0}|²)^{P/2}Π_{j≠j_0}Φ_j^Pσ ≤ C(JL)^{r−1}J
by Hölder's inequality with s_{j_0}, s_{j_0}′ and Burkholder's inequality in L^{q_{j_0}}(σ). By (6.15), (6.17) the errors contribute at most C(JL)^{r−1}(λ^PJ^{P/2}+1)Σ_I2^{−|I|}inf_{D_I}Π_jΦ_j^P ≤ C(JL)^{r−1}J.
(c) *x as in (b), all y_j ∈ B_I^* = B(c_I,ℓ_k/16).* After a dilation and a translation the weights are g and g^{−1/(r−1)}. Let 2^{−l_0} ≈ δ, F_l = {2^{−l−1} < |z| ≤ 2^{−l}} for l < l_0, F_{l_0} = {|z| ≤ 2^{−l_0}}. For x ∈ F_k the part with y_j ∈ F_{l_j}, |l_j−k| ≤ 2 for all j, is bounded without weights (the constants cancel as in (a)); the sum over k is ≤ C. In the other parts |K| ≤ C2^{mnl_∗} with l_∗ = min(k,l_1,…,l_m), so they are at most
 CΣ_{l≤k}2^{mnl}Π_j∫_{|z|≤2^{−l}}|h_j| ≤ CΣ_{l≤k}2^{mnl}Π_j(2^{−ln−l(n+1/2)/(r−1)})^{1/q_j′} = CΣ_{l≤k}2^{−l/(2P)} ≤ C,
h_j being the dilated functions with norm ≤ 1, because Σ1/q_j′ = m−1/P = (r−1)/P. As ∫g ≈ J^{P/2}, these terms contribute ≤ CJ^{P/2}Σ_IΠ_j‖φ_j1_{B_I^*}‖^P ≤ CJ^{P/2}.
(d) *x as in (b), all y_j ∈ D_I, the other cases.* Then y_{j_0} ∈ Z_I for some j_0, and |K| ≤ Cℓ_k^{−mn}. With s = s_{j_0}, P/q_{j_0}′ = P−1/s, σ(Z_I) ≤ C2^{−k}/J, (6.15), (6.16) the contribution is at most
 C(JL)^{r−1}J^{P/2}J^{−P+1/s}Σ_I‖φ_{j_0}1_{Z_I}‖^P(2^{−k})^{1−1/s}inf_{D_I}Π_{j≠j_0}Φ_j^P ≤ C(JL)^{r−1}J^{−P/2+1/s}J^{1−1/s} ≤ C(JL)^r,
by Hölder's inequality with s, s′ for the sum over I and (6.17).
(e) *x as in (b), some y_j ∉ D_I.* Let ν ⊋ I be the smallest node that contains x, y_1,…,y_m. If ν = (I^−,ς,b), I = I^−ς, then some y_{j_0} lies in E_ν, |K| ≤ Cϱ_ν^{−mn}, ϱ_ν = 2^{L−b}ℓ_k, and σ(E_ν) ≤ C2^{−k}/(JL); the estimate of (d) applies with the additional factor 2^{−(L−b)mnP}, and we sum over b. For all larger ν together (5.4) gives the bound C(2λⁿ)^m(2^{−k}ℓ_k^{−n})^minf_{D_I}Π_jΦ_j, which contributes ≤ C(2λⁿ)^r(JL)^{r−1}J^{P/2}J ≤ C if C_2 is large.
(f) *x ∉ D_∅.* There w = (JL)^{r−1}, and as in (e) of 5.3 (Hardy's inequality, ∫_{|y|≤3/8}|f_j| ≤ C) the contribution is ≤ C(JL)^{r−1}. ∎

**6.6 Remarks.**

*Remark 6.1 (which operators are used).* For m = 2, n = 1 the family (F2) consists of the two operators R^{(1)}, R^{(2)}. In (6.12) all differences and adjoints of both are used.

*Remark 6.2 (equal functions; a substitute for the theorem of Stein on H¹).* Let n = 1, m ≥ 2, let f ≥ 0 be bounded with support in an interval Q, and Mf the Hardy–Littlewood maximal function. Then
 ∫_QMf dx ≤ C(∫_ℝ|R^{(1)}(f,…,f)|^{1/m}dx+∫f dx). (6.19)
Proof. Let 𝒟 be one of the three dyadic lattices for which Mf ≤ C max_𝒟M^𝒟f, and let 𝒮 ⊂ 𝒟 be the family of its principal intervals: the maximal ones that meet Q and have length ≤ |Q|, and with R the maximal R′ ⊊ R with ⟨f⟩_{R′} > Λ⟨f⟩_R. For large Λ it is η-thin, and ∫_QM^𝒟f ≤ C(Λ)(Σ_{R∈𝒮}|R|⟨f⟩_R+∫f). (𝒮 may be infinite; take finite parts.) If ⟨f⟩_{2^kR} > K_02^{k/(2m)}⟨f⟩_R for some k ≥ 1, then ⟨f⟩_R ≤ K_0^{−1}inf_{E_R}Mf; the sum of |R|⟨f⟩_R over these R is ≤ CK_0^{−1}∫_{3Q}Mf, and ∫_{3Q}Mf ≤ C(∫_QMf+∫f). As in Lemma 6 one also reaches ∫_{R^∘}f ≥ κ_1∫_Rf, with an error Cκ_1∫_{3Q}Mf. For the other R parts (i)–(iv) of the proof of Lemma 15 (with f_l = f for all l, i = M, Lemma 13; (v) is not needed, and the points where f^m is large are not removed) give a set H_R ⊂ E_R, |H_R| ≥ c|R|, on which |R^{(1)}(f,…,f)|+f^m ≥ c⟨f⟩_R^m. So |R|⟨f⟩_R ≤ C∫_{H_R}(|R^{(1)}(f,…,f)|^{1/m}+f)dx. We add over R; for small κ_1, K_0^{−1} the terms with ∫_{3Q}Mf are absorbed (Mf is bounded). ∎
For n = 1 this is the statement (9.1) that is asked for in [A, Section 9]; see `NOTE_FOR_A.md`. It is what is missing there for the family (F2), equal weights and p < 2. [proved, not audited]

*Remark 6.3 (m ≥ 3, n = 1).* By Lemma 13 the family with I = {M} causes no problem for any m. So for n = 1 and all m ≥ 2, 1 < p_i < ∞, the number μ in ψ (Theorem 2(a)) can be replaced by min_{i≤m}1/p_i. I have not looked for (E_i), i ≤ m, if m ≥ 3; for p_{min} ≤ 2 it is not needed.

*Remark 6.4 (n ≥ 2).* The proof of Lemma 12 uses one complex variable. In ℝ^{n+1}, n ≥ 2, the function log|∇φ| of a harmonic function φ is not subharmonic, and |∇φ|^q is subharmonic only for q ≥ (n−1)/n (Stein and Weiss). In the m-linear problem the boundary values of ∇w are only in L^{1/m,∞}, so one needs an exponent q < 1/m ≤ ½ ≤ (n−1)/n. The other steps (Lemmas 15, 16 and 6.4) do not use n = 1 in an essential way. So for n ≥ 2 what is missing is an analogue of Lemmas 12 and 14: *for one non-negative function ν, the fields 𝒯_i^kν+const (k ∈ L) and ν cannot all be small at most points of a cube.* For functions ν that depend on one coordinate only this follows from the case n = 1. I expect that it is true for all n [heuristic]. For i = M one can try the function w = ∫_0^∞u^mg_tdτ in ℝⁿ, as in Lemma 13, and the integrals I_q(t) = ∫|∇w(x,t)|^qdx (on a torus). If ν is a finite sum of point masses, then |∇w|^q is of size (|x|+t)^{−mnq} near each of them, and I_q(t)−I_q(0) contains a term −ct^{n−mnq} besides terms O(t). So one may ask whether I_q is non-increasing for n−mnq ≤ 1, that is for (n−1)/(mn) ≤ q < 1/m; this range is not empty. For m = 1 this is true by the theorem of Stein and Weiss, for n = 1 (q = 0, logarithm) it is contained in the proof of Lemma 12. Small numerical experiments for m = 2, n = 2, 3 (`onestep_nd.py`, `levelwise_nd.py`) did not contradict it [numerical]. For m = 2 and p ≥ 2 one needs the indices i = 1, 2, and there I have no candidate for w if n ≥ 2 (the difference 𝒯_i^2−𝒯_i^3 is not a gradient). A test for one step of a scale-separated construction, n = 2, i = 1 (`onestep_nd_i1.py`), also supports the expected inequality [numerical].

---

## 7. Bearing on the question, and what stays open

*The question (M3)* was: with which power of the joint characteristic is ‖A_{𝒮,m}‖ bounded by the largest norm of the family (F1) or (F2), if the m functions carry different weights, and is it the same power as for equal weights?

1. *Family (F1), n ≥ 2: complete answer.* For all m ≥ 2, 1 < p_i < ∞, p > 1 the exact exponent is γ_1 = 1/(mp+min(p−1, p/max p_i)), and it is attained. For m = 2, p_1 = p_2 = 4, p = 2 it is 2/9. It is larger than for equal weights (1/5) whenever p−1 > p/max p_i. The exact power of the norm is 1+1/m, up to logarithms, for equal and for different weights.
2. *Family (F2).* Let p_{min} = min(p′,p_1,…,p_m) ≤ 2; this is so for all p ≥ 2. If m ≥ 3 (n ≥ 1), or if m = 2 and n = 1, the exponent is 1/(p(m+2β_{min})), up to powers of logarithms; for p ≥ 2 it is 1/(mp+2), the same as for equal weights. So here different weights do not lose more. For m = 2, p_1 = p_2 = 4, p = 2, n = 1 it is 1/6. For m = 2, n = 1 and p_{min} > 2 (then p < 2) it is 1/(p·min(1+p_{min},3+2/p_{max})). For m = 2, n ≥ 2 and p ≥ 2 the exponent lies between 1/(2p+2) and 1/(2p+2p/max p_i), in the case above between 1/6 and 1/5.
3. *Trivial weights.* If one of the w_i is constant, only a power of the logarithm is lost for m = 2 ([SL4, Theorem 2]); if two of them are constant, nothing is lost ([SL4, Theorem 1]). The case p_i → ∞ is not a limit of this kind: for p_i → ∞ the exponent of (F1) tends to 1/(mp), its largest value.

**Open.** (O1) Family (F2), m = 2, n ≥ 2: the exponent. What is missing is stated in Remark 6.4. (O2) Family (F2), m ≥ 3, p_{min} > 2 (so p < 2): the exponent lies between 1/(p·min(m−1+p_{min},2m−1+2/p_{max})) (6.5) and 1/(pψ) (Theorem 2(a)). One should also consider examples in which 2, …, m−1 of the functions have a common core; I did not do this. (O3) p ≤ 1. (O4) The logarithms in Theorem 1(c) and Theorems 2, 3. (O5) Other families of m-linear homogeneous kernels; Proposition 2 applies to every family with a common zero K_a(u,…,u) = 0, Proposition 3 to every family with K_a(−e,…,−e) = −K_a(e,…,e), Proposition 4 to every family with K_a(−ς_1e,…,−ς_me) = −K_a(ς_1e,…,ς_me) for all signs.

**Ledger.** Theorems 1 and 2, Propositions 1–4: [proved]. Theorem 3(b): [proved]. Theorem 3(a): [proved, computer-assisted]: the inequalities (C1)–(C3) of Lemma 14 were checked by a program in double precision with explicit error bounds, not with interval arithmetic; everything else in Section 6 is proved in the text. Lemmas 12, 13, 15, 16 and (6.19): [proved]. The expectation that the exponents for m = 2 are the same for all n: [heuristic]. Nothing in this file is conditional; [A] is quoted for comparison and for credit only. Not yet audited.

---

## 8. Literature

[A] `targets/sparse-information-loss-5/constructor_A.md` (equal weights, the same day, not yet audited): Lemma 2 (dilated cubes) and Lemma 6 (two distances from the slab) are used here with proofs for different functions; the idea to use Hölder's inequality on hidden sets and two random signs at once is there, too. I found the form of Section 3 (all M functions symmetric, spread families) independently and read [A] before writing. [SL2], [SL3], [SL4] `targets/sparse-information-loss-2`, `-3`, `-4`, files `constructor_A.md`: [SL2, Lemma 1] (thinning), [SL3, 3.4] (the lattice in 4.3), [SL4, Section 6] (the example for equal weights; Section 4 here follows it).
[LN] A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), 225–265: the question (Section 14), and the setting of Theorem 17.1 there (different weights).
[LOPTT] A. K. Lerner, S. Ombrosi, C. Pérez, R. H. Torres, R. Trujillo-González, Adv. Math. 220 (2009), 1222–1264: multiple weights; Theorem 3.11 (all m-linear Riesz transforms bounded ⟹ [w⃗] < ∞). Theorem 1(d) is a quantitative version for the family (F1).
[GT] L. Grafakos, R. H. Torres, *Multilinear Calderón–Zygmund theory*, Adv. Math. 165 (2002), 124–164: boundedness L^{q_1}×…×L^{q_m} → L^q for 1 < q_i < ∞, the weak type L¹×…×L¹ → L^{1/m,∞}, stability under transposition, the kernel representation off the diagonal. Used for the Riesz transforms, their transposes, and smooth homogeneous kernels.
[GT2] L. Grafakos, R. H. Torres, *Maximal operator and weighted norm inequalities for multilinear singular integrals*, Indiana Univ. Math. J. 51 (2002), 1261–1276: maximal truncations of m-linear Calderón–Zygmund operators. Used only for bounded functions with compact support, in (E3).
[LMS] K. Li, K. Moen, W. Sun, J. Fourier Anal. Appl. 20 (2014), 751–765: ‖A_{𝒮,m}‖ ≤ C[w⃗]^{max(1,p_1′/p,…,p_m′/p)}, sharp. Not used; it is another source for 𝔸 < ∞.
[Ler13] A. K. Lerner, Int. Math. Res. Not. IMRN 2013, no. 14, 3159–3170, Section 3; [CR] J. M. Conde-Alonso, G. Rey, Math. Ann. 365 (2016), 1111–1135: pointwise bounds for positive dyadic operators of higher complexity (compare Lemma 5).
[SW] E. M. Stein, G. Weiss, *On the theory of harmonic functions of several variables I*, Acta Math. 103 (1960), 25–62, and E. M. Stein, *Note on the class L log L*, Studia Math. 32 (1969), 305–310: for m = 1 the subharmonicity of |F|^q, q ≥ (n−1)/n, and the characterization of L log L by Riesz transforms. Lemma 12 and (6.19) take their place for m ≥ 2, n = 1. Not used in proofs.
Standard facts: Mehler's formula; Khinchine's inequality; Burkholder's square function inequality for martingales in L^q, 1 < q < ∞ (for a general finite measure); boundedness of the dyadic maximal function with respect to a measure; Hardy's inequality.

*Verdicts.* Theorem 1: NEW AS FAR AS I KNOW; no search of the literature beyond the lists in [SL2]–[SL4] and [A] was made for this file. The upper bounds by the characteristic alone are [LMS].

---

## 9. The steps an auditor should attack first

1. Lemma 1: the same signs in both functions; the sign of the numerator does not depend on the other M−2 variables, which are not restricted to R; the case that one of the two places is M (the variable x).
2. Lemma 2: the martingale property of (g_k), and the use of strict convexity for q < 2 in (ii). The family ℱ contains cubes with smaller averages; so ⟨g⟩_F does not grow along chains.
3. Lemma 3: the exponents κ_l; both exponent vectors (1/p_l) and (β_l/m) have the sum 1.
4. Lemma 5: the counting of the pairs (R,U_1), in particular if P_0 is not one of the P_R′. Lemma 6: κ_1, K_0 are chosen before η; the constant C_1 does not depend on η.
5. 3.2: for i = i(R) all other principal cubes contain π_i(R); so all γ_l are constant on 𝒞. Lemma 9 uses only one class of x_R.
6. Lemma 8(ii): the exponent e; for k ∈ I the packing Σγ_k^{p_k}σ_k(R) ≤ C is used, for k ∉ I only the disjoint sets H_R.
7. 3.4: the families 𝒰_{g,k} are k-spread; the decay (3.6) does not use f_i; in (3.7) the constant is independent of g; the polynomial bound for large g.
8. 3.5: (3.8) for p_k < 2, and that balanced cubes give (3.10) for all k ∈ L, not only for one.
9. Lemma 10: the order of the parameters; c_2, C_3 do not depend on δ_1, δ_2, ε_0, γ, θ, κ_0, η; the far part V contains all terms with at least one y_l ∉ R, so only the products in (G2) are needed; the central cubes (G1) are needed to place G_d inside R.
10. 3.7: 2m−2+2/p_i ≥ m+1/p_i needs m ≥ 2; the logarithm in (3.3) is harmless because γ_2(i) < 1/(m+μ).
11. 4.1: the exponents of g in σ_l; 4.4, B1: with different exponents q_l one needs −1/(q_l−1), so that every U_k(h_j) is bounded.
12. 5.2: the types (α), (β), (γ) and the statements (i), (ii); for |I| ≥ 2 the exponent e = |I|+2Σ_{l∈L}β_l is ≥ m+2β_{min}.
13. Lemma 12: the signs. ∂̄Φ = −iD with D ≥ 0 real; the real part of 2i∬∂̄log Φ is 2∬D Re(1/Φ) ≥ 0; the vertical sides contribute at most πh in total; v_0 is a real constant and does not change ∂̄Φ. The passage ε → 0 for the logarithm (Fatou, uniform integrability of the positive part).
14. Lemma 14: that 𝒯 is a combination of the two adjoint operators only (the numbers p_n(0) = b_n are the exact Taylor coefficients of Θ, for all n); the formula for R_n; the sign of −∂_t in (6.7); the substitution that leads to W(y,q). The programs `verify_cert.py` and `cert_sanity.py`. A second program, written independently from the statements (C1)–(C3), would be useful.
15. Lemma 15: c_6, c_7 do not depend on ϑ, only μ does; so ϑ can be chosen after c_7. In (6.8) the height h is equal to the length of I. Part (v): only the masses of the f_l in the R_j are compared, not their distribution inside R_j.
16. 6.4: "balanced" is defined with the children of R in 𝒮, not with a grid; the decay (3.6) for unbalanced intervals needs only that the smaller intervals of the family lie in children. For balanced intervals of the second kind i sees all l ∈ L.
17. 6.4: the improved exponent m+p_l−1 for L = {l}, p_l > 2, uses a ≤ CN; last step: 1/p_i+1/p_{min} ≥ ½ for m = 2.
18. 6.5, first example: where P ≥ 2 was used in 5.3. Proposition 4: the hypothesis on K kills S_1⋯S_m; P ≤ 2 is used in J^{1−P/2} and in w(D_∅) ≤ C(JL)^r; part (c) uses |K| ≤ C2^{mnl_∗} with the smallest index l_∗.
