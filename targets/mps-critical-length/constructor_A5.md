Curated by Paata Ivanisvili

# N138 at the critical length, fifth report: one lattice coset, short or sparse defect blocks, and boundedly many long runs in other cosets

- Problem N138, target mps-critical-length. Uses Theorem 13 of `constructor_A4.md` (md5 f4eebe4dd6f988dcd1339a1b99f41c3f) and its proof;
  Theorem 18 also uses Corollary E of the paper (lattice runs are protected, constant 260.1) and Ingham's max|a_j| ≤ 2∫_I|f|.
- Written 22 December 2026, times in the last line of this header. **Status: PARTIAL for N138. Theorems 16, 18 and Corollaries 17, 19 proved
  [own check only, not audited].** It contains Corollary 14 of constructor_A4.md and, for length 1, Corollaries 10 and 12 of
  constructor_A3.md (now without Kahane's theorem).
- Time: Theorem 16 written 03:45 PT, Theorem 18 added 04:10 PT, re-read 04:11 PT, 22 December 2026.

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

> **Theorem 18 (plus boundedly many long runs in other cosets).** For K, K' ∈ N and 0 < η ≤ 1 there is c(K, K', η) > 0 with the following
> property. Let Λ be finite and 1-separated, θ ∈ R, and Λ = Λ₀ ∪ R' (disjoint), where R' is a union of at most K' lattice runs of Λ (sets
> of consecutive elements of Λ in one coset of Z) that do not meet θ+Z, and suppose that any K+1 consecutive elements of Λ₀, none of
> which lies in θ+Z, span at least K+η. Then ∫_{-1/2}^{1/2}|Σ_ja_je(λ_jt)|dt ≥ c(K, K', η) Σ_j|a_j|/j for all a ∈ C^N.
>
> **Corollary 19.** For all K, K' ∈ N and 0 < η ≤ 1 there is ρ₀ > 0 such that for every 1-separated Λ which admits a ≠ 0 with
> ∫_I|f| ≤ ρ₀Σ|a_j|/j the following holds: for every θ ∈ R and every union R' of at most K' lattice runs of Λ outside θ+Z, the set Λ∖R'
> contains K+1 consecutive elements outside θ+Z with span < K+η. (Contrapositive of Theorem 18.)

Theorem 18 contains Theorem 16 (R' = ∅) and Corollary 12 of constructor_A3.md (θ chosen with Λ₀∩(θ+Z) = ∅).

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

## 3. Proof of Theorem 18

**3.1 The dual function.** Translate so that θ = 0; then R'∩Z = ∅. Let R = Λ₀∩Z, S = Λ₀∖Z, and let r denote the rank in Λ. By Section 2
applied to Λ₀, (M1)–(M3) hold for S and R with K₁, K₂, K₃ depending on K, η only. The proof of Theorem 13 (constructor_A4.md, Section 2) works for
Λ₀ with the ranks of Λ: ranks enter only through |R_q|, |S_q| ≤ 2^q and λ-λ' ≥ r(λ)-r(λ') for λ > λ' in Λ. So we have
F = F_R - F_{b'} + F_{b''} with |F| ≤ M and |F^♯(λ) - ū_λ/r(λ)| ≤ 1/(2r(λ)) for λ ∈ Λ₀. Here M and the parameters ε, η', η'' depend on K, η only;
C below denotes such constants. We now estimate F^♯(y) for y ∈ R', with 2^q ≤ r(y) < 2^{q+1} and d_y := dist(y, R) ≥ 1.

**3.2 The lattice part.**  |F_R^♯(y)| ≤ C(1 + log⁺(r(y)/d_y))/r(y).                                                                     (3.1)
Write F_R = ΣU_l, U_l = f_lG_l, as in constructor_A4.md, Section 2.3. The blocks l ≤ q-2 contribute at most 2e/(π2^qε): this part of the proof of
(2.6) there is pointwise and holds for every non-integer y ∈ Λ. For l ≥ q-1, U_l^♯(y) = Ĝ_l(0)f_l^♯(y) + Σ_{s≥1}Ĝ_l(s)f_l^♯(y+s), and by (2.1)
there the second part is ≤ ‖G_l-1‖√2‖f_l‖ ≤ √2κε2^{-l}. The first part is at most Σ_{n∈R_l}1/(πr(n)|y-n|), and we sum over n ∈ R with
r(n) ≥ 2^{q-1} ≥ r(y)/4. For |n-y| ≤ r(y), 1/r(n) ≤ 4/r(y), and the integers at distances between d_y and r(y) give
Σ1/|y-n| ≤ 2(1+log⁺(r(y)/d_y)). For n > y+r(y), put j = r(n)-r(y) ≥ 1; then |n-y| ≥ max(j, r(y)) and r(n) ≥ max(j, r(y)), so these n give at most
Σ_{j≤r(y)}r(y)^{-2} + Σ_{j>r(y)}j^{-2} ≤ 2/r(y). For n < y-r(y) there are at most r(y) terms, each ≤ 4/r(y)². This proves (3.1).

**3.3 The defect part.** By (2.8) of constructor_A4.md with y in place of λ, the terms with s ≥ 1 of F_{b'}^♯(y) and F_{b''}^♯(y) are ≤ C/r(y), as
in the proof of Lemma 2.2 there (it uses only y ∈ Λ, (2.1) for the points y+s, and Lemma 2.1(ii)). The terms with s = 0 are at most
C₁Σ_{λ∈S}|b_λ|(1+(y-λ)²)^{-1}. For b'' (|b''_λ| = 1/r(λ)) this is ≤ C/r(y): if r(λ) ≥ r(y)/2 use 1/r(λ) ≤ 2/r(y); if r(λ) < r(y)/2, then
y-λ ≥ r(y)-r(λ) ≥ r(y)/2, and these λ give at most 4r(y)^{-2}(1+log r(y)) ≤ 4/r(y). For b' = (t_λ) it is
E_y := C₁Σ_{λ∈S}|t_λ|(1+(y-λ)²)^{-1}. So
  |F^♯(y)| ≤ C(1+log⁺(r(y)/d_y))/r(y) + E_y   (y ∈ R').                                                                              (3.2)

**3.4 Sums over one run.** Let B' = {y_0 < … < y_L} be one of the lattice runs in R'. Its elements are consecutive in Λ, so r(y_j) = r_0+j, and
all points of Λ₀ lie outside [y_0, y_L]. *(a)* Σ_{y∈B'}E_y ≤ C. For λ ∈ S let D_λ ≥ 1 be its distance to [y_0, y_L]; then
Σ_{y∈B'}(1+(y-λ)²)^{-1} ≤ 2/D_λ, and by (2.6) of constructor_A4.md and Σ_{λ∈S}D_λ^{-2} ≤ π²/3 (S is 1-separated),
Σ_{y∈B'}E_y ≤ 2C₁Σ_q(Σ_{λ∈S_q}|t_λ|²)^{1/2}(Σ_{λ∈S}D_λ^{-2})^{1/2} ≤ CΣ_q2^{-q/2} ≤ C.
*(b)* Σ_{y∈B'}log⁺(r(y)/d_y)/r(y) ≤ C. Here d_{y_j} ≥ max(1, min(j, L-j)). For j ≤ L/2: the terms 1 ≤ j ≤ r_0 are ≤ r_0^{-1}log(2r_0/j), with sum
≤ 1+log 2; the term j = 0 is ≤ 1; for j > r_0, log(1+r_0/j)/(r_0+j) ≤ r_0/j², with sum ≤ 1. For j > L/2 put i = L-j and ρ = r_0+L/2 ≥ i; then
ρ ≤ r(y_j) ≤ 2ρ, the terms are ≤ ρ^{-1}log(2ρ/max(1, i)), and their sum over 0 ≤ i ≤ ρ is ≤ ρ^{-1}(log 2ρ + ρ(1+log 2)) ≤ C.

**3.5 Conclusion.** Let f = Σa_je(λ_j·) and A = ∫_I|f|. By Ingham max_j|a_j| ≤ 2A, and by Corollary E of the paper Σ_{y∈R'}|a_y|/r(y) ≤ 260.1K'A.
Hence, by (3.2) and 3.4, Σ_{y∈R'}|a_y||F^♯(y)| ≤ C·260.1K'A + 2A·K'·C ≤ CK'A, and
  ½Σ_{λ∈Λ₀}|a_λ|/r(λ) ≤ ReΣ_{λ∈Λ₀}a_λF^♯(λ) ≤ |∫_IfF| + Σ_{y∈R'}|a_y||F^♯(y)| ≤ (M + CK')A.
Together with Σ_{y∈R'}|a_y|/r(y) ≤ 260.1K'A this proves the theorem. ∎

*Remark.* Of R' only two properties are used: R' is a union of K' sets of consecutive elements of Λ that do not meet θ+Z, and each of
them satisfies Σ_{y∈B'}|a_y|/r(y) ≤ C_P∫_I|f| for all a. By Corollary I of the paper the slowly drifting runs of that corollary have the
second property (constant 272.68), so they may be used in place of lattice runs if they contain no element of θ+Z.

## 4. Remarks
1. Theorem 16 contains the results for length 1 of constructor_A3.md (Corollary 10, both statements) and of constructor_A4.md
(Corollary 14) in one statement, and its proof does not use Kahane's theorem. For the first statement of Corollary 10 (at most θR_0
points in every closed interval of length R_0) take K = ⌊θR_0⌋ and η = min{1, R_0 - ⌊θR_0⌋} > 0: K+1 points never lie in an interval of
length < R_0, so any K+1 consecutive elements span at least R_0 ≥ K+η; choose θ (the coset) with Λ∩(θ+Z) = ∅.
For lengths T ≠ 1, for the density condition D⁺ < T and for explicit constants, constructor_A3.md is still needed.
2. The remaining open case of N138 (Corollary 17) is exactly the situation in which the functions of Theorem 13 degenerate: long
stretches in at least two cosets, almost consecutive. For the dyadic chains with cosets Z and ½+Z the ℓ² bounds of Theorem 13 are critical
(constructor_A4.md, Section 4).

## 5. Numerics [numerical, evidence only]
`code_A/combined_dual_check.py` runs the matching algorithm and the dual function of Theorem 13 (ε = 0.05, four phase patterns).
Example 1: six integer runs of lengths 10–60, separated by blocks of 25 elements with gap pattern 1, 1, 3/2 and irregular fractional
parts and by single defects (N = 396, |S| = 156): max|D| = 2.8, distance to a spare ≤ 5.8, errors r|F^♯-target| ≤ 0.079, sup|F| ≤ 6.5; without the
correction F_{b'} the error is 2.29. Example 2: no lattice part, gap pattern 1, 1, 1, 1.35 (density 0.92, N = 91): max|D| = 5.0, errors ≤ 0.078,
sup|F| ≤ 5.1. The proof needs errors ≤ 1/2.
`code_A/extra_runs_check.py` (Theorem 18): five integer runs, sparse defect blocks and three long runs in the cosets 0.3, 0.65 and 0.5
(N = 450; F is built for Λ₀ only): errors on Λ₀ ≤ 0.085, sup|F| ≤ 5.5, and r(y)|F^♯(y)| ≤ 2.0 at all points y of the three extra runs.

## 6. Steps an auditor should attack hardest
1. (M2), upper bound: the counting of increments ⌊β_t⌋ - ⌊β_{t-1}⌋ over G steps, and the behaviour of D at block boundaries.
2. (M3), Case 1: the count of elements β' whose image falls in [β, β+ρ].
3. That Theorem 13 is used only through (M1)–(M3) (constants depend on K₁, K₂, K₃ only).
4. Theorem 18: that the proof of Theorem 13 may use the ranks of Λ for the subset Λ₀; the pointwise bound (3.1); and (a), (b) in 3.4
   (they are the place where the number of runs K' enters).

---

## Errata after the audit (added by the recorder, 04:55 PT, 22 December 2026)

The text above is the audited version (md5 b66845eb98998e79deac63a0a33b1a07). Status now: Theorems 16, 18 and Corollaries 17, 19 passed the hostile audit (`audit_hostile_A5.md`) and the blind reconstruction (`blind_reconstruction_A5.md`).

- F1 (citations). The bound Σ_{y∈B'}|a_y|/r(y) ≤ 260.1∫_I|f| for one lattice run inside a 1-separated set with arbitrary other frequencies is **Theorem D** of `paper/mps-inequality`, not Corollary E (header, Section 3.5). In the remark at the end of Section 3 the bound with the constant 272.68 for one slowly twisted segment is **Theorem H**, not Corollary I.
- F2 (wording, Section 3.4). The gaps inside a lattice run are positive integers and may be larger than 1; the proof uses only y_j − y_i ≥ j − i for i < j.
