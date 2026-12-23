Curated by Paata Ivanisvili

# Blind reconstruction (level 1): a computable contraction ratio outside Shmerkin's exceptional set

First version with complete proofs saved on 21 December 2026, 23:41 PT, before any literature search. Added afterwards (final version 23:47 PT): Section 7a, the tests at the end of Section 9, Section 10.

## 0. Verdicts

| Claim | Verdict | Remark |
|---|---|---|
| Theorem A (1), (2), (3), with an explicit algorithm | **VALID** | complete proof in Sections 2-5; no computer-assisted step; in (2) one needs m ≥ 2 |
| Corollary A, also for b = 1/3 | **VALID** | Section 6; uses black box 1 and the energy formula only |
| Corollary B, general statement | **VALID** | Section 7; immediate from black box 2 (Shmerkin, Theorem 1.3); the extension of black box 1 on which that theorem rests was checked in Section 7a |
| Corollary B, "applies to b = 1/M, 3 ≤ M ≤ 536" | **VALID after a small correction** | the hypothesis 0.4588 < a* gives only M ≤ 533; see Section 1 |

**Independence.** I read `blind_statements_A.md`, the rules, and the two papers that it quotes (arXiv:0905.3850, arXiv:1303.3992). Disclosure: at about 23:24 PT on 21 December, during an unrelated task, a repository-wide search for another word printed the truncated beginnings of two remarks at the end of `constructor_A.md` (lines 191 and 192: on algebraic a, and on rational a, where the words "Erdős-Kahane recursion" occur). They concern statements that are not claimed here and contain no part of the proofs. The Erdős-Kahane argument is in any case the method of the quoted paper of Shmerkin. I opened nothing else of this folder.

## 1. Corrections to the statements

1. **Corollary B, range of M.** For b = 1/M the condition d_a + d_{1/M} > 1 is equivalent to a > exp(−log 2·log M/log(M/2)). Interval arithmetic gives the thresholds 0.4587880… (M = 533), 0.4588012… (M = 534), 0.4588144… (M = 535), 0.4588276… (M = 536). So "0.4588 < a*" implies the corollary for 3 ≤ M ≤ 533 only: for a = 0.4588 one has d_a + d_{1/533} = 1.0000298…, d_a + d_{1/534} = 0.9999968…, d_a + d_{1/536} = 0.9999312…. Repair: write 0.45883 < a* in Theorem A (then 3 ≤ M ≤ 536 is right), or replace 536 by 533. The number constructed below satisfies a* ≥ 100/217 = 0.46082…, and then all 3 ≤ M ≤ 722 are allowed.
2. **Theorem A (2).** The iterated function system must have at least two maps (m ≥ 2). For m = 1 the measure is a point mass, which is not in 𝒟.

## 2. Two lemmas on integers close to a geometric progression

**Lemma 1.** Let β ≥ 2, t ≥ 1, x_n = tβ^n, m_n = ⌊x_n + 1/2⌋, ε_n = x_n − m_n (n ≥ 0); so |ε_n| = ‖x_n‖ ≤ 1/2. Then for all n ≥ 0:
(a) m_n ≥ 1, m_n ≥ (2/3)x_n and m_{n+1} ≤ (5/4)x_{n+1}; hence m_{n+1}/m_n ≤ 2β;
(b) |m_{n+2} − m_{n+1}²/m_n| ≤ 4β²·max(|ε_n|, |ε_{n+1}|, |ε_{n+2}|);
(c) |β − m_{n+1}/m_n| ≤ (3/4)(β+1)β^{−n}.

*Proof.* (a) x_n ≥ 1. If x_n < 3/2, then m_n = 1 ≥ (2/3)x_n. If x_n ≥ 3/2, then m_n ≥ x_n − 1/2 ≥ (2/3)x_n. Since x_{n+1} ≥ 2, m_{n+1} ≤ x_{n+1} + 1/2 ≤ (5/4)x_{n+1}. So m_{n+1}/m_n ≤ (5/4)(3/2)β < 2β.
From x_{n+1} = βx_n we get
(∗) m_{n+1} − βm_n = βε_n − ε_{n+1}.
(b) Let e be the maximum on the right. By (∗) for n and n+1,
m_{n+2} − m_{n+1}²/m_n = (m_{n+2} − βm_{n+1}) − (m_{n+1}/m_n)(m_{n+1} − βm_n),
so the modulus is at most (β+1)e + 2β(β+1)e = (2β²+3β+1)e ≤ (2 + 3/2 + 1/4)β²e ≤ 4β²e, because β ≥ 2.
(c) By (∗) and (a), |β − m_{n+1}/m_n| ≤ (β+1)/(2m_n) ≤ (3/4)(β+1)/x_n ≤ (3/4)(β+1)β^{−n}. ∎

**Constants.** θ_− = 207/100, θ_+ = 217/100, J = [θ_−, θ_+], |J| = 1/10. For k ≥ 1 let K_k = 4·5^k and ℓ_k = 10K_k = 40·5^k. Note θ_−² < θ_+² = 4.7089 < 5. For θ ∈ J and β = θ^k we have β ≥ 2 and 4β² ≤ K_k.

**Definition.** For k ≥ 1 and N ≥ 3 let 𝒮_{k,N} be the set of all sequences (m_0, …, m_{N−1}) of positive integers for which there is a set P ⊂ {0, …, N−1} with #P < 2N/ℓ_k such that
- m_0 ≤ 5^k and m_1 ≤ 5^k;
- for 0 ≤ n ≤ N−3: |m_{n+2} − m_{n+1}²/m_n| ≤ K_k/2, and even < 1/2 if {n, n+1, n+2} ∩ P = ∅.

𝒮_{k,N} is finite and can be listed by a finite computation with integers: run through P, m_0, m_1, then through the admissible m_2, m_3, ….

**Lemma 2.** (i) #𝒮_{k,N} ≤ 25^k·θ_−^{kN/2}.
(ii) Let θ ∈ J, β = θ^k, and suppose that some t ∈ [1, β] has #{0 ≤ n < N : ‖tβ^n‖ ≥ 1/ℓ_k} < 2N/ℓ_k. Then there is (m_j) ∈ 𝒮_{k,N} with |θ^k − m_{N−1}/m_{N−2}| ≤ ρ_{k,N} := (3/4)(θ_+^k + 1)θ_−^{−k(N−2)}.

*Proof.* (ii) Take m_n, ε_n from Lemma 1 for this t, and P = {n < N : |ε_n| ≥ 1/ℓ_k}. Then #P < 2N/ℓ_k. The integers m_0 ≤ t + 1/2 ≤ β + 1/2 and m_1 ≤ tβ + 1/2 ≤ β² + 1/2 are at most 5^k + 1/2, so at most 5^k. By Lemma 1(b) and 4β² ≤ K_k, |m_{n+2} − m_{n+1}²/m_n| ≤ K_k/2 for all n; and if n, n+1, n+2 ∉ P, it is less than K_k/ℓ_k = 1/10 < 1/2. So (m_j) ∈ 𝒮_{k,N}. Lemma 1(c) with n = N−2 gives the last inequality, since θ_−^k ≤ β ≤ θ_+^k.
(i) Fix P with p elements. There are at most 25^k pairs (m_0, m_1). Given m_n, m_{n+1}, there is at most one integer m_{n+2} with |m_{n+2} − m_{n+1}²/m_n| < 1/2, and there are at most K_k + 1 integers with the weaker bound K_k/2. The weaker bound is used for at most 3p values of n. So P admits at most 25^k(K_k+1)^{3p} sequences. Put q = 2/ℓ_k = 1/(5K_k) ≤ 1/100. By the standard bound Σ_{p ≤ qN} C(N,p) ≤ exp(N·H(q)), H(q) = −q log q − (1−q)log(1−q) ≤ q(1 + log(1/q)),
#𝒮_{k,N} ≤ 25^k exp(N·h_k), h_k = (1 + log(5K_k) + 3 log(K_k+1))/(5K_k).
h_1 = 0.1473… < 0.3637… = ½ log θ_−. The function K ↦ (1 + log 5K + 3 log(K+1))/(5K) is decreasing for K ≥ 20 (the derivative of the numerator is ≤ 4/K, and the numerator is > 4), so h_k ≤ h_1 < (k/2) log θ_− for all k. ∎

## 3. The open sets that have to be avoided

For k ≥ 1 and N ≥ 40 define U_{k,N} as follows. For each (m_j) ∈ 𝒮_{k,N} let u = m_{N−1}/m_{N−2}, ρ = ρ_{k,N} (rational numbers), and consider A(u) = {θ ∈ J : |θ^k − u| ≤ ρ}. If u − ρ > θ_+^k or u + ρ < θ_−^k, this set is empty and nothing is done. Otherwise A(u) = [α, α′] with α = max(θ_−, (max(u−ρ,0))^{1/k}), α′ = min(θ_+, (u+ρ)^{1/k}). Let h be the least natural number with 2^{−h} ≤ ρ/4, let p be the largest number of 2^{−h}ℤ with p < α, and p′ the smallest number of 2^{−h}ℤ with p′ > α′. (Whether p < α holds is decided by comparing the rational numbers p with θ_− and p^k with u − ρ; similarly for p′.) U_{k,N} is the union of all these open rational intervals (p, p′).

**Lemma 3.** (i) U_{k,N} is a finite union of open intervals with rational end points, and a list of them can be computed from (k, N).
(ii) The sum of the lengths of these intervals is at most (3/2)·α_0^k·(7/10)^{k(N−40)}, where α_0 = 625·θ_−^{−20} < 1/3000.
(iii) If θ ∈ J ∖ U_{k,N} and β = θ^k, then #{0 ≤ n < N : ‖tβ^n‖ ≥ 1/ℓ_k} ≥ 2N/ℓ_k for every t ∈ [1, β].

*Proof.* (i) is clear, and (iii) is Lemma 2(ii), because A(u) ⊂ (p, p′). (ii) If θ < θ′ both lie in A(u), then 2ρ ≥ θ′^k − θ^k ≥ kθ^{k−1}(θ′ − θ) ≥ θ′ − θ. So |A(u)| ≤ 2ρ and p′ − p ≤ 2ρ + 2·2^{−h} ≤ 3ρ. By Lemma 2(i) the sum of the lengths is at most
3ρ_{k,N}·25^kθ_−^{kN/2} = (3/2)·[(3/2)(θ_+^k+1)]·25^k·θ_−^{2k}·θ_−^{−kN/2} ≤ (3/2)·5^k·25^k·5^k·θ_−^{−kN/2} = (3/2)·α_0^k·θ_−^{−k(N−40)/2}.
Here (3/2)(θ_+^k+1) ≤ 5^k: it is 4.755 ≤ 5 for k = 1, and passing from k to k+1 multiplies the left side by less than θ_+ < 5. Finally θ_−^{−1/2} < 7/10, since 0.49·2.07 > 1; and θ_−^{20} = 2.086…·10^6 > 625·3000. ∎

For an interval I ⊂ J put F(I) = Σ_{k≥1} Σ_{N≥40} |U_{k,N} ∩ I|, and for an integer s ≥ 0 let F_s(I) be the part of the sum with k ≤ s and N ≤ 40 + s. If the end points of I are rational, then F_s(I) is a rational number that can be computed exactly.

**Lemma 4.** F(J) ≤ 1/500, and 0 ≤ F(I) − F_s(I) ≤ τ_s := (1/250)(7/10)^s for every interval I ⊂ J and s ≥ 0.

*Proof.* Since 1 − (7/10)^k ≥ 3/10, Lemma 3(ii) gives F(J) ≤ (3/2)Σ_kα_0^k/(1−(7/10)^k) ≤ 5Σ_{k≥1}α_0^k = 5α_0/(1−α_0) < 1/500. The omitted terms have k > s, or k ≥ 1 and N − 40 ≥ s+1. In the same way they add up to at most
5Σ_{k>s}α_0^k + 5Σ_{k≥1}α_0^k(7/10)^{k(s+1)} ≤ (5α_0/(1−α_0))·(α_0^s + (7/10)^{s+1}) ≤ (1/500)·2·(7/10)^s. ∎

## 4. The algorithm

- **Start.** I_0 = J.
- **Step j → j+1** (j = 0, 1, 2, …). Compute the lists of all U_{k,N} with 1 ≤ k ≤ 4j, 40 ≤ N ≤ 40 + 4j. Divide I_j into its two closed halves. Compute the rational numbers F_{4j}(left half) and F_{4j}(right half). Let I_{j+1} be the half with the smaller value; if they are equal, take the left half.
- **Output** for the accuracy 2^{−m}: q_m = 1/(left end point of I_m).

So |I_j| = 2^{−j}/10, the intervals I_j are nested, closed and rational. Let θ* be their common point and a* = 1/θ*. Since θ* ∈ J, 100/217 ≤ a* ≤ 100/207, so 0.4608 < a* < 0.4831. The left end point θ_m of I_m satisfies |θ_m − θ*| ≤ 2^{−m}/10 and θ_m, θ* ≥ 2, so |q_m − a*| ≤ |θ_m − θ*|/4 ≤ 2^{−m}. Hence a* is computable.

**Proposition 5.** θ* ∉ U_{k,N} for all k ≥ 1 and N ≥ 40.

*Proof.* Let r_j = F(I_j)/|I_j|. Then r_0 ≤ 1/50. By the choice of the half and Lemma 4,
F(I_{j+1}) ≤ F_{4j}(I_{j+1}) + τ_{4j} ≤ ½F_{4j}(I_j) + τ_{4j} ≤ ½F(I_j) + τ_{4j},
so r_{j+1} ≤ r_j + τ_{4j}/|I_{j+1}|. As (7/10)^4 = 0.2401 < 1/4, τ_{4j} ≤ 4^{−j}/250, and τ_{4j}/|I_{j+1}| ≤ (4^{−j}/250)·10·2^{j+1} = (2/25)·2^{−j}. Therefore r_j ≤ 1/50 + 4/25 < 1 for all j.
Suppose θ* ∈ U_{k,N}. This set is open, θ* ∈ I_j and |I_j| → 0, so I_j ⊂ U_{k,N} for some j. Then F(I_j) ≥ |I_j|, that is r_j ≥ 1, a contradiction. ∎

## 5. Proof of Theorem A

**(1)** Let k ≥ 1 and β = a*^{−k} = θ*^k. By Proposition 5 and Lemma 3(iii), min_{t∈[1,β]} #{0 ≤ n < N : ‖tβ^n‖ ≥ 1/ℓ_k} ≥ 2N/ℓ_k for all N ≥ 40. So the lower limit in the definition of G_{ℓ_k} is at least 2/ℓ_k > 1/ℓ_k, and β ∈ G_{ℓ_k}. Hence a*^k ∉ Ẽ for every k ≥ 1, i.e. a* ∉ E.

**(2)** This follows from (1) and Proposition 2.3 of Shmerkin. Here is a direct proof. Let λ = a*^k, β = 1/λ, ℓ = ℓ_k, let μ be the self-similar measure of {λx + t_i}_{i=1}^m, m ≥ 2, with weights p_i > 0. Then μ is the law of Σ_{j≥0}λ^jT_j with independent T_j, P(T_j = t_i) = p_i, so |μ̂(ξ)| = Π_{j≥0}|φ(λ^jξ)|, φ(s) = Σ_ip_ie^{−2πit_is}. Let D = |t_1 − t_2| > 0. Since 1 − cos 2πu = 2 sin²πu ≥ 8‖u‖²,
|φ(s)|² = 1 − Σ_{i,i′}p_ip_{i′}(1 − cos 2π(t_i − t_{i′})s) ≤ 1 − 16p_1p_2‖Ds‖².
So |φ(s)| ≤ γ := (1 − 16p_1p_2/ℓ²)^{1/2} < 1 whenever ‖Ds‖ ≥ 1/ℓ. Let D|ξ| ≥ β^{40}, choose the integer N ≥ 40 with β^N ≤ D|ξ| < β^{N+1}, and put t = D|ξ|β^{−N} ∈ [1, β). For 1 ≤ j ≤ N we have Dλ^j|ξ| = tβ^{N−j}. By (1), at least 2N/ℓ of the numbers j ∈ {1, …, N} satisfy ‖Dλ^jξ‖ ≥ 1/ℓ. So |μ̂(ξ)| ≤ γ^{2N/ℓ}, and N > log(D|ξ|)/log β − 1. This is a bound C|ξ|^{−σ} with σ = 2 log(1/γ)/(ℓ log β) > 0. For the remaining ξ use |μ̂| ≤ 1 and enlarge C. The measure μ_{a*^k} is the case t_1 = 0, t_2 = 1 − a*^k, p_1 = p_2 = 1/2.

**(3)** If β = a*^{−k} were an integer, then ‖tβ^n‖ = 0 for t = 1 and all n ≥ 0, so β ∉ G_ℓ for every ℓ, against (1). If log a*/log(1/M) were rational, it would be a positive rational p/q, and a*^{−q} = M^p would be an integer. ∎

## 6. Corollary A

Write a = a*. Splitting the sum (1−a)Σω_ja^j into even and odd j gives
μ_a = (μ_{a²} ∘ S_u^{−1}) ∗ (μ_{a²} ∘ S_v^{−1}), u = 1/(1+a), v = a/(1+a),
because (1−a)/(1−a²) = 1/(1+a). Hence
μ_a ∗ (μ_b ∘ S_r^{−1}) = ν ∗ σ, ν = μ_{a²} ∘ S_u^{−1}, σ = (μ_{a²} ∘ S_v^{−1}) ∗ (μ_b ∘ S_r^{−1}).
- ν ∈ 𝒟 by Theorem A (2) with k = 2: |ν̂(ξ)| = |μ̂_{a²}(uξ)| ≤ C|ξ|^{−t} for some t > 0.
- σ is the image under S_v of μ_{a²} ∗ (μ_b ∘ S_{r/v}^{−1}). Since log b/log a² ∉ ℚ and d_{a²} + d_b > 1 (this is the hypothesis log 2/log(1/a²) + d_b > 1), black box 1 says that its lower correlation dimension is 1; dilations do not change it. So I_s(σ) < ∞ for every s < 1.
Choose s ∈ (0,1) with 1 − s ≤ 2t. By the energy formula ∫|ξ|^{s−1}|σ̂(ξ)|²dξ < ∞, and for |ξ| ≥ 1 we have |ν̂(ξ)|² ≤ C²|ξ|^{−2t} ≤ C²|ξ|^{s−1}. So ν̂σ̂ ∈ L²(ℝ), and by Plancherel ν ∗ σ is absolutely continuous with a density in L².
*b = 1/3.* log(1/3)/log a ∉ ℚ by Theorem A (3). For every a > 0.4588, log 2/(2 log(1/a)) + log 2/log 3 > 1.0757. ∎

Only the powers k = 1 (for (3)) and k = 2 of Theorem A are used. No separation condition is needed for ν.

## 7. Corollary B

Let F_1 = {ax, ax + 1 − a}, F_2 = {bx, bx + 1 − b}. As a, b < 1/2, the images of [0,1] are disjoint, so the strong separation condition holds. The uniform self-similar measures are μ_a and μ_b, the similarity dimensions are d_a and d_b, and a = a* ∉ E. So black box 2 (Shmerkin, Theorem 1.3) with λ_1 = a, λ_2 = b gives the absolute continuity with an L² density for every r ≠ 0. The support of the convolution of two compactly supported measures is the sum of the supports, here C_a + rC_b; it carries an absolutely continuous probability measure, so it has positive Lebesgue measure.
*b = 1/M.* log b/log a ∉ ℚ by Theorem A (3). The condition d_a + d_{1/M} > 1 is monotone in a and in M. For the number of Section 4, a ≥ 100/217 and it holds for 3 ≤ M ≤ 722 (d_{100/217} + d_{1/722} = 1.0000075…), in particular for M ≤ 536. For an arbitrary a* > 0.4588 see Section 1. ∎

## 7a. The extension of black box 1 that is behind black box 2

The proof of Shmerkin's Theorem 1.3 splits off every k-th digit: μ_a = ν^{(k)} ∗ ρ_k, where ν^{(k)} is a copy of μ_{a^k} (in 𝒟 by Theorem A (2)) and ρ_k, the law of (1−a)Σ_{k∤j}ω_ja^j, is the uniform self-similar measure of 2^{k−1} maps with ratio a^k. These maps satisfy the strong separation condition (different words lie in different cylinders of C_a of level k), and the similarity dimension is (1−1/k)d_a. For large k one needs that ρ_k ∗ (μ_b ∘ S_r^{−1}) has lower correlation dimension min((1−1/k)d_a + d_b, 1) = 1. This is Theorem 1.1 of the first paper for more than two maps; both papers only say that the proof extends. I read that proof and checked the extension. It uses:
- equal ratios and equal weights inside each factor, so that all cylinder maps of one generation have the same linear part and the product measure η is the mean of its images under them;
- Ahlfors regularity of η (true under strong separation);
- the rotation by log(b/a′) modulo log(1/b^ℓ), a′ = a^k (a′ < b for large k), which is irrational exactly if log b/log a′ ∉ ℚ;
- submultiplicativity of Σ_Iη_s(I)² (Cauchy-Schwarz and the first point);
- the upper bound for *all* points in the subadditive ergodic theorem over a uniquely ergodic map, and Marstrand's theorem for almost every projection.

No step uses that there are two maps. Three small points that the source leaves to the reader: (i) s ↦ log C_{η_s}(r) jumps at the point where the interval [0, β) is closed to a circle; this is harmless, because φ_n ≤ (1/m)Σ_{i<n}φ_m∘T^i + C_m, and the averages of a bounded function with one discontinuity converge uniformly for an irrational rotation. (ii) Scalings r with 0 < |r| < 1 are reduced to |r| ≥ 1 by writing the first factor as a mean of translates of its copies scaled by (a′)^m, negative r by reflecting the second factor. (iii) If the sum of the dimensions exceeds 1, D(η) has to be replaced by min(D(η), 1). So Corollary B does not depend on an unproved remark.

## 8. Black boxes: what was compared in the sources

- **arXiv:0905.3850, Theorem 1.1.** "Let 0 < a, b < 1. If log b/log a is irrational, then D(ν^λ_{a,b}) = min(d_a + d_b, 1) for all λ ≠ 0", D the correlation dimension, ν^λ_{a,b} = μ_a ∗ (μ_b ∘ S_λ^{−1}). The measures are introduced there for 0 < a < 1/2; used here for a², b ∈ (0, 1/2). (1.2) is the characterization of the lower correlation dimension by energies.
- **arXiv:1303.3992, Lemma 2.1(1), Proposition 2.3, Theorem 1.3.** Statements and the two exceptional sets agree with the statements file: the set called E in the proof of Proposition 2.3 is Ẽ, and E = {λ : λ^k ∈ Ẽ for some k ∈ ℕ} in the proof of Theorem 1.3 (where "suppose λ_1 ∈ E" is a misprint for λ_1 ∉ E). The proof of Theorem 1.3 uses the correlation dimension theorem for homogeneous systems with the strong separation condition, which is only indicated in the source as an extension of Theorem 1.1 of the first paper ("the proof extends to this generality with very minor changes"); see Section 7a. Corollary A does not need it.
- **Energy formula:** quoted in 1303.3992 as (2.2) for probability measures; the measures here have compact support.

## 9. Special cases, and why the statement is not trivial

- E has Hausdorff dimension 0, but this alone gives no computable element outside E. For every ε > 0 there is even an open set of measure < ε, given by a computable list of intervals, that contains every computable real number (run all programs in parallel; when program i prints its approximation number m = i + c, list the interval of radius 2^{−m} around it). What is needed, and what Lemma 4 provides, is a *computable* bound for the measure of the tail of the list.
- E contains the reciprocals of all Pisot and Salem numbers and all numbers M^{−1/k} with integers M ≥ 2, k ≥ 1 (then λ^{−k} = M, and t = 1 violates the condition for every ℓ); for example 9^{−1/3} = 0.4807… ∈ E lies in the interval of the claim. The condition for all powers k is used in (3) and in Corollary B, for k = 2 in Corollary A.
- The same proof works in every compact rational interval of (1, ∞) in place of J, with other constants (for small β the factor 4β² is replaced by a constant that depends on the interval, ℓ_k is taken so large that h_k ≤ (k/2) log θ_−, and N starts at N_k with a summable total measure). If the starting values N_k are large, the total measure is as small as we like, so the algorithm can be started from any prescribed small interval: computable numbers outside E are dense in (0, 1). This is not claimed in the statements.

- **Tests (not part of the proof).** The thresholds in Section 1 and all numerical inequalities of Sections 2-4 were checked with exact rational or interval arithmetic. Lemma 1 and the membership statement in Lemma 2(ii) were checked in exact rational arithmetic for 1500 random triples (θ, k, t) and for 915 special values of θ close to limits of sequences m_{n+2} ≈ m_{n+1}²/m_n: no violation; the largest ratio of the two sides in Lemma 1(b) was 0.603.

## 10. Literature (searched on 21 December 2026, 23:43-23:46 PT, after the first version was saved)

*The question was regarded as open.*
- Shmerkin 2014 (arXiv:1303.3992, after Proposition 2.3): "Unfortunately, it appears that no explicit elements of (0,1)∖E are known."
- Shmerkin, Ann. of Math. 189 (2019), Section 9, on absolute continuity in parametrized families: "we do not know how to find even one explicit parameter that is not exceptional."
- Solomyak, arXiv:2105.08129: "very few specific λ are known, for which ν_λ has power Fourier decay".

*Explicit parameters with power decay* are known only for special digit distributions and algebraic ratios (Dai-Feng-Wang, J. Funct. Anal. 250 (2007); Streck, arXiv:2303.07785); as Shmerkin notes for the first paper, this does not show that the ratio is outside E. For rational λ ∈ (1/2, 1), Cheng-Fang-Ma-Zhang (arXiv:2612.33422, 20 December 2026) prove absolute continuity and a decay faster than every power of log|ξ|, and state that this "does not by itself establish positive Fourier dimension". Jiang-Xi (arXiv:2612.30267, 18 December 2026) obtain L² densities for μ_{1/3} ∗ (μ_{1/3} ∘ S_r^{−1}) type projections at algebraic irrational slopes; there both ratios are equal, so this is the case excluded here.

*The computability principle is classical.* Schnorr (1970/71): from a list of open sets with computable measures tending to 0 one can compute a point outside their intersection; see Rute, arXiv:1812.03375, Proposition 4. In this language Sections 2-3 show that E ∩ (interval) is a Schnorr null set, by the Erdős-Kahane count with explicit constants (Peres-Schlag-Solomyak, *Sixty years of Bernoulli convolutions*, Section 6, has explicit constants for one power k = 1 and fixed decay). Section 4 is a direct proof of the principle in this case.

*Verdict.* I found no earlier statement that a computable number lies outside E, or that a computable a gives absolute continuity of μ_a ∗ (μ_b ∘ S_r^{−1}) for all r ≠ 0 with log b/log a ∉ ℚ. New as far as I can tell; both ingredients are standard, and the credit for them should be given (Erdős, Kahane; Shmerkin; Schnorr). The result is a computable number, not an explicit one in the sense of a formula; the text should say so, as the statements file does.

No result of these searches came from a copy of this repository.
