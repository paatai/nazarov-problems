Curated by Paata Ivanisvili

# Addendum to constructor_W.md (md5 2479fd029a288942cf0d0b0bedff8db3), 30 December 2026, 02:50 PT

The audited text is not changed. This file contains two additions; notation of constructor_W.md.

## A. Literature

Three searches on 30 December 2026 found no result that contains Theorem W: Tolsa's survey (ICM 2026, Question 4.10) lists the question as open for all 2 ≤ n ≤ d−1, also for n = d−1 and also for Ahlfors regular measures; L. Chen, Liu and Liu (arXiv:2609.32179) have special classes (graphs of finite energy, measures that are flat outside a compact set); L. Cheng and L. Wang (arXiv:2503.23318) and Tavares and Terracini (2012) treat stationary potentials that vanish on the support of Δu. Here it is not known in advance that u is constant on the support.

Closest known result without a lower density bound: X. Tolsa, arXiv:2512.14534, Corollary 1.4. For n = d−1 and polynomial growth, if dim_H(μ) ≤ n+ε_n, then the points of the support with positive upper density form a rectifiable set that is dense in the support. He remarks that it is not known whether the points of density zero can have positive measure. By Theorem W there are no such points. (To be added to the sheet N052 together with Theorem W.)

## B. One lemma for both theorems

**Lemma 6.** Let ε_j ≥ 0, ε_j → 0, s_j = d−1−ε_j. Let μ_j ≠ 0 be reflectionless for s_j and Λ_d-nice, |F_j| ≤ 1, μ_j → 𝔉 weakly, p_j → e, F_j(p_j) = (1−δ_j)e with δ_j ≥ 0, and η_j := ε_j+δ_j > 0. Then ε_j/η_j → 0, and r_j/η_j → 1, |F_{j,⊥}|²/η_j → 0 in L¹_loc(ℝ^d).

*Proof.* As Lemma 2, with η_j in place of δ_j. By Section 6 (a), (b), q_j ≤ C_Aη_j on compact A ⊂ {h > 0} and ∫_Ag_j ≤ C_Aη_j for all compact A. For a subsequence ε_j/η_j → λ ∈ [0,1]. By [Y], Lemma 5.1 (ii), (1.1) divided by η_j becomes ∫∂_h²χ d𝔤+∫D_y²χ:d𝔑 = −λ∫log|h| ∂_h²χ dx. As before there is no mass on {h=0}, w = w(y), and 𝔥 = 𝔯+λlog|h| satisfies Δ𝔥 = −|D_yw|² ≤ 0 on ℝ^d. The mean of 𝔥 over ∂B(0,R) is at most 𝔥(0) and at least λ(log R+c_d). So λ = 0. The rest is (f), (g) of Lemma 2, with 𝔯(e) = Q(e) = lim δ_j/η_j = 1. ∎

- ε_j > 0, δ_j = 0 is impossible. This is [Y], Theorem 1 (after the normalization in [Y], Section 7, first two paragraphs).
- ε_j = 0, δ_j > 0 is Lemma 2.
