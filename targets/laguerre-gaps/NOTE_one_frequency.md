Curated by Paata Ivanisvili

# Note — Conjecture X for one frequency and all measures (laguerre-gaps, N134)

Tuesday 22 December 2026, 13:55 PT. A remark for further work; **no theorem on N134 or on Conjecture X is claimed here.** Notation of targets/semi-one-sided-5/constructor_A.md.

**Setting.** Let μ̄ be a probability measure, t > 0, d_j = δ̂(j) for δ = δ_{tμ̄}, k ≥ 1, S_k² = Σ_{j<k}|d_j|² (d_0 = 1). For K = {k}, cost_{tμ̄}(K)² = 1+|d_k|²/S_k² and D(t,1)² = 1+4t². So Conjecture X for one frequency is

  (1)  |d_k| ≤ 2t·S_k for all μ̄, t, k. [open; for one atom it is part of Corollary 3 of constructor_A.md]

**A sufficient inequality.** Let σ_k(ζ) = Σ_{j<k}(1−j/k)d_jζ^j be the Fejér mean. From zδ′ = −2t(Σ_{q≥1}qμ̂(q)z^q)δ (μ̂ of μ̄) we get kd_k = −2tΣ_{j<k}(k−j)μ̂(k−j)d_j, that is, d_k = −2t∫ζ̄^kσ_k(ζ)dμ̄(ζ) [proved]. So (1) follows from

  (2)  ∫|σ_k|²dμ̄ ≤ S_k². [open]

With the partial sum Σ_{j<k}d_jζ^j in place of σ_k the inequality (2) is false (ratio 1.127, constructor_A2.md of semi-one-sided-5, Section 5). With the Fejér mean the largest ratio found is 1 (`code_note/one_frequency.py`: 988 hill climbs, up to 5 atoms, 0.5 ≤ t ≤ 20, 3 ≤ k ≤ 40). Equality holds if μ̂(1) = … = μ̂(k−1) = 0
(then σ_k = 1 = S_k), for example for k equal atoms at the k-th roots of unity.

**An exact identity [proved; also checked numerically].** Let x_j(t) = |d_j(t)|². Then

  (3)  k²(S_k² − ∫|σ_k|²dμ̄) = Σ_{j=1}^{k−1}(j(2k−j) + j(k−j)/t)x_j + ½Σ_{j=1}^{k−1}(k−j)²x_j′(t).

*Proof.* Let b_{ij} = Re(μ̂(j−i)d_i d̄_j) for i < j. From d_j′ = −2Σ_{i<j}μ̂(j−i)d_i and the formula for jd_j, Σ_{i<j}b_{ij} = −x_j′/4 and Σ_{i<j}(j−i)b_{ij} = −jx_j/(2t). Now ∫|kσ_k|²dμ̄ = Σ_j(k−j)²x_j + 2Σ_{i<j}(k−i)(k−j)b_{ij}, and (k−i)(k−j) = (k−j)² + (k−j)(j−i). Insert the two sums and subtract from k²S_k². ∎

So (2) says that the weighted sum ½Σ(k−j)²x_j cannot decrease faster than the first sum in (3). All coefficients in the first sum are positive.

**Remark.** In the notation of Proposition 5 of constructor_A2.md (semi-one-sided-5), n = 1, e_1 = ζ^k·conj(Σ_{j<k}d_jζ^j)/S_k up to a unimodular factor, and ζ^k·conj(σ_k)/S_k = k^{−1}z∂_ze_1. So |α_1| = 2t|∫k^{−1}z∂_ze_1dμ̄|, and (2) reads ∫|k^{−1}z∂_ze_1|²dμ̄ ≤ 1. For general K one may look for a similar replacement of e_i by k_i^{−1}z∂_ze_i.
