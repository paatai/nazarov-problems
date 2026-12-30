Curated by Paata Ivanisvili

# Statements for a blind reconstruction (dilation-averages, N104)

**Setting.** 0 < δ < 1. K ⊂ R^n is a compact convex set with interior points, C ⊂ K compact, not empty. For a Borel set A ⊂ K let A_δ = {x ∈ A : |Δ∖A| ≤ δ|Δ| for all segments Δ ⊂ K with x ∈ Δ}, and 𝒜(C) = {A ⊂ K Borel : C ⊂ A_δ}. S = C×K. For J = (x,y) ∈ S let μ_J be the uniform probability measure on the segment [x,y] (a point mass if x = y). Measures are finite, positive, Borel. For a measure m on S: |m| is its total mass, λ_m = ∫μ_J dm(J). For a measure w on K: Λ_w(m) = δ|m|+(w−λ_m)_+(K∖C), σ_+ the positive part of a signed measure.
(1.1) |A| ≥ |A_δ|^δ|K|^{1−δ} for convex bodies K. (1.2) μ(A) ≥ μ(A_δ)^δ for log-concave probability measures μ on convex sets. (1.3) |A|^{1/n} ≥ δ|A_δ|^{1/n}+(1−δ)|K|^{1/n}. (1.1) and (1.2) are known theorems and may be quoted; (1.3) may not be quoted in the proofs of Theorems 4 and 5.

**Theorem 1.** For every measure w on K (also singular)
sup{w(K∖A) : A ∈ 𝒜(C)} = min{Λ_w(m) : m a measure on S},
the minimum is attained, by some m with |m| ≤ w(K)/δ. The supremum does not change if only those A ∈ 𝒜(C) are admitted that are intersections of K with finite unions of open balls. In particular, for c ≥ 0: w(K∖A) ≤ c for all A ∈ 𝒜(C) if and only if δ|m|+(w−λ_m)_+(K∖C) ≤ c for some measure m on S.

**Theorem 2.** (a) Let J_i = (x_i,y_i) ∈ S, p_i > 0, i = 1,…,k, Σp_i = 1; divide the unit circle into half-open arcs L_i of the lengths 2πp_i. For R > 0 let T_R(z) = x_i+(|z|−R)(y_i−x_i) for R < |z| ≤ R+1, z/|z| ∈ L_i, and for A ∈ 𝒜(C) let A'_R = {|z| ≤ R}∪T_R^{−1}(A) ⊂ D_{R+1} = {|z| ≤ R+1} ⊂ R². Then (1.1) for D_{R+1}, A'_R and δ implies Σp_iμ_{J_i}(K∖A) ≤ δ(1+ε_R) with ε_R = O(kδ^{−2}R^{−1/2}), ε_R depending on k, δ, R only.
(b) For every measure m ≠ 0 on S there are maps T_k from planar shells as in (a), which depend only on m and δ, such that for every A ∈ 𝒜(C) the inequality λ_m(K∖A) ≤ δ|m| follows in the limit k → ∞ from (1.1) for the corresponding discs (applied to sets built with T_k from sets close to A, with parameters that tend to δ).

**Theorem 3.** Let K' ⊂ R^N be convex, μ' a log-concave probability measure on K', 0 < δ' < 1, D ⊂ K' Borel, T: D → K Borel, M' ⊂ K'∖D Borel, A' = K'∖(M'∪T^{−1}(K∖A)), ν = T_*(μ'|_D). Suppose that μ'(A'_{δ'}) ≥ γ for all A ∈ 𝒜(C) with a number γ (for example, because one set C' with μ'(C') = γ lies in all A'_{δ'}). Then with β = 1−γ^{δ'}−μ'(M') there is a measure m on S with δ|m|+(ν−λ_m)_+(K∖C) ≤ β. For several maps T_i and A' = K'∖(M'∪∪_iT_i^{−1}(K∖A)), and for every single A_1 ∈ 𝒜(C), there is a measure ν_1 on K with ν_1(K∖A_1) = μ'(∪_iT_i^{−1}(K∖A_1)∖M') and ν_1(K∖A) ≤ β for all A ∈ 𝒜(C).

**Theorem 4.** Let −∞ < κ ≤ 1/2, or n = 1 and κ = 1; let w be a κ-concave probability measure on K with w(C) > 0. Then there is a measure m on S with δ|m|+(w−λ_m)_+(K∖C) ≤ 1−(δw(C)^κ+1−δ)^{1/κ} (κ = 0: 1−w(C)^δ). (May be quoted: the theorem of Fradelizi and Guédon on the extreme points of the set of κ-concave probability measures with one linear constraint, Choquet's theorem.)

**Theorem 5.** If (1.1) holds for discs in the plane (all Borel subsets, all parameters in (0,1)), then (1.3) holds for all n, all convex bodies K ⊂ R^n, all δ ∈ (0,1) and all Borel sets A ⊂ K with |A_δ| > 0.

**Proposition 7.** In Theorem 3 let M' = ∅, K' a convex body, C' ⊂ K' compact, μ'(C') > 0, C' ⊂ A'_{δ'} for all A ∈ 𝒜(C). (a) There is a measure m' on C'×K' with δ'|m'|+(μ'−λ_{m'})_+(K'∖C') ≤ 1−μ'(C')^{δ'}. (b) For every J' ∈ C'×K' there is a measure m_{J'} on S with δ|m_{J'}|+(T_*(μ_{J'}|_D)−λ_{m_{J'}})_+(K∖C) ≤ δ'.
