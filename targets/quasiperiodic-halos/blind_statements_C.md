Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): Lebesgue constants of dilates of sets in ℝ^n (N223)

Allowed files: this one, the rules, and the published literature (search only after your proofs are on file). Forbidden: every other file of this folder (in particular `constructor_*`, `lead_*`, `audit_*`, `AUDIT.md`, `blind_reconstruction_*`, and `blind_hints_C.md` until you are told to open it), the sheet N223, `paper/lattice-lebesgue`, `targets/lattice-lebesgue`, `catalog/openness/*`, `catalog/recheck/*`, PROGRESS.md.

## Definitions

e(t) = exp(2πit), 𝕋 = ℝ/ℤ with total mass 1. For a finite set S ⊂ ℤ^n let ‖S‖ = ∫_{𝕋^n}|Σ_{k∈S}e(k·x)|dx. B(z,r) is the open Euclidean ball. N is a real number, n ≥ 1.

A bounded set W ⊂ ℝ^n *satisfies (N) with the constant c > 0* if there is N_0 such that
 ‖ℤ^n∩(NW+b)‖ ≥ c (ln N)^n for all real N ≥ N_0 and all b ∈ ℝ^n.
Background: Nazarov's conjecture says that every bounded W that contains a ball has this property (for b = 0, with c depending on W). It is open for n ≥ 2.

Let G ⊂ V ⊂ ℝ^n.
- **(K)** holds on G (with respect to V) with constants c, r_0 ∈ (0,1], if for all x ∈ G and 0 < s ≤ r_0 there is z ∈ ℝ^n with B(z,cs) ⊂ V∩B(x,s).
- **(C)** holds on G (with respect to V) with constants α, c_0, h_0 ∈ (0,1] and unit vectors ν_1,…,ν_L, if for every x ∈ G there is l ∈ {1,…,L} with x+{sν_l+w : 0 < s < h_0, |w| < c_0s^{1/α}} ⊂ V.

Let W ⊂ ℝ^n, q ∈ ℝ^n, 0 < r_1 ≤ 1. The point q is a *good exposed point of W with radius r_1* if
- (E) q ∈ cl W, and there is a unit vector ξ with ξ·(x−q) > 0 for all x ≠ q in the closure of W∩B(q,r_1);
- (G) on W∩B(q,r_1/2), with respect to W, (K) holds with some c and with r_0 = r_1/2, or (C) holds with some α, c_0, ν_1,…,ν_L and with h_0 ≤ r_1/4.

## Claims

**Theorem A.** Let W ⊂ ℝ^n be bounded and non-empty.
(i) If (K) holds on W (with respect to W) with constants c, r_0, then W satisfies (N) with a constant c(n,c) that depends only on n and c.
(ii) If (C) holds on W (with respect to W) with constants α, c_0, h_0, ν_1,…,ν_L, then W satisfies (N) with a constant c(n,α) that depends only on n and α.

**Examples.** Bounded John domains satisfy (K). Bounded open sets that lie locally on one side of the graph of a Hölder function with exponent α satisfy (C) with this α. Every union (finite or infinite) of convex subsets of a fixed cube, each of which contains a ball of radius t, satisfies (C) with α = 1; so does {x : dist(x,E) < t} for every bounded E ≠ ∅ and every t > 0. If W satisfies (K) or (C), so does every set between W and its closure.

**Theorem B.** Let W ⊂ ℝ^n be bounded. If W or ℝ^n∖W has a good exposed point, then W satisfies (N), with a constant that depends only on n and c in the case (K), only on n and α in the case (C).

**Theorem C.** Let W_0 ⊂ ℝ^n be bounded and satisfy (N) with a constant c_0, and let 0 < ε ≤ 1. There is N_1 such that ‖R‖ ≥ c_0(ε/2n)^n(ln N)^n for all N ≥ N_1, all b ∈ ℝ^n and every finite R ⊂ ℤ^n that differs from ℤ^n∩(NW_0+b) in at most N^{n−ε} points (added or removed).

**Corollary G.** Let W ⊂ ℝ^n be bounded, B a ball and W_0 a set such that (WΔW_0)∩B has upper Minkowski (box) dimension < n, and such that W_0 or ℝ^n∖W_0 has a good exposed point q with a radius r_1, B(q,r_1) ⊂ B. Then W satisfies (N).

**Theorem D.** Let W ⊂ ℝ^n be bounded with non-empty interior.
(i) If W is a finite Boolean combination of half-spaces (open or closed), then W satisfies (N) with a constant c(n) that depends only on n.
(ii) If W is semialgebraic or subanalytic, or definable in some polynomially bounded o-minimal expansion of the real field, then W satisfies (N).

**Theorem E.** Let n ≥ 2, let W ⊂ ℝ^n be bounded with non-empty interior, and suppose that for some primitive ξ ∈ ℤ^n the set cl{ξ·x : x ∈ W}∖{ξ·x : x ∈ int W} ⊂ ℝ has Lebesgue measure 0 (for example: W is a bounded connected open set, or lies between such a set and its closure). Then inf_{b∈ℝ^n}‖ℤ^n∩(NW+b)‖/ln N → ∞ as N → ∞.

**Theorem F.** Let F: ℝ^n → [0,1] be Hölder continuous with exponent α ∈ (0,1] and compact support, F ≢ 0. Let θ ∈ ℝ^n satisfy dist(lθ,ℤ^n) ≥ c_0l^{−s} for all integers l ≥ 1, with some c_0 > 0 and s ≥ 1. Let {t} be the fractional part of t. Then R_N = {k ∈ ℤ^n : {k·θ} < F(k/N)} satisfies ‖R_N‖ ≥ c(n,α,s)(ln N)^n for all real N ≥ N_0(F,θ).

## Allowed tools

- The theorem of McGehee, Pigno and Smith: there is an absolute constant C_0 > 0 such that ∫_0^1|Σ_{j=1}^Ja_je(k_jt)|dt ≥ C_0Σ_{j=1}^J|a_j|/j for all integers k_1 < … < k_J and complex a_1,…,a_J.
- Elementary harmonic analysis on 𝕋^n; the Erdős–Turán inequality; Vitali's covering lemma; Lebesgue's differentiation theorem.
- For D(ii): the standard facts of o-minimal geometry (cell decomposition, dimension, monotonicity theorem, uniform finiteness, uniform bounds for the number of components in definable families), and that the real field and ℝ_an are polynomially bounded.
- Any other published theorem, with an exact citation.

## Task

Prove or refute each statement. Look for counterexamples first: thin parts of W, sections that are not empty but contain few lattice points, sections of W that are thin in one direction of coordinates only, infinitely many convex pieces, translations b, sets between W and its closure, the dependence of the constants, N not an integer. Order of importance: A(ii) with α = 1, C, B, A(i), D, F, A(ii) in general, E, Corollary G, the examples. A verdict for a part of the list is welcome; say exactly which statements you have proved. At the end say whether a statement, or a stronger one, is in the literature.
