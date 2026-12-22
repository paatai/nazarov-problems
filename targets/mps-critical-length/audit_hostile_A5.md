Curated by Paata Ivanisvili

# Hostile audit A5: `constructor_A5.md` (N138 at the critical length, one lattice coset with short or sparse defect blocks, and boundedly many other runs)

22 December 2026, 04:13–04:23 PT (first version 04:20 PT). Audited: `constructor_A5.md` md5 b66845eb98998e79deac63a0a33b1a07; statements R10, R11 in `blind_statements_A5.md` md5 bebd46c76996d90dd824d06c31fa1e11. No blind reconstruction was opened. Theorem 13 of `constructor_A4.md` is used as verified (`AUDIT.md`, third verdict); I read its proof again for the points that A5 uses.

## 0. Verdicts

| Claim | Verdict |
|---|---|
| Theorem 16 (R10): length 1, all complex a, any K+1 consecutive elements outside θ+ℤ span at least K+η; constant c(K,η) | **VALID** |
| Corollary 17 | **VALID** |
| Theorem 18 (R11): the same for Λ₀, plus at most K' lattice runs of Λ outside θ+ℤ; constant c(K,K',η) | **VALID WITH FIXES** (F1, a citation; no argument changes) |
| Corollary 19 | **VALID** |
| Special cases (a)–(c), Remark 1 (contains Corollary 10 at length 1, Corollary 12 and Corollary 14) | correct |

**Fixes.** F1: the bound Σ_{y∈B'}|a_y|/r(y) ≤ 260.1∫_I|f| for *one run inside a set with arbitrary other frequencies* is Theorem D of `paper/mps-inequality`, not Corollary E (which is about sets that are unions of k runs). In the remark at the end of Section 3 the corresponding statement for one slowly twisted segment is Theorem H, not Corollary I. Both theorems are verified (`targets/mps-inequality/AUDIT.md`).
F2 (wording, optional): in Section 3.4 say that the gaps of a run are integers, possibly larger than 1; only y_j − y_i ≥ j − i is used.

## 1. Theorem 16, line by line

*Setting.* θ = 0, R = Λ∩ℤ, S = Λ∖ℤ, B the maximal sets of consecutive elements outside ℤ. By 1-separation an element n ∈ R below B satisfies n ≤ min B − 1 < ⌊min B⌋, so H_B∩R = ∅, and two sets H_B are separated by an element of R. |H_B| ≥ |B|+1 because ⌈max B⌉−⌊min B⌋ > |B|−1. The size of B plays no role.

*(M1).* In a block ⌊β_i⌋ ≥ ⌊β_{i−1}⌋+1. The bit falls from 1 to 0 only if the increment is at least 2, and then ⌊β_i⌋ > ⌊β_{i−1}⌋+1. So m is strictly increasing. Correct.

*(M2).* Lower bound: a step with b = 0 starts from D > −1, because b is set to 1 before the next element as soon as D ≤ −1, also at the start of a block. So D > −2. Upper bound: let D ≥ 1 for the first time in a stretch with b = 1; then D < 2. If at least G = K⌈1/η⌉ further elements of the block follow, they split into ⌈1/η⌉ groups of K gaps, each of length ≥ K+η, so the span is ≥ G+1 and the integer parts grow by more than G. One of the G increments is ≥ 2, and there b becomes 0. So there are at most G−1 further steps with b = 1 and D < G+1. If the block ends earlier, the next block starts with D > 0, that is, with b = 0. This is the place where the critical length is beaten: the sparse blocks have one free lattice point for at most G elements, and the freedom to use it is what bounds D. Correct.

*(M3).* n elements in an interval of length ℓ: n < K+1+Kℓ/(K+η). With ℓ = ρ+2 the number of image points in [β,β+ρ] is < ρ−1 < ⌊ρ⌋ ≤ number of integers there, because ρη/(K+η) = (K+1)(K+4)/(K+η) ≥ K+4 ≥ K+2+2K/(K+η). Cases 1 to 3 cover everything; in Case 3 H_B ⊂ [β−ρ,β+ρ], and |H_B| > |B|. The point found lies in H_B, hence outside R and outside m(S). Correct.

*Use of Theorem 13.* Its constant depends on K₁, K₂, K₃ only. I checked in its proof that no step uses the length of a block: (2.4) uses (M2) and the monotonicity of m, the number of close factors is at most 4K₁+3, c_λ uses (M3), and the ranks occur only through |R_q|, |S_q| ≤ 2^q and λ−λ' ≥ r(λ)−r(λ').

## 2. Theorem 18, line by line

*3.1.* The ranks are those of Λ, the functions are built from Λ₀. The four facts about ranks that the proof of Theorem 13 uses (at most 2^q elements in a block; r is increasing; λ−λ' ≥ r(λ)−r(λ'); R_l and S_q far apart for l ≤ q−2) hold for a subset with the ranks of the larger 1-separated set. Correct. The hypothesis (K, η) is asked for consecutive elements of Λ₀; if a run is removed between two elements, their distance only grows.

*(3.1).* Blocks l ≤ q−2: the bound 2e/(π2^qε) is pointwise in λ and needs only λ−n_l > 2^{q−1} and λ ∉ ℤ. Blocks l ≥ q−1: the terms s ≥ 1 by Cauchy–Schwarz and (2.1), sum ≤ C/r(y); the terms s = 0 by |sinc(y−n)| ≤ 1/(π|y−n|) in the three ranges |n−y| ≤ r(y), n > y+r(y), n < y−r(y). I recomputed all three: 4/r·2(1+log⁺(r/d)), 2/r, 4/r. Correct.

*(3.2).* The terms s ≥ 1 of (2.8) are bounded for every y ∈ Λ as in Lemma 2.2. For s = 0, |Ĝ_l(0)| ≤ 1 and Lemma 2.1(ii). For b'' the split r(λ) ≷ r(y)/2. Correct.

*3.4.* The elements of a run are consecutive in Λ, so ranks and positions run together and Λ₀ has no element between them. (a) Σ_{i≥0}(D+i)^{−2} ≤ 2/D for D ≥ 1; Σ_{λ∈S}D_λ^{−2} ≤ π²/3; Cauchy–Schwarz over S_q and (2.6) give a convergent sum. (b) d_{y_j} ≥ min(j,L−j)+1. The three partial sums: Σ_{j≤r₀}r₀^{−1}log(2r₀/j) ≤ 1+log 2 (Stirling), Σ_{j>r₀}r₀/j² ≤ 1, and the upper half with ρ = r₀+L/2, where the ranks lie in [ρ,2ρ]. Correct. So one run costs a constant although r(y)|F^♯(y)| can be of the order log r(y) near its ends.

*3.5.* Σ_{y∈R'}|a_y||F^♯(y)|: the part C/r(y) by Theorem D (F1), the two other parts by max|a_j| ≤ 2∫_I|f| and 3.4. Then ½Σ_{Λ₀}|a_λ|/r(λ) ≤ (M+CK')A. Correct.

*Quoted results.* (i) max_j|a_j| ≤ 2∫_I|f| for 1-separated frequencies: Ingham 1950, quoted in Jaming–Kellay–Saba–Wang, Theorem 1.4 and the paragraph after it ("holds when T = 1/γ, and … one may take A₁(T,γ) = 1/2"). Compared with the text of arXiv:2409.07093. (ii) Theorem D: verified part, see F1.

## 3. The attack points of the task

- **How is the length 1 beaten while θ+ℤ is full?** Not by an L² bound on a shorter interval (it fails here, because long runs in θ+ℤ have density 1), but by functions that vanish on the lattice part and at ±1/2 and are biorthogonal to S. The sparse part supplies the free lattice points for them.
- **Weights.** The ranks are those of Λ everywhere, also in the dyadic blocks; no step uses the rank inside a part.
- **Uniformity.** K₁, K₂, K₃ do not depend on Λ, N, θ. For η → 0 the constant of this proof decays at least exponentially in K/η (through (2.4) with K₂ ≈ K/η), so nothing survives in the limit η = 0. This agrees with the open case.
- **Order and sign of the frequencies.** Only differences occur. By f(t) → f(−t) the theorems also hold with the ranks counted from the largest frequency.
- **Known limits at length 1.** The L² inequality fails for two long runs in cosets that differ by ½ (Ingham). Theorem 16 excludes them for every θ (one of the two runs violates the hypothesis); Theorem 18 admits a bounded number of them at the cost K'. No contradiction. For fixed K' the case Λ₀ = ∅ is Corollary E.
- **Degenerate cases.** S = ∅, R = ∅, N ≤ K, blocks of one element, runs of one element, R' between two elements of one block: all covered.

## 4. Numerics (evidence only; `code_audit_A5/`)

- `matching_check.py` (exact integer arithmetic): 1320 sets for K = 1, 2, 3, 5, 8 and η from 1 to 0.007, with adversarial choices of the gaps (greedy for large D, for small D, dense, close to ℤ). (M1), (M2), (M3) hold with the printed constants; max D reaches about half of the bound, so the dependence K/η is real for this algorithm.
- `pairing_check.py` (own implementation of the lattice part): r(y)|F_R^♯(y)|/(1+log⁺(r/d)) and the sums over a run stay bounded for N up to 16383, also with phases that maximize the leakage.
- `ratio_search.py` tries to violate the inequality: local minimization of ∫_I|f|/Σ|a_j|/j over complex a (5 to 8 starts, N ≤ 255) for dyadic chains whose blocks lie alternately in ℤ and in sparse blocks, and for the same with three runs in ½+ℤ. The values found at N = 15, …, 255 fall from about 0.49 to 0.40–0.44; for the integers they fall from 0.57 to 0.44. No sign of a decay to 0. For the chain with cosets ℤ and ½+ℤ, which is outside the theorems, the values are the same at this size, so the numerics cannot separate the open case.

## 5. Literature and novelty

Searches of 22 December 2026, 04:18–04:23 PT: arXiv (eight searches by abstract), Crossref (four), zbMATH (four, two without an answer), HAL (three), DataCite with Zenodo (five), Hexagon (six), the title and reference index of World Research State (12,195 papers), one web search. Nearest works: Jaming–Kellay–Saba, Jaming–Saba, Jaming–Kellay–Saba–Wang (all on the sheet); Bloom–Green 2026 and Alsalem 2026 concern integers. Nothing for the length 1 beyond Ingham's bound max|a_j| ≤ 2∫_I|f|. Not seen: the thesis of C. Saba (Bordeaux 2024); its file on HAL did not open for me.

**Theorems 16 and 18 are new as far as I can tell.** They are short extensions of the criterion (Theorem 13): Theorem 16 is a new choice of the map m, Theorem 18 combines it with the protected runs of the paper. Theorem 16 is more than the union of the earlier results: a set with arbitrarily many long runs in θ+ℤ *and* long sparse blocks between them was covered neither by (B1), (B2) nor by Theorem C.

## 6. Accepted wording for the sheet

> **Theorem D.** For all integers K ≥ 1, K' ≥ 0 and all 0 < η ≤ 1 there is c = c(K, K', η) > 0 with the following property. Let Λ = {λ_1 < … < λ_N} be 1-separated, θ ∈ ℝ, and let Λ be the disjoint union of Λ₀ and of at most K' lattice runs of Λ (sets of consecutive elements of Λ in one coset of ℤ) that do not meet θ+ℤ. Suppose that any K+1 consecutive elements of Λ₀, none of which lies in θ+ℤ, span at least K+η. Then ∫_{−1/2}^{1/2}|Σa_je^{2πiλ_jt}|dt ≥ cΣ|a_j|/j for all a ∈ ℂ^N.

It contains Theorem C (no K+1 consecutive elements avoid θ+ℤ, K' = 0) and, for the length 1, (B1) and (B2) (θ chosen with Λ₀∩(θ+ℤ) = ∅). It does not contain Theorem B itself (other lengths, density conditions, explicit dependence on Δ). N138 stays partial. Consequence for the open question: for all K, K', η, every 1-separated set that admits a ≠ 0 with a sufficiently small quotient ∫_I|f|/Σ|a_j|/j contains, for every θ and after the removal of any K' lattice runs outside θ+ℤ, still K+1 consecutive elements outside θ+ℤ with span < K+η. Nothing may be said about the limit η → 0 or about K' → ∞.
