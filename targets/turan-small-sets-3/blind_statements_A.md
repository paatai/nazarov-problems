Curated by Paata Ivanisvili

# Blind statements A (level 1): Turán's lemma with small exceptional sets, neighbourhood and spread criteria (problem N234)

Only definitions, hypotheses and conclusions. Prove or refute each statement from this file alone.

## Conventions

- I = [0,1]. An *n-term sum* is P(t) = Σ_{k=1}^n c_k e^{iρ_k t} with c_k ∈ ℂ and ρ_k ∈ ℝ. Its spread is Λ(P) = max_k ρ_k − min_k ρ_k
  (over the k with c_k ≠ 0).
- |·| is Lebesgue measure. For X ⊂ ℝ and δ > 0, N_δ(X) = {y ∈ ℝ : dist(y, X) < δ}.
- For a measurable E ⊂ I write M = sup_I |P| and m_E = sup_{I∖E} |P|.
- C, c are absolute constants (independent of n, P, E and of all other parameters). No explicit values are claimed.

## Statements

**Proposition R (reduction to the centre of an interval).** Suppose that B_c : [0,1] → [0,∞) is non-decreasing and that ε_n ≥ 0 satisfy
|f(0)| ≤ exp{B_c(|X|) n + ε_n} sup_{[−1,1]∖X} |f| for every n ≥ 1, every n-term sum f and every measurable X ⊂ [−1,1] with |X| ≤ 1. Then
M ≤ 30 n² exp{ 6√2 |E|^{1/4} n + B_c(|E|^{1/2}) n + ε_n } m_E for every n ≥ 1, every n-term sum P and every measurable E ⊂ I with
0 < |E| ≤ 1/16.

**Theorem C (neighbourhood criterion).** There is an absolute constant C such that the following holds. Let n ≥ 1, let P be an n-term
sum, E ⊂ I measurable, and 0 < δ ≤ r ≤ 1/4 with |N_δ(E)| ≤ r/32. Then

  M ≤ C n^{5/2} (r/δ)^{1/2} exp{ 6√(2r)·n + C n|E|/δ } · m_E .

**Corollary C1 (few components).** There are absolute constants c, C such that for all n, m ≥ 1, every n-term sum P and every set E ⊂ I
that is a union of at most m intervals with m|E| ≤ c:

  M ≤ C n^{5/2} m^{1/2} exp{ C (m|E|)^{1/3} n } · m_E .

**Corollary C2 (form without r).** There is an absolute constant C such that for every n ≥ 2, every n-term sum P, every measurable ∅ ≠ E ⊂ I and
every δ ∈ (0,1/4] with |N_δ(E)| ≤ 1/128:

  log(M/m_E) ≤ C n ( |N_δ(E)|^{1/2} + |E|/δ ) + C log(n/δ).

**Theorem D (spread criterion).** There are absolute constants c, C such that for every n ≥ 2, every n-term sum P and every measurable
E ⊂ I with 0 < |E| ≤ c and τ := Λ(P)|E|²/n ≤ c:

  M ≤ C n^{5/2} |E|^{−1/2} exp{ C n · max(|E|^{1/6}, τ^{1/12}) } · m_E .

**Corollary D1.** For every c_0 ∈ (0,1] there is κ > 0 such that: if n ≥ 2, P is an n-term sum, E ⊂ I is measurable with 0 < |E| ≤ κ,
n ≥ κ^{−1} log(1/|E|), and M > e^{c_0 n} m_E, then Λ(P)|E|² ≥ κ n.

## What may be used

Any theorem published in a refereed journal or in a standard book, with exact citation and a check of its hypotheses; and the following
statements, proved and checked in earlier parts of this project.

**(L) Lattice inequality with holes.** Let f(x) = Σ_{j=1}^n b_j e^{λ_j x} with complex b_j, λ_j; let N ≥ 8n be an integer and
J ⊂ {1, …, N − 8n + 2} with |J| = h. Then
  |f(0)| ≤ (128N)^{1/2} β^{2h} max_{1≤k≤N, k∉J} max(|f(k/N)|, |f(−k/N)|),   β = 128e/π.

**(T) Local Remez bound for small spread.** Let n ≥ 2, P an n-term sum with spread Λ, E ⊂ I measurable with |E| ≤ x. If
u := max{√x, (Λx/(n−1))^{1/3}} ≤ 1/2, then sup_I|P| ≤ e^{7.2u(n−1)} sup_{I∖E}|P|.

## What is not claimed

- Nothing is claimed for general measurable E: the question of the sheet (B(|E|) → 0 for all frequencies and all E) is not answered.
- No claim about the optimal exponents 1/3, 1/6, 1/12 or about constants.
- Theorem C makes no assumption on the frequencies; Theorem D makes no assumption on the structure of E.

Report for each statement: proved (with your proof), false (with a counterexample), or not reconstructed. State every extra hypothesis that
you need.
