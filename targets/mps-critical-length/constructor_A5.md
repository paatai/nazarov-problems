Curated by Paata Ivanisvili

# N138 at the critical length, fifth report: one lattice coset with short or sparse defect blocks

- Problem N138, target mps-critical-length. Uses Theorem 13 of `constructor_A4.md` (md5 f4eebe4dd6f988dcd1339a1b99f41c3f) and nothing else.
- Written 22 December 2026, times in the last line of this header. **Status: PARTIAL for N138. Theorem 16 and Corollary 17 proved [own check
  only, not audited].** It contains Corollary 14 of constructor_A4.md and, for length 1, the second statement of Corollary 10 of
  constructor_A3.md (now without Kahane's theorem).
- Time: written 03:45 PT, 22 December 2026.

Notation as in constructor_A4.md: e(x) = e^{2πix}, I = [-1/2, 1/2], f = Σ_ja_je(λ_j·), {β} = β - ⌊β⌋.

## 1. Statements

> **Theorem 16.** For K ∈ N = {1, 2, …} and 0 < η ≤ 1 there is c(K, η) > 0 with the following property. Let Λ = {λ_1 < … < λ_N} be 1-separated and
> θ ∈ R, and suppose that any K+1 consecutive elements λ < … < λ' of Λ, none of which lies in θ+Z, satisfy λ' - λ ≥ K+η. Then
> ∫_{-1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≥ c(K, η) Σ_j|a_j|/j for all a ∈ C^N.

Special cases. (a) If no K+1 consecutive elements avoid θ+Z, the condition is empty: Corollary 14. (b) If θ is chosen with Λ∩(θ+Z) = ∅,
the condition is λ_{k+K} - λ_k ≥ K+η for all k (for instance, one gap ≥ 1+η among any K consecutive gaps). (c) Between them: arbitrarily
many arbitrarily long runs in one coset θ+Z, separated by blocks of other elements which are short, or long but with one gap ≥ 1+η among
any K consecutive gaps of the block.

> **Corollary 17 (structure of near-minimizers).** For all K ∈ N and 0 < η ≤ 1 there is ρ₀ > 0 such that every 1-separated Λ which admits
> a ≠ 0 with ∫_I|f| ≤ ρ₀Σ|a_j|/j contains, for every θ ∈ R, K+1 consecutive elements outside θ+Z whose span is < K+η. So, if C(1) = 0,
> near-minimizing sets contain, for every coset θ+Z, arbitrarily long stretches of almost consecutive elements (all gaps < 1+η) that avoid it.

*Proof.* If for some θ no such K+1 elements exist, Theorem 16 gives ∫_I|f| ≥ c(K, η)Σ|a_j|/j; take ρ₀ < c(K, η). In a stretch of span < K+η
every gap is < 1+η, because all gaps are ≥ 1. ∎

## 2. Proof of Theorem 16

After translation θ = 0. Let R = Λ∩Z, S = Λ∖Z. We verify (M1)–(M3) of Theorem 13. Let B run over the maximal sets of consecutive elements
of Λ outside Z, and let H_B be the set of integers in [⌊min B⌋, ⌈max B⌉]. As in constructor_A4.md, Section 3 (where the size of B is not used),
H_B∩R = ∅, the sets H_B are pairwise disjoint and ordered like the blocks, and |H_B| ≥ |B|+1. Put G = K⌈1/η⌉.

**The matching.** Go through S in increasing order with a state (D, b), D real, b ∈ {0, 1}; at the beginning D = 0. Before the first element of
a block put b := 1 if D ≤ 0 and b := 0 if D > 0. Before every later element β_i of the block (β_{i-1} the previous one):
if b = 1, D ≥ 1 and ⌊β_i⌋ ≥ ⌊β_{i-1}⌋ + 2, put b := 0; if b = 0 and D ≤ -1, put b := 1. Then put m(β_i) := ⌊β_i⌋ + b and
D := D + m(β_i) - β_i.

*(M1), K₁ = 1.* m(β_i) ∈ {⌊β_i⌋, ⌈β_i⌉} ⊂ H_B, so m(S) ⊂ Z∖R and |m(β)-β| < 1. Within a block ⌊β_i⌋ ≥ ⌊β_{i-1}⌋ + 1, and b decreases only
if ⌊β_i⌋ ≥ ⌊β_{i-1}⌋ + 2; so m is strictly increasing in a block, and across blocks because the H_B are disjoint and ordered.

*(M2), K₂ = G+2.* After λ ∈ S has been processed, D = Σ_{μ∈S, μ≤λ}(m(μ)-μ). Each step adds b - {β}, which lies in (0,1) if b = 1 and in (-1,0)
if b = 0. *Lower bound.* D decreases only when b = 0. The value b = 0 is set only when D > 0, and it is changed to 1 before the next element
as soon as D ≤ -1. So D > -2. *Upper bound.* b = 1 is set only when D ≤ 0. While b = 1 and D < 1, one step gives D < 2. Suppose b = 1 and
D ≥ 1 at some element β_i of a block. If the block has G more elements, then β_{i+G} - β_i ≥ (K+η)⌈1/η⌉ ≥ G+1, since any K+1 consecutive
elements of the block have span ≥ K+η. Hence ⌊β_{i+G}⌋ - ⌊β_i⌋ > β_{i+G} - 1 - β_i ≥ G, and one of the G increments ⌊β_t⌋ - ⌊β_{t-1}⌋,
i < t ≤ i+G, is ≥ 2. At this t the bit is set to 0, unless it was set to 0 earlier. So D grows for at most G more steps, D < G+2, and then
it decreases. At the start of a block with D > 0 the bit is 0. Hence -2 < D < G+2 always.

*(M3), K₃ = ρ := (K+1)(K+4)/η.* Let β ∈ B. If n elements of B lie in an interval of length ℓ and n ≥ K+1, then ⌊(n-1)/K⌋(K+η) ≤ ℓ, so
n < K+1+Kℓ/(K+η); this also holds for n ≤ K. *Case 1:* β+ρ ≤ ⌈max B⌉. The interval [β, β+ρ] contains at least ⌊ρ⌋ integers, all in H_B. Those
in m(B) are values m(β') with β' ∈ B∩[β-1, β+ρ+1], so there are fewer than K+1+K(ρ+2)/(K+η) ≤ ρ-1 of them, since ρη/(K+η) ≥ K+4 ≥
K+2+2K/(K+η). So some integer in [β, β+ρ]∩H_B is outside m(B). *Case 2:* β-ρ ≥ ⌊min B⌋: the same with [β-ρ, β]. *Case 3:* otherwise
H_B ⊂ [β-ρ, β+ρ], and |H_B| > |B| = |m(B)| gives an integer of H_B outside m(B). In all cases the integer σ found lies in H_B, hence outside
R and outside m(S) (as m(S)∩H_B = m(B)), and |σ-β| ≤ ρ.

So Theorem 13 applies with K₁ = 1, K₂ = K⌈1/η⌉+2, K₃ = (K+1)(K+4)/η, and these depend on K and η only. ∎

## 3. Remarks
1. Theorem 16 contains the results for length 1 of constructor_A3.md (Corollary 10, both statements) and of constructor_A4.md
(Corollary 14) in one statement, and its proof does not use Kahane's theorem. For the first statement of Corollary 10 (at most θR_0
points in every closed interval of length R_0) take K = ⌊θR_0⌋ and η = min{1, R_0 - ⌊θR_0⌋} > 0: K+1 points never lie in an interval of
length < R_0, so any K+1 consecutive elements span at least R_0 ≥ K+η; choose θ (the coset) with Λ∩(θ+Z) = ∅. For lengths T ≠ 1, for the density condition D⁺ < T and for explicit constants, constructor_A3.md is still needed.
2. The remaining open case of N138 (Corollary 17) is exactly the situation in which the functions of Theorem 13 degenerate: long
stretches in at least two cosets, almost consecutive. For the dyadic chains with cosets Z and ½+Z the ℓ² bounds of Theorem 13 are critical
(constructor_A4.md, Section 4).

## 4. Numerics [numerical, evidence only]
`code_A/combined_dual_check.py` runs the matching algorithm and the dual function of Theorem 13 (ε = 0.05, four phase patterns).
Example 1: six integer runs of lengths 10–60, separated by blocks of 25 elements with gap pattern 1, 1, 3/2 and irregular fractional
parts and by single defects (N = 396, |S| = 156): max|D| = 2.8, distance to a spare ≤ 5.8, errors r|F^♯-target| ≤ 0.079, sup|F| ≤ 6.5; without the
correction F_{b'} the error is 2.29. Example 2: no lattice part, gap pattern 1, 1, 1, 1.35 (density 0.92, N = 91): max|D| = 5.0, errors ≤ 0.078,
sup|F| ≤ 5.1. The proof needs errors ≤ 1/2.

## 5. Steps an auditor should attack hardest
1. (M2), upper bound: the counting of increments ⌊β_t⌋ - ⌊β_{t-1}⌋ over G steps, and the behaviour of D at block boundaries.
2. (M3), Case 1: the count of elements β' whose image falls in [β, β+ρ].
3. That Theorem 13 is used only through (M1)–(M3) (constants depend on K₁, K₂, K₃ only).
