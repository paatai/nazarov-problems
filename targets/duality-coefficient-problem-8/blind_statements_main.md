Curated by Paata Ivanisvili

# Statements for blind reconstruction: N141 and the finite-dimensional question (Theorem A, Corollaries A.1, A.2)

Only the setting and the claims. No proofs, no hints. All spaces are real.

## Setting

X is a Banach space, x_1, x_2, … ∈ X* with Σ_j|x_j(f)|² ≤ ‖f‖² for all f ∈ X. |·| is the ℓ² norm, ℓ²_+ = {a ∈ ℓ² : a_j ≥ 0}, c_00^+ = the finitely supported sequences c ≥ 0. A sign sequence is s ∈ {−1,1}^N.
X is *finitely C-large* if for every finite J ⊂ N and all a_j ≥ 0 with Σ_Ja_j² ≤ 1 there is F ∈ X, ‖F‖ ≤ C, with |x_j(F)| ≥ a_j for j ∈ J; it is *C-large* if the same holds for J = N. (Problem N142: does finitely C-large imply C'-large for some C'?)

## Definitions for Theorem A

(D_c): sup_{‖f‖≤1}Σ_jb_j|x_j(f)| ≥ c|b| for all b ∈ c_00^+ (0 < c ≤ 1). For a compact convex symmetric K ⊂ B_2^m (Euclidean unit ball of R^m): d(K) = min_b max_{v∈K}Σb_j|v_j|, L(K) = max_a min{λ ≥ 0 : some v ∈ λK has |v_j| ≥ a_j for all j}, where a, b run through the vectors with entries ≥ 0 and |a| = |b| = 1. φ(c) = sup{L(K) : m ∈ N, K ⊂ B_2^m compact convex symmetric, d(K) ≥ c}. FD-Q3: is φ(c) < ∞ for all c > 0? N141: does (D_c) for some c > 0 imply that X is C-large for some C? (All X, all systems with the inequality above.)

## Claims

**Theorem A.** Let (D_c) hold, a ∈ ℓ²_+, |a| < 1, 0 < δ ≤ 1/2. There are 1 ≥ τ_1 ≥ τ_2 ≥ … > 0 with Σ_ja_j²/τ_j² ≤ 1 and a norm-compact convex symmetric set W ⊂ 8δ^{−3/2}c^{−1}B_X with (A1) Σ_j|x_j(F)|²/τ_j² ≤ 1 for all F ∈ W; (A2) sup_{F∈W}Σ_jb_j|x_j(F)|/τ_j ≥ (1−δ)c|b| for all b ∈ c_00^+.

**Corollary A.1.** Let (D_c) hold and φ(c_0) < ∞ for some c_0 with c/2 ≤ c_0 < c. Then for every a ∈ ℓ²_+ with |a| < 1 there is F ∈ X with |x_j(F)| ≥ a_j for all j and ‖F‖ ≤ 8δ^{−3/2}c^{−1}φ(c_0), δ = 1−c_0/c.

**Corollary A.2.** N141 has a positive answer if and only if FD-Q3 has a positive answer. If FD-Q3 has a positive answer, then so has N142; more precisely, if φ(c_0) < ∞ for some c_0 < 1/C, then every finitely C-large X is C'-large with some C' that depends only on C.
