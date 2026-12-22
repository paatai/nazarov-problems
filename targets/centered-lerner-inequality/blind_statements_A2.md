Curated by Paata Ivanisvili

# Statements for the blind reconstruction of the second part (level 1): hypotheses and conclusions only

Allowed reading: this file, `blind_statements_A.md` and your own `blind_reconstruction_A.md` in this folder, and published literature (keep downloads in /tmp).
Forbidden: every other file of this folder, the folder `paper/`, the sheet `problems/N023*`, `PROGRESS.md`, git history, and keyword searches of the repository.

## Setting
A *body* K ⊂ ℝⁿ is compact, convex, symmetric (K = −K), with nonempty interior. A_r f(x) = |rK|^{−1}∫_{x+rK}f and M_0 = M_0^{(K)} = sup_{r>0}A_r. *Lerner's inequality holds for (p,K)* if there is A > 1 with ‖M_0 f‖_p ≥ A‖f‖_p for all 0 ≤ f ∈ L^p(ℝⁿ).
A *nonzero fixed point in L^p* is a function 0 ≤ f ∈ L^p(ℝⁿ), f ≠ 0, with M_0 f = f a.e. Put

    P(K) = {p ∈ (1,∞) : Lerner's inequality holds for (p,K)},          p_0(K) = sup P(K),
    Q(K) = {p ∈ (1,∞) : M_0 has a nonzero fixed point in L^p(ℝⁿ)},   q_0(K) = inf Q(K)   (inf ∅ = ∞).

You may use what is proved in your first reconstruction: for n ≥ 3 one has (1, n/(n−2)) ⊂ P(K) for every body; for balls Lerner's inequality fails for all p ≥ n/(n−2); for n ≤ 2, P(K) = (1,∞).

Background (S. Zbarsky, J. Geom. Anal. 31 (2021)): for generic bodies the critical exponent can be larger than n/(n−2). He asks for the largest p_0(K).

## Claims
**Theorem 1.** Let K ⊂ ℝⁿ be a body.
(a) If p ∈ P(K) and 1 < p′ < p, then p′ ∈ P(K).
(b) v_K := sup_{N≥1} M_0^N 1_K is a fixed point of M_0, 0 < v_K ≤ 1, and p ∈ Q(K) if and only if v_K ∈ L^p(ℝⁿ). If p ∈ Q(K) and p′ > p, then p′ ∈ Q(K).
(c) p_0(K) ≤ q_0(K). If n ≥ 3, then n/(n−2) ≤ p_0(K) ≤ q_0(K); for balls both are equal to n/(n−2). If n ≤ 2, then p_0(K) = q_0(K) = ∞.

**Proposition 2.** For 1 < p < ∞ and N ≥ 1 let R_N(p) = inf{‖M_0^N 1_E‖_p^p/|E| : E ⊂ ℝⁿ measurable, 0 < |E| < ∞}. Then p_0(K) = sup{p > 1 : lim_{N→∞}R_N(p) = ∞} (= 1 if there is no such p).

**Theorem 3.** Let n ≥ 3, let K ⊂ ℝⁿ be a body and a_K(R) = inf_{x∈RK}v_K(x), R > 0.
(a) The limit α(K) = lim_{R→∞} −log a_K(R)/log R exists and 0 ≤ α(K) ≤ n−2. For balls α(K) = n−2.
(b) q_0(K) = n/α(K) and p_0(K) ≥ 1 + 2/α(K) = 1 + (2/n)q_0(K) (with n/0 = 2/0 = ∞).
(c) The following are equivalent: (1) Lerner's inequality holds for (n/(n−2),K); (2) p_0(K) > n/(n−2); (3) q_0(K) > n/(n−2); (4) α(K) < n−2; (5) for a linear image K′ of K in isotropic position (∫_{K′}x_ix_jdx = cδ_{ij}) and h(x) = |x|^{2−n} there are x ≠ 0 and r > 0 with A_r^{(K′)}h(x) > h(x).
Condition (5) holds for the cube and for the cross-polytope in ℝⁿ, n ≥ 3.

**Theorem 4.** Let n ≥ 20000 and K = B^{n−1} × [−1,1]. Then

    p_0(K) ≤ (n−1)/(n−3) < q_0(K).

So for every p with (n−1)/(n−3) ≤ p < q_0(K) the operator M_0 has no nonzero fixed point in L^p(ℝⁿ), and Lerner's inequality fails for (p,K).

**Proposition 5 (products).** Let K_1 ⊂ ℝ^d and K_2 ⊂ ℝ^m be bodies, K = K_1 × K_2 ⊂ ℝ^{d+m}, 1 < p < ∞. If Lerner's inequality fails for (p,K_1), then it fails for (p,K). Hence p_0(K_1×K_2) ≤ min(p_0(K_1), p_0(K_2)).

## What to deliver
Complete proofs or refutations of all statements, in your own way. The number 20000 is not important: if you prove Theorem 4 for all sufficiently large n, say so, and say which part of the statement "n ≥ 20000" you confirm.
