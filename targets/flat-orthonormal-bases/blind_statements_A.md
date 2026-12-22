Curated by Paata Ivanisvili

# Blind statements A — flat orthonormal bases (problem N187), level 1

Only definitions, hypotheses and conclusions. Prove or refute each statement from this file alone.

## Conventions

- 𝔽 is ℝ or ℂ. All Hilbert spaces are over 𝔽. ⟨·,·⟩ is linear in the first argument. |v| = ⟨v,v⟩^{1/2}.
- "Depends only on B" means: a finite number that is a function of B alone. In particular it does not depend on the dimension, on the number of vectors, or on 𝔽.
- I = [0,1] and 3I = [−1,2]. L²(3I) is taken with Lebesgue measure and complex scalars, ⟨f,g⟩ = ∫_{−1}^{2} f ḡ dx.
- For a finite multiset Ξ of N real numbers, consisting of points η with multiplicities m(η), let
  H(Ξ) = span_ℂ{ x^r e^{iηx} : η ∈ Ξ, 0 ≤ r < m(η) }. This is a space of entire functions of dimension N. If all multiplicities are 1, H(Ξ) = span{e^{iξx} : ξ ∈ Ξ}. Restriction to an interval of positive length is injective on H(Ξ).
- diam Ξ = max Ξ − min Ξ. Note the normalization e^{iξx} (no factor 2π).

## Statements

**Theorem 1 (flat orthonormal bases).** For every B ≥ 1 there is a constant C_1(B), depending only on B, with the following property. Let N ≥ 1, let ℋ be a Hilbert space over 𝔽 of dimension N, let Y be a finite set, and let a_y ∈ ℋ (y ∈ Y) satisfy

(i) |a_y| ≤ 1 for all y ∈ Y,
(ii) Σ_{y∈Y} |⟨v,a_y⟩|² ≤ B|v|² for all v ∈ ℋ.

Then ℋ has an orthonormal basis v_1,…,v_N such that

|⟨v_j,a_y⟩| ≤ C_1(B) N^{−1/2} for all j = 1,…,N and all y ∈ Y.

(The number of elements of Y is not restricted. It is not claimed that C_1(B) is bounded in B.)

**Theorem 2 (absorption).** There is an absolute constant C_2 with the following property. Let X be a non-empty set, D ≥ 1, and let V be a D-dimensional vector space over 𝔽 of bounded functions f: X → 𝔽, with some inner product. Let f_1,…,f_D be an orthonormal basis of V, and let A ≥ 0 be such that

(1/D) Σ_{j=1}^{D} sup_{x∈X}|f_j(x)|² ≤ A².

Then V has an orthonormal basis g_1,…,g_D (for the same inner product) with sup_{x∈X}|g_j(x)| ≤ C_2 A for all j. Moreover (g_j) can be obtained from (f_j) by a real orthogonal D×D matrix that depends only on the numbers sup_X|f_j|.

**Theorem 3 (frequency sets of spread O(N)).** For every K ≥ 1 there is a constant C_3(K), depending only on K, such that for every N ≥ 1 and every multiset Ξ of N real numbers with diam Ξ ≤ KN, the space H(Ξ) has a basis u_1,…,u_N that is orthonormal in L²(3I) and satisfies

sup_{x∈I}|u_j(x)| ≤ C_3(K) for j = 1,…,N.

**Corollary 4 (two clusters).** For every K ≥ 1 there is C_4(K) such that for all integers n, m ≥ 1 and all real D with |D| ≤ K(n+m) the space

{ p(x) + e^{iDx} q(x) : p, q polynomials, deg p < n, deg q < m } (for D ≠ 0; for D = 0 read: polynomials of degree < n+m)

has a basis that is orthonormal in L²(3I) and bounded by C_4(K) on I.

*Reformulation.* Call a measurable w: ℝ → [0,∞) C-admissible if C^{−1}1_I ≤ w ≤ C1_{3I} almost everywhere, and call (w,(u_j)) a C-good pair for Ξ if w is C-admissible, (u_j) is a basis of H(Ξ), orthonormal in L²(w), and sup_I|u_j| ≤ C for all j. Theorem 3 says that (1_{3I},(u_j)) is a max(1,C_3(K))-good pair for every Ξ with N points and diam Ξ ≤ KN.

## What may be used

Any theorem published in a refereed journal or in a standard book, with exact citation and a check of its hypotheses. For exponential sums, for example: Turán's lemma (sup_{J'}|f| ≤ (4e|J'|/|J|)^{N−1} sup_J|f| for f ∈ H(Ξ), intervals J ⊂ J'); P. Borwein, T. Erdélyi, *Nikolskii-type inequalities for shift invariant function spaces*, Proc. Amer. Math. Soc. 134 (2006), 3243–3246; T. Erdélyi, *Inequalities for exponential sums*, Sb. Math. 208 (2017), 433–464.

Theorem 2 has to be proved and not only quoted. (Statements of this kind go back to A. M. Olevskii.) Preprints of 2026 on uniformly bounded bases of spherical harmonics or of homogeneous polynomials are unrefereed and may not be used.

## What is not claimed

- Nothing is claimed for frequency sets with diam Ξ / N unbounded; so the general question (is there an absolute C such that every finite Ξ ⊂ ℝ has a C-good pair?) is not answered by this file.
- No explicit or good values of C_1, C_2, C_3, C_4.
- No constructive or explicit description of the bases.
- In Theorem 1, condition (ii) is part of the hypothesis; no statement is made without it.

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed. State every extra hypothesis that you need.
