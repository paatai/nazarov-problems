Curated by Paata Ivanisvili

# N017-B4, blind reconstruction (level 1)

Input: `blind_inputs/n017_B4_blind_statements.md` (md5 9b54f939f0667621e5fd73ba733d069a). The statements S1, S2 were answered without opening the key lemma. No other file on the subject was opened.

## 0. Verdict table

| statement | verdict | level | what is proved |
|---|---|---|---|
| S1 (n ≥ 2, p ≠ 2, polynomial tests) | **REFUTED** | 1 | one pair σ, w (no point masses) for which the quadratic tests hold for *every* degree m, uniformly in a, b, and sup‖T_{a,b}‖ = ∞ |
| S2 (n ≥ 2, p = 2, tests on cubes) | **REFUTED** | 1 | one pair σ, w (no point masses) with test constants ≤ C, sup‖T_{a,b}‖ = ∞ |
| L1 (key lemma, opened after S1, S2 were answered) | **PROVED** | – | true exactly if all λ_i ≠ 0 (Section 4); not used for S1, S2 |

**Idea.** For x = (0,ρ,0,…,0), y = (y₁,0,…,0), 0 < y₁ ≤ 1 ≤ ρ, the kernel is k(x,y) = −y₁(ρ²+y₁²)^{−(n+1)/2} ≈ −y₁ω(ρ), ω(ρ) := ρ^{−n−1}, i.e. almost of rank one. Its norm is ‖y₁‖_{L^{p′}(σ)}‖ω‖_{L^p(w)}, attained at the function y₁^{p′−1}, which is not constant for p = 2 and not a polynomial for p > 2. If σ and w have power densities on many scales, the tests see essentially one scale and the norm sees all of them.

## 1. Preparations

**1.1 Truncations.** With Ω_{a,b}(r) := χ(r/a)χ(b/r)r^{−n−1} we have k_{a,b}(x,y) = (x₁−y₁)Ω_{a,b}(|x−y|), 0 ≤ Ω_{a,b}(r) ≤ r^{−n−1}, |Ω′_{a,b}(r)| ≤ Cr^{−n−2} with C = C(n,χ). 

**1.2 Duality.** k_{a,b}(x,y) = −k_{a,b}(y,x), so T*_{a,b}: L^{p′}(w) → L^{p′}(σ) is −1 times the operator T_{a,b} for the pair (w,σ) and the exponent p′. Hence (σ,w) is a counterexample for p if and only if (w,σ) is one for p′. So in S1 we may assume p > 2; then 1 < p′ < 2.

**1.3 Gluing.** Suppose that for l = 1, 2, … there are finite measures σ_l, w_l without point masses and with compact supports, for which the tests in question hold with a constant C₀ independent of l, a, b, and sup_{a,b}‖T_{a,b}‖_{L^p(σ_l)→L^p(w_l)} ≥ l. Then there is one pair σ, w as claimed. *Proof.* Translate the l-th pair by z_l ∈ ℝⁿ (the kernels and the class of the functions 1_Rq, deg q ≤ m, are translation invariant), σ := Σσ_l(·−z_l), w := Σw_l(·−z_l). Choose z_1, z_2, … one after the other, |z_l| → ∞, so far apart that for l ≠ l′ the supports of the l-th and the l′-th pair have a distance d_{ll′} with d_{ll′}^{−n}σ_l(ℝⁿ)^{1/p′}w_{l′}(ℝⁿ)^{1/p} ≤ 2^{−l−l′}. σ, w are locally finite without point masses. Since |k_{a,b}(x,y)| ≤ |x−y|^{−n}, the part of T_{a,b} that maps functions on supp σ_l to supp w_{l′}, l ≠ l′, has altogether norm ≤ Σ_{l,l′}2^{−l−l′} ≤ 1; so it satisfies all quadratic tests with constant 1 (for a bounded linear operator L between L^p spaces ‖(Σ|Lf_i|²)^{1/2}‖ ≤ ‖L‖‖(Σ|f_i|²)^{1/2}‖, Marcinkiewicz–Zygmund). For the diagonal part ⊕_lT^{(l)}, ‖(Σ_i|⊕_lT^{(l)}f_i|²)^{1/2}‖^p_{L^p(w)} = Σ_l‖(Σ_i|T^{(l)}f_i|²)^{1/2}‖^p_{L^p(w_l)} ≤ C₀^p‖(Σ_i|f_i|²)^{1/2}‖^p_{L^p(σ)}; the same for T* with p′. So the tests hold with C₀+1. And ‖T_{a,b}‖ ≥ ‖T^{(l)}_{a,b}‖ for every l, so sup_{a,b}‖T_{a,b}‖ = ∞. ∎

## 2. S2 is false

Let X ≥ 1. Let σ live on {(y₁,0,…,0): e^{−X} ≤ y₁ ≤ 1} with dσ = X^{−1}y₁^{−3}dy₁, and w on {(0,ρ,0,…,0): 1 ≤ ρ ≤ e^X} with dw = ρ^{2n+1}dρ. For these x, y: y₁ ≤ 1 ≤ ρ, x₁−y₁ = −y₁ and

(2.1) 0 ≤ −k_{a,b}(x,y) ≤ −k(x,y) ≤ y₁ω(ρ), −k(x,y) ≥ 2^{−(n+1)/2}y₁ω(ρ), ω(ρ) = ρ^{−n−1};
∫y₁²dσ = 1, ∫ω²dw = X.

*Tests for T.* A cube R meets supp σ in an interval A ≤ y₁ ≤ B (or the empty set). By (2.1) |T_{a,b}1_R(x)| ≤ ω(ρ)∫_Ry₁dσ = ω(ρ)X^{−1}(1/A−1/B), so ‖T_{a,b}1_R‖²_{L²(w)} ≤ X^{−1}(1/A−1/B)², while σ(R) = (2X)^{−1}(1/A²−1/B²). The quotient is ≤ 2(1/A−1/B)/(1/A+1/B) ≤ 2.
*Tests for T*.* R meets supp w in A ≤ ρ ≤ B; |T*_{a,b}1_R(y)| ≤ y₁∫_A^Bρⁿdρ ≤ y₁(B^{n+1}−A^{n+1})/(n+1), so ‖T*_{a,b}1_R‖²_{L²(σ)} ≤ (B^{n+1}−A^{n+1})²/(n+1)², while w(R) = (B^{2n+2}−A^{2n+2})/(2n+2). The quotient is ≤ 2/(n+1) ≤ 1.
*Norm.* Let a ≤ 1/2, b ≥ 4e^X. Then 2a ≤ ρ ≤ |x−y| ≤ 2e^X ≤ b/2, so k_{a,b} = k on the supports. For f(y) := y₁, ‖f‖_{L²(σ)} = 1 and |T_{a,b}f(x)| ≥ 2^{−(n+1)/2}ω(ρ), so ‖T_{a,b}‖ ≥ 2^{−(n+1)/2}X^{1/2}.

With X = X_l → ∞ and 1.3 (p = 2, class of the 1_R; for p = 2 the quadratic tests are the sums of the single ones) S2 is refuted. ∎

## 3. S1 is false

**3.1 Lemma.** Let λ₀, …, λ_m be different real numbers, all ≠ 0, E := span{e^{λ₀x},…,e^{λ_mx}}, 1 < q < ∞, I₀ ⊂ ℝ an interval of length X ≥ 1. For a, b > 0 let θ(x) := χ(e^x/a)χ(be^{−x}), or θ := 1. Then for all finite families h_i = 1_{I_i}e_i, I_i ⊂ I₀ intervals, e_i ∈ E,
(Σ_i|∫θh_idx|²)^{1/2} ≤ C X^{(1/2−1/q)_+}‖(Σ_i|h_i|²)^{1/2}‖_{L^q(dx)}, C = C(λ₀,…,λ_m,q).

*Proof.* Put G := (Σ|h_i|²)^{1/2}. (a) *θ = 1.* For e = Σc_ke^{λ_kx} ∈ E let 𝓔 := Σ(c_k/λ_k)e^{λ_kx}, 𝓔′ = e. E is invariant under translations, 𝓔 is translated with e, and ∫₀¹|e|dx is a norm on the finite-dimensional space E (exponentials with different exponents are linearly independent on every interval). So |𝓔(x₀)| ≤ C∫_J|e|dx for every interval J of length 1 and x₀ ∈ J. If |I_i| ≥ 1 let I_i^± ⊂ I_i be the intervals of length 1 at the two ends; then |∫h_i| = |𝓔_i(B_i)−𝓔_i(A_i)| ≤ C∫_{I_i^−∪I_i^+}|h_i|. If |I_i| < 1 put I_i^± := I_i; the inequality is trivial. Let U_j := [j,j+1), j ∈ ℤ. Each I_i^± meets at most two of the U_j, so Σ_i|∫h_i|² ≤ CΣ_jΣ_i(∫_{U_j}|h_i|)². By Minkowski and Hölder (Σ_i(∫_{U_j}|h_i|)²)^{1/2} ≤ ∫_{U_j}G ≤ S_j := (∫_{U_j}G^q)^{1/q}. At most X+2 of the S_j are ≠ 0, so (ΣS_j²)^{1/2} ≤ (X+2)^{(1/2−1/q)_+}(ΣS_j^q)^{1/q} = (X+2)^{(1/2−1/q)_+}‖G‖_q.
(b) *General θ.* 0 ≤ θ ≤ 1, θ = 0 off [log a,log b], θ = 1 on Y := [log 2a,log(b/2)]. If 2a ≤ b/2, let Z := [log a,log b]∖Y (length 2log 2) and I_i′ := I_i∩Y; otherwise Z := [log a,log b] (length < log 4, or empty) and I_i′ := ∅. Then |∫θh_i| ≤ |∫1_{I_i′}e_i|+∫_Z|h_i|. The first terms are covered by (a), and (Σ(∫_Z|h_i|)²)^{1/2} ≤ ∫_ZG ≤ 2‖G‖_q. ∎

**3.2 The pairs.** Let p > 2 (1.2), X ≥ 1, X′ := X^{p/2}, δ := X^{−1/4} ≤ 1. 
σ lives on {(y₁,0,…,0): δe^{−X} ≤ y₁ ≤ δ}, dσ = X^{−1}y₁^{−p′−1}dy₁; w lives on {(0,ρ,0,…,0): 1 ≤ ρ ≤ e^{X′}}, dw = ρ^{(n+1)p−1}dρ. Then
‖y₁‖_{L^{p′}(σ)} = 1, ‖ω‖_{L^p(w)} = X′^{1/p} = X^{1/2}.

*Main part.* Let T⁰_{a,b}f(x) := −Ω_{a,b}(ρ)∫y₁f(y)dσ(y), T⁰*_{a,b}g(y) = −y₁∫Ω_{a,b}(ρ)g dw. On the supports k_{a,b}(x,y) = −y₁Ω_{a,b}((ρ²+y₁²)^{1/2}), and (ρ²+y₁²)^{1/2}−ρ ≤ y₁²/(2ρ), so by 1.1
|k_{a,b}(x,y)+y₁Ω_{a,b}(ρ)| ≤ Cρ^{−n−2}y₁²ρ^{−1}·y₁ ≤ Cδ²y₁ω(ρ).
Hence ‖T_{a,b}−T⁰_{a,b}‖_{L^p(σ)→L^p(w)} ≤ Cδ²‖y₁‖_{L^{p′}(σ)}‖ω‖_{L^p(w)} = C. By Marcinkiewicz–Zygmund the difference (and its adjoint) satisfies all quadratic tests with the constant C.

*Tests for T⁰.* Let f_i = 1_{R_i}q_i, deg q_i ≤ m. On supp σ, f_i = 1_{I_i}(y₁)q̃_i(y₁) with an interval I_i and a polynomial q̃_i of degree ≤ m. Put y₁ = e^x and h_i(x) := e^{−(p′−1)x}f_i. Then h_i has the form of 3.1 with the exponents λ_k = k−(p′−1), k = 0,…,m; they are different and ≠ 0, because 0 < p′−1 < 1. Since (p′−1)p = p′,
∫y₁f_idσ = X^{−1}∫h_idx, ‖(Σ|f_i|²)^{1/2}‖^p_{L^p(σ)} = X^{−1}‖(Σ|h_i|²)^{1/2}‖^p_{L^p(dx)}.
Lemma 3.1 (q = p, θ = 1) and 0 ≤ Ω_{a,b} ≤ ω give
‖(Σ|T⁰_{a,b}f_i|²)^{1/2}‖_{L^p(w)} ≤ X^{1/2}(Σ|∫y₁f_idσ|²)^{1/2} ≤ X^{1/2}·X^{−1}·CX^{1/2−1/p}·X^{1/p}‖(Σ|f_i|²)^{1/2}‖_{L^p(σ)} = C‖(Σ|f_i|²)^{1/2}‖_{L^p(σ)}.

*Tests for T⁰*.* Let g_i = 1_{R_i}q_i; on supp w it is 1_{I_i}(ρ)q̃_i(ρ). Put ρ = e^x, h_i(x) := e^{(n+1)(p−1)x}g_i; exponents λ_k = k+(n+1)(p−1) > 0. Since (p−1)p′ = p and Ω_{a,b}(ρ) = θ(x)ω(ρ) with θ as in 3.1,
∫Ω_{a,b}g_idw = ∫θh_idx, ‖(Σ|g_i|²)^{1/2}‖_{L^{p′}(w)} = ‖(Σ|h_i|²)^{1/2}‖_{L^{p′}(dx)}.
Lemma 3.1 with q = p′ < 2 (no power of X′) gives ‖(Σ|T⁰*_{a,b}g_i|²)^{1/2}‖_{L^{p′}(σ)} = ‖y₁‖_{L^{p′}(σ)}(Σ|∫Ω_{a,b}g_idw|²)^{1/2} ≤ C‖(Σ|g_i|²)^{1/2}‖_{L^{p′}(w)}.

So the quadratic tests for T_{a,b} and T*_{a,b} hold with a constant C = C(n,p,m,χ), independent of a, b, X.

*Norm.* For a ≤ 1/2, b ≥ 2e^{X′}, Ω_{a,b}(ρ) = ω(ρ) on supp w, so ‖T⁰_{a,b}‖ = ‖y₁‖_{L^{p′}(σ)}‖ω‖_{L^p(w)} = X^{1/2} and ‖T_{a,b}‖ ≥ X^{1/2}−C.

**3.3 End.** The pairs do not depend on m. Take X = X_l → ∞ in 1.3 (the choice of the z_l does not depend on m either). The glued pair σ, w satisfies the quadratic tests on {1_Rq: deg q ≤ m} for every m, with constants C(n,p,m), uniformly in a, b, and sup_{a,b}‖T_{a,b}‖_{L^p(σ)→L^p(w)} = ∞. For 1 < p < 2 take (w,σ) from the case p′ > 2. So no m has the property asked for in S1. **S1 is refuted.** ∎

**Remarks.** (1) The kernel of R₁ vanishes for x₁ = y₁, so the A_p-type condition is not a consequence of the tests; this is the only reason for the failure (for kernels with |k| ≥ c|x−y|^{−n} the tests do control the norm). (2) For p = 2 the extremal function y₁^{p′−1} = y₁ is a polynomial of degree 1, and λ₁ = 1−(p′−1) = 0; therefore this example does not refute polynomial tests of degree ≥ 1 for p = 2, only the tests on cubes (Section 2). Whether polynomial tests are sufficient for p = 2 is not decided here.

## 4. The key lemma L1 (opened after Sections 0–3 were saved, 11:55 Pacific time)

**L1.** Let λ₀, …, λ_m be different real numbers. There is a constant C with Σ_{k∈I}|v_k| ≤ C(Σ_{k∈I}|v_k|²)^{1/2} for all finite intervals I ⊂ ℤ and all v_k = Σ_ic_i2^{λ_ik} **if and only if all λ_i ≠ 0.**

*Proof.* If λ_i = 0 for some i, take v_k = 1: |I| ≤ C|I|^{1/2} fails for long I. Let all λ_i ≠ 0. If |I| ≤ m use Cauchy–Schwarz. Let I = [A,B] have at least m+1 points, J^− := [A,A+m], J^+ := [B−m,B]. The numbers 2^{λ_i} are different, so the Vandermonde matrix (2^{λ_ik})_{0≤i,k≤m} is invertible, and by translation (c_i ↦ c_i2^{λ_iA} etc.) for all i
|c_i|2^{λ_iA} ≤ C max_{J^−}|v|, |c_i|2^{λ_iB} ≤ C max_{J^+}|v|.
For λ_i > 0 and k ∈ I, |c_i|2^{λ_ik} ≤ C2^{−λ_i(B−k)}max_{J^+}|v|; for λ_i < 0, |c_i|2^{λ_ik} ≤ C2^{−|λ_i|(k−A)}max_{J^−}|v|. Sum over i and k: Σ_{k∈I}|v_k| ≤ C(max_{J^−}|v|+max_{J^+}|v|) ≤ C(Σ_{k∈I}|v_k|²)^{1/2}. ∎

This is the discrete form of Lemma 3.1 (there with the ℓ²-valued version, which the quadratic tests need).

## 5. Numerical check of Section 2 (not part of the proof)

n = 2, discretized in the logarithmic variables (500 points each), four choices of (a,b), intervals from a grid: for X = 4, 8, 16, 32 the norm is 1.96, 2.82, 4.00, 5.66 (≈ X^{1/2}) without truncation effects, while the test constants stay ≤ 1.42 for T and ≤ 0.82 for T* in all cases; this agrees with the bounds √2 and √(2/3) of Section 2.
