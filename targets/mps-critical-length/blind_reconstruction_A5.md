Curated by Paata Ivanisvili

# Blind reconstruction, level 1: statements R10 and R11 (problem N138, critical length)

Final version, 22 December 2026, 04:58 PT (first version 04:51 PT). Read: only `blind_statements_A5.md` (md5 `bebd46c76996d90dd824d06c31fa1e11`) and the rules. No other file of the target folder, no paper draft, no sheet and no git history was opened.

## Verdict

| Claim | Verdict | Proof |
|---|---|---|
| R10 (Theorem 16) | **VALID** | complete, Sections 1–4 (the case R' = ∅ of the theorem below) |
| R11 (Theorem 18) | **VALID** | complete, Sections 1–4; the permitted fact on lattice runs is used once, and Section 5 proves it independently (with another absolute constant) |

I prove the following common form. It is slightly stronger than the statements: the dependence on K' is linear.

> **Theorem.** Let Λ, θ, Λ = Λ₀ ∪ R' be as in R11, where R' is a union of at most K' ≥ 0 lattice runs of Λ. Then Σ_j |a_j|/j ≤ C(K, η)(1 + K') ∫_{-1/2}^{1/2} |Σ_j a_j e(λ_j t)| dt for all a ∈ C^N.

K' = 0 (R' = ∅) is R10. No correction of the statements is necessary. The assumption that the runs of R' do not meet θ+Z is not used.

**Route.** Write Λ₀ = A ∪ B with A ⊂ θ+Z and B outside θ+Z. (1) For μ ∈ B there is a bounded function on the interval whose transform is 1 at μ, vanishes on the rest of Λ₀ and is O(|ξ−μ|^{-2}); it comes from an entire function of type π with zeros A ∪ B ∪ (one additional complex zero for each cluster of B). (2) With these functions the McGehee–Pigno–Smith construction bounds the sum over B by ‖f‖₁ + ε·(sum over A) + C·(sum over R'), with ε as small as we like. (3) The same construction with exponentials for A, corrected at the nearby points of B, bounds the sum over A by ‖f‖₁ + C·(sum over B) + C(1+K')‖f‖₁. (4) (2) and (3) together give the claim.

## 0. Conventions

I = [−1/2, 1/2], e_ξ(t) = e(ξt), f = Σ_{λ∈Λ} a_λ e_λ, ‖f‖₁ = ∫_I |f|, and for G ∈ L¹(I) and real ξ

  Ĝ(ξ) = ∫_I G(t) e(−ξt) dt.

Functions on I are also regarded as 1-periodic functions. For integers n, Ĝ(n) is the Fourier coefficient. "G has spectrum in Z_{≤m}" means Ĝ(n) = 0 for all integers n > m. C is an absolute constant, C_* depends only on K and η; both may change from line to line. We may assume **θ = 0** (multiply f by e(−θt)). Let

  A = Λ₀ ∩ Z,  B = Λ₀ ∖ Z.

For λ ∈ Λ let j(λ) be its rank in Λ, r(λ) = ⌊log₂ j(λ)⌋ and P_r = {λ ∈ Λ : r(λ) = r}. Then #P_r ≤ 2^r and 1/j(λ) ≤ 2^{−r(λ)} ≤ 2/j(λ). Since Λ is 1-separated, differences of elements are at least the differences of their ranks. Hence

(0.1) if r(λ') ≤ r(λ) − 2, then λ − λ' ≥ j(λ) − j(λ') > 2^{r(λ)} − 2^{r(λ)−1} = 2^{r(λ)−1}.

For X ⊂ Λ put V(X) = Σ_{λ∈X} |a_λ| 2^{−r(λ)}. The claim is V(Λ) ≤ C_*(1+K')‖f‖₁. Let u_λ = a_λ/|a_λ| if a_λ ≠ 0 and u_λ = 0 otherwise. For every F ∈ L^∞(I)

(0.2) Σ_{λ∈Λ} a_λ · conj(F̂(λ)) = ∫_I f · conj(F) dt, so |Σ_λ a_λ conj(F̂(λ))| ≤ ‖F‖_∞ ‖f‖₁.

## 1. Tools

**Lemma 1.** Let X ⊂ R be 1-separated.
(a) Σ_{x∈X} |Ĝ(x)|² ≤ C‖G‖²_{L²(I)} for G ∈ L²(I).
(b) If g_x ∈ L²(I) and |ĝ_x(ξ)| ≤ c₀(1+|ξ−x|)^{−2} for all real ξ and x ∈ X, then ‖Σ_x b_x g_x‖₂ ≤ C c₀ (Σ|b_x|²)^{1/2}.

*Proof.* (a) Let χ ∈ C_c^∞(R) with χ = 1 on I. Then G = χG, so Ĝ = Ĝ ∗ χ̂ and |Ĝ(x)|² ≤ ‖χ̂‖₁ ∫ |Ĝ(ξ)|² |χ̂(x−ξ)| dξ. Sum over x; Σ_x |χ̂(x−ξ)| ≤ C. (b) By Plancherel and Cauchy–Schwarz the square of the norm is at most c₀² ∫ Σ_x |b_x|²(1+|ξ−x|)^{−2} · Σ_x (1+|ξ−x|)^{−2} dξ, and the second sum is at most C. ∎

**Lemma 2 (damping factors of McGehee, Pigno and Smith).** Let w₀, …, w_R ≥ 0 be functions on I with ‖w_r‖_∞ ≤ c₁ and ‖w_r‖₂ ≤ c₁2^{−r/2}, and let 0 < κ ≤ 1/c₁. There are E₀, …, E_R ∈ L^∞(I) with
(i) |E_r| = exp(−κ Σ_{l>r} w_l) ≤ 1, and E_r has spectrum in Z_{≤0};
(ii) ‖E_r − 1‖₂ ≤ 5c₁κ2^{−r/2};
(iii) Σ_r w_r |E_r| ≤ 2/κ.

*Proof.* Let h_l = ŵ_l(0) + 2Σ_{n<0} ŵ_l(n)e_n. Then Re h_l = w_l, ‖h_l‖₂ ≤ √2 ‖w_l‖₂, and h_l is the boundary function of an analytic function of the variable e(−t) in the unit disc, with real part ≥ 0 (the Poisson integral of w_l). So E_r = exp(−κΣ_{l>r} h_l) is the boundary function of a bounded analytic function of e(−t). This is (i). Since |e^{−z} − 1| ≤ |z| for Re z ≥ 0, ‖E_r − 1‖₂ ≤ κ Σ_{l>r} √2 c₁2^{−l/2} ≤ 5c₁κ2^{−r/2}. (iii): for 0 ≤ κx ≤ 1 we have x ≤ (2/κ)(1−e^{−κx}). So Σ_r w_r|E_r| ≤ (2/κ) Σ_r (1−e^{−κw_r}) e^{−κΣ_{l>r}w_l} = (2/κ)(1 − e^{−κΣ_l w_l}) ≤ 2/κ (telescoping sum). ∎

**Lemma 3 (decay above the spectrum).**
(a) Let Φ ∈ L^∞(I) have spectrum in Z_{≤m}, m ∈ Z. Then |Φ̂(ξ)| ≤ C‖Φ‖_∞/(ξ−m) for all real ξ ≥ m+1.
(b) Let g ∈ L^∞(I), x ∈ R, |ĝ(ξ)| ≤ c₀(1+|ξ−x|)^{−2} for all real ξ, and let E ∈ L^∞(I), |E| ≤ 1, have spectrum in Z_{≤0}. Then |(gE)^(ξ)| ≤ 2c₀(1+ξ−x)^{−3/2} for all real ξ ≥ x.

*Proof.* (a) Let n = ⌊ξ⌋, y = ξ−n ∈ [0,1), N = n−m ≥ 1, and let b be the 1-periodic function with b(t) = e(−yt) on [−1/2,1/2). Its total variation on the circle is at most 4π. If p is a trigonometric polynomial of degree < N, then ∫_I Φ(t)e(−nt)p(t)dt is a combination of the numbers Φ̂(n−i), |i| < N, and n−i > m, so it is 0. Hence |Φ̂(ξ)| = |∫_I Φ e_{−n}(b−p)| ≤ ‖Φ‖_∞‖b−p‖_{L¹(I)}. Take p = b∗J with a Jackson kernel J ≥ 0 of degree < N, ∫J = 1, ∫_I|t|J(t)dt ≤ C/N. Then ‖b−p‖₁ ≤ ∫J(τ)‖b−b(·−τ)‖₁dτ ≤ 4π∫J(τ)|τ|dτ ≤ C/N, and N ≥ (ξ−m)/2.
(b) E = Σ_{i≥0} Ê(−i)e_{−i} in L²(I) and g is bounded, so (gE)^(ξ) = Σ_{i≥0} Ê(−i)ĝ(ξ+i). By Cauchy–Schwarz and Σ|Ê(−i)|² ≤ 1 this is at most c₀(Σ_{i≥0}(1+ξ−x+i)^{−4})^{1/2} ≤ c₀(4(1+ξ−x)^{−3}/3)^{1/2}. ∎

**Lemma 4 (coefficient bound at the critical length; this is an inequality of Ingham).** Let Λ be finite and 1-separated. Then |a_λ| ≤ 2‖f‖₁ for all λ ∈ Λ.

*Proof.* We may assume that λ = 0. Then Λ∖{0} ⊂ (−∞,−1] ∪ [1,∞). For k ≥ 1 the interval [k,k+1) contains at most one element of Λ; let ν_k be this element, and ν_k = k if there is none. In the same way let ν_{−k} be the element of Λ in (−k−1,−k], or −k. Let M be so large that Λ ⊂ (−M−1, M+1), and put

  S(ξ) = (sin πξ)/(πξ) · ∏_{0<|k|≤M} (1−ξ/ν_k)/(1−ξ/k).

S is entire, S(0) = 1, S = 0 on Λ∖{0}, and S is sin(πξ)/ξ times a rational function that is bounded at infinity. So S has exponential type π and is in L²(R), and by the Paley–Wiener theorem S = ĝ with g ∈ L²(I). Since S(n) = 0 for integers |n| > M, g(t) = Σ_{|n|≤M} S(n)e(nt).

*Signs:* (−1)^n S(n) ≤ 0 for 1 ≤ |n| ≤ M. Let n ≥ 1. The value of (sin πξ)/(πξ(1−ξ/n)) at ξ = n is (−1)^{n+1}. Moreover 1−n/ν_n ≥ 0 because ν_n ≥ n, and (1−n/ν_k)/(1−n/k) > 0 for k ≠ n: for k > n and for k < 0 numerator and denominator are positive, and for 1 ≤ k < n both are negative because ν_k < k+1 ≤ n. The case n < 0 is symmetric.

*Sum:* S(ξ) = (sin πξ)/π · Σ_{|n|≤M} (−1)^nS(n)/(ξ−n). Let ξ → ∞ through half-integers and compare πξS(ξ)/(sin πξ) in both formulas: Σ_{|n|≤M}(−1)^nS(n) = ∏_{0<|k|≤M} k/ν_k > 0. By the signs, Σ_{n≠0}|S(n)| < S(0) = 1. So |g| < 2, and a₀ = Σ_λ a_λ conj(ĝ(λ)) = ∫_I f·conj(g), |a₀| ≤ 2‖f‖₁. ∎

**Lemma 5 (dual functions for B).** Let W = K⌈1/η⌉ + 1. For every μ ∈ B there is a continuous function g_μ on R with support in I such that

  ĝ_μ(μ) = 1,  ĝ_μ(λ) = 0 for λ ∈ Λ₀∖{μ},  |ĝ_μ(ξ)| ≤ C_*(1+|ξ−μ|)^{−2} for all real ξ;

here C_* depends only on W. In particular ‖g_μ‖_∞ ≤ ∫_R|ĝ_μ| ≤ 2C_*.

*Proof. Clusters.* For μ ∈ B let n_μ = ⌊μ⌋. Since Λ₀ is 1-separated, the integers n_μ are distinct, and

(1.1) n_μ ∉ A, n_μ+1 ∉ A,

because μ−n_μ and n_μ+1−μ are in (0,1). Divide {n_μ : μ ∈ B} into its maximal blocks of consecutive integers. Consider one block {n, n+1, …, n+T}, with the corresponding elements μ₀ < … < μ_T of B. No element λ of Λ₀ lies between μ_i and μ_{i+1}: otherwise μ_i+1 ≤ λ ≤ μ_{i+1}−1, but μ_i+1 > n+i+1 > μ_{i+1}−1. So μ₀, …, μ_T are consecutive elements of Λ₀, none of them in Z. Let k₀ = ⌈1/η⌉. If T ≥ k₀K, then the assumption, used k₀ times, gives μ_{k₀K} − μ₀ ≥ k₀(K+η) ≥ k₀K+1. But ⌊μ_{k₀K}⌋ − ⌊μ₀⌋ = k₀K, so μ_{k₀K} − μ₀ < k₀K+1, a contradiction. Hence T+1 ≤ k₀K = W−1.

Number the blocks by s. For the block s let B_s = {μ₀,…,μ_T}, φ_s = n+T+1, and J_s = {n,…,n+T, φ_s}. By maximality φ_s is not one of the numbers n_μ, and by (1.1) J_s ∩ A = ∅. So the sets J_s are disjoint sets of integers outside A, and #J_s = #B_s+1 ≤ W. Put

(1.2) z_s = Σ_{n∈J_s} n − Σ_{μ∈B_s} μ + i = φ_s − Σ_{μ∈B_s}(μ−n_μ) + i,  so |z_s−φ_s| ≤ W+1, Im z_s = 1,

  S(ξ) = sin(πξ) · ∏_s ρ_s(ξ),  ρ_s(ξ) = (ξ−z_s) ∏_{μ∈B_s}(ξ−μ) / ∏_{n∈J_s}(ξ−n).

The poles are simple and lie at integers, so S is entire. It is sin(πξ) times a rational function with limit 1 at infinity, and it vanishes on A (because A ∩ J_s = ∅), on B and at the points z_s.

*Upper bound: |S(ξ)| ≤ C_* for |Im ξ| ≤ 1.* Let y = Im ξ. Numerator and denominator of ρ_s have the same number of zeros, and by (1.2) the sum of the zeros of the numerator minus the sum of the zeros of the denominator is i. If |ξ−φ_s| ≥ 4W, we write ρ_s(ξ) = (1−(z_s−φ_s)/(ξ−φ_s)) · ∏_{μ∈B_s}(1−(μ−n_μ)/(ξ−n_μ)) and use |log(1−z)+z| ≤ |z|² for |z| ≤ 1/2, and |1/(ξ−n_μ) − 1/(ξ−φ_s)| ≤ 2W/|ξ−φ_s|². This gives

  log|ρ_s(ξ)| = Re(−i/(ξ−φ_s)) + O(W²/|ξ−φ_s|²),  Re(−i/(ξ−φ_s)) = −y/|ξ−φ_s|²,

so |log|ρ_s(ξ)|| ≤ CW²/|ξ−φ_s|². The φ_s are distinct integers. So the product of all |ρ_s(ξ)| with |ξ−φ_s| ≥ 4W lies between e^{−CW} and e^{CW}. There are at most 8W+1 other s, and all zeros and poles of their ρ_s are at a distance at most 6W from ξ. If n_* is an integer nearest to Re ξ, then |sin πξ| and |sin(πξ)/(ξ−n_*)| are at most C, and |ξ−n| ≥ 1/2 for the other integers n. So the product of |sin πξ| and of these |ρ_s(ξ)| is at most C(W).

*Lower bound: |S'(μ)| ≥ 1/C_* for μ ∈ B.* Let μ ∈ B_s and δ = μ−n_μ ∈ (0,1). Both n_μ and n_μ+1 belong to J_s. Hence

  |S'(μ)| = [sin(πδ)/(δ(1−δ))] · [ |μ−z_s| ∏_{μ'∈B_s, μ'≠μ}|μ−μ'| / ∏_{n∈J_s, n≠n_μ, n≠n_μ+1}|μ−n| ] · ∏_{s'≠s}|ρ_{s'}(μ)|.

The first factor is at least π, because sin πδ ≥ πδ(1−δ). In the second one the numerator is at least 1 and the denominator at most W^W. In the third one the factors with |μ−φ_{s'}| ≥ 4W give at least e^{−CW}; for the other at most 8W+1 factors the numerator is at least 1, because |μ−μ'| ≥ 1 and |μ−z_{s'}| ≥ 1, and the denominator is at most (6W)^W.

*The functions.* For μ ∈ B_s let

  G_μ(ξ) = (μ−z_s)S(ξ) / (S'(μ)(ξ−μ)(ξ−z_s)).

G_μ is entire of exponential type π, G_μ(μ) = 1 and G_μ = 0 on Λ₀∖{μ}. We have |μ−z_s| ≤ 2W+1. For real ξ with |ξ−μ| ≥ 1/2 we have |ξ−z_s| ≥ max{1, |ξ−μ|−2W−1} ≥ |ξ−μ|/(4W+2), and so |G_μ(ξ)| ≤ C_*|ξ−μ|^{−2}. For |ξ−μ| ≤ 1/2 the maximum principle for the disc |ζ−μ| ≤ 1/2, on whose boundary |ζ−z_s| ≥ 1/2, gives |G_μ(ξ)| ≤ C_*. So |G_μ(ξ)| ≤ C_*(1+|ξ−μ|)^{−2} on R. By the Paley–Wiener theorem G_μ = ĝ_μ with g_μ ∈ L²(R) supported in I, and g_μ is continuous because G_μ is integrable. ∎

## 2. The sum over B

**Proposition 6.** For every ε > 0 there is C(K,η,ε) with V(B) ≤ C(K,η,ε)‖f‖₁ + ε V(Λ₀) + C_* V(R'). Here C_* does not depend on ε.

*Proof.* Let f_r = 2^{−r} Σ_{μ∈B∩P_r} u_μ g_μ with the functions of Lemma 5. Since #P_r ≤ 2^r, Lemma 5 and Lemma 1(b) give ‖f_r‖_∞ ≤ C_* and ‖f_r‖₂ ≤ C_*2^{−r/2}, and by Lemma 5

(2.1) f̂_r(λ) = 2^{−r}u_λ if λ ∈ B∩P_r, and f̂_r(λ) = 0 for all other λ ∈ Λ₀.

Apply Lemma 2 to w_r = |f_r|, with 0 < κ ≤ 1/C_* ≤ 1, and let F = Σ_r f_rE_r. Then ‖F‖_∞ ≤ 2/κ. For all real ξ

(2.2) |(f_r(E_r−1))^(ξ)| ≤ ‖f_r‖₂‖E_r−1‖₂ ≤ C_*κ2^{−r}.

If ξ − μ > 2^{s−1} for all μ ∈ B∩P_r, then by Lemma 3(b), summed over μ with the coefficients 2^{−r}u_μ,

(2.3) |(f_rE_r)^(ξ)| ≤ C_*2^{−3s/2}.

*Values on Λ₀.* Let λ ∈ Λ₀, s = r(λ), and let q ≥ 2 be an integer. By (2.1)

  F̂(λ) − 1_B(λ)2^{−s}u_λ = Σ_r (f_r(E_r−1))^(λ).

By (2.2) the terms with r ≥ s−q contribute at most C_*κ2^q2^{−s}. If r < s−q, then f̂_r(λ) = 0 by (2.1), so the term is (f_rE_r)^(λ); by (0.1) and (2.3) it is at most C_*2^{−3s/2}. There are at most (s−q)^+ such r, and (s−q)^+2^{−s/2} ≤ C2^{−q/2}. So

  |F̂(λ) − 1_B(λ)2^{−s}u_λ| ≤ C_*(κ2^q + 2^{−q/2})2^{−s} ≤ ε2^{−s},

if we choose first q and then κ, depending on K, η, ε.

*Values on R'.* Let ρ ∈ R', s = r(ρ). For r ≤ s−2 we use (0.1) and (2.3): at most s terms, each at most C_*2^{−3s/2}, so their sum is at most C_*2^{−s}. For r ≥ s−1 we have |f̂_r(ρ)| ≤ 2^{−r}Σ_{μ∈B}C_*(1+|ρ−μ|)^{−2} ≤ C_*2^{−r}, and with (2.2) and κ ≤ 1 the sum of these terms is at most C_*2^{−s}. So |F̂(ρ)| ≤ C_*2^{−r(ρ)} with C_* independent of ε.

Insert this into (0.2): (2/κ)‖f‖₁ ≥ V(B) − εV(Λ₀) − C_*V(R'). ∎

## 3. The sum over A

**Proposition 7.** V(A) ≤ C_*(1+K')‖f‖₁ + C_*V(B) + C_* Σ_i V(B_i), where B_1, B_2, … are the at most K' lattice runs with union R'.

*Proof. Construction.* Let W_r = P_{r−1}∪P_r∪P_{r+1} (P_{−1} = ∅), so #W_r ≤ 4·2^r. Let

  f_r^A = 2^{−r}Σ_{n∈A∩P_r}u_ne_n,  f_r^B = −Σ_{μ∈B∩W_r}b_{r,μ}g_μ with b_{r,μ} = (f_r^A)^(μ).

We have ‖f_r^A‖_∞ ≤ 1 and, since A ⊂ Z, ‖f_r^A‖₂ ≤ 2^{−r/2}. By Lemma 1(a) and Cauchy–Schwarz

(3.1) Σ_{μ∈B}|b_{r,μ}|² ≤ C2^{−r},  Σ_{μ∈B∩W_r}|b_{r,μ}| ≤ (4·2^r)^{1/2}(C2^{−r})^{1/2} ≤ C.

(This is the point where the logarithm disappears: a single number b_{r,μ} can be as large as r2^{−r}, but their sum is bounded.) So by Lemma 5 and Lemma 1(b) ‖f_r^B‖_∞ ≤ C_* and ‖f_r^B‖₂ ≤ C_*2^{−r/2}. Apply Lemma 2 to w_r = |f_r^A|+|f_r^B|, with 0 < κ ≤ 1/C_* ≤ 1, and let F = Σ_r(f_r^A+f_r^B)E_r. By Lemma 2(iii), for all s,

(3.2) ‖F‖_∞ ≤ 2/κ,  ‖Σ_{r≤s}f_r^AE_r‖_∞ ≤ 2/κ.

As in (2.2), for all real ξ,

(3.3) |(f_r^A(E_r−1))^(ξ)| + |(f_r^B(E_r−1))^(ξ)| ≤ C_*κ2^{−r}.

As in (2.3), by Lemma 3(b) and (3.1), if ξ−μ > 2^{s−1} for all μ ∈ B∩W_r, then

(3.4) |(f_r^BE_r)^(ξ)| ≤ C_*2^{−3s/2}.

By Lemma 5: (f_r^B)^ = 0 on A; (f_r^A+f_r^B)^ = 0 on B∩W_r; (f_r^B)^ = 0 on B∖W_r. And (f_r^A)^(n) = 2^{−r}u_n for n ∈ A∩P_r, (f_r^A)^(n) = 0 for all other integers n.

*(i) Values on A.* Let n ∈ A, s = r(n), and let q ≥ 3 be an integer. Then F̂(n) − 2^{−s}u_n = Σ_r((f_r^A+f_r^B)(E_r−1))^(n). The terms with r ≥ s−q contribute at most C_*κ2^q2^{−s} by (3.3). For r < s−q the transform of f_r^A+f_r^B vanishes at n, so the term is (f_r^AE_r)^(n) + (f_r^BE_r)^(n). The first number is 0, because f_r^AE_r has spectrum in Z_{≤max P_r} and n > max P_r. For μ ∈ W_r we have r(μ) ≤ r+1 ≤ s−3, so by (0.1) and (3.4) the second number is at most C_*2^{−3s/2}. As in Section 2,

  |F̂(n) − 2^{−s}u_n| ≤ C_*(κ2^q + 2^{−q/2})2^{−s} ≤ ½2^{−s}

if q and then κ are chosen suitably. **From now on κ = κ(K,η) is fixed**, and C_* may depend on it.

*(ii) Values on B:* |F̂(μ)| ≤ C_*2^{−r(μ)}. Let s = r(μ).
- |r−s| ≤ 1: μ ∈ W_r, the transform of f_r^A+f_r^B vanishes at μ, and (3.3) gives C_*2^{−s}.
- r ≥ s+2: (f_r^B)^(μ) = 0, and by (0.1) |(f_r^A)^(μ)| ≤ 2^{−r}Σ_{n∈A∩P_r}1/(π|μ−n|) ≤ 2^{−r}·2^r·2^{1−r} = 2^{1−r}. With (3.3) the sum over r is at most C_*2^{−s}.
- r ≤ s−2, part A: Φ = Σ_{r≤s−2}f_r^AE_r satisfies (3.2) and has spectrum in Z_{≤m}, where m is the largest element of A with r(m) ≤ s−2 (Φ = 0 if there is none). By (0.1) μ−m > 2^{s−1} ≥ 1, so |Φ̂(μ)| ≤ C_*2^{−s} by Lemma 3(a).
- r ≤ s−3, part B: by (0.1) and (3.4) at most s terms C_*2^{−3s/2}, together at most C_*2^{−s}.
- r = s−2, part B: μ ∉ W_r, so (f_r^B)^(μ) = 0, and (3.3) gives C_*2^{−s}.

*(iii) Values on R'.* Let ρ ∈ R', let B_i be a run that contains ρ, s = r(ρ), and D = 1+min{ρ−min B_i, max B_i−ρ} ≥ 1. B_i consists of consecutive elements of the 1-separated set Λ and does not meet Λ₀. So |ρ−λ| ≥ D for all λ ∈ Λ₀. We claim

(3.5) |F̂(ρ)| ≤ C_*(2^{−s} + 2^{−s}log⁺(2^s/D) + 2^{−s/2}D^{−3/2}).

- The numbers (3.3) with r ≥ s−2 contribute at most C_*2^{−s}. So for these r it remains to estimate the transforms of f_r^A and f_r^B at ρ.
- f_r^A, r ≥ s+2: at most 2^{1−r} as in (ii).
- f_r^A, |r−s| ≤ 1: the set A∩P_r has at most 2^r ≤ 2^{s+1} elements, they are 1-separated and have a distance ≥ D from ρ. So |(f_r^A)^(ρ)| ≤ 2^{−r}·2Σ_{0≤i≤2^{s+1}}1/(D+i) ≤ C2^{−s}(1+log⁺(2^s/D)).
- f_r^B, r ≥ s+3: for μ ∈ W_r we have r(μ) ≥ r−1 ≥ s+2, so |ρ−μ| > 2^{r−2} by (0.1), and |(f_r^B)^(ρ)| ≤ C_*2^{−2r} by Lemma 5 and (3.1).
- f_r^B, |r−s| ≤ 2: by Lemma 5, (3.1) and Cauchy–Schwarz |(f_r^B)^(ρ)| ≤ C_*(Σ_μ|b_{r,μ}|²)^{1/2}(Σ_{μ∈B}|ρ−μ|^{−4})^{1/2} ≤ C_*2^{−r/2}D^{−3/2}.
- r ≤ s−2 for part A and r ≤ s−3 for part B: as in (ii), at most C_*2^{−s} (Lemma 3(a) with (3.2); (3.4)).

*(iv) Sum over R'.* We claim

(3.6) Σ_{ρ∈R'}|a_ρ||F̂(ρ)| ≤ C_*Σ_iV(B_i) + C_*K'‖f‖₁.

Consider one run B_i = {ρ₁ < … < ρ_L} with the ranks p+1, …, p+L. For ρ = ρ_i we have D ≥ min{i, L+1−i}. By Lemma 4, |a_ρ| ≤ 2‖f‖₁. The third term of (3.5) contributes at most C_*‖f‖₁Σ_i i^{−3/2}. For the second term we use log⁺(2^s/D) ≤ log⁺(2^s/i)+log⁺(2^s/i'), i' = L+1−i, and 2^s ≤ p+i < 2^{s+1}.
- If i ≥ p, then 2^s ≤ 2i and log⁺(2^s/i) ≤ 1; this is a part of the first term. If i < p, then 2^{−s} < 2/p and 2^s < 2p, and Σ_{i<p}(2/p)log(2p/i) ≤ C.
- Let p' = p+L+1, so the rank is p'−i'. If i' ≥ p'/2, then 2^s ≤ p'−i' ≤ i' and log⁺(2^s/i') = 0. If i' < p'/2, then 2^{−s} < 2/(p'−i') ≤ 4/p', and Σ_{i'<p'/2}(4/p')log(p'/i') ≤ C.

So the second term contributes at most C_*V(B_i)+C_*‖f‖₁. This proves (3.6).

*(v) Conclusion.* By (0.2), (i), (ii) and (3.6), (2/κ)‖f‖₁ ≥ ½V(A) − C_*V(B) − C_*Σ_iV(B_i) − C_*K'‖f‖₁. ∎

## 4. End of the proof

By the permitted fact and 2^{−r(λ)} ≤ 2/j(λ), V(B_i) ≤ 520.2‖f‖₁ for every run, so V(R') ≤ Σ_iV(B_i) ≤ 520.2K'‖f‖₁. (If R' = ∅, neither this fact nor Lemma 4 is needed.) With a constant C₁ = C₁(K,η) ≥ 1 Propositions 6 and 7 read

  V(A) ≤ C₁(1+K')‖f‖₁ + C₁V(B),  V(B) ≤ C(K,η,ε)‖f‖₁ + ε(V(A)+V(B)) + C₁K'‖f‖₁.

Choose ε = 1/(4C₁). Then V(B) ≤ (C(K,η,ε)+C₁+1)(1+K')‖f‖₁ + ½V(B). All sums are finite, so V(B) ≤ C_*(1+K')‖f‖₁. Then the same holds for V(A) and for V(Λ) = V(A)+V(B)+V(R') ≥ Σ_j|a_j|/j. This proves the theorem, and with it R10 (K' = 0) and R11. ∎

## 5. An independent proof of the permitted fact

**Proposition 8.** Let Λ be finite and 1-separated, and let B' be a lattice run of Λ. Then V(B') ≤ C‖f‖₁ with an absolute constant C.

So R11 does not depend on the statement that was allowed (with the constant 260.1, which I did not check).

**Lemma 3(c).** Let Φ ∈ L^∞(I) have spectrum in Z_{≤m}, let 0 < h ≤ 1/2 and φ(t) = min{1, (½−|t|)/h} on I. Then |(φΦ)^(ξ)| ≤ C‖Φ‖_∞h^{−1}(ξ−m)^{−2} for all real ξ ≥ m+1.

*Proof.* With n, y, N as in the proof of Lemma 3(a) let b(t) = φ(t)e(−yt) on I. Since φ(±½) = 0, the periodic extension of b is Lipschitz, and b' has total variation at most C/h on the circle. With the kernel J of Lemma 3 let p = 2b∗J − b∗J∗J, a trigonometric polynomial of degree < N. Then ‖b−p‖₁ ≤ ∬J(τ)J(τ')‖Δ_τΔ_{τ'}b‖₁dτdτ' ≤ (C/h)(∫|τ|J(τ)dτ)² ≤ Ch^{−1}N^{−2}, where Δ_τb = b−b(·−τ). As before |(φΦ)^(ξ)| ≤ ‖Φ‖_∞‖b−p‖₁. ∎

*Proof of Proposition 8.* We may assume B' ⊂ Z. Let p+1, …, p+L be the ranks of the elements of B'. By Lemma 4 |a_λ| ≤ 2‖f‖₁ for all λ ∈ Λ, so V(P_r) ≤ 2‖f‖₁ for every r. Let 𝓡 be the set of all r ≥ 0 with p < 2^r and 2^{r+4} ≤ p+L+1. If P_r meets B' and r ∉ 𝓡, then 2^r ≤ p < 2^{r+1} or (p+L+1)/16 < 2^r ≤ p+L; these are at most 5 values of r, and they contribute at most 10‖f‖₁ to V(B'). Let 𝓡 ≠ ∅. Then 𝓡 = {r₀, …, r₁}, and P_r ⊂ B' for r ∈ 𝓡.

Let f_r = 2^{−r}Σ_{n∈P_r}u_ne_n for r ∈ 𝓡. Then |f_r| ≤ 1 and ‖f_r‖₂ ≤ 2^{−r/2}. Take the E_r of Lemma 2 for w_r = |f_r| (w_r = 0 for r ∉ 𝓡), c₁ = 1, κ = 1/40, and let F = Σ_{r∈𝓡}f_rE_r, so |F| ≤ 2/κ. Let φ be as in Lemma 3(c) with h = σ2^{−r₁}, σ = κ/8, and use φF in (0.2). For all real ξ

  |((1−φ)F)^(ξ)| ≤ (2/κ)∫_I(1−φ) = (2/κ)h = ¼2^{−r₁},  |(f_r(E_r−1))^(ξ)| ≤ 5κ2^{−r}.

The elements of Λ are of the following four kinds.
1. n ∈ P_s, s ∈ 𝓡. The terms r < s of F have spectrum in Z_{<n}, and f̂_r(n) = 0 for r > s. So |(φF)^(n) − 2^{−s}u_n| ≤ 10κ2^{−s}+¼2^{−r₁} ≤ ½2^{−s}.
2. j(λ) < 2^{r₀}; these are fewer than 2^{r₀} elements. For r > r₀ the distance of λ and P_r is at least 2^r−2^{r₀} ≥ 2^{r−1}, so |f̂_r(λ)| ≤ 2^{−r}. By Lemma 1(a) and Cauchy–Schwarz the sum of |f̂_{r₀}(λ)| over these λ is at most 2^{r₀/2}·C2^{−r₀/2} = C. Hence the sum of |(φF)^(λ)| over these λ is at most C.
3. λ ∈ B' with j(λ) ≥ 2^{r₁+1}. This is an integer above the spectrum of F, so |(φF)^(λ)| ≤ ¼2^{−r₁}. Since r₁+1 ∉ 𝓡, we have p+L+1 < 2^{r₁+5}. So the sum over these λ is at most 8.
4. λ > max B'. Then j(λ) ≥ p+L+1 ≥ 2^{r₁+4}. If m = max P_{r₁}, the numbers λ−m are 1-separated and at least 2^{r₁+4}−2^{r₁+1} ≥ 2^{r₁}. By Lemma 3(c) the sum of |(φF)^(λ)| over these λ is at most C(2/κ)h^{−1}Σ_{i≥0}(2^{r₁}+i)^{−2} ≤ C.

By (0.2) and Lemma 4, (2/κ)‖f‖₁ ≥ ½Σ_{s∈𝓡}V(P_s) − C·2‖f‖₁. ∎

## 6. Remarks

1. *What is used of the hypothesis.* The numbers K and η enter only through Lemma 5, and there only through the bound W−1 for the length of the blocks of consecutive integers in {⌊λ−θ⌋ : λ ∈ Λ₀, λ ∉ θ+Z}. So both claims hold, with C depending only on W, under a weaker hypothesis: *for any W consecutive elements of Λ₀ outside θ+Z, with first element λ and last element λ', we have ⌊λ'−θ⌋−⌊λ−θ⌋ ≥ W.* The span condition implies this for W = K⌈1/η⌉+1, because then λ'−λ ≥ K⌈1/η⌉+1 = W.
2. *Special cases.* If Λ ⊂ θ+Z, then B = R' = ∅, f_r^B = 0, and Section 3 is the proof of McGehee, Pigno and Smith. If no element of Λ₀ lies in θ+Z and R' = ∅, Section 2 alone gives the claim (with ε = 1/2); this is an inequality of Nazarov's type for a set whose upper density is at most K/(K+η) < 1 = |I|. If all elements of Λ lie in one block P_r, the claim follows from Lemma 4.
3. *The order is right, and R11 is not a consequence of an L² bound.* For a_j = 1 and Λ = {1,…,N} both sides are of the order log N. For Λ₀ = {1,…,M}, R' = {M+3/2, M+5/2, …} the lower bound of ‖f‖_{L²(I)} by the ℓ²-norm of a is not uniform in the numbers of elements (up to a translation the frequencies are ±(k−1/4), k ≥ 1, and the canonical product with these zeros is of the size |ξ|^{−1/2} between its zeros, so its square is not an A₂ weight). In the proof this case is covered by Lemma 4 and the fact on lattice runs. For Λ₀ alone, on the contrary, the system is a Riesz sequence in L²(I) with constants depending on K and η. This follows from Lemmas 1 and 5: for b ∈ ℓ²(Λ₀) and g = Σ_{n∈A}b_ne_n the function g + Σ_{μ∈B}(b_μ−ĝ(μ))g_μ has the transform b on Λ₀ and an L²-norm at most C_*‖b‖.
4. *Why B and A are treated in two steps.* If one tried to prescribe the values 2^{−r}u_λ on A and B by one function F, the lower blocks of A would cause an error of the order κ^{−1}2^{−r} at μ ∈ B∩P_r, because Σf_r^AE_r need not be small near the end points ±1/2 of I. So Section 3 gives only a bound with a large constant on B, see (ii). In Section 2 there is no such error, because the functions g_μ vanish at ±1/2: ĝ_μ is integrable and g_μ is supported in I.

## 7. Numerical checks (evidence only, not used in the proofs)

Folder `code_blind_A5/`; each output file has the name of its program.
- `check_lemmas.py`: Lemma 4 for random 1-separated sets with up to 160 elements: the signs are as claimed, Σ_{n≠0}|S(n)| = 1−∏k/ν_k < 1 up to rounding, and the transform vanishes on Λ∖{0}. Lemma 5 for random sets with up to 480 elements, K ≤ 3, 0.3 ≤ η ≤ 1, with elements of B very close to integers: the largest value of |ĝ_μ(ξ)|(1+|ξ−μ|)² was between 4 and 19 and depends on K and η, not visibly on the number of elements.
- `check_construction.py`: the functions F of Sections 2 and 3 on a grid of 2^15 points, for random sets with 63, 255, 1023 elements and three lattice runs in R'. The errors (2^r|F̂(λ)−…|) on Λ₀ in Section 2 and on A in Section 3 are proportional to κ (0.2–0.4 for κ = 0.1, 0.04–0.07 for κ = 0.02). sup|F| ≤ 7.1. In Section 3 the values 2^r|F̂(μ)| on B stay below 1.9, and the quotient of the two sides of (3.5) stays below 0.6. Σ|b_{r,μ}| stays below 0.3.
- `check_constant.py`: local minima of ‖f‖₁/Σ|a_j|/j for sets covered by R10 and R11 with 16 to 128 elements: between 0.32 and 0.57, with the slow decrease in N that also occurs for integers. No sign of a counterexample.

## 8. Literature (searched only after the proofs had been written down, 22 December 2026)

- Lemma 4 is due to Ingham, *A further note on trigonometrical inequalities*, Proc. Cambridge Philos. Soc. 46 (1950), 535–537, with the same constant 2. I saw only the abstract page of this note. The content is reported in Jaming, Kellay, Saba and Wang, arXiv:2409.07093, Section 1 (the inequality holds for an interval of the length 1/γ, γ the gap, with the constant 1/2 on the left side; improved by Mordell, 1957). The proof above is self-contained.
- McGehee, Pigno and Smith, Ann. of Math. 113 (1981), 613–618, and Nazarov, St. Petersburg Math. J. 7 (1996): only the idea of the damping factors (Lemma 2) is used, with proof.
- The inequality for all 1-separated sets on an interval of length exactly 1 is called an open question in arXiv:2409.07093, Section 1, and in the survey of Jaming and Saba, arXiv:2311.17714, Section 5, Question 2. I found no statement of the type of R10 or R11 in the arXiv (8 queries). So both seem to be new partial results. This was a short check, not a complete search. No page of a copy of this repository appeared.

## 9. Corrections to the statements

None. R10 and R11 are correct as stated. Three optional improvements follow from the proof: c(K,K',η) can be taken as c(K,η)/(1+K'); the runs of R' may meet θ+Z; and the span condition can be replaced by the weaker condition of Remark 1.
