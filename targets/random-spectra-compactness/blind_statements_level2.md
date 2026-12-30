Curated by Paata Ivanisvili

# Statements for the blind reconstruction of N233, LEVEL 2 (statements of the claims and of the key lemmas, no proofs)

The setting and the claims B1–B5 are those of `n233_blind_statements.md` in this folder (read that file first). Below are statements of the lemmas of one proof.
Nothing is proved here. Your task: prove every lemma that you use, on your own, and prove B1, B2, B3, B4 (and B5, or say exactly what replaces it).
You may use other lemmas, other constants, another order. If a statement below is false or imprecise, say so and repair it.

Notation: β = 1−p, v_0 = ⌊1/β⌋, A = A_n, property (R): P(S ⊂ A) ≤ n^{−β#S} for all S ⊂ [n]. ‖·‖_HS is the Hilbert–Schmidt norm on End(ℂ^M).
"n ≥ n_0(…)" means: n larger than a number that depends only on the parameters named.

## Structured part

**L1 (components).** For Q ⊂ ℤ∖{0}, Q = −Q, let G_Q be the graph on A in which a, a′ are joined iff a−a′ ∈ Q, and X_Q the union of its components with more than v_0 elements. For every N there is D(N,p) such that with probability ≥ 1−1/n (n ≥ n_0(N,p)): #X_Q ≤ D(N,p) for all symmetric Q with #Q ≤ N.

**L2 (kernel).** For finite Q ⊂ ℤ, κ ∈ (0,1) there is a trigonometric polynomial K ≥ 0, ∫K = 1, 0 ≤ K̂ ≤ 1, K̂ ≥ 1−κ on Q, with at most N_1(#Q,κ) nonzero coefficients.

**L3 (Turán–Nazarov, qualitative; may be quoted: Nazarov 1993, Theorem 1.4).** ∫_E|P|² ≥ t_v(μ(E))‖P‖_2² for all P with at most v terms, t_v > 0 nondecreasing in μ(E).

## Uniform part

**L4 (rows).** Let ρ ∈ (0,1). There is ε_0 = ε_0(ρ,p) > 0 such that for all fixed numbers p_r ∈ [0,ε_0²] (r ∈ ℤ) with Σp_r ≤ 1, all K ≥ 1, n ≥ n_0(ρ,p): P(#{a ∈ A : Σ_{b∈A}p_{b−a} ≥ ρ} ≥ K) ≤ n^{−βρK/16}.

**L5 (main union bound).** For every δ ∈ (0,1) there are ε = ε(δ,p) > 0, C = C(δ,p) such that for all M ∈ ℕ, n ≥ n_0(δ,p,M), s ≥ 1 and every *fixed* measurable Ψ: 𝕋 → End(ℂ^M) with ‖Ψ(x)‖_HS ≤ 1 for all x and ‖Ψ̂(r)‖_HS ≤ ε for all r ∈ ℤ, with probability ≥ 1−n^{−6s}:
|∫⟨Ψu,v⟩dμ| ≤ δ for all u = Σ_{a∈A}c_ae_a, v = Σ_{b∈A}d_be_b, c_a, d_b ∈ ℂ^M, Σ|c_a|² ≤ 1, Σ|d_b|² ≤ 1, |c_a|², |d_b|² ≤ 1/(Cs).
(ε and C do not depend on M. Hint: a naive union bound over the spectrum S of u works only for p < ½; a random part of S with θ#S elements determines a set of O(#S) elements that contains a positive part of the spectrum of v.)

**L6 (functions of low complexity).** (a) For δ ∈ (0,1) there is C_δ such that for M ∈ ℕ, n ≥ n_0(δ,p,M), s ≥ 1 and every fixed measurable u: 𝕋 → ℂ^M, |u| ≤ 1, on the event of L1 (for a suitable N(δ,p)) and outside an event of probability ≤ n^{−6s}: ∫|⟨g,u⟩|²dμ ≤ v_0∫|u|²dμ+δM for all g = Σ_{a∈A}G(a)e_a, G(a) ∈ ℂ^M, with ΣG(a)⊗G(a)* ≤ I_M, |G(a)|² ≤ M/(C_δs).
(b) For m ∈ (0,1] there are c_* > 0, C_* (depending on p, m) such that for n ≥ n_0(p,m), s ≥ 1 and every fixed φ: 𝕋 → [0,1], ∫φ ≥ m, on the event of L1 (suitable N) and outside an event of probability ≤ n^{−6s}: ∫φ|g|²dμ ≥ c_*W for all M and all g = Σ_{a∈A}G(a)e_a, G(a) ∈ ℂ^M, W = Σ|G(a)|², |G(a)|² ≤ W/(C_*s).
Consequence (B4): these inequalities hold at once for all s ∈ [n] and all functions u, φ from fixed families with at most n^{4s} members, for instance functions determined by at most s elements of A and rounded coefficients.

## Dimension bound (B3)

Let f = (f_1,…,f_M) be an orthonormal basis of U, F(a) = f̂(a) ∈ ℂ^M, w_a = |F(a)|² ≤ 1, Σw_a = M, ΣF(a)⊗F(a)* = I_M, level ℓ(a) = M/w_a; for an interval I let f^I be the part of f with levels in I, ν(I) = M^{−1}∫|f^I|². Suppose ∫_Z|f|² ≤ ϵM, μ(Z) ≥ m.

**L7 (separation of scales).** For η_A > 0 there are H, ε_2, M_0 (H, ε_2 independent of M), ϵ > 0 such that for M ≥ M_0, n ≥ n_0, with probability → 1: if ν((s,Hs]) ≤ ε_2, then ∫_Z|f^{(0,s]}|² ≤ η_AM.

**L8 (many scales).** The case that ν([t,H_1t]) < 1/(4L) for all t is impossible: L windows, each with energy ≥ M/(2L), would give L disjoint sets of measure ≥ c′ > 1/L.

**L9 (one scale; sampling).** Let f° be the part of f on a window A° of levels of bounded ratio, e° = M^{−1}∫|f°|² , ζ_a independent selectors with mean θ, g_0 = Σ_{a∈A°}ζ_aF(a)e_a. Then 𝔼∫||g_0|²/(θM) − θ|f°|²/M − (1−θ)e°|²dμ ≤ 21/(θM). So for large M the set where f° is small is determined, up to a small measure, by a random part of A° with O(θ·#A°) elements, and L6(b) gives a contradiction if ν([t,H_1t]) ≥ 1/(4L) for some t.

## From the dimension bound to B1

**L10.** Let m ∈ (0,1], M ≥ 2, ϵ > 0, B ≥ 1, q > 2. There is c > 0, depending only on these numbers, with the following property. If A ⊂ ℤ is finite, ‖f‖_q ≤ B‖f‖_2 on L²_A, and there is no pair (Z,U), μ(Z) ≥ m/2, U ⊂ L²_A, dim U = M, with ∫_Z|f|² ≤ ϵ‖f‖_2² on U, then ∫_E|f|² ≥ c‖f‖_2² for all f ∈ L²_A and all E with μ(E) ≥ m.
(Hint: L²_A is invariant under translations; if f is small on E, compare the common almost-zero set with small translates of it, and increase the dimension step by step.)

## The Λ(q) estimate (B5)

For uniformly distributed sets B5 is contained in Bourgain's theorem (Acta Math. 162 (1989)), with a constant that depends on the confidence level. If you do not want to prove B5 for all A_n with (R) and with probability → 1, use Bourgain's theorem and say which form of B1 and B2 you obtain (B2 is the question that matters).

**L11 (flat polynomials; one way to B5).** There is C_7(p) such that with probability → 1, for all S ⊂ A, σ = #S, |c_a| ≤ 1, P = Σ_{a∈S}c_ae_a, 1 ≤ T ≤ n^{β/3}: σ^{−1}∫_{|P|²≥Tσ}|P|²dμ ≤ C_7T^{−1/13}.
