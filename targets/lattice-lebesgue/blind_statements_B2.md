# Blind reconstruction B2 — statements only (target lattice-lebesgue, problem N223, third pass)

Allowed reading: the final paper `paper/lattice-lebesgue/main.tex` (version 2; definitions: Q_N, the norm ‖R‖ of a finite R ⊂ ℤ² (the L¹ norm on
𝕋² of the indicator's Fourier series, i.e. the Lebesgue constant), Conjecture `conj:C`, (Q*₂), Theorem `thm:lattice`, Theorems A0, B, the dyadic
pieces Π_{a,b}(f; v, θ), boxes E_{a,b}, S′_a × S′_b, windows w_{a,b}, Problem `prob:MLB` (missing lemma ML-B), Problems `prob:density` etc.),
`NOTE.md` §§1–3, and published literature (Yudin's lower bound for Lebesgue constants of convex sets, Ash, Belinsky). Forbidden: every
`constructor*.md`, `code_*` of constructors, every audit and blind file of this target, and their git history.

## Claims to reconstruct (prove or refute each, with your own proof)

**R1 (ML-B fails: the diamond).** For the diamond R = {k ∈ ℤ² : |k_1 − c| + |k_2 − c| ≤ N − 1} with Q_N ⊂ R ⊂ [−CN, CN]² (suitable c, C), for every
c₀ > 0 and K the number of dyadic pairs (a, b) admitting centres (v, θ) with piece Π_{a,b} ≥ c₀ and K-bounded overlap is O(log N), not ≳ ln²N;
so ML-B (Problem prob:MLB) is false. (The constructor proves this for all "Λ-doubly Lipschitz" sets; the diamond suffices.) This does not refute
(Q*₂).

**R2 ((Q*₂) for unions of convex sets).** For m ≥ 1, C ≥ 1 and convex K_1, …, K_m ⊂ [−CN, CN]² with Q_N ⊂ R = ℤ² ∩ (K_1 ∪ … ∪ K_m):
‖R‖ ≥ c(m, C) ln²N for N ≥ N_0(m, C) (constructor: c = C_0²/(1728·9^m) with C_0 from the paper, N_0 = (1344 m√C)^{4·3^{m+1}}).

**R3 ((Q*₂) for rectilinear sets).** If Q_N ⊂ R ⊂ ℤ² and R is "rectilinear with at most m cuts per axis" (there are X, Y ⊂ ℤ + ½ with |X|, |Y| ≤ m
such that R is a union of products of intervals of ℤ ∖ X by intervals of ℤ ∖ Y — use the precise definition you find natural and state it), then
‖R‖ ≥ c(log₂N − C(m))² with an ABSOLUTE c (constructor: 0.00218) and C(m) = 3 + (m − 1)(2 log₂m + 35.3).

**R4 (thin frame on one side).** If Q_N ⊂ R ⊂ [−CN, CN]² and R ∩ {k_1 < −w} = ∅, then ‖R‖ ≥ C_0² ln(N + 1) ln((N + w + 1)/(w + 1)).

Levels: Level 1 = R1 and R3; Level 2 = R1–R4 (constants of the same form suffice).
