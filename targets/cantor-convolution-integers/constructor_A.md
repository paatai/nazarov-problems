Curated by Paata Ivanisvili

# N189 (Target 1): μ_{1/p} ∗ (μ_{1/q} ∘ S_λ^{−1}) for multiplicatively independent integers p, q — OBSTRUCTION report with partial results

**Problem:** N189 (Nazarov–Peres–Shmerkin, Israel J. Math. 187 (2012), arXiv:0905.3850), main test case (p, q) = (3, 4), λ = 1; relevant for N190(a).
**Role:** Constructor A, Target 1.
**Times (Pacific):** started 23:05 PT Monday 21 December 2026 (after Target 2); this version: see the end of the file.

## Status: OBSTRUCTION for Target 1 (not proved); PARTIAL results proved: Propositions 1–4 and Theorem C; numerics

Target 1 asks to prove that ν^λ := μ_{1/p} ∗ (μ_{1/q} ∘ S_λ^{−1}) is absolutely continuous (preferably with an L² density) for multiplicatively independent integers p, q ≥ 3 with d_p + d_q > 1 and algebraic λ ≠ 0, above all for (p, q, λ) = (3, 4, 1). **This is not proved here.** What is proved:

* **Proposition 1** (exact criterion). For λ = 1, ν has an L² density iff Σ_{n≥1} F_p(n)F_q(n) < ∞ with explicit digit products F_p, F_q; the terms are small unless n is sparse in base p and (3n/2-type multiples of n) sparse in base q.
* **Proposition 2** (the Fourier-decay route needs an open digit statement). If any convolution factor of ν^λ obtained by splitting digit positions (the factor used in Shmerkin's argument) had power Fourier decay, then μ̂_{1/q} would decay exponentially along the geometric sequence λp^n/(1 − 1/p): |μ̂_{1/q}(λp^n/(1 − 1/p))| ≤ Cp^{−αn}. No result of this kind is known for any pair of multiplicatively independent integers; it is a "positive proportion of non-trivial digits of p^n in base q" statement, and the best known results on digits of powers in another base give only ≫ log n/log log n non-zero digits (Stewart 1980). Conversely (Proposition 2′), for (p, q, λ) = (3, 4, 1) the source's question has a positive answer, with an L² density, as soon as the convolution of the laws of (2/3)Σ_iω_i3^{−9i} and (3/4)Σ_iω_i4^{−9i} has power Fourier decay.
* **Proposition 3** (non-robustness). For (p, q) with 1/(p−1) + 1/(q−1) < 1, in particular (3,4), (3,5), (3,6), the sets {λ : ν^λ singular} and {λ : Leb(C_{1/p} + λC_{1/q}) = 0} are dense G_δ sets (known results), and λ ↦ ‖ν^λ‖_{L²} ∈ [0, ∞] is lower semicontinuous. Hence no argument that gives an L² bound, absolute continuity or positive measure on a neighbourhood of λ = 1 can exist: a proof must use the arithmetic of the specific λ.
* **Proposition 4** (a remark: an exact identity linking Erdős problem 125 with sums of the Cantor sets of ratios 1/3, 1/4 at the scalings λ ∈ 2·3^ℤ4^ℤ). With C_3 = {Σ_{i≥1} ε_i3^{−i}}, C_4 = {Σ_{i≥1} ε_i4^{−i}}, A_k = {Σ_{j<k} ε_j3^j}, B_m = {Σ_{j<m} ε_j4^j} (ε ∈ {0,1}): for all k, m ≥ 0, Leb(C_3 + (4^m/3^k)C_4) = 3^{−k}·#(A_k + B_m)·Leb(C_3 + C_4). Since C_{1/3} = 2C_3 and C_{1/4} = 3C_4, these are the sums C_{1/3} + λC_{1/4} with λ = (2/3)4^m/3^k; the orbit of λ = 1 is not among them, and for λ = 1 only an inequality holds.
* **Theorem C** (a computable scaling for the Pisot pair). For (p,q) ∈ {(3,4),(3,5),(3,6)} and any rational interval [λ_0, λ_1] ⊂ (0,∞) an explicit algorithm computes λ* ∈ [λ_0, λ_1] with ν^{λ*} ∈ L²; in particular Leb(C_{1/3} + λ*C_{1/4}) > 0. (Not λ = 1; the λ = 1 question is reduced to whether 1 avoids an explicit open set, §9.)
* **Analysis of the only method known to work at a prescribed algebraic direction** (Jiang–Xi, arXiv:2612.30267, same base): of its three ingredients, the strip estimate should transfer to two bases (via Shmerkin's L^q theorem), but the Subspace-theorem step and the decoupling by random shifts do not, for two specific reasons identified in §6.
* **Numerics** (evidence only): partial sums of the L² series for (3, 4, λ = 1) up to n < 2^{27}.
* **Smallest missing lemmas:** ML-S (no doubly structured frequencies) — sufficient, but stronger than an open digit problem; ML-J (summability of the sparse part, a two-base analogue of Jiang–Xi's Proposition 3.1) — weaker, and enough if combined with the expected two-base strip estimate. See §7.

**Not claimed:** any statement about absolute continuity or singularity of μ_{1/3} ∗ μ_{1/4}, or of ν^λ for any algebraic λ; that L² density holds (the numerics are inconclusive); that ML-J is true.

---

## Claims (self-contained)

**Notation.** For an integer p ≥ 3, μ_{1/p} = law of (1 − 1/p)Σ_{j≥0} ω_jp^{−j} (ω_j i.i.d. fair bits), C_{1/p} = supp μ_{1/p}, d_p = log 2/log p. ν^λ = μ_{1/p} ∗ (μ_{1/q} ∘ S_λ^{−1}), S_λ(x) = λx. μ̂(ξ) = ∫e^{−2πiξx}dμ(x). 𝒟 = measures with power Fourier decay. ‖x‖ = distance to ℤ.

**Proposition 1.** Let p, q ≥ 2 be integers and λ = 1. Then ν = ν^1 is absolutely continuous with a density in L²(ℝ) iff
 Σ_{n≥1} F_p(n)F_q(n) < ∞, where F_b(n) = Π_{j≥1} cos²(π(b−1)n/(2b^j)).
Moreover, writing n in balanced base 3 (digits in {−1,0,1}) and 3n/2 in base 4 with digits in {−1,0,1,2} (plus a fractional digit 2 when n is odd), F_3(n) ≤ (3/4)^{#non-zero digits of n} and F_4(n) ≤ (0.974)^{#non-zero digits of 3n/2}.

**Proposition 2.** Let p ≥ 3, q ≥ 2 be integers, λ > 0, and let S, T ⊂ ℕ_0 be sets of digit positions. Let ρ_S be the law of (1−1/p)Σ_{j∈S} ω_jp^{−j}, ρ'_T the law of (1−1/q)Σ_{j∈T} ω_jq^{−j}, and σ = ρ_S ∗ (ρ'_T ∘ S_λ^{−1}). If σ ∈ 𝒟 with |σ̂(ξ)| ≤ C|ξ|^{−α}, then
 |μ̂_{1/q}(λp^n/(1 − 1/p))| ≤ C c_p^{−1}(1 − 1/p)^{α} p^{−αn} for all n ≥ 0, where c_p = Π_{i≥1}|cos(πp^{−i})| > 0.

**Proposition 2′.** Let ρ_2 and ρ'_2 be the laws of (2/3)Σ_{i≥0} ω_i3^{−9i} and (3/4)Σ_{i≥0} ω_i4^{−9i}. If ρ_2 ∗ ρ'_2 ∈ 𝒟, then μ_{1/3} ∗ μ_{1/4} has a density in L²(ℝ). (ρ_2 ∗ ρ'_2 is a rescaled copy of μ_{3^{−9}} ∗ (μ_{4^{−9}} ∘ S_κ^{−1}) with κ = (9/8)(1 − 3^{−9})/(1 − 4^{−9}).)

**Proposition 3.** Let p, q ≥ 3 be multiplicatively independent integers with 1/(p−1) + 1/(q−1) < 1. Then (i) {λ > 0 : ν^λ is singular} contains a dense G_δ subset of (0,∞) [NPS, Thm 4.1]; (ii) {λ > 0 : Leb(C_{1/p} + λC_{1/q}) = 0} is a dense G_δ subset of (0,∞) [Branch; anonymous preprint 2612.02339; for (3,4) also derived in the project's sweep from a refereed theorem]; (iii) λ ↦ ‖ν^λ‖_{L²} (with value +∞ for measures without L² density) is lower semicontinuous on (0,∞). Consequently, for every λ_0 > 0 and every neighbourhood V of λ_0, there is no M < ∞ with ‖ν^λ‖_{L²} ≤ M for all λ ∈ V, and C_{1/p} + λC_{1/q} is null for some λ ∈ V.

**Theorem C.** Let p, q ≥ 3 be multiplicatively independent integers with d_p + d_q > 1 and λ_0 < λ_1 positive rationals. There is an explicit algorithm computing λ* ∈ [λ_0, λ_1] (nested rational intervals) such that ν^{λ*} has a density in L²(ℝ); in particular Leb(C_{1/p} + λ*C_{1/q}) > 0.

**Proposition 4.** In the notation above, for all integers k, m ≥ 0,
 Leb(C_3 + (4^m/3^k)C_4) = 3^{−k}·#(A_k + B_m)·Leb(C_3 + C_4).
Hence, with g(τ) = Leb(C_3 + τC_4): if g(1) > 0 then #(A_k + B_m)/3^k = g(4^m/3^k)/g(1) for all k, m. Here g(τ) = (1/2)Leb(C_{1/3} + (2τ/3)C_{1/4}); so the identity concerns the scalings λ = (2/3)4^m/3^k of the N190 question, not λ = 1.

---

## Claim ledger

| # | Claim | Tag |
|---|---|---|
| P1 | Exact L² criterion and digit bounds | [proved] §2 |
| P2 | Power decay of any digit-splitting factor ⟹ exponential decay of μ̂_{1/q} along λp^n/(1−1/p) | [proved] §3 |
| P2′ | Power decay of ρ_2 ∗ ρ'_2 (digits at positions ≡ 0 mod 9) ⟹ L² density of μ_{1/3} ∗ μ_{1/4} | [proved] §3, using [Shm14, Lemma 2.1 and Theorem 3.2] |
| P3 | Non-robustness | [proved] §4, from [NPS, Thm 4.1], [Bra26]/[An26] (unrefereed, checked in the project) and the sweep's derivation for (3,4) from a refereed theorem |
| P4 | Identity Leb(C_3 + (4^m/3^k)C_4) = 3^{−k}#(A_k+B_m)Leb(C_3+C_4) (scalings λ ∈ (2/3)4^ℤ3^ℤ, not λ = 1) | [proved] §5 |
| C | Theorem C (computable λ* with ν^{λ*} ∈ L²) | [proved] §9, using [Shm14, Lemma 2.1, Thm 3.2] and the bisection of Target 2 (Proposition 4 there) |
| J | Transfer analysis of Jiang–Xi | analysis, §6 (the claims "does not transfer" refer to their proof, not to the truth of the statements) |
| ML-S | Missing lemma S | [conditional/open] §7 |
| ML-J | Missing lemma J | [conditional/open] §7 |
| N | Partial sums of the L² series for (3,4,1) | [numerical] §8 |

---

## 1. Ideas tried and where each fails (summary)

1. **Shmerkin's convolution argument** (split μ_{1/p}, μ_{1/q} by digit positions; one factor of full correlation dimension, the other with power Fourier decay). The full-dimension factor is available (NPS Thm 1.1 / Shmerkin Thm 3.2, uniformly in λ). The decaying factor is not: Proposition 2 shows that its power decay would imply exponential decay of μ̂_{1/q} along a geometric sequence λp^n/(1 − 1/p), a statement about base-q digits of p^n far beyond current knowledge. (For λ = 1 this is the statement that the base-4 expansion of (9/8)3^n, say, is non-trivial at a positive proportion of scales.)
2. **Direct L² estimate by counting resonances with the Subspace theorem.** By Proposition 1 the L² norm is a weighted count of integers by their digit patterns in two bases. The Subspace theorem (Evertse, van der Poorten–Schlickewei) gives, for each fixed number K of non-zero digits, finitely many integers whose base-p and base-q expansions both have ≤ K non-zero digits (Senge–Straus), but the known bounds for the number of such integers are super-exponential in K (Evertse–Schlickewei–Schmidt bound exp((6K)^{3K}(r+1)) for non-degenerate S-unit equations; Stewart's effective height bound gives log log n ≪ K log K and hence a count exp(O(K² log K))). Summability of the L² series needs, roughly, a bound C·A^K with A below the reciprocal of the per-digit weight. Not available.
3. **Jiang–Xi's method** (L² densities at algebraic slopes for a common base) — §6: the strip estimate transfers, but the Subspace step and the random-shift decoupling do not.
4. **Robust methods** (transversality, thickness, recurrent compact sets / stable intersections, continuity in λ of L² bounds): excluded by Proposition 3.
5. **Dual / digit-function methods** (joint distribution of q- and q'-multiplicative functions, Bésineau, Kim, "Gelfond's problem"): these control Σ_{n<N} f(n)g(n) for bounded f, g at the level o(N) or N^{1−η}; here f = F_p, g = F_q have means N^{−d_p}, N^{−d_q}, and one needs the sum at the scale N^{1−d_p−d_q} (a large-deviation regime). Averaged estimates along geometric sequences for the middle-third Cantor measure exist (Bandi, arXiv:2606.27034: Σ_{M<n≤M+H}|μ̂(q2^n)| ≪ H^{γ}), but they control only the lowest ≈ log H ternary digits and give no pointwise or summable information.
6. **Restricting to typical points** (Shmerkin's Lemma 2.1(2) idea: remove a small set and get L² for the rest): the dangerous pairs are pairs of points that differ in few digits of both coordinates; removing a set of small measure does not remove them, since every point has such partners.
7. **Kittle's "detail" method** for absolute continuity: requires a large entropy surplus relative to separation quantities; here the surplus d_p + d_q − 1 ≤ 0.131.
8. **Computable λ instead of λ = 1.** An effective Erdős–Kahane argument in the parameter λ (as in Target 2) gives a computable λ* with ν^{λ*} ∈ L² for the pair (1/3,1/4); this does not address λ = 1 (see §9).

## 2. Proof of Proposition 1

ν is supported in [0, 2] (μ_{1/p}, μ_{1/q} are supported in [0, 1]) and has no atoms. View ν as a measure on ℝ/2ℤ; its Fourier coefficients are ν̂(n/2), n ∈ ℤ. A finite measure on the circle has an L² density iff its Fourier coefficients are square summable (Riesz–Fischer and uniqueness of Fourier–Stieltjes coefficients), and then the density is supported in [0,2]; conversely an L² density on ℝ supported in [0,2] gives square-summable coefficients by Parseval. Now |ν̂(n/2)|² = |μ̂_{1/p}(n/2)|²|μ̂_{1/q}(n/2)|² and |μ̂_{1/b}(ξ)| = Π_{j≥0}|cos(π(1 − 1/b)b^{−j}ξ)|, so at ξ = n/2 the j-th factor is cos(π(b−1)n/(2b^{j+1})), giving F_b(n) (shift j → j−1). The term n = 0 equals 1 and ν̂(−n/2) = conj(ν̂(n/2)).

*Digit bounds.* Base 3: (b−1)/2 = 1, F_3(n) = Π_{j≥1}cos²(πn/3^j). Write n = Σ_{i≥0} e_i3^i with e_i ∈ {−1,0,1} (unique finite balanced ternary expansion). Then n/3^j ≡ y_j := Σ_{i<j} e_i3^{i−j} (mod 1) with |y_j| ≤ Σ_{k=1}^{j}3^{−k} < 1/2. If e_{j−1} ≠ 0 then |y_j| ≥ 1/3 − Σ_{k≥2}3^{−k} = 1/3 − 1/6 = 1/6, so cos²(πy_j) ≤ cos²(π/6) = 3/4. Each non-zero digit e_{j−1} gives such a factor.
Base 4: (b−1)/2 = 3/2, F_4(n) = Π_{j≥1}cos²(πx/4^j) with x = 3n/2. For n even, x ∈ ℤ, x = Σ f_i4^i with f_i ∈ {−1,0,1,2} (a complete residue system mod 4, so a unique finite expansion exists). Then x/4^j ≡ y_j := Σ_{i<j} f_i4^{i−j} (mod 1), and if f_{j−1} ≠ 0 then ‖y_j‖ ≥ 1/4 − Σ_{k≥2}2·4^{−k} = 1/4 − 1/6 = 1/12, whence cos²(πy_j) ≤ cos²(π/12) < 0.934. For n odd, x = x' + 1/2 with x' ∈ ℤ expanded as before, and y_j shifts by 4^{−j}/2: for j = 1, y_1 = (f_0 + 1/2)/4 ∈ {±1/8, ±3/8} (mod 1), factor ≤ cos²(π/8) < 0.854; for j ≥ 2 and f_{j−1} ≠ 0, ‖y_j‖ ≥ 1/12 − 1/32 > 0.052, factor ≤ cos²(0.052π) < 0.974. □

So the L² series is dominated by integers n whose balanced ternary expansion **and** the base-4 expansion of 3n/2 both have few non-zero digits. Such integers correspond to exact solutions of S-unit equations 3·Σ e_i3^i = 2·Σ f_j4^j with few terms.

## 3. Proofs of Propositions 2 and 2′

*Proposition 2.* σ̂(ξ) = ρ̂_S(ξ)ρ̂'_T(λξ) with |ρ̂_S(ξ)| = Π_{j∈S}|cos(π(1−1/p)p^{−j}ξ)|, |ρ̂'_T(η)| = Π_{j∈T}|cos(π(1−1/q)q^{−j}η)|. Take ξ_n = p^n/(1 − 1/p). For j ≤ n the factor is |cos(πp^{n−j})| = 1, and for j > n it is |cos(πp^{−(j−n)})|; hence |ρ̂_S(ξ_n)| ≥ Π_{i≥1}|cos(πp^{−i})| = c_p, which is positive because p ≥ 3 gives p^{−i} ≤ 1/3 and Σ_i p^{−2i} < ∞. Also |ρ̂'_T(η)| ≥ |μ̂_{1/q}(η)|, since ρ̂'_T is a product over a subset of the factors of μ̂_{1/q}, each of modulus ≤ 1. Therefore c_p|μ̂_{1/q}(λξ_n)| ≤ |σ̂(ξ_n)| ≤ C|ξ_n|^{−α} = C(1 − 1/p)^{α}p^{−αn}. □

*Remark (what this means).* |μ̂_{1/q}(x)| = Π_{j≥0}|cos(π(1−1/q)q^{−j}x)| is ≥ c^{(number of "non-trivial" base-q positions of (1−1/q)x)} up to the effect of positions where (1−1/q)xq^{−j} is close to 1/2 mod 1. Exponential decay along x_n = λp^n/(1−1/p) for λ = 1, p = 3, q = 4, i.e. along x_n = (3/2)3^n, says that the base-4 expansions of (9/8)3^n are non-trivial at a positive proportion of their ≈ 0.79n positions. Statements of this type ("the base-q digits of p^n are not mostly 0 and q−1") are open for every pair of multiplicatively independent integers; the best known lower bounds for the number of non-zero base-q digits of p^n are of order log n/log log n (Stewart, J. Reine Angew. Math. 319 (1980) 63–72; see also the survey remarks in Bugeaud, "On the digital representation of integers with bounded prime factors"), while linear growth is conjectural. Shmerkin's route therefore cannot be completed with present knowledge, for any choice of digit splitting.

*Proposition 2′.* Split the digit positions of μ_{1/3} into those ≡ 0 mod 9 and the others: μ_{1/3} = ρ_1 ∗ ρ_2, where ρ_2 is the law of (2/3)Σ_iω_{9i}3^{−9i} (this is the ρ_2 of the statement) and ρ_1 the law of the remaining part of (2/3)Σ_jω_j3^{−j}. Likewise μ_{1/4} = ρ'_1 ∗ ρ'_2 with ρ'_2 the law of (3/4)Σ_iω_{9i}4^{−9i}. Then μ_{1/3} ∗ μ_{1/4} = (ρ_1 ∗ ρ'_1) ∗ (ρ_2 ∗ ρ'_2).
ρ_1 is the uniform self-similar measure of the homogeneous IFS {x ↦ 3^{−9}x + (2/3)Σ_{j=1}^{8} ω_j3^{−j} : (ω_1,…,ω_8) ∈ {0,1}^8} (2^8 maps of ratio 3^{−9}, uniform weights), because (2/3)Σ_{j≢0 (9)}ω_j3^{−j} = Σ_{i≥0}3^{−9i}·(2/3)Σ_{r=1}^{8}ω_{9i+r}3^{−r}. Strong separation: the attractor lies in [0, 1/3], so the first-level images lie in t_ω + [0, 3^{−10}] with t_ω = (2/3)Σ_{r=1}^{8}ω_r3^{−r}; two distinct t_ω first differing at position r ≤ 8 differ by at least (2/3)(3^{−r} − Σ_{s>r}3^{−s}) = 3^{−r}/3 ≥ 3^{−9} > 3^{−10}. Its similarity dimension is 8 log 2/(9 log 3) = (8/9)d_3. Likewise ρ'_1 (2^8 maps of ratio 4^{−9}; attractor in [0, 1/4], images of length ≤ 4^{−10}, translations (3/4)Σ_{r≤8}ω_r4^{−r} pairwise at distance ≥ (3/4)(4^{−r} − Σ_{s>r}4^{−s}) = 4^{−r}/2 ≥ 4^{−8}/2; dimension (8/9)d_4). Since log 3^9/log 4^9 ∉ ℚ, [Shm14, Theorem 3.2] (for all r ≠ 0, here r = 1) gives dim_2(ρ_1 ∗ ρ'_1) = min(1, (8/9)(d_3 + d_4)) = 1, because (8/9)(0.63093 + 0.5) = 1.0053 > 1. By hypothesis ρ_2 ∗ ρ'_2 ∈ 𝒟, and [Shm14, Lemma 2.1(1)] gives an L² density for (ρ_2 ∗ ρ'_2) ∗ (ρ_1 ∗ ρ'_1) = μ_{1/3} ∗ μ_{1/4}. The parenthetical rescaling statement: ρ_2 is the image of μ_{3^{−9}} under x ↦ c_1x, c_1 = (2/3)/(1 − 3^{−9}), and ρ'_2 the image of μ_{4^{−9}} under x ↦ c_2x, c_2 = (3/4)/(1 − 4^{−9}); so ρ_2 ∗ ρ'_2 is the image under x ↦ c_1x of μ_{3^{−9}} ∗ (μ_{4^{−9}} ∘ S_{c_2/c_1}^{−1}). □

## 4. Proof of Proposition 3

(i) [NPS, Theorem 4.1]: if 0 < a < b < 1/2, log b/log a ∉ ℚ and 1/a, 1/b are Pisot, then ν^λ_{a,b} is singular for a dense G_δ set of λ ∈ (0,∞) (the set constructed is one where ν̂ does not tend to 0). Integers ≥ 3 are Pisot; apply with {a, b} = {1/p, 1/q} (and S_λ ↔ S_{1/λ} by scaling if the order is reversed).
(ii) For integers this is [Bra26, Theorem 1] and [An26, Theorem 3.2] (unrefereed; the short proof is reproduced and checked on the N190 sheet: for a dense G_δ set of t there are n_j, m_j → ∞ with tp^{n_j} − q^{m_j} → 0, and then p^{n_j}(A + tB) avoids a fixed interval mod 1 because A + B ⊂ [0, 1/(p−1) + 1/(q−1)] has length < 1). For (3,4) the conclusion also follows from the refereed theorem of Tsoukalas et al. (Science 394 (2026)) as derived in `catalog/recheck/sweep2_G.md`.
(iii) For a finite measure ν, ‖ν‖_{L²} = sup_φ |∫φ dν| over φ ∈ C_c^∞ with ‖φ‖_{L²} ≤ 1 (value +∞ if ν has no L² density). For fixed φ, λ ↦ ∫φ dν^λ = ∫∫φ(x + λy)dμ_{1/p}(x)dμ_{1/q}(y) is continuous. A supremum of continuous functions is lower semicontinuous.
Consequences: {λ : ‖ν^λ‖ ≤ M} is closed; if it contained a neighbourhood V of λ_0, then V would contain a point of the dense set in (i), where ν^λ is singular and ‖ν^λ‖ = ∞. The statement about null sum sets is (ii). □

*Meaning.* Any proof at λ = 1 must use a property of λ = 1 (or of algebraic λ) that fails on a dense G_δ set. The NPS singular parameters are Liouville-like with respect to {q^m/p^n}; for algebraic λ, Baker's theorem gives |log λ + n log p − m log q| ≥ max(n,m)^{−C(λ)}, and Nguyen's theorem (arXiv:2604.18875, Thm 1.6; see the sweep) gives ν̂^λ(ξ) → 0, which excludes the NPS mechanism. Singularity at an algebraic λ would need a different mechanism; absolute continuity needs a quantitative use of such Diophantine information.

## 5. Proof of Proposition 4

3^kC_3 = {Σ_{i=1}^{k} ε_i3^{k−i}} + {Σ_{i>k} ε_i3^{k−i}} = A_k + C_3 and 4^mC_4 = B_m + C_4. Hence
 3^k(C_3 + (4^m/3^k)C_4) = 3^kC_3 + 4^mC_4 = (A_k + B_m) + (C_3 + C_4).
A_k + B_m ⊂ ℤ and C_3 + C_4 ⊂ [0, 1/2 + 1/3] = [0, 5/6], so the translates s + (C_3 + C_4), s ∈ A_k + B_m, are pairwise disjoint. Taking Lebesgue measure: 3^k·Leb(C_3 + (4^m/3^k)C_4) = #(A_k + B_m)·Leb(C_3 + C_4). Finally C_{1/3} = {(2/3)Σ_{j≥0}ω_j3^{−j}} = 2C_3 and C_{1/4} = 3C_4, so g(τ) = Leb(C_3 + τC_4) = (1/2)Leb(C_{1/3} + (2τ/3)C_{1/4}). □

*Scope.* For λ = 1 the analogous computation gives 3^k(C_{1/3} + (4^m/3^k)C_{1/4}) = (2A_k + 3B_m) + (C_{1/3} + C_{1/4}) with C_{1/3} + C_{1/4} ⊂ [0, 2], so the integer translates may overlap and only the inequality Leb ≤ 3^{−k}#(2A_k + 3B_m)·Leb(C_{1/3} + C_{1/4}) holds. The orbit of λ = 1 under λ ↦ 3^{±1}λ, 4^{±1}λ (which preserves positivity of the measure) is 3^ℤ4^ℤ and does not meet (2/3)3^ℤ4^ℤ.

*Remark.* The inclusion "⊂" behind this identity was used in the sweep to show inf g = 0 from the theorem that A + B has lower density 0 (Erdős problem 125). The identity shows that the two questions are tied quantitatively: if Leb(C_3 + C_4) > 0, the density of A_k + B_m in [0, 3^k] equals g(4^m/3^k)/g(1), so the counting function of A + B at scale 3^k is governed by the function g at the phase 4^m/3^k; and since g = 0 on a dense G_δ and is upper semicontinuous, A_k + B_m has density → 0 along every sequence (k,m) with 4^m/3^k converging to a point of that G_δ.

## 6. Why the same-base method (Jiang–Xi) does not transfer to two bases

Jiang–Xi (arXiv:2612.30267, Theorem 1.2; proof in §§2–3) prove: for a non-collinear planar digit set in base b with weights p_ij and a real algebraic irrational a, the projection x + ay has an L² density iff Σp_ij² < 1/b. Frequencies are encoded by integer pairs (P, Q) ≈ (ξ, aξ) in a strip |Q − aP| ≤ H_0, written column by column in base b. Three ingredients:

(a) **Strip estimate** (their Lemma 2.1): Σ over strip pairs of length L of e^{−E_L} ≤ C_ε e^{εL}, from Shmerkin's L^q theorem applied to an auxiliary self-similar measure with weights ∝ e^{−E_m(w)} on blocks. *Two bases:* the auxiliary object becomes the convolution of a base-p^m and a base-q^{m'} self-similar measure, and Shmerkin's L^q theorem for convolutions of homogeneous self-similar measures with irrational log-ratio (uniform in the scaling) should give the analogous ε-loss estimate, because d_p + d_q > 1 leaves room for the tilt (τ, β) exactly as Σp_ij² < 1/b does. Not checked in detail; recorded as "expected" (this is the bulk part of ML-J).

(b) **Subspace step** (their Lemma 3.2): among strip words of length 4R with first column active, the last 3R columns contain at least m active columns once R ≥ R_0(m). The proof applies the S-adic Subspace theorem to X = (b^{3R}p, b^{3R}q, b^{e_1}, …, b^{e_s}) with the fixed linear form X_2 − aX_1 + Σ ℓ(d_i)X_{2+i} at infinity; the product of the forms over S is ≤ Hb^{−2R} < ‖X‖^{−1/3}. *Two bases:* the prefix of a frequency is a pair (P', Q') = (top 4R digits of ξ in base p, top 4R' digits of λξ in base q). It lies in a strip |Q' − κλP'| ≤ C whose slope κ = p^{a}/q^{b} (a, b = numbers of discarded lower digits) depends on ξ and runs through a dense subset of a compact interval. The Subspace theorem needs fixed linear forms. Absorbing κ into the variables (X_1 = p^{a+3R}P_0, X_2 = q^{b+3R'}Q_0, …) makes the forms fixed but raises the height of X from ≈ p^{4R} to ≈ ξ, while the gain stays ≈ p^{−2R}: the hypothesis "product < ‖X‖^{−δ}" fails as soon as ξ ≥ p^{2R/δ}. Working in ℤ[1/(pq)] instead (X_2 = p^{−a}q^{b+3R'}Q_0) restores the product bound ≲ p^{−2R} but the S-height of X then includes |X_2|_p = p^{a}, with the same effect. So the window lemma is not obtained, and with it the bound log n = o(k) (number of active digits) is lost. (For λ = 1 and integer frequencies the window lemma would in particular give #nz_p(n) + #nz_q(n) = ω(log log n) for all n, an (ineffective) improvement of Stewart's bound that we could not establish.)

(c) **Entropy decoupling by random shifts** (their Proposition 3.1, proof of (3.1)): R independent copies of a sparse block are shifted by random numbers u_h of positions and added; ℓ is linear and a shift by u positions is the common dilation by b^{u} of both coordinates, so the sum stays in a strip of width ≤ RM and the strip estimate can be applied once for R copies, beating the ε-loss. *Two bases:* a shift by u positions in base p and u' positions in base q multiplies (P, Q) by (p^u, q^{u'}); since p^u ≠ q^{u'}, the residual q^{u'}Q − λp^{u}P = q^{u'}(Q − λP) + λP(q^{u'} − p^u) is of size ≈ |P|·|1 − p^u/q^{u'}|, which is unbounded even for the best near-coincidences p^u ≈ q^{u'} (Baker: |1 − p^u/q^{u'}| ≥ u^{−C}). Shifts restricted to exact coincidences do not exist, and shifts with |1 − p^u/q^{u'}| ≤ p^{−F} (needed for blocks of length F) have density ≈ p^{−F}, far too sparse for the averaging. Without decoupling, the sparse regime (k = o(n) active digits) is not controlled.

The common theme: everything in Jiang–Xi rests on the common dilation b of both coordinates; in two bases the relative scale is an irrational rotation (the phase log κ), which is harmless for ε-loss statements (uniformity in the phase, Shmerkin/NPS) but destroys the two mechanisms that remove the loss.

## 7. The smallest missing lemmas

Fix (p, q) = (3, 4) (the general case is the same). For a real x > 0 and an integer base B ≥ 3, call i ≥ 1 a *bad position* of x if ‖xB^{−i}‖ ≥ 1/(2B), and let β_B(x) be the number of bad positions with B^{i} ≤ 2x.

**ML-S (no doubly structured frequencies).** There are γ > 0 and ξ_0 such that every ξ ≥ ξ_0 satisfies β_{3^9}((2/3)ξ) + β_{4^9}((3/4)ξ) ≥ γ log ξ.

ML-S implies that ρ_2 ∗ ρ'_2 of Proposition 2′ has power Fourier decay: |ρ̂_2(ξ)| = Π_{i≥0}|cos(π(2/3)ξ3^{−9i})| and each bad position i of (2/3)ξ in base B = 3^9 gives a factor ≤ cos(π/(2B)); similarly for ρ'_2 with B = 4^9; so |ρ̂_2(ξ)ρ̂'_2(ξ)| ≤ cos(π/(2·4^9))^{γ log ξ} = ξ^{−γ log(1/cos(π/(2·4^9)))}. Hence μ_{1/3} ∗ μ_{1/4} has an L² density (Proposition 2′). Conversely, at ξ_n = (3/2)3^{9n} the number (2/3)ξ_n = 3^{9n} has no bad position i with 3^{9i} ≤ 2·3^{9n}, so ML-S forces β_{4^9}((9/8)3^{9n}) ≥ γ·9n·log 3: the base-4^9 expansion of (9/8)3^{9n} has ≫ n bad positions, an open problem of "positive proportion of non-trivial digits of powers" type (Proposition 2 and the remark after it). So ML-S is sufficient but at least as hard as a well-known open problem. **Evidence for:** random model (the number of doubly structured ξ ∈ [R, 2R] at resolution 1 is ≈ R^{c(γ)−1} → 0); Senge–Straus and Stewart (finitely many integers with bounded digit sums in two bases). **Evidence against:** none; but the statement is false for Liouville-type scalings λ (NPS), so it must use λ = 1.

**ML-J (summable sparse part; two-base analogue of Jiang–Xi's Proposition 3.1).** There are γ > 0 and C such that, with ν_3(n) = number of non-zero balanced ternary digits of n and ν_4(n) = number of non-zero digits of 3n/2 in the base-4 expansion of Proposition 1,
 Σ_{N = 2^t} Σ_{n ∈ [N, 2N), ν_3(n) + ν_4(n) ≤ γ log N} F_3(n)F_4(n) < ∞.
Together with the **bulk estimate** BE: for every γ > 0 there are η > 0 and C with Σ_{n∈[N,2N), ν_3(n)+ν_4(n) > γ log N} F_3(n)F_4(n) ≤ CN^{−η} — which should follow from Shmerkin's L^q theorem by the tilting argument of Jiang–Xi §2 (ingredient (a) of §6) — ML-J gives Σ_n F_3(n)F_4(n) < ∞, i.e. an L² density (Proposition 1). ML-J does **not** require the absence of doubly sparse integers, only that their weighted contribution is summable; it is implied by ML-S but not conversely. **Evidence for ML-J:** the random model predicts dyadic block sums ≈ N^{1−d_3−d_4} = N^{−0.131}; the numerics of §8 are compatible with slow decay but cannot distinguish it from slow divergence. **Evidence against:** none known. Proving ML-J seems to require either a two-base substitute for the random-shift decoupling or a bound C·A^K, with A below the reciprocal per-digit weight, for the number of integers with K non-zero digits in bases 3 and 4 together (the known bounds are exp(O(K² log K))).

## 8. Numerics (evidence only)

`code_A/l2_blocks.py` computes the dyadic block sums B_t = Σ_{2^t ≤ n < 2^{t+1}} F_3(n)F_4(n) of the series of Proposition 1 for (3,4), λ = 1, with exact integer reduction of the arguments (n mod 3^j, 3n mod 2·4^j) and double precision products. Log: `code_A/l2_blocks_3_4_log.txt`. [numerical] Results so far (t ≤ 26; see the log for the final run):

| t | B_t | partial sum S(2^{t+1}) |
|---|---|---|
| 13 | 1.25e−2 | 0.4176 |
| 15 | 2.82e−2 | 0.4474 |
| 17 | 3.76e−2 | 0.4915 |
| 19 | 1.40e−2 | 0.5122 |
| 21 | 3.62e−3 | 0.5169 |
| 23 | 1.23e−2 | 0.5297 |
| 25 | 1.06e−2 | 0.5427 |
| 14, 16, 18, 20, 22, 24 | 1.5e−3, 6.5e−3, 6.7e−3, 1.1e−3, 4.9e−4, 2.4e−3 | — |

Observations. (1) Odd t carry most of the mass (for odd t the range of 3n/2 starts at 3·4^{(t−1)/2}, a leading-digit effect). (2) Over t = 13…25 the odd-block average decreases by a factor ≈ 2.5, comparable with the random-model factor 2^{−0.131·12} ≈ 0.34, but the fluctuations (factor ≈ 10 between neighbouring odd blocks) are larger than the trend. (3) The largest single terms come from S-unit coincidences, e.g. n = 3^7 = 2187 with F_3F_4 ≈ 1.6·10^{−2}: here 3n/2 = (3^8)/2 and 3^8 − 1 = 2·3280 with 3280 = 303100 in base 4, so both expansions are sparse. (4) The numerics do not decide L² density; they are consistent with convergence at the predicted slow rate and with the presence of sporadic resonances.

## 9. A positive statement at a computable scaling (Theorem C)

**Theorem C.** Let p, q ≥ 3 be multiplicatively independent integers with d_p + d_q > 1 (so (p,q) ∈ {(3,4), (3,5), (3,6)} up to order), and let λ_0 < λ_1 be positive rationals. There is an explicit algorithm computing λ* ∈ [λ_0, λ_1] (nested rational intervals of length 2^{−m}(λ_1 − λ_0)) such that ν^{λ*} = μ_{1/p} ∗ (μ_{1/q} ∘ S_{λ*}^{−1}) has a density in L²(ℝ). In particular Leb(C_{1/p} + λ*C_{1/q}) > 0.

For the source's pair (1/3, 1/4) no explicit or computable λ with Leb(C_{1/3} + λC_{1/4}) > 0 seems to have been known: the thickness product is 1/2 for every λ, robust certificates are impossible (Proposition 3), and the known results are for Lebesgue-almost every λ or outside a zero-dimensional set (Shmerkin–Solomyak). Theorem C does **not** address λ = 1 (see the remark at the end of this section).

**Lemma C1 (digit count).** Let B ≥ 3 be an integer, L ≥ 1, g ≥ 0. For real y ∈ [B^L, B^{L+1}) call i ∈ {2, …, L+1} a bad position of y if ‖yB^{−i}‖ ≥ B^{−2}. The set of y ∈ [B^L, B^{L+1}) with at most g bad positions is contained in a union of at most (2B)^{g+1}·Σ_{j≤g} C(L, j) intervals [N, N+1), N ∈ ℤ, and the integers N can be listed explicitly (from their base-B digits). If y has at least g+1 bad positions then Π_{i≥0}|cos(πyB^{−i})| ≤ cos(π/B²)^{g+1}.

*Proof.* Let y = Σ_{m≤L} y_mB^m be the base-B expansion (not ending with all digits B−1), so N = ⌊y⌋ has digits y_0, …, y_L. For 2 ≤ i ≤ L+1, f := frac(yB^{−i}) = y_{i−1}/B + y_{i−2}/B² + r with 0 ≤ r < B^{−2}. If f < B^{−2} then y_{i−1} = y_{i−2} = 0. If f > 1 − B^{−2}: should y_{i−1} ≤ B−2 then f < (B−2)/B + (B−1)/B² + B^{−2} = 1 − 1/B ≤ 1 − B^{−2}, impossible, so y_{i−1} = B−1; then y_{i−2}/B² + r > (B−1)/B², and r < B^{−2} forces y_{i−2} = B−1. So at a good position i, y_{i−1} = y_{i−2} ∈ {0, B−1}. Link the digit indices i−1 and i−2 for every good i: each connected component with at least one link is a block of consecutive indices with a common value in {0, B−1} (2 choices), and there are at most (number of maximal runs of good positions) ≤ g+1 such blocks. A digit index m is in no link iff neither m+1 nor m+2 is a good position in {2,…,L+1}; then m+2 ∈ Bad ∪ {L+2}, so there are at most g+1 such m, each with B choices. With at most Σ_{j≤g} C(L,j) choices of the bad set, the count follows. For the last claim, each bad position gives a factor |cos(πyB^{−i})| = cos(π‖yB^{−i}‖) ≤ cos(π/B²), and the remaining factors are ≤ 1. □

*Proof of Theorem C.* (1) *Splitting.* Fix an integer k ≥ 2 with (1 − 1/k)(d_p + d_q) > 1 (k = 9 for (3,4), k = 18 for (3,5), k = 58 for (3,6)). Split μ_{1/p} = ρ_1 ∗ ρ_2 and μ_{1/q} = ρ'_1 ∗ ρ'_2, ρ_2, ρ'_2 = the digits at positions ≡ 0 (mod k), as in Proposition 2′. Then ν^λ = (ρ_1 ∗ (ρ'_1 ∘ S_λ^{−1})) ∗ (ρ_2 ∗ (ρ'_2 ∘ S_λ^{−1})). ρ_1 is the uniform self-similar measure of {x ↦ p^{−k}x + t_ω : ω ∈ {0,1}^{k−1}}, t_ω = (1−1/p)Σ_{r=1}^{k−1}ω_rp^{−r} (2^{k−1} maps); its attractor lies in [0, 1/p], so the first-level images have length ≤ p^{−k−1}, while two translations first differing at position r ≤ k−1 differ by ≥ (1−1/p)(p^{−r} − Σ_{s>r}p^{−s}) = p^{−r}(p−2)/p ≥ p^{−k}(p−2) > p^{−k−1}: the strong separation condition holds. Its similarity dimension is (k−1)log 2/(k log p) = (1−1/k)d_p. The same holds for ρ'_1 with q. By [Shm14, Theorem 3.2], dim_2(ρ_1 ∗ (ρ'_1 ∘ S_λ^{−1})) = 1 for every λ ≠ 0.
(2) *Decay of σ_λ = ρ_2 ∗ (ρ'_2 ∘ S_λ^{−1}) outside a small set.* Put P = p^k, Q = q^k, c = 1 − 1/p, c' = 1 − 1/q (both ≥ 2/3). Then |ρ̂_2(ξ)| = Π_{i≥0}|cos(πcξP^{−i})| and |ρ̂'_2(η)| = Π_{i≥0}|cos(πc'ηQ^{−i})|. Fix γ = 1/100 and g_L = ⌊γL⌋. For L ≥ 2 let 𝒩_L be the explicit list of Lemma C1 for B = P, g = g_L, and 𝒩'_{L'} the list for B = Q, g = g_{L'}. For N ∈ 𝒩_L let I_N = [N/c, (N+1)/c); for N' ∈ 𝒩'_{L'} let J_{N'} = [N'/c', (N'+1)/c'). Let 𝓛'(L) be the set of L' ≥ 2 with [Q^{L'}, Q^{L'+1}) ∩ [c'λ_0P^L/c, c'λ_1(P^{L+1}+1)/c) ≠ ∅; #𝓛'(L) ≤ r_0 := ⌈log_Q(λ_1(P+1)/λ_0)⌉ + 2. Define the explicit finite union of intervals
 B̃_L = ∪_{N∈𝒩_L} ∪_{L'∈𝓛'(L)} ∪_{N'∈𝒩'_{L'}} [inf J_{N'}/sup I_N, sup J_{N'}/inf I_N] ∩ [λ_0, λ_1].
*Claim:* if λ ∈ [λ_0, λ_1] ∖ ∪_{L≥L_0} B̃_L, then σ_λ ∈ 𝒟. Indeed, let ξ ≥ P^{L_0}/c and L with cξ ∈ [P^L, P^{L+1}). If cξ has ≥ g_L + 1 bad positions (base P), Lemma C1 gives |ρ̂_2(ξ)| ≤ cos(π/P²)^{γL}. Otherwise cξ ∈ [N, N+1) for some N ∈ 𝒩_L, i.e. ξ ∈ I_N; let L' with c'λξ ∈ [Q^{L'}, Q^{L'+1}), so L' ∈ 𝓛'(L). If c'λξ had ≤ g_{L'} bad positions (base Q), then λξ ∈ J_{N'} for some N' ∈ 𝒩'_{L'}, and λ = (λξ)/ξ ∈ [inf J_{N'}/sup I_N, sup J_{N'}/inf I_N], i.e. λ ∈ B̃_L, excluded. So |ρ̂'_2(λξ)| ≤ cos(π/Q²)^{γL'}. In both cases |σ̂_λ(ξ)| ≤ C|ξ|^{−α} with α = γ·min(log(1/cos(π/P²))/log P, log(1/cos(π/Q²))/log Q)/2 > 0 (using L ≥ log_P(cξ) − 1 and L' ≥ log_Q(c'λ_0ξ) − 1).
(3) *Measure.* Each interval in B̃_L has length ≤ |J|/inf I + (sup J/sup I)|I|/inf I ≤ (3/2)(λ_1 + 2)P^{−L}, because |I|, |J| ≤ 3/2, inf I ≥ P^L, and nonempty intersection with [λ_0, λ_1] gives sup J ≤ λ_1 sup I + 3/2. By Lemma C1 and Σ_{j≤γL}C(L,j) ≤ e^{Lh(γ)} (h(γ) = −γlog γ − (1−γ)log(1−γ) = 0.0560… for γ = 0.01),
 Leb(B̃_L) ≤ (2P)^{γL+1}e^{Lh(γ)}·r_0·max_{L'∈𝓛'(L)}(2Q)^{γL'+1}e^{L'h(γ)}·(3/2)(λ_1+2)P^{−L}.
Since Q^{L'} ≤ c'λ_1(P^{L+1}+1)/c gives L' ≤ L log P/log Q + C_1, the right side is ≤ C_2·exp(−L[log P − γ log(2P) − h(γ) − (log P/log Q)(γ log(2Q) + h(γ))]) and the bracket is positive: for γ = 0.01 it equals 9.8875 − 0.1058 − 0.0560 − 0.7925·(0.1317 + 0.0560) = 9.577 for (3,4) with k = 9, about 19.27 for (3,5) with k = 18, and about 62.3 for (3,6) with k = 58. So Σ_{L≥L_0}Leb(B̃_L) → 0 as L_0 → ∞, with an explicit tail bound τ̄(L) ≥ Σ_{L'' > L}Leb(B̃_{L''}).
(4) *Selection.* Choose L_0 (explicitly, as the least integer with 2·τ̄(L_0 − 1) ≤ (λ_1 − λ_0)/8) and run the bisection of Target 2 (§4.1 there) on J_0 = [λ_0, λ_1] with the open set U = ∪_{L≥L_0} 2B̃_L (doubled intervals), its truncations U_L = ∪_{L_0≤L''≤L} 2B̃_{L''} and the tail bound 2τ̄(L). Proposition 4 of Target 2, whose proof uses only these three properties (U open, Leb(J_0 ∩ U) ≤ |J_0|/8, Leb(U ∖ U_L) ≤ 2τ̄(L) with τ̄ explicit and → 0), gives a computable λ* ∉ U. By the Claim in (2), σ_{λ*} ∈ 𝒟; by (1) and [Shm14, Lemma 2.1(1)], ν^{λ*} has an L² density. □

*Remark (λ = 1).* Take [λ_0, λ_1] = [1, 2] and the rule "left half on ties". If the algorithm never leaves the left endpoint, then λ* = 1, hence 1 ∉ U by Proposition 4 of Target 2, and Theorem C would prove that μ_{1/p} ∗ μ_{1/q} has an L² density. (Conversely 1 ∉ U does not force λ* = 1, since intervals of U may accumulate at 1 from the right.) Whether 1 ∈ U is a question about frequencies ξ that are simultaneously structured in base p^k (for (1−1/p)ξ) and in base q^k (for (1−1/q)ξ), i.e. an instance of ML-S; it is not decided by any finite run of the algorithm. Theorem C is therefore not a statement about λ = 1. It does give a sufficient condition for the source's question at λ = 1: that the point 1 avoid the explicit open set U (of measure < (λ_1−λ_0)/8), roughly: that no frequency ξ ≥ P^{L_0}/c is simultaneously structured in the two bases in the sense of Lemma C1 (the doubling of the intervals adds a margin).

## 10. Bearing on the sheets

N189: no change of status. The obstruction sharpens the remark of the source ("Theorem 4.1 precludes using the ideas in the proof of Theorem 1.1"): besides the ideas of Theorem 1.1, Shmerkin's Fourier-decay route is blocked by a digit problem (Proposition 2), robust methods are excluded (Proposition 3), and the only method that works at prescribed algebraic directions breaks at two identified points (§6). Theorem C gives, for the source's own pair (1/3,1/4) (and (1/3,1/5), (1/3,1/6)), absolute continuity with L² density and positive Lebesgue measure of C_{1/3} + λ*C_{1/4} at a computable scaling λ* in any prescribed interval; for N190(a) this is the first concrete λ of this kind that we know of for this pair, but the sheet's question (λ = 1) is untouched. Proposition 4 records an exact identity linking the scalings λ ∈ (2/3)4^ℤ3^ℤ with Erdős problem 125.

## 11. Literature

*Read:* [NPS] (Thm 1.1, Thm 4.1, §5); [Shm14] (Lemma 2.1, Thm 1.3, Thm 3.2); Jiang–Xi, arXiv:2612.30267 v1 (Introduction, §§2–3 in detail: Lemma 2.1, Proposition 3.1, Lemmas 3.2–3.3); the N189 and N190 sheets and `catalog/recheck/sweep2_G.md` (N189, N190, leads 6–9); Bandi, arXiv:2606.27034 (main estimates); Stewart 1980 (statement, via Bugeaud's survey and Radcliffe's note); Pethő–Ziegler type multi-base digit results (Publ. Math. Debrecen 90 (2017) 181–194, statement).
*Searched:* digits in two bases (lower bounds, Subspace improvements), Fourier coefficients of Cantor measures along geometric sequences, absolute continuity of convolutions of Pisot Cantor measures (2024–2026).
*Verdict:* Target 1: OPEN (no solution found in the literature; the sheet's openness statement stands). Propositions 1, 3: elementary/known ingredients, recorded for completeness. Proposition 2 and the transfer analysis of §6: NEW AS FAR AS WE CAN TELL (as explicit statements). Proposition 4: NEW AS FAR AS WE CAN TELL as an identity (the inclusion is in the project's sweep). Theorem C: NEW AS FAR AS WE CAN TELL; the method is the Erdős–Kahane argument in the parameter λ as in Shmerkin–Solomyak (Trans. Amer. Math. Soc. 368 (2016) 5125–5151) combined with Shmerkin's convolution lemma, made explicit and followed by the bisection of Target 2; the novelty is only the computability of λ*.

## 12. What an auditor should check

1. Proposition 1: the Parseval argument on ℝ/2ℤ (support in [0,2], no atoms at the endpoints) and the digit bounds (especially n odd in base 4).
2. Proposition 2: c_p > 0 and the inequality |ρ̂'_T| ≥ |μ̂_{1/q}|.
3. Proposition 2′: hypotheses of [Shm14, Thm 3.2] for the sub-systems (strong separation, uniform weights); the arithmetic (8/9)(d_3 + d_4) > 1.
4. Proposition 3(iii): lower semicontinuity.
5. Proposition 4: disjointness of the translates (C_3 + C_4 ⊂ [0, 5/6]).
6. §6: whether the two failure points are genuine (could a different choice of variables rescue the Subspace step? could shifts by near-coincidences p^u ≈ q^{u'} suffice?).
7. Theorem C: Lemma C1 (threshold B^{−2}, the run structure and the count (2B)^{g+1}ΣC(L,j)); the covering claim in step (2) (every ξ in a P-structured interval and λξ in a Q-structured interval give λ in one of the listed intervals); the length bound (3/2)(λ_1+2)P^{−L}; the exponent bracket; the reuse of Proposition 4 of Target 2.

The proofs in this section were generated using Grok Bot using Grok Build.
