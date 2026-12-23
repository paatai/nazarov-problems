Curated by Paata Ivanisvili

# N028. m-linear sparse operators: a power of the characteristic is lost for m = 1, the square root of a logarithm for m = 2, nothing for m ≥ 3

Problem: N028 (what information is lost when Calderón–Zygmund operators are replaced by sparse operators; Lerner and Nazarov ask it for the operators A_{𝒮,m}, m ≥ 1). Role: constructor A, folder `targets/sparse-information-loss-4`. Started 22 December 2026, 06:32 PT; times of the versions in `MAIN_READY.txt`.

**Status: PROVED** (Theorems 1–4). Theorems 1, 2(a), 3 and 4(c) are proved here from standard facts. Theorem 2(b) and Theorem 4(a), (b) use the weights and the gluing lemma of `targets/sparse-information-loss/constructor_A.md` (called **[SL1]**, audited). The exact exponent in Theorem 3 is open.

**What is proved, in words.** Let one of the m functions carry a weight. The other m−1 functions can be chosen freely, and this changes the answer. For m ≥ 3 nothing is lost: one m-linear operator, a difference of two m-linear Riesz transforms, controls all sparse operators, for every pair of weights. For m = 2 the factor (log[w])^{1/2} is lost against the two bilinear Riesz transforms with derivatives in x_1, and not more (n ≥ 2). For m = 1 a power of [w] is lost. If all m functions carry weights (multiple weights, diagonal case), a power is lost for every m; for p = 2 its exponent lies between 1/(2m+1) and 1/(2m−1).

---

## Claims

**Definitions.** n, m ≥ 1. Cubes have sides parallel to the axes, ℓ(Q) is the side, ⟨f⟩_Q the Lebesgue mean, M the maximal function over cubes. A weight is a locally integrable function ≥ 0. A family 𝒮 of cubes of a dyadic lattice 𝒟 ([LN, Definition 2.1]) is Λ-Carleson if Σ_{R∈𝒮,R⊂Q}|R| ≤ Λ|Q| for all Q ∈ 𝒟.
 A_{𝒮,m}(f_1,…,f_m) = Σ_{R∈𝒮}⟨|f_1|⟩_R…⟨|f_m|⟩_R1_R, A_𝒮 = A_{𝒮,1}.
The m-linear Riesz transforms ([GT, p. 162]) are, up to a constant factor,
 R_j^{(i)}(f_1,…,f_m)(x) = p.v.∫ (x−y_i)_j |(x−y_1,…,x−y_m)|^{−mn−1} f_1(y_1)…f_m(y_m) dy_1…dy_m, 1 ≤ i ≤ m, 1 ≤ j ≤ n
(Euclidean norm in ℝ^{mn}; for m = 1 these are the Riesz transforms). D^{(i,k)} = R_1^{(k)}−R_1^{(i)}; its kernel is (y_i−y_k)_1|(x−y_1,…,x−y_m)|^{−mn−1}. Norms of operators are taken over functions f_1,…,f_m (in (1) below: f_1 = φσ) that are bounded with bounded support; by monotone convergence this does not change the norms of sparse operators. C, c > 0 depend only on n, m, the exponents, Λ, and on the kernels in Theorem 3(b).

**Setting I: one weighted function.** For weights σ, w and exponents p_1,…,p_m, p let ‖T‖_{σ→w} be the best N in
 ‖T(φσ,f_2,…,f_m)‖_{L^p(w)} ≤ N‖φ‖_{L^{p_1}(σ)}‖f_2‖_{p_2}…‖f_m‖_{p_m}. (1)
If p_2 = … = p_m = ∞, then p = p_1 is the natural choice, and ‖A_{𝒮,m}‖_{σ→w} = ‖A_𝒮‖_{L^p(σ)→L^p(w)}, f ↦ A_𝒮(fσ): the sparse side does not see m. One weight w ∈ A_p: σ = w^{1−p′}, and (1) is the norm L^p(w)×L^∞×…×L^∞ → L^p(w).

> **Theorem 1 (m ≥ 3: nothing is lost).** Let m ≥ 3, 0 < p < ∞, 1 < p_2, p_3 ≤ ∞, 1 ≤ p_i ≤ ∞ for i ≠ 2, 3. For all weights σ, w and all Λ-Carleson families 𝒮
> ‖A_{𝒮,m}‖_{σ→w} ≤ C‖D^{(2,3)}‖_{σ→w}.
> The same holds if f_4,…,f_m also carry arbitrary weights. If f_2, f_3 carry weights u_2, u_3, it holds with the additional factor ‖M‖_{L^{p_2}(u_2)}‖M‖_{L^{p_3}(u_3)}.

Pointwise sparse domination ([CR, LN]) gives the converse ‖T‖_{σ→w} ≤ C_T sup_𝒮‖A_{𝒮,m}‖_{σ→w} for every m-linear Calderón–Zygmund operator T. So here sup_𝒮‖A_{𝒮,m}‖, the norm of the single operator D^{(2,3)} and the maximum of the norms of all R_j^{(i)} are comparable, with constants that do not depend on the weights.

> **Theorem 2 (m = 2: the root of a logarithm).** (a) Let 1 < p_1 < ∞, 1 < p_2 ≤ ∞, 1/p = 1/p_1+1/p_2 < 1. For a weight w > 0 let σ = w^{1−p_1′}, ν = w^{p/p_1}, [w]_* = sup_Q⟨ν⟩_Q⟨σ⟩_Q^{p/p_1′} < ∞ (the characteristic of the multiple weight (w,1); [w]_* = [w]_{A_p} for p_2 = ∞). Let N(w) be the larger of the norms of R_1^{(1)}, R_1^{(2)}: L^{p_1}(w)×L^{p_2} → L^p(ν). Then [w]_* ≤ CN(w)^p, and for all Λ-Carleson 𝒮
> ‖A_{𝒮,2}‖_{L^{p_1}(w)×L^{p_2}→L^p(ν)} ≤ C(log(e+[w]_*))^{1/2}N(w).
> (b) Let n ≥ 2, p_1 = p = 2, p_2 = ∞. There are w_i ∈ A_2, bounded and bounded away from 0, [w_i]_{A_2} → ∞, and 8/3-Carleson families 𝒮_i with
> ‖A_{𝒮_i}‖_{L²(w_i)} ≥ c(log[w_i]_{A_2})^{1/2}N(w_i).

| p = 2, n ≥ 2, operators R_1^{(1)},…,R_1^{(m)}: largest loss for characteristic ≤ K | m = 1 | m = 2 | m ≥ 3 |
|---|---|---|---|
| Setting I, p_2 = … = p_m = ∞ | K^{1/2} ([SL2]) | (log K)^{1/2} | 1 |
| Setting II (below), exponent of K | 1/2 ([SL2]) | between 1/5 and 1/3 | between 1/(2m+1) and 1/(2m−1) |

**Setting II: all functions carry the weight** (multiple weights, diagonal case). 1 < p < ∞, p_1 = … = p_m = mp, w ∈ A_{mp}, norms L^{mp}(w)×…×L^{mp}(w) → L^p(w). The characteristic of the multiple weight (w,…,w) is [w]_{A_{mp}}.

> **Theorem 3 (a power is lost).** Let m ≥ 2. (a) Let N(w) be the larger of the norms of R_1^{(1)}, R_1^{(2)}. For all w ∈ A_{mp} and all Λ-Carleson 𝒮
> ‖A_{𝒮,m}‖ ≤ C(log(e+[w]_{A_{mp}}))^{1/2}‖M‖_{L^{mp}(w)}N(w) ≤ C(log(e+[w]_{A_{mp}}))^{1/2}[w]_{A_{mp}}^{1/(mp−1)}N(w).
> (b) Let T_1,…,T_M be m-linear Calderón–Zygmund operators whose kernels K_i ∈ C¹(ℝ^{mn}∖{0}) are homogeneous of degree −mn, and let K_i(u,…,u) = 0 for all i and some u ∈ ℝⁿ∖{0}. There are w_J ∈ A_{mp}, [w_J]_{A_{mp}} → ∞, and 2-Carleson 𝒮_J with
> ‖A_{𝒮_J,m}‖ ≥ c[w_J]_{A_{mp}}^{1/((m+1)p−1)}max_i‖T_i‖ and ‖A_{𝒮_J,m}‖ ≥ c(max_i‖T_i‖)^{1+1/m}.
> (c) With N(w) as in (a), [w]_{A_{mp}} ≤ CN(w)^{p(m+1)/m} for all w ∈ A_{mp}; so ‖A_{𝒮,m}‖ ≤ C(log(e+N(w)))^{1/2}N(w)^β, β = 1+p(m+1)/(m(mp−1)).

For n ≥ 2 the operators R_1^{(1)},…,R_1^{(m)} satisfy (b) with u = e_2, and contain the two operators of (a). So for this family the infimum of the γ with ‖A_{𝒮,m}‖ ≤ C[w]^γmax_i‖R_1^{(i)}‖ lies in [1/((m+1)p−1), 1/(mp−1)], and the best power of the norm lies in [1+1/m, β].

> **Theorem 4 (two weights).** Setting I with p_1 = p = 2, p_2 = … = p_m = ∞.
> (a) For every m ≥ 1 there are strictly positive, locally bounded weights σ, w and an 8/3-Carleson family 𝒮 with ‖A_{𝒮,m}‖_{σ→w} = ∞ such that ‖T‖_{σ→w} < ∞ for all m-linear Calderón–Zygmund operators T for which T(1,f_2,…,f_m) is bounded modulo constants by C_TΠ‖f_i‖_∞; for example for all R_j^{(1)}, 1 ≤ j ≤ n, simultaneously. For the pair (w,σ) the same is true with T^{*1}(1,f_2,…,f_m) in place of T(1,f_2,…,f_m), T^{*1} the adjoint in the first function; for example for all sums S_j = Σ_{i=1}^mR_j^{(i)}, 1 ≤ j ≤ n.
> (b) Let m = 2, n ≥ 2. There are strictly positive, locally bounded σ, w and an 8/3-Carleson 𝒮 with ‖A_{𝒮,2}‖_{σ→w} = ∞, ‖R_1^{(1)}‖_{σ→w} < ∞ and ‖R_1^{(2)}‖_{σ→w} < ∞.
> (c) Let m = 2, A = sup_{R∈𝒮}⟨σ⟩_R⟨w⟩_R, a = inf_{R∈𝒮}⟨σ⟩_R⟨w⟩_R > 0. Then ‖A_{𝒮,2}‖_{σ→w} ≤ C(1+log(A/a))^{1/2}max(‖R_1^{(1)}‖_{σ→w},‖R_1^{(2)}‖_{σ→w}).

So also for m ≥ 3 the choice of the family matters: by Theorem 1 the operator D^{(2,3)} is unbounded for the weights of (a), although all R_j^{(1)} (for the other pair: all sums S_j) are bounded.

**The whole class** (known, [SL1, Theorem 1]). For every m ≥ 1 a monotone inequality holds uniformly for all normalized m-linear Calderón–Zygmund operators if and only if it holds uniformly for all A_{𝒮,m}.

**Ledger.** Theorems 1, 2(a), 3, 4(c) [proved]. Theorem 2(b), Theorem 4(a), (b) [proved, using Theorem 3, Theorem 5(b), Theorem 6 and Lemma 5 of [SL1]]. The entries m = 1 of the table [SL2]. The class [SL1]. Numerical check in Section 9 [numerical, not used]. The exact exponents in Theorem 3; m = 2 and all bilinear Riesz transforms together (or n = 1) in Theorem 2(b) [open].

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

## 5. Proof of Theorem 3(a), (c)

Setting II: 1 < p < ∞, m ≥ 2, r = mp, w ∈ A_r, σ = w^{−1/(r−1)}, K = [w]_{A_r} = sup_Q⟨w⟩_Q⟨σ⟩_Q^{r−1}, L = log(e+K), 𝔪 = ‖M‖_{L^r(w)}, N = N(w). By [Buc], 1 ≤ 𝔪 ≤ CK^{1/(r−1)}. If f = φσ, then ‖f‖_{L^r(w)} = ‖φ‖_{L^r(σ)}, because σ^rw = σ. 𝒮 is finite, Λ-Carleson and ½-thin. From |E|^r ≤ w(E)σ(E)^{r−1} for E = E_R in (S2) we get w(R) ≤ CKw(E_R) and σ(R) ≤ CKσ(E_R).

**5.1 Two square functions.** *For f_1,…,f_m, ψ ≥ 0*
 (B1′) ‖(Σ_{R∈𝒮}Π_{j=1}^m⟨f_j⟩_R²1_R)^{1/2}‖_{L^p(w)} ≤ CN𝔪Π_{j=1}^m‖f_j‖_{L^r(w)},
 (B2′) ‖(Σ_{R∈𝒮}⟨ψw⟩_R²Π_{j=2}^m⟨f_j⟩_R²1_R)^{1/2}‖_{L^{r′}(σ)} ≤ CN𝔪‖ψ‖_{L^{p′}(w)}Π_{j=2}^m‖f_j‖_{L^r(w)}.
Proof. As in 3.1, with v_ε = Σ_Rε_R⟨f_2⟩_R1_{G_R} in the second place and f_3,…,f_m in the other places; now ‖v_ε‖_{L^r(w)} ≤ 5ⁿ‖Mf_2‖_{L^r(w)} ≤ C𝔪‖f_2‖_{L^r(w)}. The numerators (x−y_2)_1 of R_1^{(2)} and (y_1−y_2)_1 of D^{(1,2)} do not contain y_3,…,y_m; restricting the integrals to y_3,…,y_m ∈ R we get the factors ⟨f_j⟩_R, j ≥ 3. The dual spaces of L^r(w) and L^p(w) are L^{r′}(σ) and L^{p′}(w^{1−p′}). ∎
(B1′) for one arbitrary cube R and f_j = σ1_R reads ⟨σ⟩_R^mw(R)^{1/p} ≤ CN𝔪σ(R)^{1/p}. So K ≤ C(N𝔪)^p, and N𝔪 ≥ c. (5.1)

**5.2 Lemma D.** *Let F ∈ 𝒟, let 𝒮_0 be a subfamily of 𝒮, all cubes of 𝒮_0 in F, and f ≥ 0. Then*
 (i) ‖Σ_{R∈𝒮_0}⟨σ⟩_R^m1_R‖_{L^p(w)} ≤ CL^{1/2}N𝔪σ(F)^{1/p}; (ii) ‖Σ_{R∈𝒮_0}⟨w⟩_R⟨f⟩_R^{m−1}1_R‖_{L^{r′}(σ)} ≤ CL^{1/2}N𝔪w(F)^{1/p′}‖f‖^{m−1}_{L^r(w)}.
Proof. We use 3.2 with c_R = ⟨σ⟩_R^m and with c_R = ⟨w⟩_R⟨f⟩_R^{m−1}; H = ⌈C_1L⌉. The cubes with g(R) < H are treated with (3.4) and with (B1′) for f_j = σ1_F, and (B2′) for ψ = 1_F, f_2 = … = f_m = f; note Π_j‖σ1_F‖_{L^r(w)} = σ(F)^{m/r} = σ(F)^{1/p}. Let γ ≥ H, Y_γ = Σ_{g(R)=γ}c_R1_R. As in 3.3, Y_γ ≤ 4max{c_R: R ∋ x, g(R) = γ}; R_0 denotes the maximal cubes of a level set 𝒮_{[l]}; the cubes R ∈ 𝒮_{[l]}, R ⊂ R_0, g(R) = γ are disjoint and cover at most 2^{−γ}|R_0|.
(i) ∫Y_γ^pw ≤ 4^pΣ_{g(R)=γ}⟨σ⟩_R^{mp}w(R) ≤ 4^pKΣ_{g(R)=γ}⟨σ⟩_R|R|. In a level set ⟨σ⟩_R ≤ 2⟨σ⟩_{R_0}, so this is ≤ CK2^{−γ}Σ_{R_0}σ(R_0) ≤ CK2^{−γ}Σ_{R∈𝒮_0}σ(R) ≤ CK²2^{−γ}σ(F).
(ii) Let κ = (m−1)/(r−1) ∈ (0,1); then (m−1)r′ = κr. As ⟨σ⟩_R ≤ (K/⟨w⟩_R)^{1/(r−1)} and r′−1/(r−1) = 1,
 ∫Y_γ^{r′}dσ ≤ 4^{r′}Σ_{g(R)=γ}c_R^{r′}⟨σ⟩_R|R| ≤ CK^{1/(r−1)}Σ_{g(R)=γ}⟨w⟩_R⟨f⟩_R^{κr}|R|.
Since κr−(m−1) = κ, we have ⟨w⟩_R⟨f⟩_R^{κr} = c_R⟨f⟩_R^κ ≤ 2c_{R_0}⟨f⟩_R^κ in a level set, and by Hölder's inequality Σ⟨f⟩_R^κ|R| ≤ (∫_{R_0}f)^κ(2^{−γ}|R_0|)^{1−κ} for the sum over the R ∈ 𝒮_{[l]}, R ⊂ R_0, g(R) = γ. So
 Σ_{g(R)=γ}⟨w⟩_R⟨f⟩_R^{κr}|R| ≤ 2·2^{−γ(1−κ)}Σ_{R_0}c_{R_0}⟨f⟩_{R_0}^κ|R_0| ≤ 2·2^{−γ(1−κ)}Σ_{R∈𝒮_0}w(R)⟨f⟩_R^{κr} ≤ 2·2^{−γ(1−κ)}(Σ_{R∈𝒮_0}w(R))^{1−κ}(Σ_{R∈𝒮_0}w(R)⟨f⟩_R^r)^κ.
By w(R) ≤ CKw(E_R) the last two sums are ≤ CKw(F) and ≤ CK∫(Mf)^rw ≤ CK𝔪^r‖f‖^r_{L^r(w)}. Since (1−κ)/r′ = 1−m/r = 1/p′ and κr/r′ = m−1, we get ‖Y_γ‖_{L^{r′}(σ)} ≤ CK^C2^{−γ(1−κ)/r′}w(F)^{1/p′}‖f‖^{m−1}_{L^r(w)}.
In both cases the sum over γ ≥ H is, for a large C_1, at most C times the right side without L^{1/2}N𝔪; use (5.1). ∎

**5.3 End of the proof.** By duality, and since Σ_RΠ_j⟨φ_jσ⟩_R⟨ψw⟩_R|R| ≤ Π_j(Σ_R⟨φ_jσ⟩_R^m⟨ψw⟩_R|R|)^{1/m}, it is enough to show for φ, ψ ≥ 0
 Σ_{R∈𝒮}⟨φσ⟩_R^m⟨ψw⟩_R|R| ≤ CL^{1/2}N𝔪‖φ‖^m_{L^r(σ)}‖ψ‖_{L^{p′}(w)}. (5.2)
Let ℱ, π be the principal cubes of (φ,σ) and 𝒢, ϖ those of (ψ,w), as in 3.4: Σ_F(⟨φ⟩_F^σ)^rσ(F) ≤ C‖φ‖^r_{L^r(σ)}, Σ_G(⟨ψ⟩_G^w)^{p′}w(G) ≤ C‖ψ‖^{p′}_{L^{p′}(w)}.
*Cubes with ϖ(R) ⊂ π(R) = F.* With ψ_F as in 3.4, Σ_F‖ψ_F‖^{p′}_{L^{p′}(w)} ≤ C‖ψ‖^{p′}_{L^{p′}(w)}, and by Lemma D(i) their part of (5.2) is at most
 CΣ_F(⟨φ⟩_F^σ)^m∫(Σ_{π(R)=F}⟨σ⟩_R^m1_R)ψ_Fdw ≤ CL^{1/2}N𝔪Σ_F(⟨φ⟩_F^σ)^mσ(F)^{1/p}‖ψ_F‖_{L^{p′}(w)} ≤ CL^{1/2}N𝔪‖φ‖^m_{L^r(σ)}‖ψ‖_{L^{p′}(w)}, since mp = r.
*Cubes with π(R) = F ⊊ ϖ(R) = G.* Then ϖ(F) = G. Let φ_G = sup{⟨φ⟩_F^σ1_F: F ∈ ℱ, ϖ(F) = G} and f_G = φ_Gσ. We have ⟨φσ⟩_R ≤ 2⟨φ⟩_F^σ⟨σ⟩_R ≤ 2⟨f_G⟩_R, and Σ_G‖φ_G‖^r_{L^r(σ)} ≤ Σ_F(⟨φ⟩_F^σ)^rσ(F) ≤ C‖φ‖^r_{L^r(σ)}. By Lemma D(ii) their part of (5.2) is at most
 CΣ_G⟨ψ⟩_G^w∫φ_G(Σ_{ϖ(R)=G}⟨w⟩_R⟨f_G⟩_R^{m−1}1_R)dσ ≤ CL^{1/2}N𝔪Σ_G⟨ψ⟩_G^ww(G)^{1/p′}‖φ_G‖^m_{L^r(σ)} ≤ CL^{1/2}N𝔪‖ψ‖_{L^{p′}(w)}‖φ‖^m_{L^r(σ)}
by Hölder's inequality with p′ and p. This is (5.2). ∎

**5.4 Part (c): the characteristic against the norm.** Let q be a cube and q^* = q−2ℓ(q)e_1. For x ∈ q^* and y_1,…,y_m ∈ q the numerator (x−y_1)_1 of the kernel of R_1^{(1)} is < −ℓ(q); so |R_1^{(1)}(σ1_q,…,σ1_q)| ≥ c⟨σ⟩_q^m on q^*. For x ∈ q, y_2 ∈ q^* and y_i ∈ q (i ≠ 2) we have (x−y_2)_1 > ℓ(q); so R_1^{(2)}(σ1_q,1_{q^*},σ1_q,…,σ1_q) ≥ c⟨σ⟩_q^{m−1} on q. (If σ is not bounded, use min(σ,h) and let h → ∞.) As p/r = 1/m, the norm inequalities give
 ⟨σ⟩_q^{mp}w(q^*) ≤ CN^pσ(q), ⟨σ⟩_q^{(m−1)p}w(q) ≤ CN^pσ(q)^{(m−1)/m}w(q^*)^{1/m},
that is ⟨σ⟩_q^{mp−1}⟨w⟩_{q^*} ≤ CN^p and ⟨σ⟩_q^{(m−1)(mp−1)/m}⟨w⟩_q ≤ CN^p⟨w⟩_{q^*}^{1/m}. We insert the first inequality into the second one and get ⟨σ⟩_q^{mp−1}⟨w⟩_q ≤ CN^{p+p/m}. The second statement in (c) follows from (a). ∎

## 6. Proof of Theorem 3(b)

1 < p < ∞, m ≥ 2, r = mp. T_1,…,T_M have the kernels K_i ∈ C¹(ℝ^{mn}∖{0}), homogeneous of degree −mn, and K_i(u,…,u) = 0 for all i, |u| = 1. We construct for all large integers J a weight w and a 2-Carleson family 𝒮 with
 [w]_{A_r} ≤ CJ^{(m+1)p−1}, max_i‖T_i‖_{L^r(w)^m→L^p(w)} ≤ CJ^m, ‖A_{𝒮,m}‖_{L^r(w)^m→L^p(w)} ≥ cJ^{m+1}, [w]_{A_r} → ∞ (J → ∞). (6.1)
Then ‖A_{𝒮,m}‖ ≥ cJ max_i‖T_i‖ ≥ c[w]^{1/((m+1)p−1)}max_i‖T_i‖, and ‖A_{𝒮,m}‖ ≥ cJ^{m+1} ≥ c(max_i‖T_i‖)^{1+1/m}. For m = 1 and p ≤ 2 this is the example of [SL3, Section 3].

**6.1 The weight.** |·| is the Euclidean norm. Let L_0 = ⌈C_2log₂J⌉ (C_2 = C_2(n,m,p) large), ρ = 1/100, α = n+p/2, δ = J^{−2}, and
 σ_0 = 2^{Jn} for |x| ≤ 2^{−J}; σ_0 = max(J^{−1}|x|^{−n}, 2^{−Jn}|x|^{−2n}) for 2^{−J} < |x| ≤ 1; σ_0 = J^{−1} for |x| > 1; w_0 = σ_0^{1−r};
 p_i = 2^{−i}u, B_i = B(p_i,ρ2^{−i}), i ∈ I = {2,…,J−L_0}; g(v) = (max(|v|,δ)/ρ)^{−α} for |v| ≤ ρ, g = 1 for |v| > ρ;
 w = w_0(x)g(2^i(x−p_i)) on B_i (i ∈ I), w = w_0 elsewhere; σ = w^{−1/(r−1)} ≤ σ_0.
So σ has a core of mass ≈ 1 at 0 and mass ≈ 1/J on each of J dyadic annuli, and w has peaks at the points p_i; from there the core is seen in the direction u.
Let A_l = {2^{−l−1} < |x| ≤ 2^{−l}} for 0 ≤ l < J, A_J = B(0,2^{−J}), A_{−1} = {|x| > 1}. The radial functions σ_0, w_0 are monotone and are comparable to constants on {2^{−l−4} ≤ |x| ≤ 2^{−l+3}}. For 0 ≤ l ≤ J let s_l = σ_0(A_l). Then
 s_l ≈ J^{−1}+2^{−(J−l)n}, Σ_{l=0}^Js_l ≤ C, w_0(A_l) ≈ s_l^{1−r}2^{−lnr}, and s_l ≤ C/J for l ≤ J−L_0+5. (6.2)
∫_{|v|≤ρ}g ≈ δ^{n−α} = J^p and ∫_{|v|≤ρ}|v|^pg ≤ C, because n < α < n+p. On B(p_i,2^{−i−1}), i ∈ I, w_0 ≈ J^{r−1}2^{−in(r−1)}. So
 w(B_i) ≈ J^{p+r−1}2^{−inr}, ∫_{B_i}(2^i|x−p_i|)^pw ≤ CJ^{r−1}2^{−inr}. (6.3)

**6.2 The characteristic.** (a) [w_0]_{A_r} ≤ CJ^{r−1}: let Q have side s. If dist(0,Q) ≥ s or s ≤ 2^{−J}, σ_0 is comparable to a constant on Q. Otherwise Q ⊂ B(0,Cs), ⟨σ_0⟩_Q ≤ C min(s,1)^{−n} and, since σ_0 ≥ J^{−1}max(1,|x|^{−n}) for |x| ≥ 2^{−J}, ⟨w_0⟩_Q ≤ CJ^{r−1}min(s,1)^{n(r−1)}. (b) [g]_{A_r} ≤ CJ^p: if Q has side s and dist(0,Q) ≥ s or s ≤ δ, then g is comparable to a constant on Q; otherwise ⟨g⟩_Q ≤ C(1+J^ps^{−n}) and ⟨g^{−1/(r−1)}⟩_Q^{r−1} ≤ C min(1,s^α), and α > n. (c) [w]_{A_r} ≤ CJ^{p+r−1}: if Q meets no B_i, use (a). If Q meets a B_i with s ≤ ρ2^{−i}/√n, then w is on Q ⊂ B(p_i,2^{−i−1}) comparable to a constant times g(2^i(·−p_i)); use (b). Otherwise let i_1 be the smallest i with Q∩B_i ≠ ∅; then 2^{−i_1} ≤ Cs and Q ⊂ B(0,Cs), and by (6.3)
 w(Q) ≤ w_0(B(0,Cs))+Σ_{i≥i_1}w(B_i) ≤ CJ^{p+r−1}min(s,1)^{n(r−1)}s^n, ⟨σ⟩_Q ≤ ⟨σ_0⟩_Q ≤ C min(s,1)^{−n}.
Since p+r−1 = (m+1)p−1, this is the first claim in (6.1). For the cube Q = [−1,1]^n, w(B_2)σ(A_J)^{r−1} ≥ cJ^{p+r−1}, so [w]_{A_r} → ∞.

**6.3 The sparse operator.** As in [SL3, 3.4], there are cubes R_i of one dyadic lattice, 0 ∈ R_i, ℓ(R_i) = 2^{3−i}, i ∈ I, such that the distance of 0 from ∂R_i is at least ℓ(R_i)/3; so B_i ⊂ B(0,2·2^{−i}) ⊂ R_i. 𝒮 = {R_i} is 2-Carleson. Let f = σ1_{B(0,1)}: ‖f‖^r_{L^r(w)} = σ(B(0,1)) ≤ C, and ⟨f⟩_{R_i} ≥ |R_i|^{−1}σ(A_J) ≥ c2^{in}. So A_{𝒮,m}(f,…,f) ≥ c2^{imn} on B_i, and by (6.3), with mnp = nr, ∫A_{𝒮,m}(f,…,f)^pw ≥ cΣ_{i∈I}2^{inr}J^{p+r−1}2^{−inr} ≥ cJ^{p+r} = cJ^{(m+1)p}.

**6.4 The operators.** Let T be one of the T_i with the kernel K, and ‖f_j‖_{L^r(w)} = 1 for j = 1,…,m; a_l^{(j)} = ‖f_j1_{A_l}‖_{L^r(w)}. As σ ≤ σ_0, Hölder's inequality gives
 ∫_{A_l}|f_j| ≤ Cs_l^{1/r′}a_l^{(j)} (0 ≤ l ≤ J), ∫_{B(0,1)}|f_j| ≤ C, ∫_{|y|>1}|f_j||y|^{−n}dy ≤ CJ^{−1/r′}a_{−1}^{(j)}. (6.4)
*A. Output off the peaks.* There w = w_0, and ‖f_j‖_{L^r(w_0)} ≤ 1.
Let x ∈ A_k, 0 ≤ k ≤ J, and let A_k^* = {2^{−k−3} ≤ |y| ≤ 2^{−k+2}} for k < J, A_J^* = B(0,2^{−J+2}). For the functions f_j1_{A_k^*} we use the boundedness of T: L^r×…×L^r → L^p without weights; w_0 is comparable to a constant on A_k^*, so their contribution to ∫_{A_k}|T(f⃗)|^pw_0 is ≤ CΠ_j‖f_j1_{A_k^*}‖^p_{L^r(w_0)}, and the sum over k is ≤ C by Hölder's inequality (m factors in ℓ^m). In the other terms at least one y_j lies off A_k^*, so |(x−y_1,…,x−y_m)| ≥ c max(2^{−k},|y_1|,…,|y_m|), |K| ≤ CΠ_jmax(2^{−k},|y_j|)^{−n}, and they are at most CΠ_jU_k^{(j)},
 U_k^{(j)} = 2^{kn}∫_{|y|≤2^{−k+2}}|f_j|+∫_{|y|>2^{−k+2}}|f_j||y|^{−n}dy ≤ C2^{kn},
by (6.4), since |y|^{−n} ≤ 2^{kn} for |y| ≥ 2^{−k}. By (6.2) their contribution to ∫|T(f⃗)|^pw_0 is ≤ CΣ_{k=0}^Jw_0(A_k)2^{knmp} ≤ CΣ_{k=0}^Js_k^{1−r} ≤ CJ·J^{r−1} = CJ^{mp}.
Let |x| > 1; w_0 = J^{r−1} there. For the functions f_j1_{|y|>1/2} we argue as before (w_0 ≈ J^{r−1} for |y| > ½). In the other terms the functions with indices j ∈ 𝒜, 𝒜 ≠ ∅, are restricted to |y| ≤ ½; then |K| ≤ C(|x|+Σ|y_j|)^{−mn}, and the term is ≤ CΠ_{j∈𝒜}|x|^{−n}·Π_{j∉𝒜}V_j(x), V_j(x) = ∫_{|y|>1/2}|f_j(y)|(|x|+|y|)^{−n}dy. By Hardy's inequality ‖V_j‖_{L^r(dx)} ≤ C‖f_j1_{|y|>1/2}‖_{L^r(dy)} ≤ CJ^{−(r−1)/r} ≤ C. By Hölder's inequality, and since |x|^{−nr} is integrable on |x| > 1, the contribution is ≤ CJ^{r−1} ≤ CJ^{mp}.
*B. Output on B_i, i ∈ I.* Let B_i^* = B(p_i,2^{−i−2}); these balls are disjoint, and B_i^* meets no other B_{i′}. We split f_j = f_j′+f_j″+f_j‴, f_j′ = f_j1_{B_i^*}, f_j″ = f_j1_{|y|≤2^{−i−4}}.
*B1. All functions f_j′.* On B_i^*, w is comparable to a constant times g(2^i(·−p_i)). We claim ∫_{B_i}|T(f_1′,…,f_m′)|^pw ≤ CJ^pΠ_j‖f_j′‖^p_{L^r(w)}. By dilation and translation we may replace w by g and B_i^*, B_i by B(0,¼), B(0,ρ). Let E_l = {2^{−l−1} < |v| ≤ 2^{−l}} for 2 ≤ l < l_0, E_{l_0} = B(0,2^{−l_0}), 2^{−l_0} ≈ δ. By Hölder's inequality ∫_{E_l}|h| ≤ C2^{−l(n(r−1)+α)/r}‖h1_{E_l}‖_{L^r(g)}. As in A, on E_k the terms in which not all functions are restricted to neighbouring annuli are ≤ CΠ_jU_k(h_j), and U_k(h) ≤ C(2^{−k(α−n)/r}+Σ_{l≥2}2^{−l(α−n)/r})‖h‖_{L^r(g)} ≤ C‖h‖_{L^r(g)} because α > n; and ∫_{|v|≤ρ}g ≤ CJ^p. The remaining terms are bounded by C as in A. This proves the claim. The sum over i is ≤ CJ^p ≤ CJ^{mp}.
*B2. Terms with f_j′ or f_j‴ for j ∈ 𝒜 ≠ ∅, f_j″ for j ∉ 𝒜, not all of them f_j′.* For x ∈ B_i at least one y_j satisfies |x−y_j| ≥ c2^{−i}; so |K| ≤ CΠ_jmax(2^{−i},|y_j|)^{−n}. For j ∈ 𝒜 only |y_j| > 2^{−i−4} matters. By (6.4) and s_l ≤ C/J for l ≤ i+4 the j-th factor is ≤ C2^{in}J^{−1/r′}ã_i^{(j)}, ã_i^{(j)} = Σ_{−1≤l≤i+4}2^{−n(i−max(l,0))}a_l^{(j)}, ‖ã^{(j)}‖_{ℓ^r} ≤ C; for j ∉ 𝒜 it is ≤ C2^{in}. So by (6.3) and Hölder's inequality ((ã^{(j)})^p ∈ ℓ^m) the sum over i of the p-th powers of the norms is at most
 CJ^{p+r−1}J^{−|𝒜|p/r′}Σ_{i∈I}Π_{j∈𝒜}(ã_i^{(j)})^p ≤ CJ^{p+r−1−|𝒜|p/r′+1−|𝒜|/m} = CJ^{p+r−|𝒜|p} ≤ CJ^{mp}, because p/r′ = p−1/m.
*B3. All functions f_j″.* Here K(p_i,…,p_i) = 0 is used: for x ∈ B_i and |y_j| ≤ 2^{−i−4}, |K(x−y_1,…,x−y_m)| ≤ C2^{i(mn+1)}(|x−p_i|+Σ_j|y_j|). So
 |T(f_1″,…,f_m″)(x)| ≤ C2^{imn}(2^i|x−p_i|+Σ_kG_{k,i}), G_{k,i} = 2^i∫_{|y|≤2^{−i−4}}|y||f_k|dy ≤ CΣ_{l≥i+4}2^{−(l−i)}s_l^{1/r′}a_l^{(k)}.
First term: by (6.3) Σ_{i∈I}∫_{B_i}2^{imnp}(2^i|x−p_i|)^pw ≤ CJ·J^{r−1} = CJ^{mp}. Second term: s_l^{1/r′} ≤ C(J^{−1/r′}+2^{−(J−l)/2}) since n/r′ ≥ ½; so G_{k,i} ≤ CJ^{−1/r′}â_i+C2^{−(J−i)/2} with â_i = Σ_{l≥i}2^{−(l−i)}a_l^{(k)}, ‖â‖_{ℓ^r} ≤ C, and
 Σ_{i∈I}w(B_i)2^{imnp}G_{k,i}^p ≤ CJ^{p+r−1}(J^{−p/r′}Σ_{i∈I}â_i^p+Σ_{i≤J−L_0}2^{−(J−i)p/2}) ≤ CJ^{p+r−1−(p−1/m)+1−1/m}+CJ^{p+r−1}2^{−L_0p/2} ≤ CJ^{mp}, if C_2 ≥ 2.
A and B prove the second claim in (6.1), first for bounded f_j with bounded support. ∎

*Application.* For n ≥ 2 the kernels of R_1^{(1)},…,R_1^{(m)} vanish at (e_2,…,e_2). The kernels of the differences D^{(i,k)} vanish at (u,…,u) for every u, also for n = 1.

## 7. Two weights: proof of Theorem 4

p = 2, p_2 = … = p_m = ∞. For bounded f_2,…,f_m with bounded support, ‖f_i‖_∞ ≤ 1, and an m-linear Calderón–Zygmund operator T with kernel K(x,y,y_2,…,y_m) let T_v h = T(h,f_2,…,f_m), v = (f_2,…,f_m). T_v is a linear operator with the kernel k_v(x,y) = ∫K(x,y,y_2,…,y_m)Πf_i(y_i)dy_2…dy_m. By [GT] ‖T_v‖_{L²→L²} ≤ C_T. Integrating the size and smoothness estimates of K over y_2,…,y_m we get |k_v(x,y)| ≤ C_T|x−y|^{−n} and the corresponding Hölder (Dini) estimates in x and in y. So the T_v are linear Calderón–Zygmund operators with uniformly bounded constants, and ‖T‖_{σ→w} = sup_v‖T_v‖_{L²(σ)→L²(w)}, h = φσ.

**7.1 (a).** [SL1, Theorem 3(a), (b)]: there are strictly positive, locally bounded σ, w and a 3/8-sparse (so 8/3-Carleson) 𝒮 such that A_𝒮(fσ) ∉ L²(w) for some f ∈ L²(σ), while ‖T‖_{σ→w} ≤ C_n(‖T‖_{CZ}+‖T1‖_*) for every linear Calderón–Zygmund operator T; ‖·‖_* is the norm of L^∞ modulo constants. Apply this to T_v; ‖T_v1‖_* ≤ C_T by assumption.
*T = R_j^{(1)}:* T_v1 = 0 modulo constants. Indeed for fixed x and y_2,…,y_m the (truncated) kernel (x−y)_j|(x−y,x−y_2,…,x−y_m)|^{−mn−1} is odd in x−y, so the principal value of ∫_{B(x,ρ)}k_v(x,y)dy is 0 for all ρ. For a cube P with centre c and x ∈ P, T_v1(x) = T_v1_{2P}(x)+∫_{(2P)^c}(k_v(x,y)−k_v(c,y))dy = lim_{ρ→∞}[p.v.∫_{B(x,ρ)}k_v(x,y)dy−∫_{B(c,ρ)∖2P}k_v(c,y)dy] = 0, because |B(x,ρ)ΔB(c,ρ)|ρ^{−n} → 0 and 2P is symmetric about c.
*The pair (w,σ).* If ‖T_v^*1‖_* ≤ C_T for all v, then ‖T_v‖_{w→σ} = ‖T_v^*‖_{σ→w} ≤ C_n(‖T_v^*‖_{CZ}+‖T_v^*1‖_*) ≤ C, while ‖A_𝒮‖_{w→σ} = ‖A_𝒮‖_{σ→w} = ∞.
*T = S_j:* the kernel of S_j is −(mn−1)^{−1}∂_{x_j}|(x−y_1,…,x−y_m)|^{−mn+1}. So k_v = ∂_{x_j}q_v with |∇_yq_v(x,y)| ≤ C|x−y|^{−n}. For a smooth cut-off χ_ρ = χ(·/ρ), χ = 1 near 0, T_v^*χ_ρ(y)−T_v^*χ_ρ(y′) = −∫(q_v(x,y)−q_v(x,y′))∂_jχ_ρ(x)dx = O(|y−y′|/ρ) → 0 (ρ → ∞). So T_v^*1 = 0 modulo constants. ∎

**7.2 (b).** Let N ≥ 3 and w_0, 𝒮_N, w(x) = w_0(x_2), 𝒮 be as in 4.3, σ = 1/w, Q_0 = [0,1)ⁿ. We know: ‖(R_1^{(i)})_v‖_{σ→w} ≤ CN^{1/2}2^N (i = 1, 2); all cubes of 𝒮 lie in Q_0, and ∫_{Q_0}(A_𝒮(σ1_{Q_0}))²w ≥ cN²4^Nσ(Q_0) (this is the test function used in [SL1, 8.3]); σ(Q_0)w(Q_0) ≤ [w]_{A_2} ≤ C4^N. Let σ^* = aσ1_{Q_0}, w^* = bw1_{Q_0} with ab = N^{−1}4^{−N}. Norms are monotone in both weights and are multiplied by (ab)^{1/2} if (σ,w) is replaced by (aσ,bw). So ‖(R_1^{(i)})_v‖_{σ^*→w^*} ≤ C, ‖A_𝒮‖_{σ^*→w^*} ≥ cN^{1/2}, and σ^*(Q_0)w^*(Q_0) ≤ C/N. For N ≥ N_0 we can choose a, b such that σ^*(Q_0) ≤ 1 and w^*(Q_0) ≤ 1.
*Gluing.* Let σ^{(k)}, w^{(k)} be the translates of these weights for N = N_0+k to the cubes β_k = 16^ke_1+Q_0, k ≥ 1. [SL1, Lemma 5] (p = 2) gives τ > 0, bounded, such that for all linear operators T with ‖T‖_{L²→L²} ≤ B and |Th(x)|, |T^*h(x)| ≤ B dist(x,β)^{−n}‖h‖_1 for h supported in a cube β,
 ‖T‖_{Σσ^{(k)}+τ→Σw^{(k)}+τ} ≤ C(1+sup_k‖T‖_{σ^{(k)}→w^{(k)}}).
The operators (R_1^{(i)})_v satisfy the assumption with one constant B, and their class is invariant under translations. So R_1^{(1)}, R_1^{(2)} are bounded for the pair (Σσ^{(k)}+τ,Σw^{(k)}+τ) of strictly positive, locally bounded weights. The union 𝒮 of the translated families is 8/3-Carleson, and ‖A_𝒮‖ ≥ c(N_0+k)^{1/2} for every k. ∎

**7.3 (c).** Let N be the larger of the two norms. The proof of (B1), (B2) in 3.1 does not use the relation between the weights; for p_1 = p = 2, q = ∞, h = 1 it gives
 ‖(Σ_{R∈𝒮}⟨φσ⟩_R²1_R)^{1/2}‖_{L²(w)} ≤ CN‖φ‖_{L²(σ)}, ‖(Σ_{R∈𝒮}⟨ψw⟩_R²1_R)^{1/2}‖_{L²(σ)} ≤ CN‖ψ‖_{L²(w)}. (7.1)
Let 𝒮 be finite and ½-thin. By the testing theorem for positive dyadic operators ([Tre]; [SL1, (8.2)]) and symmetry it is enough to show ‖Σ_{R∈𝒮,R⊂Q}⟨σ⟩_R1_R‖_{L²(w)} ≤ C(1+log₂(A/a))^{1/2}Nσ(Q)^{1/2} for Q ∈ 𝒟. Use 3.2 with c_R = ⟨σ⟩_R, H = 1+⌈log₂(A/a)⌉. By (3.4) and (7.1), φ = 1_Q, the cubes with g(R) < H give ≤ CH^{1/2}Nσ(Q)^{1/2}. For γ ≥ H and Y_γ = Σ_{g(R)=γ}⟨σ⟩_R1_R, as in 3.3,
 ∫Y_γ²w ≤ 16Σ_{g(R)=γ}⟨σ⟩_R²w(R) ≤ 16AΣ_{g(R)=γ}σ(R) ≤ 32A2^{−γ}Σ_{R⊂Q}σ(R) ≤ 32(A/a)2^{−γ}Σ_{R⊂Q}⟨σ⟩_R²w(R) ≤ C(A/a)2^{−γ}N²σ(Q),
the last step by (7.1). The sum of the square roots over γ ≥ H is ≤ CNσ(Q)^{1/2}. ∎

## 8. Bearing on the question, and what stays open

The question of Lerner and Nazarov (Section 14 of [LN]: how much information is lost if operators are replaced by A_{𝒮,m}) has, for m ≥ 2, these answers. (1) For the whole class nothing is lost [SL1]. (2) For individual families the answer depends on the number of functions that carry no weight. *Two such functions* (m ≥ 3): nothing is lost, for all pairs of weights, already for one suitable operator. *One such function* (m = 2; R_1^{(1)}, R_1^{(2)}): exactly the root of a logarithm is lost in the one-weight case (n ≥ 2), and the loss is unbounded for two weights. *None* (multiple weights, diagonal case): a power is lost, with an exponent between 1/((m+1)p−1) and 1/(mp−1). (3) If the operators are cancellative in the weighted function (T(1,f_2,…,f_m) bounded), the two-weight loss is unbounded for every m, as in the linear case.

**Open.** (O1) m = 2 and *all* bilinear Riesz transforms R_j^{(i)} (or n = 1): is the root of the logarithm needed? For f, g ≥ 0 let M(f,g) = sup_{Q∋x}⟨f⟩_Q⟨g⟩_Q. It is easy to see that sup_𝒮Σ_{R∈𝒮}⟨f⟩_R⟨g⟩_R|R| ≈ ‖M(f,g)‖_{L¹}, and for p_2 = ∞ the norm ‖T‖_{σ→w} is the supremum of ‖T^{*2}(φσ,ψw)‖_{L¹(dx)} over the unit balls of L^p(σ), L^{p′}(w), T^{*2} the adjoint in the second function. So nothing would be lost, for all pairs of weights, if
 ‖M(f,g)‖_{L¹(ℝⁿ)} ≤ CΣ_{i,j}‖(R_j^{(i)})^{*2}(f,g)‖_{L¹(ℝⁿ)} for all f, g ≥ 0 (‖fg‖_{L¹} may be added on the right side). For f = 1 compare, locally, the classical fact that g ≥ 0 is in L log L, and Mg is integrable, if g and its Riesz transforms are integrable [St].
By Theorem 2(b) this is false if only j = 1 is used and n ≥ 2. (O2) The exact exponents in Theorem 3, and Setting II for all R_j^{(i)} together: their kernels have no common zero (u,…,u), so (b) does not apply. (O3) Sharpness of the root in Theorem 2 for p_1 ≠ 2 or p_2 < ∞. (O4) Which finite families of m-linear homogeneous operators have the property of Theorem 1.

## 9. Numerical check (not used)

`code_A/one_slot_check.py` (n = 1, m = 2, p = 2, p_2 = ∞, power weights w = |x|^{−1+ε} and the dual weight, ε = 0.4, 0.2, 0.1): the norm of R^{(2)}(·,v) for v = 1 is 1.45, 1.44, 1.46 (the linear operator does not see the weight), for v = −sgn x it is 14.8, 28.1, 54.8, that is, of the order [w]_{A_2} ≈ 1/ε; for the dual weight 12.0, 21.4, 40.1. This agrees with Theorem 2(a).
`code_A/zero_example_check.py` (n = 1, m = 2, p = 2, the operator D^{(1,2)} and the weight of Section 6 with ρ = ¼, L_0 = 2): a lower estimate of the norm by alternating maximization is 2.05J², 2.29J², 2.50J² for J = 6, 8, 12, and the sparse operator has norm at least 0.40J³, 0.52J³, 0.63J³. This agrees with (6.1).

## 10. Literature

[SL1] `targets/sparse-information-loss/constructor_A.md`: Theorem 1 (whole class), Theorem 3 (two weights, linear), Theorem 5(b) and Section 8.3 (the weight w_0), Theorem 6 (maximal function), Lemma 5 (gluing). [SL2] `targets/sparse-information-loss-2/constructor_A.md`: Lemma 1 (thinning), Theorem 2(a), Corollary 3(b) (for R_1, n ≥ 2, the loss in L²(w) is exactly [w]^{1/2}). [SL3] `targets/sparse-information-loss-3/constructor_A.md`: Section 3 (the example for m = 1).
[LN] A. K. Lerner, F. Nazarov, *Intuitive dyadic calculus: the basics*, Expo. Math. 37 (2019), 225–265 (Lemma 6.3; Section 14 for the question). [CR] J. M. Conde-Alonso, G. Rey, Math. Ann. 365 (2016), 1111–1135 (pointwise sparse domination, also m-linear). [GT] L. Grafakos, R. H. Torres, *Multilinear Calderón–Zygmund theory*, Adv. Math. 165 (2002), 124–164. [LOPTT] A. K. Lerner, S. Ombrosi, C. Pérez, R. H. Torres, R. Trujillo-González, Adv. Math. 220 (2009), 1222–1264 (multiple weights). [DLP] W. Damián, A. K. Lerner, C. Pérez, J. Fourier Anal. Appl. 21 (2015), 161–181. [LMS] K. Li, K. Moen, W. Sun, J. Fourier Anal. Appl. 20 (2014), 751–765 (the sharp power max(1,p_i′/p) of the characteristic for multiple weights). [Buc] S. M. Buckley, Trans. Amer. Math. Soc. 340 (1993), 253–272. [Tre] S. Treil, *A remark on two weight estimates for positive dyadic operators*, Abel Symp. 9, Springer 2015, 185–195. [St] E. M. Stein, *Note on the class L log L*, Studia Math. 32 (1969), 305–310.

| Statement | Verdict |
|---|---|
| Theorem 1 | NEW AS FAR AS WE CAN TELL. We found no paper that bounds m-linear sparse operators by one or finitely many given m-linear operators. Domination of sparse operators by averages of *variable* Calderón–Zygmund operators is in [SL1]; the point here is one fixed convolution type operator and free functions. |
| Theorem 2(a) | NEW AS FAR AS WE CAN TELL; principal cubes, level sets of averages and random signs are standard tools. |
| Theorem 2(b) | NEW AS FAR AS WE CAN TELL, a consequence of the example in [SL1]. |
| Theorem 3 | NEW AS FAR AS WE CAN TELL. (b) extends the example of [SL3, Section 3] to m ≥ 2. The bound of A_{𝒮,m} by a power of the characteristic alone is [LMS] (also [DLP]). |
| Theorem 4 | (a) is a corollary of [SL1, Theorem 3]; (b), (c) NEW AS FAR AS WE CAN TELL. |

Search (22 December 2026, arXiv abstracts and Crossref): "multilinear" with "sparse operators"/"lower bound"/"converse"/"necessary", "bilinear Riesz transforms", "multilinear Riesz transforms", "multilinear Muckenhoupt", "sharp weighted" multilinear, "two-weight" bilinear. No paper on this question was found; the search does not cover full texts.

## 11. The steps an auditor should attack first

1. Section 2: that every term in (2.3) is ≥ 0 for *all* x and all y_1, y_4,…; formula (2.3) (the same signs in v_ε and u_ε); (2.4) for p < 1.
2. 3.1: (B2), the adjoint D^t, the sign of (y_1−y_2)_1, the dual norms.
3. 3.3: (3.5)–(3.6), the exponents, the case q = ∞, and the exchange (p_1,p,σ,ν) → (p′,p_1′,ν,σ).
4. 3.4: ⟨h_F⟩_R = ⟨h⟩_R, (3.8), (3.9), Hölder's inequality over F.
5. Lemma B: the kernel bound near s⃗ = 0; the partition with one or two dominating frequencies; that for |A| = 1 the output has x′-frequency ≈ 2^k.
6. Proposition C: (4.3)–(4.5), especially the passage from boxes to intervals (a_I) and the count of the 𝒥_h; the type A = {1,2}.
7. 4.3: that [SL1, 8.3, Theorem 6] give ‖M‖ ≤ C2^N for w_0 and for 1/w_0, and the lower bound cN2^N for the sparse operator.
8. 5.2: the tail in Lemma D(ii), the exponents κ, κr, 1/p′; that (5.1) needs only one cube.
9. 5.3: ⟨φσ⟩_R ≤ 2⟨f_G⟩_R and ϖ(F) = G for π(R) = F ⊊ ϖ(R) = G; the sum of ‖φ_G‖^r.
10. 6.1–6.2: (6.2), (6.3), the three cases for [w]_{A_r}.
11. 6.4: the kernel bound when at least one variable is separated; the exponent of J in B2 for |𝒜| = 1; the use of K(u,…,u) = 0 in B3; the local claim B1.
12. 7.2: the normalization of the masses and the use of the gluing lemma for all v at once. 7.1: T_v^*1 = 0 for the sums S_j.

## 12. Proposed text for the sheet

```latex
\begin{theorem}[$m$-linear sparse operators]\label{t:mlin}
Let $R_1^{(i)}$, $1\le i\le m$, be the $m$-linear Riesz transforms with the kernels $(x-y_i)_1\,|(x-y_1,\dots,x-y_m)|^{-mn-1}$, and let $\mathcal S$ be $\Lambda$-Carleson.

$($a$)$ Let $m\ge3$, $0<p<\infty$, $1<p_2,p_3\le\infty$. For all pairs of weights $\sigma,w$ the norm of $(\varphi,f_2,\dots,f_m)\mapsto\mathcal A_{\mathcal S,m}(\varphi\sigma,f_2,\dots,f_m)$ from $L^{p_1}(\sigma)\times L^{p_2}\times\dots\times L^{p_m}$ to $L^p(w)$ is at most $C$ times the norm of the single operator $R_1^{(3)}-R_1^{(2)}$. Nothing is lost.

$($b$)$ Let $m=2$, $1<p<\infty$, $w\in A_p$, and let $N(w)$ be the larger of the norms of $R_1^{(1)}$, $R_1^{(2)}$ from $L^p(w)\times L^\infty$ to $L^p(w)$. Then $\|\mathcal A_{\mathcal S}\|_{L^p(w)}\le C(\log(e+[w]_{A_p}))^{1/2}N(w)$. For $n\ge2$, $p=2$ the power $\frac12$ of the logarithm is sharp. For two weights the loss is unbounded.

$($c$)$ Let all functions carry the weight: $m\ge2$, $1<p<\infty$, $w\in A_{mp}$, norms $L^{mp}(w)\times\dots\times L^{mp}(w)\to L^p(w)$. Then $\|\mathcal A_{\mathcal S,m}\|\le C(\log(e+[w]_{A_{mp}}))^{1/2}[w]_{A_{mp}}^{1/(mp-1)}\max(\|R_1^{(1)}\|,\|R_1^{(2)}\|)$. If the kernels of finitely many $m$-linear homogeneous Calder\'on--Zygmund operators $T_i$ have a common zero of the form $(u,\dots,u)$, $u\ne0$ $($for $R_1^{(1)},\dots,R_1^{(m)}$, $n\ge2$: $u=e_2)$, then at least the factor $[w]_{A_{mp}}^{1/((m+1)p-1)}$ can be lost against $\max_i\|T_i\|$.

$($d$)$ For every $m\ge1$ there are $\sigma,w$ and $\mathcal S$ such that $\mathcal A_{\mathcal S,m}$ is unbounded from $L^2(\sigma)\times L^\infty\times\dots\times L^\infty$ to $L^2(w)$, but all $m$-linear Calder\'on--Zygmund operators $T$ with $T(1,f_2,\dots,f_m)$ bounded modulo constants by $C\prod\|f_i\|_\infty$ are bounded, for instance all $R_j^{(1)}$.
\end{theorem}

\noindent So for one weighted function and the operators $R_1^{(i)}$, $n\ge2$, $p=2$, the largest loss is $[w]_{A_2}^{1/2}$ for $m=1$, $(\log[w]_{A_2})^{1/2}$ for $m=2$, and a constant for $m\ge3$. If all functions carry the weight and $p=2$, the best exponent of $[w]_{A_{2m}}$ is between $\frac1{2m+1}$ and $\frac1{2m-1}$ for $m\ge2$.

\medskip\noindent\emph{Ideas of the proof.} \emph{$($a$)$.} The kernel of $D=R_1^{(3)}-R_1^{(2)}$ is $(y_2-y_3)_1\,|(x-y_1,\dots,x-y_m)|^{-mn-1}$; its sign does not depend on $x$ and $y_1$. Take disjoint sets $E_R\subset R$ and $G_R\subset R-2\ell(R)e_1$ of measure at least $c|R|$, independent signs $\varepsilon_R$, and
$v=\sum\varepsilon_R\langle f_2\rangle_R1_{E_R}$, $u=\sum\varepsilon_R\langle f_3\rangle_R1_{G_R}$. The mean value of $D(\varphi\sigma,v,u,f_4,\dots)$ over the signs is $\sum_R\langle f_2\rangle_R\langle f_3\rangle_RD(\varphi\sigma,1_{E_R},1_{G_R},f_4,\dots)\ge c\,\mathcal A_{\mathcal S,m}(\varphi\sigma,f_2,\dots,f_m)$ at every point, and $|v|\le Mf_2$, $|u|\le CMf_3$.
\emph{$($b$)$.} One free function gives with random signs the square function $(\sum\langle f\rangle_R^21_R)^{1/2}$ instead of the sum, on $L^p(w)$ and on the dual space. In a level set of the averages the cubes that are contained in more than $C\log[w]_{A_p}$ larger ones are negligible; for the others the Cauchy--Schwarz inequality costs the root of the logarithm. For sharpness let $w$ depend on $x_2$ only.
At frequency $2^k$ in the other variables the operators are averages at the scale $2^{-k}$ in $x_2$, and a bounded function gives only Carleson sequences in $\ell^2$; then the one-dimensional weight of Theorem~\ref{t:one} is an example. \emph{$($c$)$.} The upper bound is proved in the same way; the free function costs the norm of the maximal function on $L^{mp}(w)$. For the lower bound $\sigma=w^{-1/(mp-1)}$ has a core of mass one and mass $1/J$ on each of $J$ dyadic annuli, and $w$ has peaks at the points $2^{-i}u$, which do not see the core. The norms are at most $CJ^m$ for the $T_i$ and at least $cJ^{m+1}$ for the sparse operator, and $[w]_{A_{mp}}\approx J^{(m+1)p-1}$.
\emph{$($d$)$.} For fixed bounded $f_2,\dots,f_m$ the operator $T(\cdot,f_2,\dots,f_m)$ is linear, and Theorem~\ref{t:two} applies. $\square$

\noindent\emph{Credit.} Multilinear Calder\'on--Zygmund operators: Grafakos and Torres \cite{GT02}; multiple weights: Lerner, Ombrosi, P\'erez, Torres and Trujillo-Gonz\'alez \cite{LOPTT}; the sharp bounds of $\mathcal A_{\mathcal S,m}$ by the characteristic alone: Li, Moen and Sun \cite{LMS14}. New as far as we can tell: the theorem.
\emph{Open:} the exponent in (c); whether the logarithm in (b) is needed for all bilinear Riesz transforms together. It is not needed if $\|\sup_{Q\ni x}\langle f\rangle_Q\langle g\rangle_Q\|_{L^1}\le C\sum_{i,j}\|(R_j^{(i)})^{*2}(f,g)\|_{L^1}$ for all $f,g\ge0$, where $*2$ is the adjoint in the second function.

\bibitem{GT02} L.~Grafakos, R.~H. Torres, \emph{Multilinear Calder\'on--Zygmund theory}, Adv.\ Math.\ \textbf{165} (2002), 124--164; DOI 10.1006/aima.2001.2028.
\bibitem{LOPTT} A.~K. Lerner, S.~Ombrosi, C.~P\'erez, R.~H. Torres, R.~Trujillo-Gonz\'alez, \emph{New maximal functions and multiple weights for the multilinear Calder\'on--Zygmund theory}, Adv.\ Math.\ \textbf{220} (2009), 1222--1264; DOI 10.1016/j.aim.2008.10.014.
\bibitem{LMS14} K.~Li, K.~Moen, W.~Sun, \emph{The sharp weighted bound for multilinear maximal functions and Calder\'on--Zygmund operators}, J.\ Fourier Anal.\ Appl.\ \textbf{20} (2014), 751--765; DOI 10.1007/s00041-014-9326-5.
```

---

## Errata after the audit (22 December 2026; added by the recorder, the text above is unchanged)

No proof needs a correction. The points concern credit and wording (F1–F4 of `audit_hostile_A.md`).

1. *Credit (F1).* That the boundedness of all m-linear Riesz transforms (there the sums S_j = Σ_iR_j^{(i)}) implies the condition for multiple weights is due to Lerner, Ombrosi, Pérez, Torres and Trujillo-González [LOPTT, Theorem 3.11]. So [w]_* ≤ CN(w)^p in Theorem 2(a) and Theorem 3(c) are quantitative versions of a known fact, for two components.
2. *Names (F1).* The operators R_j^{(i)} should be called "components of the m-linear Riesz transforms".
3. *7.1, T = S_j (F2):* the formula with (mn−1)^{−1} needs mn > 1. For m = n = 1, S_1 = H and H^*1 = 0.
4. *Text for the sheet (F3):* in (a) add 1 ≤ p_1, p_4, …, p_m ≤ ∞ and that norms are taken over bounded functions with bounded support; in (b) the unbounded loss for two weights is proved for n ≥ 2, p = 2; in (c) the kernels are in C¹ off 0 and homogeneous of degree −mn.
5. *Summary, table (F4):* the second line is the diagonal case, the same weight w ∈ A_{mp} for all functions.
6. *Section 8, (2):* "nothing is lost" needs that the exponents p_2, p_3 of the two functions without weight are greater than 1, as in Theorem 1.
7. *A shorter variant of the proof of Theorem 1* (blind reconstruction, Section 1) takes both free functions on parts of the same sets E_R, with the largest and the smallest first coordinates; the shifted cubes of 1.2 are then not needed. The sheet uses this variant.
