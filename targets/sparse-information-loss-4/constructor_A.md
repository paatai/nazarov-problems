Curated by Paata Ivanisvili

# N028. m-linear sparse operators: a power of the characteristic is lost for m = 1, the square root of a logarithm for m = 2, nothing for m ≥ 3

Problem: N028 (what information is lost when Calderón–Zygmund operators are replaced by sparse operators; Lerner and Nazarov ask it for the operators A_{𝒮,m}, m ≥ 1). Role: constructor A, folder `targets/sparse-information-loss-4`. Started 22 December 2026, 06:32 PT; times of the versions in `MAIN_READY.txt`.

**Status: PROVED** (Theorems 1–4). Theorem 1 is self-contained. Theorem 2(b) and Theorem 4 use the weights and the gluing lemma of `targets/sparse-information-loss/constructor_A.md` (called **[SL1]**, audited). Exact exponents in Theorem 3 are open.

**What is proved, in words.** Let one of the m functions carry a weight. The other m−1 functions can be chosen freely, and this changes the answer. For m ≥ 3 nothing is lost: one m-linear operator, a difference of two m-linear Riesz transforms, controls all sparse operators, for every pair of weights. For m = 2 exactly the factor (log[w])^{1/2} is lost against the two bilinear Riesz transforms with derivatives in x_1 (n ≥ 2). For m = 1 a power of [w] is lost. If all m functions carry weights (multiple weights, diagonal case), a power is lost for every m, and its exponent is of the order 1/m.

    10|---

## Claims

**Definitions.** n, m ≥ 1. Cubes have sides parallel to the axes, ℓ(Q) is the side, ⟨f⟩_Q the Lebesgue mean. A weight is a locally integrable function ≥ 0. A family 𝒮 of cubes of a dyadic lattice 𝒟 ([LN, Definition 2.1]) is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟.
 A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R, A_𝒮 = A_{𝒮,1}.
The m-linear Riesz transforms are, up to a constant factor,
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫ (x−y_i)_j |(x−y_1,…,x−y_m)|^{−mn−1} f_1(y_1)…f_m(y_m) dy_1…dy_m, 1 ≤ i ≤ m, 1 ≤ j ≤ n
(Euclidean norm in ℝ^{mn}; for m = 1 these are the Riesz transforms). D^{(i,k)} = R_1^{(k)}−R_1^{(i)}; its kernel is (y_i−y_k)_1|(x−y_1,…,x−y_m)|^{−mn−1}. Norms of operators are taken over functions f_1,…,f_m (in (1) below: f_1 = φσ) that are bounded with bounded support; by monotone convergence this does not change the norms of sparse operators. C, c > 0 depend only on n, m, the exponents and Λ.

**Setting I: one weighted function.** For weights σ, w and exponents p_1,…,p_m, p let ‖T‖_{σ→w} be the best N in
 ‖T(φσ,f_2,…,f_m)‖_{L^p(w)} ≤ N‖φ‖_{L^{p_1}(σ)}‖f_2‖_{p_2}…‖f_m‖_{p_m}. (1)
    20|If p_2 = … = p_m = ∞, then p = p_1 is the natural choice, and ‖A_{𝒮,m}‖_{σ→w} = ‖A_𝒮‖_{L^p(σ)→L^p(w)}, f ↦ A_𝒮(fσ): the sparse side does not see m. One weight w ∈ A_p: σ = w^{1−p′}, and (1) is the norm L^p(w)×L^∞×…×L^∞ → L^p(w).

> **Theorem 1 (m ≥ 3: nothing is lost).** Let m ≥ 3, 0 < p < ∞, 1 < p_2, p_3 ≤ ∞, 1 ≤ p_i ≤ ∞ for i ≠ 2, 3. For all weights σ, w and all Λ-Carleson families 𝒮
> ‖A_{𝒮,m}‖_{σ→w} ≤ C‖D^{(2,3)}‖_{σ→w}.
> The same holds if f_4,…,f_m also carry arbitrary weights. If f_2, f_3 carry weights u_2, u_3, it holds with the additional factor ‖M‖_{L^{p_2}(u_2)}‖M‖_{L^{p_3}(u_3)}, M the maximal function over cubes.

Pointwise sparse domination ([CR, LN]) gives the converse ‖T‖_{σ→w} ≤ C_T sup_𝒮‖A_{𝒮,m}‖_{σ→w} for every m-linear Calderón–Zygmund operator T. So here sup_𝒮‖A_{𝒮,m}‖, the norm of the single operator D^{(2,3)} and the maximum of the norms of all m-linear Riesz transforms are comparable, with constants that do not depend on the weights.

> **Theorem 2 (m = 2: the root of a logarithm).** (a) Let 1 < p_1 < ∞, 1 < p_2 ≤ ∞, 1/p = 1/p_1+1/p_2 < 1. For a weight w > 0 let σ = w^{1−p_1′}, ν = w^{p/p_1}, [w]_* = sup_Q⟨ν⟩_Q⟨σ⟩_Q^{p/p_1′} < ∞ (the characteristic of the multiple weight (w,1); [w]_* = [w]_{A_p} for p_2 = ∞). Let N(w) be the larger of the norms of R_1^{(1)}, R_1^{(2)}: L^{p_1}(w)×L^{p_2} → L^p(ν). Then [w]_* ≤ CN(w)^p, and for all Λ-Carleson 𝒮
> ‖A_{𝒮,2}‖_{L^{p_1}(w)×L^{p_2}→L^p(ν)} ≤ C(log(e+[w]_*))^{1/2}N(w).
> (b) Let n ≥ 2, p_1 = p = 2, p_2 = ∞. There are w_i ∈ A_2, bounded and bounded away from 0, [w_i]_{A_2} → ∞, and 8/3-Carleson families 𝒮_i with
    30|> ‖A_{𝒮_i}‖_{L²(w_i)} ≥ c(log[w_i]_{A_2})^{1/2}N(w_i).

| Setting I, p = 2, p_2 = … = p_m = ∞, n ≥ 2, family R_1^{(1)},…,R_1^{(m)} | m = 1 | m = 2 | m ≥ 3 |
|---|---|---|---|
| largest loss for [w]_{A_2} ≤ K | K^{1/2} ([SL2]) | (log K)^{1/2} | 1 |

**Setting II: all functions carry the weight** (multiple weights, diagonal case). p = 2, p_1 = … = p_m = 2m, w ∈ A_{2m}, norms L^{2m}(w)×…×L^{2m}(w) → L²(w). The characteristic of the multiple weight (w,…,w) is K = [w]_{A_{2m}} = sup⟨w⟩_Q⟨σ⟩_Q^{2m−1}, σ = w^{−1/(2m−1)}. The trivial bound is ‖A_{𝒮,m}‖ ≤ CK [LMS].

> **Theorem 3 (a power is lost).** Let N(w) be the maximum of the norms of R_1^{(1)},…,R_1^{(m)}.
> (a) ‖A_{𝒮,m}‖ ≤ CK^{γ_m}N(w) for all w ∈ A_{2m} and Λ-Carleson 𝒮, with γ_2 = 1/3, γ_3 = 5/16, γ_m = 2/(2m−1) for m ≥ 4.
> (b) If n ≥ 2, there are w_ε ∈ A_{2m}, [w_ε]_{A_{2m}} → ∞, and 2-Carleson 𝒮 with ‖A_{𝒮,m}‖ ≥ cK^{1/(2(2m−1))}N(w_ε).

So the best exponent for this family lies in [1/6, 1/3] for m = 2, and in [1/(4m−2), 4/(4m−2)] for m ≥ 4; for m = 1 it is 1/2 [SL2].

> **Theorem 4 (two weights).** Setting I with p_1 = p = 2, p_2 = … = p_m = ∞.
    40|> (a) For every m ≥ 1 there are strictly positive, locally bounded weights σ, w and a 8/3-Carleson family 𝒮 with ‖A_{𝒮,m}‖_{σ→w} = ∞ such that ‖T‖_{σ→w} < ∞ for all m-linear Calderón–Zygmund operators T for which T(1,f_2,…,f_m) is bounded modulo constants by C_TΠ‖f_i‖_∞; for example for all R_j^{(1)}, 1 ≤ j ≤ n, simultaneously.
> (b) Let m = 2, n ≥ 2. There are such σ, w, 𝒮 with ‖A_{𝒮,2}‖_{σ→w} = ∞, ‖R_1^{(1)}‖_{σ→w} < ∞ and ‖R_1^{(2)}‖_{σ→w} < ∞.
> (c) Let m = 2, A = sup_{R∈𝒮}⟨σ⟩_R⟨w⟩_R, a = inf_{R∈𝒮}⟨σ⟩_R⟨w⟩_R > 0. Then ‖A_{𝒮,2}‖_{σ→w} ≤ C(1+log(A/a))^{1/2}max(‖R_1^{(1)}‖_{σ→w},‖R_1^{(2)}‖_{σ→w}).

By Theorem 1 the operators D^{(2,3)} are unbounded for the weights of (a) if m ≥ 3. So the answer depends on the family: T(1,f_2,…,f_m) must not be bounded.

**The whole class** (known, [SL1, Theorem 1]). For every m ≥ 1 a monotone inequality holds uniformly for all normalized m-linear Calderón–Zygmund operators if and only if it holds uniformly for all A_{𝒮,m}.

**Ledger.** Theorem 1 [proved, self-contained]. Theorem 2(a), Theorem 3, Theorem 4(c) [proved]. Theorem 2(b), Theorem 4(a), (b) [proved, using Theorem 3, Theorem 5(b), Theorem 6 and Lemma 5 of [SL1]]. The entry m = 1 of the table [SL2]. The class [SL1]. Numerical check in Section 8 [numerical, not used]. Exact exponent in Theorem 3; m = 2 and all bilinear Riesz transforms together (or n = 1) in Theorem 2(b) [open].

---

## 1. Tools

**1.1** (S1) [SL2, Lemma 1] For 0 < η < 1 a finite Λ-Carleson family is a union of at most Λ/η+1 subfamilies 𝒮′ that are *η-thin*: the cubes R′ ∈ 𝒮′, R′ ⊊ R, cover at most η|R|, for every R ∈ 𝒮′. (Subfamilies of thin families are thin.) So in upper bounds for A_{𝒮,m} (p ≥ 1, or p > 0 with the quasi-triangle inequality) we may assume that 𝒮 is finite and thin; infinite 𝒮 follow by monotone convergence.
(S2) [LN, Lemma 6.3] 𝒮 is Λ-Carleson iff there are pairwise disjoint E_R ⊂ R, |E_R| ≥ |R|/Λ.
(S3) For a finite Λ-Carleson family and 1 < s < ∞, Σ_{R∈𝒮}⟨|h|⟩_R^s|R| ≤ C‖h‖_s^s.

**1.2 Shifted sets.** For R ∈ 𝒟 let R^− = R−2ℓ(R)e_1 ∈ 𝒟. If Q ∈ 𝒟 and R^− ⊂ Q, then R lies in one of the cubes Q, Q+ℓ(Q)e_1, Q+2ℓ(Q)e_1. So {R^−: R ∈ 𝒮} is 3Λ-Carleson if 𝒮 is Λ-Carleson, and by (S2) there are pairwise disjoint G_R ⊂ R^− (R ∈ 𝒮) with |G_R| ≥ |R|/(3Λ). For x ∈ R, z ∈ R^−: ℓ(R) < (x−z)_1 < 3ℓ(R), and |x−z| ≤ 3√n ℓ(R).

**1.3 Kernels.** Let B ≥ 0 be the denominator |(x−y_1,…,x−y_m)|^{mn+1}. If x and all y_i lie in R ∪ R^−, then B ≤ Cℓ(R)^{mn+1}. m-linear Riesz transforms are m-linear Calderón–Zygmund operators [GT]: bounded from L^{s_1}×…×L^{s_m} to L^s for 1 < s_i ≤ ∞, 0 < 1/s = Σ1/s_i, and T(f⃗)(x) is given by the absolutely convergent integral if x ∉ ∩supp f_i.

**1.4 Independent signs.** ε = (ε_R)_{R∈𝒮} are independent random signs, 𝔼 is the mean value. For numbers b_R and 0 < s < ∞: 𝔼|Σε_Rb_R|^s ≈_s (Σb_R²)^{s/2} (Khinchine). For numbers b_{R,R′}: 𝔼Σ_{R,R′}ε_Rε_{R′}b_{R,R′} = Σ_Rb_{R,R}, and all moments (𝔼|Σε_Rε_{R′}b_{R,R′}|^s)^{1/s}, 0 < s < ∞, are comparable with constants that depend only on s (hypercontractivity for polynomials of degree 2, and Hölder's inequality for s < 2).

## 2. Proof of Theorem 1

Let 𝒮 be finite and Λ-Carleson, E_R ⊂ R as in (S2), G_R ⊂ R^− as in 1.2. Let f_1 = φσ, f_2,…,f_m ≥ 0 be bounded with bounded support, D = D^{(2,3)}, and
 v_ε = Σ_{R∈𝒮}ε_R⟨f_2⟩_R1_{E_R}, u_ε = Σ_{R∈𝒮}ε_R⟨f_3⟩_R1_{G_R}. (2.1)
The sets E_R are disjoint, and so are the G_R. Hence |v_ε| ≤ Mf_2 and |u_ε| ≤ 5ⁿMf_3 (since G_R ⊂ 5R), so
 ‖v_ε‖_{p_2} ≤ C‖f_2‖_{p_2}, ‖u_ε‖_{p_3} ≤ C‖f_3‖_{p_3} for every choice of signs. (2.2)
For almost every x, X_ε(x) := D(f_1,v_ε,u_ε,f_4,…,f_m)(x) = Σ_{R,R′}ε_Rε_{R′}⟨f_2⟩_R⟨f_3⟩_{R′}D(f_1,1_{E_R},1_{G_{R′}},f_4,…)(x), a finite sum. So
 𝔼X_ε(x) = Σ_{R∈𝒮}⟨f_2⟩_R⟨f_3⟩_RD(f_1,1_{E_R},1_{G_R},f_4,…,f_m)(x). (2.3)
*Every term is ≥ 0 for every x.* The kernel of D is (y_2−y_3)_1/B. For y_2 ∈ E_R ⊂ R and y_3 ∈ G_R ⊂ R^− we have (y_2−y_3)_1 > ℓ(R) by 1.2, whatever x, y_1, y_4,…,y_m are. (Also max(|x−y_2|,|x−y_3|) ≥ ℓ(R)/2, so the integral converges absolutely for every x.)
*For x ∈ R the term is large.* Restrict the integral to y_1, y_4,…,y_m ∈ R; there B ≤ Cℓ(R)^{mn+1}. So
 D(f_1,1_{E_R},1_{G_R},f_4,…)(x) ≥ cℓ(R)^{−mn}∫_Rf_1·|E_R||G_R|·Π_{i≥4}∫_Rf_i ≥ c⟨f_1⟩_RΠ_{i≥4}⟨f_i⟩_R.
Hence, almost everywhere,
 A_{𝒮,m}(f_1,…,f_m) ≤ C𝔼X_ε ≤ C(𝔼|X_ε|^p)^{1/p}; (2.4)
the second inequality is Hölder's inequality for p ≥ 1 and 1.4 for p < 1. We integrate the p-th power against w and use the definition of N = ‖D‖_{σ→w} for every fixed ε, and (2.2):
 ∫A_{𝒮,m}(f_1,…,f_m)^pw ≤ C𝔼∫|D(φσ,v_ε,u_ε,f_4,…)|^pw ≤ CN^p‖φ‖^p_{L^{p_1}(σ)}Π_{i≥2}‖f_i‖^p_{p_i}.
Nothing was used about σ, w and the spaces of f_1, f_4,…,f_m. If f_2, f_3 carry weights u_2, u_3, (2.2) is replaced by |v_ε| ≤ Mf_2, |u_ε| ≤ 5ⁿMf_3 and the norms of M. ∎

*Remark.* Only this was used of the kernel K of D: K ≥ 0 for all x, y_1, y_4,…,y_m if y_2 ∈ R, y_3 ∈ R^−, and K ≥ cℓ(R)^{−mn} if in addition x, y_i ∈ R (i ≠ 3). If all pairs (R, R^−) are replaced by (R, R−2ℓ(R)e_j), the operators R_j^{(3)}−R_j^{(2)} have the same property.

## 3. Proof of Theorem 2(a)

**3.0 Notation.** q = p_2, so 1/p = 1/p_1+1/q; N = N(w), K = [w]_*, L = log(e+K). ν^{1/p}σ^{1/p_1′} = 1 a.e., σ^{p_1−1}w = 1. A function f_1 ≥ 0 is written f_1 = φσ; then ‖f_1‖_{L^{p_1}(w)} = ‖φ‖_{L^{p_1}(σ)}. 𝒮 is finite, Λ-Carleson, and ½-thin.
Since 1/p+1/p_1′ = 1+1/q, Hölder's inequality gives |E|^{1+1/q} ≤ ν(E)^{1/p}σ(E)^{1/p_1′} for measurable E. (3.1)
So K ≥ 1. With E = E_R from (S2) and ⟨ν⟩_R⟨σ⟩_R^{p/p_1′} ≤ K we get σ(R) ≤ CK^{p_1′/p}σ(E_R) and ν(R) ≤ CKν(E_R), hence for every Q ∈ 𝒟
 Σ_{R∈𝒮,R⊂Q}σ(R) ≤ CK^{p_1′/p}σ(Q), Σ_{R∈𝒮,R⊂Q}ν(R) ≤ CKν(Q). (3.2)

**3.1 Two square functions.** *For φ, ψ, h ≥ 0*
 (B1) ‖(Σ_{R∈𝒮}⟨φσ⟩_R²⟨h⟩_R²1_R)^{1/2}‖_{L^p(ν)} ≤ CN‖φ‖_{L^{p_1}(σ)}‖h‖_q,
 (B2) ‖(Σ_{R∈𝒮}⟨ψν⟩_R²⟨h⟩_R²1_R)^{1/2}‖_{L^{p_1′}(σ)} ≤ CN‖ψ‖_{L^{p′}(ν)}‖h‖_q.
Proof. By monotone convergence let f = φσ, g = ψν and h be bounded with bounded support. Let G_R ⊂ R^− be as in 1.2 and v_ε = Σ_Rε_R⟨h⟩_R1_{G_R}; |v_ε| ≤ 5ⁿMh, so ‖v_ε‖_q ≤ C‖h‖_q.
(B1): For x ∈ R and y_2 ∈ G_R the numerator (x−y_2)_1 of the kernel of R_1^{(2)} is > ℓ(R), whatever y_1 is. Restricting the integral to y_1 ∈ R we get R_1^{(2)}(f,1_{G_R})(x) ≥ cℓ(R)^{−2n}∫_Rf·|G_R| ≥ c⟨f⟩_R for x ∈ R. By linearity and Khinchine's inequality, for almost every x,
 𝔼|R_1^{(2)}(f,v_ε)(x)|^p ≥ c(Σ_R⟨h⟩_R²|R_1^{(2)}(f,1_{G_R})(x)|²)^{p/2} ≥ c(Σ_R⟨f⟩_R²⟨h⟩_R²1_R(x))^{p/2}.
Integrate against ν.
(B2): D = D^{(1,2)} has norm ≤ 2N and the kernel (y_1−y_2)_1/B. Let D^t be its adjoint in the first function, ∫gD(f,v) = ∫fD^t(g,v), D^t(g,v)(y_1) = ∫∫(y_1−y_2)_1B^{−1}g(x)v(y_2)dxdy_2. For y_1 ∈ R, y_2 ∈ G_R the numerator is > ℓ(R), whatever x is. Restricting to x ∈ R we get D^t(g,1_{G_R}) ≥ c⟨g⟩_R on R. The dual spaces of L^{p_1}(w) and L^p(ν) are L^{p_1′}(σ) and L^{p′}(ν^{1−p′}), and ‖ψν‖_{L^{p′}(ν^{1−p′})} = ‖ψ‖_{L^{p′}(ν)}; so ‖D^t(g,v_ε)‖_{L^{p_1′}(σ)} ≤ 2N‖ψ‖_{L^{p′}(ν)}‖v_ε‖_q. Conclude with Khinchine's inequality as before. ∎
(B1) with one arbitrary cube R, φ = 1_R, h = 1_R reads ⟨σ⟩_Rν(R)^{1/p} ≤ CNσ(R)^{1/p_1}|R|^{1/q}, that is ⟨ν⟩_R^{1/p}⟨σ⟩_R^{1/p_1′} ≤ CN. Hence
 K ≤ CN^p, and N ≥ c. (3.3)

**3.2 From ℓ² to ℓ¹.** Let c_R ≥ 0 (R ∈ 𝒮_0, a finite subfamily of 𝒟), 𝒮_{[l]} = {R: 2^l < c_R ≤ 2^{l+1}} (l ∈ ℤ), and for R ∈ 𝒮_{[l]} let g(R) = #{R′ ∈ 𝒮_{[l]}: R′ ⊋ R}. *For every integer H ≥ 1 and every x*
 Σ_{R∋x,g(R)<H}c_R ≤ 12H^{1/2}(Σ_{R∋x}c_R²)^{1/2}. (3.4)
Proof. Let T² = Σ_{R∋x}c_R² > 0. The cubes R ∋ x of 𝒮_{[l]} form a chain, so at most H of them have g(R) < H; and at most 4^{−l}T² cubes of 𝒮_{[l]} contain x. So the left side is ≤ Σ_l2^{l+1}min(H,4^{−l}T²). The terms with 2^l ≤ TH^{−1/2} give ≤ 4TH^{1/2}, the others ≤ 4TH^{1/2}. ∎

**3.3 Lemma A.** *Let F ∈ 𝒟, let 𝒮_0 be a subfamily of 𝒮, all cubes of 𝒮_0 in F, and h ≥ 0, h = 0 off F. Then*
 ‖Σ_{R∈𝒮_0}⟨σ⟩_R⟨h⟩_R1_R‖_{L^p(ν)} ≤ CL^{1/2}Nσ(F)^{1/p_1}‖h‖_q, ‖Σ_{R∈𝒮_0}⟨ν⟩_R⟨h⟩_R1_R‖_{L^{p_1′}(σ)} ≤ CL^{1/2}Nν(F)^{1/p′}‖h‖_q.
Proof. First inequality: λ_R = ⟨h⟩_R, c_R = ⟨σ⟩_Rλ_R, H = ⌈C_1L⌉. By (3.4) and (B1) with φ = 1_F the cubes with g(R) < H contribute at most CH^{1/2}Nσ(F)^{1/p_1}‖h‖_q.
Let γ ≥ H and Y_γ = Σ_{g(R)=γ}c_R1_R. For each l at most one cube R ∋ x of 𝒮_{[l]} has g(R) = γ, so Y_γ(x) ≤ 4max{c_R: R ∋ x, g(R) = γ}, and
 ∫Y_γ^pν ≤ 4^pΣ_{g(R)=γ}⟨σ⟩_R^pλ_R^pν(R) ≤ 4^pKΣ_{g(R)=γ}⟨σ⟩_R^{p/p_1}λ_R^p|R|, (3.5)
because ⟨σ⟩_R^p = ⟨σ⟩_R^{p/p_1′}⟨σ⟩_R^{p/p_1}. Let R_0 be a maximal cube of 𝒮_{[l]}. The cubes R ∈ 𝒮_{[l]}, R ⊂ R_0, g(R) = γ are disjoint and cover at most 2^{−γ}|R_0| (thinness, γ times), and for them ⟨σ⟩_R^{p/p_1}λ_R^p = c_R^{p/p_1}λ_R^{p/p_1′} ≤ 2c_{R_0}^{p/p_1}λ_R^{p/p_1′}.
*q < ∞.* Let θ = qp_1′/p; θ > 1 since q > p. By Hölder's inequality the sum in (3.5) over these R is at most
 2c_{R_0}^{p/p_1}(Σ_{R∈𝒮_{[l]},R⊂R_0}λ_R^q|R|)^{1/θ}(2^{−γ}|R_0|)^{1−1/θ} = 2·2^{−γ(1−1/θ)}σ(R_0)^{p/p_1}(λ_{R_0}^q|R_0|)^{p/(qp_1)}(Σ_{R∈𝒮_{[l]},R⊂R_0}λ_R^q|R|)^{p/(qp_1′)};
the powers of |R_0| agree because p/p_1+p/q = 1. The three exponents p/p_1, p/(qp_1), p/(qp_1′) have the sum 1. We sum over l and R_0 with Hölder's inequality; by (3.2) and (S3) the result is
 ∫Y_γ^pν ≤ CK2^{−γ(1−1/θ)}(K^{p_1′/p}σ(F))^{p/p_1}‖h‖_q^p = CK^{p_1′}2^{−γ(1−1/θ)}σ(F)^{p/p_1}‖h‖_q^p. (3.6)
*q = ∞.* Then p = p_1, ⟨σ⟩_Rλ_R^p = c_Rλ_R^{p−1} ≤ 2c_{R_0}‖h‖_∞^{p−1}, and the sum over R ⊂ R_0 is ≤ 2·2^{−γ}σ(R_0)‖h‖_∞^p; so (3.6) holds with 1/θ = 0.
If C_1 is large, Σ_{γ≥H}‖Y_γ‖_{L^p(ν)} ≤ Cσ(F)^{1/p_1}‖h‖_q, and N ≥ c by (3.3).
The second inequality is the first one after the exchange (p_1,p,σ,ν) → (p′,p_1′,ν,σ), with (B2) in place of (B1): 1/p_1′ = 1/p′+1/q < 1, and the characteristic becomes sup_Q⟨σ⟩_Q⟨ν⟩_Q^{p_1′/p} = K^{p_1′/p}. ∎

**3.4 End of the proof.** By duality it is enough to show, for φ, ψ, h ≥ 0,
 Σ_{R∈𝒮}⟨φσ⟩_R⟨ψν⟩_R⟨h⟩_R|R| ≤ CL^{1/2}N‖φ‖_{L^{p_1}(σ)}‖ψ‖_{L^{p′}(ν)}‖h‖_q. (3.7)
For a weight u let ⟨φ⟩_R^u = u(R)^{−1}∫_Rφdu. *Principal cubes:* ℱ ⊂ 𝒮 contains the maximal cubes of 𝒮, and with F the maximal R ∈ 𝒮, R ⊊ F, with ⟨φ⟩_R^σ > 2⟨φ⟩_F^σ (the children of F). π(R) is the smallest F ∈ ℱ with R ⊂ F; so ⟨φ⟩_R^σ ≤ 2⟨φ⟩_{π(R)}^σ. The children of F have total σ-measure ≤ σ(F)/2, and therefore Σ_{F∈ℱ}(⟨φ⟩_F^σ)^{p_1}σ(F) ≤ C‖φ‖^{p_1}_{L^{p_1}(σ)}. Let 𝒢, ϖ(R) be the same objects for (ψ,ν); Σ_{G∈𝒢}(⟨ψ⟩_G^ν)^{p′}ν(G) ≤ C‖ψ‖^{p′}_{L^{p′}(ν)}.
We consider the cubes R with ϖ(R) ⊂ π(R); the others satisfy π(R) ⊊ ϖ(R) and are treated in the same way with the roles of (φ,σ,p_1) and (ψ,ν,p′) exchanged and the second inequality of Lemma A.
Let π(R) = F, ϖ(R) = G ⊂ F. Then π(G) = F. Let ψ_F = sup{⟨ψ⟩_G^ν1_G: G ∈ 𝒢, π(G) = F}. So ⟨ψ⟩_R^ν ≤ 2ψ_F on R, and
 Σ_F‖ψ_F‖^{p′}_{L^{p′}(ν)} ≤ Σ_{G∈𝒢}(⟨ψ⟩_G^ν)^{p′}ν(G) ≤ C‖ψ‖^{p′}_{L^{p′}(ν)}. (3.8)
Let h_F = h on F minus its children, h_F = ⟨h⟩_{F′} on every child F′ of F, and h_F = 0 off F. If π(R) = F, then every child of F is contained in R or disjoint from R; so ⟨h_F⟩_R = ⟨h⟩_R. The sets F∖∪{children} are disjoint and ℱ ⊂ 𝒮 is Λ-Carleson; so by (S3)
 Σ_F‖h_F‖_q^q ≤ ‖h‖_q^q+Σ_{F′∈ℱ}⟨h⟩_{F′}^q|F′| ≤ C‖h‖_q^q (q < ∞), sup_F‖h_F‖_∞ ≤ ‖h‖_∞ (q = ∞). (3.9)
The part of (3.7) under consideration is therefore at most
 4Σ_F⟨φ⟩_F^σ∫(Σ_{R:π(R)=F}⟨σ⟩_R⟨h_F⟩_R1_R)ψ_Fdν ≤ CL^{1/2}NΣ_F⟨φ⟩_F^σσ(F)^{1/p_1}‖h_F‖_q‖ψ_F‖_{L^{p′}(ν)}
by Hölder's inequality and Lemma A. Since 1/p_1+1/q+1/p′ = 1, Hölder's inequality for the sum over F, the bound for Σ(⟨φ⟩_F^σ)^{p_1}σ(F), (3.8) and (3.9) give (3.7). ∎

**Remark (which properties of the operators were used).** (B1) needs one operator of the family (or a linear combination) whose kernel K satisfies K ≥ 0 for y_2 ∈ R^− and x ∈ R, for all y_1, and K ≥ cℓ(R)^{−2n} if also y_1 ∈ R. (B2) needs K ≥ 0 for y_2 ∈ R^−, y_1 ∈ R, for all x, and K ≥ cℓ(R)^{−2n} if also x ∈ R. For the linear operators (m = 1) there is no free function: random signs must multiply the weighted function itself, and there the packing constants of σ and w enter ([SL2, Lemmas 6, 7]); this costs a power.

## 4. Weights of one variable; proof of Theorem 2(b)

**4.1 Lemma B (decomposition).** Let n, m ≥ 2, T = R_1^{(i_0)}. We write x = (x′,t), t = x_2, x′ ∈ ℝ^{n−1} the other coordinates (x_1 is one of them). ξ_i = (ξ_i′,τ_i) are the dual variables, ξ⃗′ = (ξ_1′,…,ξ_m′), τ⃗ = (τ_1,…,τ_m). Fix a large M. Let Δ_k, S_k (k ∈ ℤ) be the Fourier multipliers in x′ with the symbols δ(2^{−k}ξ′), s(2^{−k}ξ′), where δ, s ∈ C_c^∞(ℝ^{n−1}), δ = 0 near 0, δ = 1 on {c_1 ≤ |ξ′| ≤ 2}, s = 1 on {|ξ′| ≤ 2}. For k ∈ ℤ, l ≥ 0 put
 E_{k,l}g(x′,t) = ∫∫2^{k(n−1)}(1+2^k|x′−y′|)^{−M}e_{k,l}(t−s)g(y′,s)dy′ds, e_{k,0}(s) = 2^k(1+2^k|s|)^{−M}, e_{k,l}(s) = 2^{k+l}1{|s| ≤ 2^{−k−l}} for l ≥ 1.
*For f_i ∈ C_c^∞, T(f⃗) = Σ_{k∈ℤ}Σ_AT_{k,A}(f⃗) pointwise, where A runs over the subsets of {1,…,m} with one or two elements, and*
 |T_{k,A}(f⃗)| ≤ CΣ_{l≥0}2^{−l}Π_{i∈A}E_{k,l}|Δ_kf_i|·Π_{i∉A}E_{k,l}|S_kf_i|. (4.1)
*If A has one element, the Fourier transform in x′ of T_{k,A}(f⃗)(·,t) is supported in {c2^k ≤ |ξ′| ≤ C2^k}.*
Proof. T is the Riesz transform of ℝ^{mn} in the direction of the first coordinate of y_{i_0}, applied to f_1⊗…⊗f_m and restricted to the diagonal. So its symbol is μ(ξ⃗) = c(ξ_{i_0})_1(|ξ⃗′|²+|τ⃗|²)^{−1/2}. It is homogeneous of degree 0, vanishes for ξ⃗′ = 0, and for ½ ≤ |ξ⃗′| ≤ 2 it is smooth with |∂^α_{ξ⃗′}∂^β_{τ⃗}μ| ≤ C_{α,β}(1+|τ⃗|)^{−1−|β|}. Let Σ_kζ(2^{−k}ξ⃗′) = 1 (ξ⃗′ ≠ 0), ζ ∈ C_c^∞(½ < |ξ⃗′| < 2). On supp ζ let i be an index with the largest |ξ_i′|; then |ξ_i′| ≥ 1/(2√m), and either |ξ_j′| < |ξ_i′|/(2m) for all j ≠ i, or |ξ_j′| > |ξ_i′|/(4m) for some j ≠ i. So there is a smooth partition of unity ζ = Σ_Aζ_A, |A| ∈ {1,2}, with |ξ_i′| ≥ c_1 on supp ζ_A for i ∈ A, and for A = {i} also |Σ_jξ_j′| ≥ ½|ξ_i′| on supp ζ_A. T_{k,A} has the symbol μ(ξ⃗)ζ_A(2^{−k}ξ⃗′). The statement on the support for A = {i} follows. T_{k,A} does not change if f_i is replaced by Δ_kf_i (i ∈ A), S_kf_i (i ∉ A). By homogeneity its kernel is 2^{kmn}κ_A(2^k·), where κ_A is the inverse Fourier transform of μζ_A; since μζ_A is a symbol of order −1 in τ⃗ ∈ ℝ^m with compact support in ξ⃗′,
 |κ_A(u⃗′,s⃗)| ≤ C(1+|u⃗′|+|s⃗|)^{−2mM}|s⃗|^{−(m−1)}, and |s⃗|^{−(m−1)} ≤ CΣ_{l≥1}2^{−l}Π_{i=1}^m2^l1{|s_i| ≤ 2^{−l}} for |s⃗| ≤ ½.
This gives (4.1). The sum over k converges absolutely for f_i ∈ C_c^∞ by dominated convergence on the Fourier side. ∎
*In norm estimates* it is enough to bound finite partial sums of Σ_kT_{k,A}(f⃗) for f_i ∈ C_c^∞, by Fatou's lemma; for locally bounded weights the bounds extend to bounded f_i with bounded support by approximation (T is bounded without weights).

**4.2 Proposition C.** *Let n ≥ 2, m = 2, w(x) = w_0(x_2), w_0 ∈ A_2(ℝ) locally bounded, σ_0 = 1/w_0, L_0 = 1+log₂[w_0]_{A_2}, μ = ‖M‖_{L²(w_0)}+‖M‖_{L²(σ_0)} (M on ℝ). Then for i = 1, 2*
 ‖R_1^{(i)}(f,v)‖_{L²(w)} ≤ CL_0^{1/2}μ‖f‖_{L²(w)}‖v‖_∞.
Proof. Let ‖v‖_∞ = 1, σ = 1/w. For l ≥ 0 let ℬ_l be the set of the boxes R = J×I, J ⊂ ℝ^{n−1} a dyadic cube with side 2^{−k}, I ⊂ ℝ (the variable t) a dyadic interval of length 2^{−k−l}, k = k(R) ∈ ℤ. Two boxes of ℬ_l are nested or disjoint. aR is the concentric dilate. If k(R) = k and g ≥ 0, then
 sup_RE_{k,l}g ≤ CΣ_{j≥0}2^{−jM/2}⟨g⟩_{2^{j+2}R}. (4.2)
*Packing.* α_R := sup_R(E_{k,l}|Δ_kv|)², k = k(R). For boxes Q ∈ ℬ_l
 Σ_{R∈ℬ_l,R⊂Q}α_R|R| ≤ C|Q|. (4.3)
Indeed α_R ≤ CΣ_j2^{−jM/2}⟨|Δ_kv|²⟩_{2^{j+2}R} by (4.2) and the Cauchy–Schwarz inequality; the sum over the R ⊂ Q with k(R) = k is ≤ CΣ_j2^{−jM/2}∫_{2^{j+3}Q}|Δ_kv|²dx; and for |v| ≤ 1 and every cube J_1 ⊂ ℝ^{n−1} and every t, Σ_{k:2^{−k}≤ℓ(J_1)}∫_{J_1}|Δ_kv(x′,t)|²dx′ ≤ C|J_1| (the Carleson measure of a bounded function).
*Embedding.* For j ≥ 0
 Σ_{R∈ℬ_l}α_R⟨|f|⟩²_{2^{j+2}R}w(2^{j+2}R) ≤ C2^{C_nj}L_0μ²‖f‖²_{L²(w)}, Σ_{R∈ℬ_l}α_R⟨|g|⟩²_{2^{j+2}R}σ(2^{j+2}R) ≤ C2^{C_nj}L_0μ²‖g‖²_{L²(σ)}. (4.4)
By symmetry we prove the first one. By the one-third trick 2^{j+2}R is contained in a box P(R) with k(P(R)) = k(R)−j−5 of one of 3ⁿ systems of the same kind as ℬ_l (shifted lattices in x′ and in t). We fix one system ℬ. Let α̃_P be the sum of the α_R with P(R) = P (at most C2^{jn} boxes R). By (4.3), Σ_{P∈ℬ,P⊂Q}α̃_P|P| ≤ C2^{jn}|Q| for Q ∈ ℬ. So we need Σ_{P∈ℬ}α̃_P⟨|f|⟩_P²w(P) ≤ C2^{jn}L_0μ²‖f‖²_{L²(w)}, and by the Carleson embedding theorem in L²(σ) (f = φσ) it is enough that
 Σ_{P∈ℬ,P⊂Q}α̃_P⟨σ⟩_P²w(P) ≤ C2^{jn}L_0μ²σ(Q), Q = J_0×I_0 ∈ ℬ. (4.5)
Let a_I = |J_0|^{−1}Σ_{J⊂J_0,J×I∈ℬ}α̃_{J×I}|J|. Since σ, w depend only on t, the left side of (4.5) is |J_0|Σ_{I⊂I_0}a_I⟨σ_0⟩_I²w_0(I), and Σ_{I⊂I_1}a_I|I| ≤ C2^{jn}|I_1| for every I_1 ⊂ I_0 (add the packing conditions for the boxes J_1×I_1, J_1 ⊂ J_0). We sort the intervals: 𝒥_h = {I ⊂ I_0: 2^{h−1} < ⟨σ_0⟩_I⟨w_0⟩_I ≤ 2^h} is empty unless 0 ≤ h ≤ L_0. Let ℱ be the principal intervals of I_0: I_0 ∈ ℱ, and with F the maximal I ⊂ F with ⟨σ_0⟩_I > 4⟨σ_0⟩_F. Let F ∈ ℱ and let I_1, I_2,… be the maximal intervals among the I ∈ 𝒥_h whose smallest F′ ⊃ I in ℱ is F. Then the sum over these I satisfies
 Σa_I⟨σ_0⟩_I²w_0(I) ≤ 2^hΣa_I⟨σ_0⟩_I|I| ≤ 2^h4⟨σ_0⟩_FC2^{jn}Σ_i|I_i| ≤ C2^{jn}⟨σ_0⟩_FΣ_i⟨σ_0⟩_{I_i}w_0(I_i) ≤ C2^{jn}⟨σ_0⟩_F²w_0(F).
Since Σ_{F∈ℱ}⟨σ_0⟩_F²1_F ≤ 2M(σ_01_{I_0})² on I_0, the sum over F ∈ ℱ is ≤ C2^{jn}‖M(σ_01_{I_0})‖²_{L²(w_0)} ≤ C2^{jn}μ²σ_0(I_0). There are at most L_0+1 values of h. This is (4.5).
*The three types of A in Lemma B* (f_1 = f, f_2 = v). Note |S_kv| ≤ C, and E_{k,l}|S_kf| ≤ C E′_{k,l}|f|, where E′_{k,l} is defined with M−n in place of M; so (4.2) holds for it with a smaller power, which is harmless. Σ_k‖Δ_kf‖²_{L²(w)} ≤ C‖f‖²_{L²(w)} and, if A has one element, ‖Σ_kT_{k,A}(f,v)‖²_{L²(w)} ≤ CΣ_k‖T_{k,A}(f,v)‖²_{L²(w)}, by Plancherel's theorem in x′ for fixed t, because w depends only on t.
A = {1}: |T_{k,A}(f,v)| ≤ CΣ_l2^{−l}E_{k,l}|Δ_kf|. In t the operator E_{k,l} is dominated by CM, in x′ it is a convolution with an L¹ function; so ‖E_{k,l}g‖_{L²(w)} ≤ Cμ‖g‖_{L²(w)}, and ‖Σ_kT_{k,A}(f,v)‖²_{L²(w)} ≤ Cμ²Σ_k‖Δ_kf‖²_{L²(w)} ≤ Cμ²‖f‖²_{L²(w)}.
A = {2}: By (4.1), (4.2) and (4.4)
 ‖Σ_kT_{k,A}(f,v)‖²_{L²(w)} ≤ CΣ_l2^{−l}Σ_k∫(E_{k,l}|S_kf|)²(E_{k,l}|Δ_kv|)²w ≤ CΣ_l2^{−l}Σ_j2^{−jM/4}Σ_{R∈ℬ_l}α_R⟨|f|⟩²_{2^{j+2}R}w(R) ≤ CL_0μ²‖f‖²_{L²(w)}.
A = {1,2}: Let g ≥ 0, ‖g‖_{L²(σ)} = 1. On R ∈ ℬ_l, k(R) = k, we use (4.2) for |Δ_kf|, the inequality ⟨|Δ_kf|⟩_{R′} ≤ |R′|^{−1}(∫_{R′}|Δ_kf|²w)^{1/2}σ(R′)^{1/2} for R′ = 2^{j+2}R, and ∫_Rg ≤ |R′|⟨g⟩_{R′}:
 Σ_k∫|T_{k,A}(f,v)|g ≤ CΣ_{l,j}2^{−l−jM/2}Σ_{R∈ℬ_l}α_R^{1/2}⟨g⟩_{2^{j+2}R}σ(2^{j+2}R)^{1/2}(∫_{2^{j+2}R}|Δ_{k(R)}f|²w)^{1/2} ≤ CL_0^{1/2}μ‖f‖_{L²(w)}
by the Cauchy–Schwarz inequality for the sum over R, the second inequality in (4.4), and Σ_{k(R)=k}1_{2^{j+2}R} ≤ C2^{jn}. ∎

**4.3 Proof of Theorem 2(b).** We use [SL1] for n = 1: Section 8.3 (Theorem 5(b)) gives for every integer N ≥ 3 a weight w_0 on ℝ, bounded and bounded away from 0, with c4^N ≤ [w_0]_{A_2} ≤ C4^N, sup_{T∈𝒦_0}‖T‖_{L²(w_0)} ≤ C2^N, and a 3/8-sparse family 𝒮_N of dyadic intervals in [0,1) with ‖A_{𝒮_N}‖_{L²(w_0)} ≥ cN2^N. Here 𝒦_0 is the class of all normalized linear Calderón–Zygmund operators on ℝ with T1 = T^*1 = 0. By [SL1, Theorem 6], applied to (σ_0,w_0) and to (w_0,σ_0) (𝒦_0 is invariant under T ↦ T^*), ‖M‖_{L²(w_0)}+‖M‖_{L²(σ_0)} ≤ C2^N. Let w(x) = w_0(x_2) on ℝⁿ. Averages of w, w^{−1} over cubes are averages over intervals, so [w]_{A_2} = [w_0]_{A_2}, and L_0 ≤ CN. Proposition C gives N(w) ≤ CN^{1/2}2^N.
Let 𝒮 be the set of the cubes {x: x_2 ∈ P, x′ ∈ J}, P ∈ 𝒮_N, J ⊂ [0,1)^{n−1} dyadic, ℓ(J) = ℓ(P). With the sets E_P of 𝒮_N, the sets {x_2 ∈ E_P, x′ ∈ J} show that 𝒮 is 3/8-sparse, hence 8/3-Carleson. For f(x) = 1_{[0,1)^{n−1}}(x′)f_0(x_2), f_0 ≥ 0, we have A_𝒮f(x) = 1_{[0,1)^{n−1}}(x′)A_{𝒮_N}f_0(x_2). So ‖A_𝒮‖_{L²(w)} ≥ ‖A_{𝒮_N}‖_{L²(w_0)} ≥ cN2^N ≥ cN^{1/2}N(w), and N ≥ c log[w]_{A_2}. ∎

*Why m = 2 and m ≥ 3 differ.* For m ≥ 3 there is a fourth type: two of the bounded functions have the high frequency 2^k, and f_1 a lower one. For it Σ_k is neither orthogonal nor controlled by the frequencies of f_1, and Σ_kE_{k,0}|Δ_kf_2|·E_{k,0}|Δ_kf_3|·E_{k,0}f_1 can be a full sparse operator. This is what the proof of Theorem 1 uses.

**4.4 Lemma D.** *Let m ≥ 2, r = 2m, 0 < ε ≤ ½, σ = |t|^{−1+ε}, w = |t|^{(1−ε)(r−1)} on ℝ. For k ∈ ℤ and l ≥ 0 let e_{k,l} be as in 4.1. For measurable g_{i,k} ≥ 0 on ℝ (1 ≤ i ≤ m, k ∈ ℤ) let Γ_1 = (Σ_kg_{1,k}²)^{1/2}, Γ_i = sup_kg_{i,k} for i ≥ 2, and Γ_2^+ = (Σ_kg_{2,k}²)^{1/2}. Then, with constants that do not depend on ε and l,*
 (a) ∫Σ_kΠ_{i=1}^m(e_{k,l}∗g_{i,k})²w dt ≤ Cε^{−(r−1)}Π_{i=1}^m‖Γ_i‖²_{L^r(w)};
 (b) ∫(Σ_kΠ_{i=1}^me_{k,l}∗g_{i,k})²w dt ≤ Cε^{−(r−1)}‖Γ_1‖²_{L^r(w)}‖Γ_2^+‖²_{L^r(w)}Π_{i≥3}‖Γ_i‖²_{L^r(w)}.
Proof. Let E_kg(t) = 2^k∫_{|s−t|≤2^{−k}}g ds. For l ≥ 1, e_{k,l}∗g = E_{k+l}g, and a shift of the index k does not change the right sides. For l = 0, e_{k,0}∗g ≤ CΣ_{h≥0}2^{−h(M−1)}E_{k−h}g; a product of m such sums is at most Σ_{h_1,…,h_m}CΠ_i2^{−h_i(M−1)}2^{h−h_i}E_{k−h}g_{i,k} with h = max h_i ≤ CΣ_h2^{−h(M−m−2)}Π_iE_{k−h}g_{i,k}. So it is enough to prove (a), (b) with E_k in place of e_{k,l}∗.
Write g_{i,k} = γ_{i,k}σ, Γ_i = Γ̃_iσ; then ‖Γ_i‖_{L^r(w)} = ‖Γ̃_i‖_{L^r(σ)}, because σ^rw = σ. Let D_j = {2^{−j} ≤ |t| < 2^{1−j}}, j ∈ ℤ.
*Coarse scales, 2^{−k} ≥ |t|/4.* Then {|s−t| ≤ 2^{−k}} ⊂ B_k := {|s| ≤ 5·2^{−k}}, so E_kg_{i,k}(t) ≤ b_{i,k} := 2^k∫_{B_k}γ_{i,k}dσ. Put β_k = Π_ib_{i,k}, and w_k = 2^{−k(1+(1−ε)(r−1))} ≈ w({|t| ≤ 4·2^{−k}}) (constants depend only on m). So the coarse part of (a) is ≤ CΣ_kβ_k²w_k. For (b): if t ∈ D_j, coarse means k ≤ j+2, and (Σ_{k≤j+2}β_k)² ≤ CΣ_{k≤j+2}2^{(j−k)/2}β_k² by the Cauchy–Schwarz inequality; since w(D_j) ≤ Cw_j ≤ C2^{−(j−k)}w_k for j ≥ k, the sum over j shows that the coarse part of (b) is also ≤ CΣ_kβ_k²w_k. As r = 2m,
 β_k²w_k = 2^{2mk}w_kΠ_i(∫_{B_k}γ_{i,k}dσ)² = 2^{kε(r−1)}Π_i(∫_{B_k}γ_{i,k}dσ)². (4.6)
We collect the k in blocks: for b ∈ ℤ let 𝒦_b = {k: b ≤ εk < b+1} and B^{(b)} = {|s| ≤ 5·2^{−b/ε}}; so B_k ⊂ B^{(b)} and 2^{kε(r−1)} ≤ C2^{b(r−1)} for k ∈ 𝒦_b. By Minkowski's inequality in ℓ², (Σ_{k∈𝒦_b}(∫_{B^{(b)}}γ_{1,k}dσ)²)^{1/2} ≤ ∫_{B^{(b)}}Γ̃_1dσ =: X_{1,b}, and for i ≥ 2 and k ∈ 𝒦_b the integral in (4.6) is ≤ X_{i,b} := ∫_{B^{(b)}}Γ̃_idσ. So Σ_kβ_k²w_k ≤ CΣ_b2^{b(r−1)}Π_iX_{i,b}². The sets A_b = B^{(b)}∖B^{(b+1)} have σ(A_b) ≤ σ(B^{(b)}) = 2(5·2^{−b/ε})^ε/ε ≤ C2^{−b}/ε. With u_{i,b} = ‖Γ̃_i1_{A_b}‖_{L^r(σ)} and Hölder's inequality
 X_{i,b} ≤ Σ_{b′≥b}σ(A_{b′})^{1/r′}u_{i,b′} ≤ Cε^{−1/r′}2^{−b/r′}U_{i,b}, U_{i,b} = Σ_{b′≥b}2^{−(b′−b)/r′}u_{i,b′}, ‖U_i‖_{ℓ^r} ≤ C‖u_i‖_{ℓ^r} ≤ C‖Γ_i‖_{L^r(w)}.
Since 2m/r′ = r/r′ = r−1, the powers of 2^b cancel, and Hölder's inequality with m factors gives
 Σ_b2^{b(r−1)}Π_iX_{i,b}² ≤ Cε^{−(r−1)}Σ_bΠ_iU_{i,b}² ≤ Cε^{−(r−1)}Π_i(Σ_bU_{i,b}^{2m})^{1/m} ≤ Cε^{−(r−1)}Π_i‖Γ_i‖²_{L^r(w)}.
In (b), Γ_2 ≤ Γ_2^+.
*Fine scales, 2^{−k} < |t|/4.* If t ∈ D_j, then |s−t| ≤ 2^{−k} implies s ∈ D_j^* := {2^{−j−1} ≤ |s| ≤ 2^{2−j}}, so E_kg(t) ≤ CM(g1_{D_j^*})(t). On D_j^* the weight w is comparable to a constant w^{(j)}, with constants depending only on m. The fine part of (a) over D_j is at most
 Cw^{(j)}∫Σ_kM(g_{1,k}1_{D_j^*})²Π_{i≥2}M(Γ_i1_{D_j^*})²dt ≤ Cw^{(j)}Π_i‖Γ_i1_{D_j^*}‖²_{L^{2m}(dt)} ≤ CΠ_i‖Γ_i1_{D_j^*}‖²_{L^r(w)},
by Hölder's inequality and the vector-valued maximal theorem of Fefferman and Stein in L^{2m}(ℓ²). In (b) use Σ_kM(g_{1,k}·)M(g_{2,k}·) ≤ (Σ_kM(g_{1,k}·)²)^{1/2}(Σ_kM(g_{2,k}·)²)^{1/2}. The sum over j is ≤ CΠ_i(Σ_j‖Γ_i1_{D_j^*}‖^{2m}_{L^r(w)})^{1/m} ≤ CΠ_i‖Γ_i‖²_{L^r(w)}. ∎

## 5. Proof of Theorem 3

Setting II: r = 2m, w ∈ A_r, σ = w^{−1/(r−1)}, K = [w]_{A_r}; f_i = φ_iσ, ‖f_i‖_{L^r(w)} = ‖φ_i‖_{L^r(σ)}.

**5.1 Part (b).** Let 0 < ε ≤ ½, t = x_2, σ = |t|^{−1+ε}, w = |t|^{(1−ε)(r−1)} on ℝⁿ. Averages over cubes are averages over intervals, and c ε^{−(r−1)} ≤ K ≤ Cε^{−(r−1)} (power weights).
*Sparse operator.* Q_0 = {0 ≤ x_i < 1}; 𝒮 is the set of the cubes {0 ≤ t < 2^{−j}, x′ ∈ J}, J ⊂ [0,1)^{n−1} dyadic, ℓ(J) = 2^{−j}, j ≥ 0; 𝒮 is 2-Carleson. For 2^{−j−1} ≤ t < 2^{−j}, x ∈ Q_0, one of these cubes, R ∋ x, has side 2^{−j}, and ⟨σ⟩_R = 2^{j(1−ε)}/ε. So for f_1 = … = f_m = σ1_{Q_0}
 ∫A_{𝒮,m}(f⃗)²w ≥ cΣ_{j≥0}ε^{−2m}2^{2mj(1−ε)}·2^{−j−j(1−ε)(2m−1)} = cε^{−2m}Σ_{j≥0}2^{−jε} ≥ cε^{−2m−1},
and Π_i‖f_i‖²_{L^r(w)} = σ(Q_0)^{2m/r} = 1/ε. Hence ‖A_{𝒮,m}‖ ≥ cε^{−m}.
*Riesz transforms.* Let T = R_1^{(i_0)}; we use Lemma B. Let M′ be the maximal function in x′. Then E_{k,l}g(x′,t) ≤ C(e_{k,l}∗(M′g)(x′,·))(t). Let A = {i} or A = {i,i′}; after a permutation of the functions A = {1} or A = {1,2}. Put g_{i,k} = M′|Δ_kf_i| for i ∈ A and g_{i,k} = M′|S_kf_i| ≤ CM′M′f_i for i ∉ A. For A = {1}, by Plancherel's theorem in x′ (w depends only on t), (4.1) and Lemma D(a) for fixed x′,
 ‖Σ_kT_{k,A}(f⃗)‖²_{L²(w)} ≤ CΣ_k‖T_{k,A}(f⃗)‖²_{L²(w)} ≤ CΣ_l2^{−l}∫dx′∫Σ_kΠ_i(e_{k,l}∗g_{i,k})²w dt ≤ Cε^{−(r−1)}∫Π_i‖Γ_i(x′,·)‖²_{L^r(w)}dx′,
and by Hölder's inequality in x′ (m factors, 2m = r) the last integral is ≤ Π_i‖Γ_i‖²_{L^r(w;ℝⁿ)}. For A = {1,2} the same bound follows directly from (4.1) and Lemma D(b), with Γ_2^+ in place of Γ_2. For fixed t, the Fefferman–Stein and Littlewood–Paley inequalities in L^r(ℝ^{n−1}) give ‖(Σ_k|M′Δ_kf_i|²)^{1/2}‖_{L^r(w)} ≤ C‖f_i‖_{L^r(w)}, and ‖M′M′f_i‖_{L^r(w)} ≤ C‖f_i‖_{L^r(w)}. So N(w) ≤ Cε^{−(r−1)/2} = Cε^{−m+1/2}, and
 ‖A_{𝒮,m}‖ ≥ cε^{−m} ≥ cε^{−1/2}N(w) ≥ cK^{1/(2(2m−1))}N(w). ∎

**5.2 Part (a).** N = N(w). By 1.1 let 𝒮 be finite and ⅛-thin.
*Step 1: K ≤ CN^{2(m+1)/m}, and N ≥ c.* Let q be a cube and q^* = q−2ℓ(q)e_1. For x ∈ q^* and y_1,…,y_m ∈ q the numerator (x−y_1)_1 of the kernel of R_1^{(1)} is < −ℓ(q), so |R_1^{(1)}(σ1_q,…,σ1_q)| ≥ c⟨σ⟩_q^m on q^*. For x ∈ q, y_2 ∈ q^* and y_i ∈ q (i ≠ 2), (x−y_2)_1 > ℓ(q); so with 1_{q^*} in the second place and σ1_q in the others R_1^{(2)}(σ1_q,1_{q^*},σ1_q,…) ≥ c⟨σ⟩_q^{m−1} on q. (If σ is not bounded, use min(σ,h) and let h → ∞.) As r = 2m, the bounds for the norms give
 ⟨σ⟩_q^{2m}w(q^*) ≤ CN²σ(q), ⟨σ⟩_q^{2(m−1)}w(q) ≤ CN²σ(q)^{(m−1)/m}w(q^*)^{1/m},
that is ⟨σ⟩_q^{2m−1}⟨w⟩_{q^*} ≤ CN² and ⟨σ⟩_q^{(2m−1)(m−1)/m}⟨w⟩_q ≤ CN²⟨w⟩_{q^*}^{1/m}. Together ⟨σ⟩_q^{2m−1}⟨w⟩_q ≤ CN^{2+2/m}. Since K ≥ 1, N ≥ c.
*Step 2: m ≥ 4.* Theorem 1 with all weights equal to w gives ‖A_{𝒮,m}‖ ≤ C‖M‖²_{L^{2m}(w)}‖D^{(2,3)}‖ ≤ CK^{2/(2m−1)}N, because ‖M‖_{L^r(w)} ≤ C[w]_{A_r}^{1/(r−1)} [Buc].
*Step 3: m = 2, 3* (the argument holds for all m ≥ 2). Let m_σ = max(1,sup_{Q∈𝒟}σ(Q)^{−1}Σ_{R∈𝒮,R⊂Q}σ(R)), and m_w in the same way. We show
 (i) ‖A_{𝒮,m}‖ ≤ CK^{1/2}(m_σ^{1/2}+m_w^{1/2}); (ii) m_w ≤ CN; (iii) m_σ ≤ CK^{1/(2m−1)}.
Then K^{1/2}m_w^{1/2} ≤ CK^{1/2}N^{−1/2}N ≤ CK^{1/2−m/(4(m+1))}N = CK^{(m+2)/(4(m+1))}N, and K^{1/2}m_σ^{1/2} ≤ CK^{m/(2m−1)} ≤ CK^{m/(2m−1)−m/(2(m+1))}N = CK^{3m/(2(2m−1)(m+1))}N by Step 1. The larger exponent is 1/3 for m = 2 and 5/16 for m = 3.
(iii) With E_R from (S2), |R|^{2m} ≤ C|E_R|^{2m} ≤ Cσ(E_R)^{2m−1}w(R) ≤ CK|R|^{2m}(σ(E_R)/σ(R))^{2m−1}.
(ii) Let E_R = R∖∪{R′ ∈ 𝒮: R′ ⊊ R}; |R∖E_R| ≤ |R|/8. Let G_R, G_R^♭ be the parts of E_R in the right and in the left quarter of R in the direction e_1; they have measure ≥ |R|/8, and (y_1−y_2)_1 ≥ ℓ(R)/2 for y_1 ∈ G_R, y_2 ∈ G_R^♭. For Q ∈ 𝒟 let v_ε = Σ_{R∈𝒮,R⊂Q}ε_R1_{G_R}, u_ε = Σ_{R∈𝒮,R⊂Q}ε_R1_{G_R^♭}. As in Section 2, D^{(1,2)} has the kernel (y_1−y_2)_1/B, hence 𝔼D^{(1,2)}(v_ε,u_ε,1_Q,…,1_Q) = Σ_{R⊂Q}D^{(1,2)}(1_{G_R},1_{G_R^♭},1_Q,…) ≥ cΣ_{R∈𝒮,R⊂Q}1_R. All functions are bounded by 1_Q; so ‖Σ_{R⊂Q}1_R‖_{L²(w)} ≤ CNw(Q)^{m/r} = CNw(Q)^{1/2}, and Σ_{R⊂Q}w(R) ≤ ‖Σ_{R⊂Q}1_R‖_{L²(w)}w(Q)^{1/2} ≤ CNw(Q).
(i) By duality and Hölder's inequality for sums, Σ_RΠ_i⟨φ_iσ⟩_R⟨ψw⟩_R|R| ≤ Π_i(Σ_R⟨φ_iσ⟩_R^m⟨ψw⟩_R|R|)^{1/m}, it is enough to bound Σ_R⟨φσ⟩_R^m⟨ψw⟩_R|R| for φ, ψ ≥ 0 by C(𝔱_1+𝔱_2)‖φ‖^m_{L^{2m}(σ)}‖ψ‖_{L²(w)}, where
 𝔱_1 = sup_Qσ(Q)^{−1/2}‖Σ_{R⊂Q}⟨σ⟩_R^m1_R‖_{L²(w)}, 𝔱_2 = sup_Qw(Q)^{−1/2}‖Σ_{R⊂Q}⟨σ⟩_R^{m−1}⟨w⟩_R1_R‖_{L²(σ)} (R ∈ 𝒮, Q ∈ 𝒟),
and to show 𝔱_1² ≤ CKm_σ, 𝔱_2² ≤ CKm_w.
*Testing.* Let ℱ, π, ⟨·⟩^σ and 𝒢, ϖ, ⟨·⟩^w be the principal cubes of (φ,σ) and (ψ,w) as in 3.4. The cubes with ϖ(R) ⊂ π(R) = F: with ψ_F as in 3.4 their sum is ≤ CΣ_F(⟨φ⟩_F^σ)^m∫(Σ_{R⊂F}⟨σ⟩_R^m1_R)ψ_Fdw ≤ C𝔱_1Σ_F(⟨φ⟩_F^σ)^mσ(F)^{1/2}‖ψ_F‖_{L²(w)} ≤ C𝔱_1‖φ‖^m_{L^{2m}(σ)}‖ψ‖_{L²(w)}. The cubes with π(R) ⊊ ϖ(R) = G: let φ_G = sup{⟨φ⟩_F^σ1_F: F ∈ ℱ, ϖ(F) = G}; then ⟨φσ⟩_R ≤ 2⟨σ⟩_Rφ_G on R, and their sum is ≤ CΣ_G⟨ψ⟩_G^w∫(Σ_{R⊂G}⟨σ⟩_R^{m−1}⟨w⟩_R1_R)φ_G^mdσ ≤ C𝔱_2Σ_G⟨ψ⟩_G^ww(G)^{1/2}‖φ_G‖^m_{L^{2m}(σ)} ≤ C𝔱_2‖ψ‖_{L²(w)}‖φ‖^m_{L^{2m}(σ)}.
*The testing constants.* For a, b > 0, a+b < 1 and R ∈ 𝒟, Σ_{R′∈𝒮,R′⊂R}⟨w⟩_{R′}^a⟨σ⟩_{R′}^b|R′| ≤ C∫_RM(w1_R)^aM(σ1_R)^bdx ≤ C⟨w⟩_R^a⟨σ⟩_R^b|R| (Hölder and Kolmogorov). Choose ½ < θ < m/(2m−1), a = 1−θ, b = m−θ(2m−1); then a+b = m+1−2mθ < 1. Since ⟨w⟩⟨σ⟩^{2m−1} ≤ K,
 Σ_{R′⊂R}⟨σ⟩_{R′}^m⟨w⟩_{R′}|R′| ≤ K^θΣ_{R′⊂R}⟨w⟩_{R′}^a⟨σ⟩_{R′}^b|R′| ≤ CK^θ⟨w⟩_R^{1−θ}⟨σ⟩_R^{m−θ(2m−1)}|R|. (5.1)
Now ‖Σ_Rc_R1_R‖²_{L²(ρ)} ≤ 2Σ_Rc_RΣ_{R′⊂R}c_{R′}ρ(R′). For 𝔱_1 (c_R = ⟨σ⟩_R^m, ρ = w) and for 𝔱_2 (c_R = ⟨σ⟩_R^{m−1}⟨w⟩_R, ρ = σ) the inner sum is the left side of (5.1). So
 ‖Σ_{R⊂Q}⟨σ⟩_R^m1_R‖²_{L²(w)} ≤ CK^θΣ_{R⊂Q}(⟨w⟩_R⟨σ⟩_R^{2m−1})^{1−θ}⟨σ⟩_R|R| ≤ CKΣ_{R⊂Q}σ(R) ≤ CKm_σσ(Q),
 ‖Σ_{R⊂Q}⟨σ⟩_R^{m−1}⟨w⟩_R1_R‖²_{L²(σ)} ≤ CK^θΣ_{R⊂Q}(⟨w⟩_R⟨σ⟩_R^{2m−1})^{1−θ}⟨w⟩_R|R| ≤ CKm_ww(Q). ∎

## 6. Two weights: proof of Theorem 4

p = 2, p_2 = … = p_m = ∞. For bounded f_2,…,f_m with bounded support, ‖f_i‖_∞ ≤ 1, and an m-linear Calderón–Zygmund operator T with kernel K(x,y,y_2,…,y_m) let T_v h = T(h,f_2,…,f_m), v = (f_2,…,f_m). T_v is a linear operator with the kernel k_v(x,y) = ∫K(x,y,y_2,…,y_m)Πf_i(y_i)dy_2…dy_m. By [GT] ‖T_v‖_{L²→L²} ≤ C_T. Integrating the size and smoothness estimates of K over y_2,…,y_m we get |k_v(x,y)| ≤ C_T|x−y|^{−n} and the corresponding Hölder (Dini) estimates in x and in y. So the T_v are linear Calderón–Zygmund operators with uniformly bounded constants, and ‖T‖_{σ→w} = sup_v‖T_v‖_{L²(σ)→L²(w)}, h = φσ.

**6.1 (a).** [SL1, Theorem 3(a), (b)]: there are strictly positive, locally bounded σ, w and a 3/8-sparse 𝒮 such that A_𝒮(fσ) ∉ L²(w) for some f ∈ L²(σ), while ‖T‖_{σ→w} ≤ C_n(‖T‖_{CZ}+‖T1‖_*) for every linear Calderón–Zygmund operator T; ‖·‖_* is the norm of L^∞ modulo constants. Apply this to T_v; ‖T_v1‖_* ≤ C_T by assumption.
*T = R_j^{(1)}:* T_v1 = 0 modulo constants. Indeed for fixed x and y_2,…,y_m the (truncated) kernel (x−y)_j|(x−y,x−y_2,…,x−y_m)|^{−mn−1} is odd in x−y, so the principal value of ∫_{B(x,ρ)}k_v(x,y)dy is 0 for all ρ. For a cube P with centre c and x ∈ P, T_v1(x) = T_v1_{2P}(x)+∫_{(2P)^c}(k_v(x,y)−k_v(c,y))dy = lim_{ρ→∞}[p.v.∫_{B(x,ρ)}k_v(x,y)dy−∫_{B(c,ρ)∖2P}k_v(c,y)dy] = 0, because |B(x,ρ)ΔB(c,ρ)|ρ^{−n} → 0 and 2P is symmetric about c. ∎

**6.2 (b).** Let N ≥ 3 and w_0, 𝒮_N, w(x) = w_0(x_2), 𝒮 be as in 4.3, σ = 1/w, Q_0 = [0,1)ⁿ. We know: ‖(R_1^{(i)})_v‖_{σ→w} ≤ CN^{1/2}2^N (i = 1, 2); all cubes of 𝒮 lie in Q_0, and ∫_{Q_0}(A_𝒮(σ1_{Q_0}))²w ≥ cN²4^Nσ(Q_0) (this is the test function used in [SL1, 8.3]); σ(Q_0)w(Q_0) ≤ [w]_{A_2} ≤ C4^N. Let σ^* = aσ1_{Q_0}, w^* = bw1_{Q_0} with ab = N^{−1}4^{−N}. Norms are monotone in both weights and are multiplied by (ab)^{1/2} if (σ,w) is replaced by (aσ,bw). So ‖(R_1^{(i)})_v‖_{σ^*→w^*} ≤ C, ‖A_𝒮‖_{σ^*→w^*} ≥ cN^{1/2}, and σ^*(Q_0)w^*(Q_0) ≤ C/N. For N ≥ N_0 we can choose a, b such that σ^*(Q_0) ≤ 1 and w^*(Q_0) ≤ 1.
*Gluing.* Let σ^{(k)}, w^{(k)} be the translates of these weights for N = N_0+k to the cubes β_k = 16^ke_1+Q_0, k ≥ 1. [SL1, Lemma 5] (p = 2) gives τ > 0, bounded, such that for all linear operators T with ‖T‖_{L²→L²} ≤ B and |Th(x)|, |T^*h(x)| ≤ B dist(x,β)^{−n}‖h‖_1 for h supported in a cube β,
 ‖T‖_{Σσ^{(k)}+τ→Σw^{(k)}+τ} ≤ C(1+sup_k‖T‖_{σ^{(k)}→w^{(k)}}).
The operators (R_1^{(i)})_v satisfy the assumption with one constant B, and their class is invariant under translations. So R_1^{(1)}, R_1^{(2)} are bounded for the pair (Σσ^{(k)}+τ,Σw^{(k)}+τ) of strictly positive, locally bounded weights. The union 𝒮 of the translated families is 8/3-Carleson, and ‖A_𝒮‖ ≥ c(N_0+k)^{1/2} for every k. ∎

**6.3 (c).** Let N be the larger of the two norms. The proof of (B1), (B2) in 3.1 does not use the relation between the weights; for p_1 = p = 2, q = ∞, h = 1 it gives
 ‖(Σ_{R∈𝒮}⟨φσ⟩_R²1_R)^{1/2}‖_{L²(w)} ≤ CN‖φ‖_{L²(σ)}, ‖(Σ_{R∈𝒮}⟨ψw⟩_R²1_R)^{1/2}‖_{L²(σ)} ≤ CN‖ψ‖_{L²(w)}. (6.1)
Let 𝒮 be finite and ½-thin. By the testing theorem for positive dyadic operators ([Tre]; [SL1, (8.2)]) and symmetry it is enough to show ‖Σ_{R∈𝒮,R⊂Q}⟨σ⟩_R1_R‖_{L²(w)} ≤ C(1+log₂(A/a))^{1/2}Nσ(Q)^{1/2} for Q ∈ 𝒟. Use 3.2 with c_R = ⟨σ⟩_R, H = 1+⌈log₂(A/a)⌉. By (3.4) and (6.1), φ = 1_Q, the cubes with g(R) < H give ≤ CH^{1/2}Nσ(Q)^{1/2}. For γ ≥ H and Y_γ = Σ_{g(R)=γ}⟨σ⟩_R1_R, as in 3.3,
 ∫Y_γ²w ≤ 16Σ_{g(R)=γ}⟨σ⟩_R²w(R) ≤ 16AΣ_{g(R)=γ}σ(R) ≤ 32A2^{−γ}Σ_{R⊂Q}σ(R) ≤ 32(A/a)2^{−γ}Σ_{R⊂Q}⟨σ⟩_R²w(R) ≤ C(A/a)2^{−γ}N²σ(Q),
the last step by (6.1). The sum of the square roots over γ ≥ H is ≤ CNσ(Q)^{1/2}. ∎

## 7. Bearing on the question, and what stays open

The question of Lerner and Nazarov (Section 14 of [LN]: how much information is lost if operators are replaced by A_{𝒮,m}) has, for m ≥ 2, these answers. (1) For the whole class nothing is lost [SL1]. (2) For individual families the answer depends on the number of functions that carry no weight: with two such functions nothing is lost, for all pairs of weights, already for one operator; with one such function and f_1 weighted the loss is exactly the root of a logarithm in the one-weight case and unbounded for two weights; with none a power is lost, also in the class of multiple weights. (3) If the operators are cancellative in the weighted function (T(1,f_2,…,f_m) bounded), the two-weight loss is unbounded for every m, as in the linear case.

**Open.** (O1) m = 2 and *all* bilinear Riesz transforms R_j^{(i)} (or n = 1): is the root of the logarithm needed? For f, g ≥ 0 let M(f,g) = sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q. It is easy to see that sup_𝒮Σ_{R∈𝒮}⟨f⟩_R⟨g⟩_R|R| ≈ ‖M(f,g)‖_{L¹}, and for p_2 = ∞ the norm ‖T‖_{σ→w} is the supremum of ‖T^{*2}(φσ,ψw)‖_{L¹(dx)} over the unit balls of L^p(σ), L^{p′}(w), T^{*2} the adjoint in the second function. So nothing would be lost, for all pairs of weights, if
 ‖M(f,g)‖_{L¹(ℝⁿ)} ≤ CΣ_{i,j}‖(R_j^{(i)})^{*2}(f,g)‖_{L¹(ℝⁿ)} for all f, g ≥ 0.
By Theorem 2(b) this is false if only j = 1 is used and n ≥ 2. (O2) The exact exponent in Theorem 3, and Setting II for all R_j^{(i)} together. (O3) Sharpness of the root in Theorem 2 for p_1 ≠ 2 or p_2 < ∞. (O4) Which finite families of m-linear homogeneous operators have the property of Theorem 1.

## 8. Numerical check (not used)

`code_A/one_slot_check.py` (n = 1, m = 2, p = 2, p_2 = ∞, power weights w = |x|^{−1+ε} and the dual weight, ε = 0.4, 0.2, 0.1): the norm of R^{(2)}(·,v) for v = 1 is 1.45, 1.44, 1.46 (the linear operator does not see the weight), for v = −sgn x it is 14.8, 28.1, 54.8, that is, of the order [w]_{A_2} ≈ 1/ε; for the dual weight 12.0, 21.4, 40.1. This agrees with Theorem 2(a).

## 9. Literature

[SL1] `targets/sparse-information-loss/constructor_A.md`: Theorem 1 (whole class), Theorem 3 (two weights, linear), Theorem 5(b) and Section 8.3 (the weight w_0), Theorem 6 (maximal function), Lemma 5 (gluing). [SL2] `targets/sparse-information-loss-2/constructor_A.md`: Lemma 1 (thinning), Corollary 3 (for R_1, n ≥ 2, the loss in L²(w) is exactly [w]^{1/2}).
[LN] A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), 225–265 (Lemma 6.3; Section 14 for the question). [CR] J. M. Conde-Alonso, G. Rey, Math. Ann. 365 (2016), 1111–1135 (pointwise sparse domination, also m-linear). [GT] L. Grafakos, R. H. Torres, *Multilinear Calderón–Zygmund theory*, Adv. Math. 165 (2002), 124–164. [LOPTT] A. K. Lerner, S. Ombrosi, C. Pérez, R. H. Torres, R. Trujillo-González, Adv. Math. 220 (2009), 1222–1264 (multiple weights). [DLP] W. Damián, A. K. Lerner, C. Pérez, J. Fourier Anal. Appl. 21 (2015), 161–181. [LMS] K. Li, K. Moen, W. Sun, J. Fourier Anal. Appl. 20 (2014), 751–765 (the bound max(1,p_i′/p) for multiple weights; here 1). [HL] T. Hytönen, K. Li, Proc. Amer. Math. Soc. 146 (2018), 2497–2507 (mixed bounds; (i) in 5.2 is of this type, with packing constants). [Buc] S. M. Buckley, Trans. Amer. Math. Soc. 340 (1993), 253–272. [Tre] S. Treil, *A remark on two weight estimates for positive dyadic operators*, Abel Symp. 9, Springer 2015, 185–195. [FS] C. Fefferman, E. M. Stein, Amer. J. Math. 93 (1971), 107–115.

| Statement | Verdict |
|---|---|
| Theorem 1 | NEW AS FAR AS WE CAN TELL. We found no paper that bounds m-linear sparse operators by one or finitely many given m-linear operators. Domination of sparse operators by averages of *variable* Calderón–Zygmund operators is in [SL1]; the point here is one fixed convolution type operator and free functions. |
| Theorem 2(a) | NEW AS FAR AS WE CAN TELL; principal cubes, level sets of averages and random signs are standard tools. |
| Theorem 2(b) | NEW AS FAR AS WE CAN TELL, a consequence of the example in [SL1]. |
| Theorem 3 | NEW AS FAR AS WE CAN TELL; the weights are the usual power weights, the bound by K is [LMS]. |
| Theorem 4 | (a) is a corollary of [SL1, Theorem 3]; (b), (c) NEW AS FAR AS WE CAN TELL. |

Search (22 December 2026, arXiv abstracts and Crossref): "multilinear" with "sparse operators"/"lower bound"/"converse"/"necessary", "bilinear Riesz transforms", "multilinear Riesz transforms", "multilinear Muckenhoupt", "sharp weighted" multilinear, "two-weight" bilinear. No paper on this question was found; the search does not cover full texts.

## 10. The steps an auditor should attack first

1. Section 2: that every term in (2.3) is ≥ 0 for *all* x and all y_1, y_4,…; formula (2.3) (the same signs in v_ε and u_ε); (2.4) for p < 1.
2. 3.1: (B2), the adjoint D^t, the sign of (y_1−y_2)_1, the dual norms.
3. 3.3: (3.5)–(3.6), the exponents, the case q = ∞, and the exchange (p_1,p,σ,ν) → (p′,p_1′,ν,σ).
4. 3.4: ⟨h_F⟩_R = ⟨h⟩_R, (3.8), (3.9), Hölder's inequality over F.
5. Lemma B: the kernel bound near s⃗ = 0; the partition with one or two dominating frequencies; that for |A| = 1 the output has x′-frequency ≈ 2^k.
6. Proposition C: (4.3)–(4.5), especially the passage from boxes to intervals (a_I) and the count of the 𝒥_h; the type A = {1,2}.
7. 4.3: that [SL1, 8.3, Theorem 6] give ‖M‖ ≤ C2^N for w_0 and for 1/w_0, and the lower bound cN2^N for the sparse operator.
8. Lemma D: (4.6), the blocks 𝒦_b, the uniformity in ε; the fine scales.
9. 5.2: Step 1 (which operator, which functions), (ii) (supports of G_R, G_R^♭), (5.1) and the exponents.
10. 6.2: the normalization of the masses and the use of the gluing lemma for all v at once.

## 11. Proposed text for the sheet

```latex
\begin{theorem}[$m$-linear sparse operators]\label{t:mlin}
Let $R_1^{(i)}$, $1\le i\le m$, be the $m$-linear Riesz transforms with the kernels $(x-y_i)_1\,|(x-y_1,\dots,x-y_m)|^{-mn-1}$, and let $\mathcal S$ be $\Lambda$-Carleson.

$($a$)$ Let $m\ge3$, $0<p<\infty$, $1<p_2,p_3\le\infty$. For all pairs of weights $\sigma,w$ the norm of $(\varphi,f_2,\dots,f_m)\mapsto\mathcal A_{\mathcal S,m}(\varphi\sigma,f_2,\dots,f_m)$ from $L^{p_1}(\sigma)\times L^{p_2}\times\dots\times L^{p_m}$ to $L^p(w)$ is at most $C$ times the norm of the single operator $R_1^{(3)}-R_1^{(2)}$. Nothing is lost.

$($b$)$ Let $m=2$, $1<p<\infty$, $w\in A_p$, and let $N(w)$ be the larger of the norms of $R_1^{(1)}$, $R_1^{(2)}$ from $L^p(w)\times L^\infty$ to $L^p(w)$. Then $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C(\log(e+[w]_{A_p}))^{1/2}N(w)$. For $n\ge2$, $p=2$ the power $\frac12$ of the logarithm is sharp. For two weights the loss is unbounded.

$($c$)$ Let all functions carry the weight: $w\in A_{2m}$, norms $L^{2m}(w)\times\dots\times L^{2m}(w)\to L^2(w)$, $N(w)=\max_i\|R_1^{(i)}\|$. The best $\gamma$ in $\|\mathcal A_{\mathcal S,m}\|\le C[w]_{A_{2m}}^{\gamma}N(w)$ satisfies $\frac1{2(2m-1)}\le\gamma\le\gamma_m$ for $n\ge2$, where $\gamma_2=\frac13$, $\gamma_3=\frac5{16}$, $\gamma_m=\frac2{2m-1}$ for $m\ge4$.

$($d$)$ For every $m\ge1$ there are $\sigma,w$ and $\mathcal S$ such that $\mathcal A_{\mathcal S,m}$ is unbounded from $L^2(\sigma)\times L^\infty\times\dots\times L^\infty$ to $L^2(w)$, but all $m$-linear Calder\'on--Zygmund operators $T$ with $T(1,f_2,\dots,f_m)$ bounded modulo constants by $C\prod\|f_i\|_\infty$ are bounded, for instance all $R_j^{(1)}$.
\end{theorem}

\noindent So for one weighted function and the operators $R_1^{(i)}$, $n\ge2$, $p=2$, the largest loss is $[w]_{A_2}^{1/2}$ for $m=1$, $(\log[w]_{A_2})^{1/2}$ for $m=2$, and a constant for $m\ge3$.

\medskip\noindent\emph{Ideas of the proof.} \emph{$($a$)$.} The kernel of $D=R_1^{(3)}-R_1^{(2)}$ is $(y_2-y_3)_1\,|(x-y_1,\dots,x-y_m)|^{-mn-1}$; its sign does not depend on $x$ and $y_1$. Take disjoint sets $E_R\subset R$ and $G_R\subset R-2\ell(R)e_1$ of measure at least $c|R|$, independent signs $\varepsilon_R$, and
$v=\sum\varepsilon_R\langle f_2\rangle_R1_{E_R}$, $u=\sum\varepsilon_R\langle f_3\rangle_R1_{G_R}$. The mean value of $D(\varphi\sigma,v,u,f_4,\dots)$ over the signs is $\sum_R\langle f_2\rangle_R\langle f_3\rangle_RD(\varphi\sigma,1_{E_R},1_{G_R},f_4,\dots)\ge c\,\mathcal A_{\mathcal S,m}(\varphi\sigma,f_2,\dots,f_m)$ at every point, and $|v|\le Mf_2$, $|u|\le CMf_3$.
\emph{$($b$)$.} One free function gives with random signs the square function $(\sum\langle f\rangle_R^21_R)^{1/2}$ instead of the sum, on $L^p(w)$ and on the dual space. In a level set of the averages the cubes that are contained in more than $C\log[w]_{A_p}$ larger ones are negligible; for the others the Cauchy--Schwarz inequality costs the root of the logarithm. For sharpness let $w$ depend on $x_2$ only.
At frequency $2^k$ in the other variables the operators are averages at the scale $2^{-k}$ in $x_2$, and a bounded function gives only Carleson sequences in $\ell^2$; then the one-dimensional weight of Theorem~\ref{t:one} is an example. \emph{$($c$)$.} $w^{-1/(2m-1)}=|x_2|^{-1+\varepsilon}$; the norms are $\varepsilon^{-m}$ for the sparse operator and at most $C\varepsilon^{-m+1/2}$ for $R_1^{(i)}$.
\emph{$($d$)$.} For fixed bounded $f_2,\dots,f_m$ the operator $T(\cdot,f_2,\dots,f_m)$ is linear, and Theorem~\ref{t:two} applies. $\square$

\noindent\emph{Credit.} Multilinear Calder\'on--Zygmund operators: Grafakos and Torres \cite{GT02}; multiple weights: Lerner, Ombrosi, P\'erez, Torres and Trujillo-Gonz\'alez \cite{LOPTT}; the bound $[w]_{A_{2m}}$ in (c) without $N(w)$: Li, Moen and Sun \cite{LMS14}. New as far as we can tell: the theorem.
\emph{Open:} the exponent in (c); whether the logarithm in (b) is needed for all bilinear Riesz transforms together. The last question has a positive answer to ``nothing is lost'' if $\|\sup_{Q\ni x}\langle f\rangle_Q\langle g\rangle_Q\|_{L^1}\le C\sum_{i,j}\|(R_j^{(i)})^{*2}(f,g)\|_{L^1}$ for all $f,g\ge0$, where $*2$ is the adjoint in the second function.

\bibitem{GT02} L.~Grafakos, R.~H. Torres, \emph{Multilinear Calder\'on--Zygmund theory}, Adv.\ Math.\ \textbf{165} (2002), 124--164; DOI 10.1006/aima.2001.2028.
\bibitem{LOPTT} A.~K. Lerner, S.~Ombrosi, C.~P\'erez, R.~H. Torres, R.~Trujillo-Gonz\'alez, \emph{New maximal functions and multiple weights for the multilinear Calder\'on--Zygmund theory}, Adv.\ Math.\ \textbf{220} (2009), 1222--1264; DOI 10.1016/j.aim.2008.10.014.
\bibitem{LMS14} K.~Li, K.~Moen, W.~Sun, \emph{The sharp weighted bound for multilinear maximal functions and Calder\'on--Zygmund operators}, J.\ Fourier Anal.\ Appl.\ \textbf{20} (2014), 751--765; DOI 10.1007/s00041-014-9326-5.
```
