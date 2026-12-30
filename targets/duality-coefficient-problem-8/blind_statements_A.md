Curated by Paata Ivanisvili

# Statements for blind reconstruction: N142 (and N141), constructor A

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


**Theorem 1.** Let 𝒮 be a finite or countable set of sign sequences, C < ∞. Suppose that for every a ∈ ℓ²_+ with |a| ≤ 1 there is s ∈ 𝒮 such that for every n some F ∈ X with ‖F‖ ≤ C satisfies s_jx_j(F) ≥ a_j for all j ≤ n. Then for every a ∈ ℓ²_+ with |a| < 1 there are s ∈ 𝒮 and F ∈ X, ‖F‖ ≤ C, with s_jx_j(F) ≥ a_j for all j ∈ N.

**Corollary 2.3.** Let c > 0 and let s be one sign sequence with ‖Σ_jb_js_jx_j‖_{X*} ≥ c|b| for all b ∈ c_00^+. Then for every a ∈ ℓ²_+ with |a| < 1 some F ∈ X with ‖F‖ ≤ 1/c satisfies s_jx_j(F) ≥ a_j for all j.

**Theorem 2.** (Here Bessel's inequality is not assumed.) Let a_j ≥ 0, v_j ≠ 0 real, |v_j| ≥ a_j for all j, a_j/|v_j| → 0, and B, M < ∞. Suppose that F_1, F_2, … ∈ X, ‖F_i‖ ≤ B, and that t_{ij} = x_j(F_i)/v_j satisfy (1) lim_{i→∞}t_{ij} = 1 for every j; (2) liminf_{j→∞}t_{ij} ≥ 0 for every i; (3) t_{ij} ≥ −M for all i, j. Then for every δ ∈ (0,1/2] there is F ∈ X with ‖F‖ ≤ B and |x_j(F)| ≥ (1−δ)a_j for all j.

**Corollary 3.1.** Let X be finitely C-large, and let T_n: X → X be weakly compact operators with ‖T_n‖ ≤ B_0 and T_n^*x_j = t_{nj}x_j with real numbers t_{nj} ≥ −M, lim_nt_{nj} = 1 for every j, liminf_jt_{nj} ≥ 0 for every n. Then X is C'-large for every C' > B_0C.

**Corollary 3.2.** Let {ψ_j} be an orthonormal system in L²(μ), μ a probability measure, λ_j ≥ 0, λ_j → ∞, (P_t)_{0<t≤1} self-adjoint bounded operators on L²(μ) with P_tψ_j = e^{−tλ_j}ψ_j; X ⊂ L²(μ) a Banach space with ‖f‖_2 ≤ ‖f‖_X, P_t(X) ⊂ X, sup_t‖P_t‖_{X→X} ≤ B_0, every P_t weakly compact on X; x_j = (·,ψ_j). If X is finitely C-large, then it is C'-large for every C' > B_0C.

**Proposition 3.** Let K ⊂ R^m be compact, convex and symmetric, a ∈ R^m with all a_j > 0, Δ = {β ∈ R^m : β_j ≥ 0, Σβ_j = 1}, Λ < ∞. Suppose that there is a continuous map w: Δ → ΛK with Σ_jβ_j|w_j(β)|/a_j ≥ 1 for all β ∈ Δ. Then some w_0 ∈ ΛK satisfies |w_{0,j}| ≥ a_j for all j.

**Proposition 4 (level game).** Let 0 < η ≤ 1/2, ‖u‖ = (m^{−1}Σ_{j≤m}u_j²)^{1/2}. A state is x ∈ [0,∞)^m, at the start x = 0. One move: the solver chooses S ⊂ {1,…,m} and y_j ≥ 0 (j ∈ S), sets x_j := y_j on S and pays c = ‖y1_S‖; the adversary names δ ∈ R^m with ‖δ‖ ≤ ηc; the solver chooses ε ∈ {−1,1}; then x_j := |x_j+εδ_j| for all j. The solver has won when x_j ≥ 1 for all j after a move. Claim: if Λ ≥ 1 and ln m ≥ 2(4Λ)^{2.8/η}ln(80Λ/η)+1, then the adversary can prevent a win as long as the total cost is ≤ Λ. (So every winning strategy costs at least c(η)(ln m)^{η/3} in the worst case.)
