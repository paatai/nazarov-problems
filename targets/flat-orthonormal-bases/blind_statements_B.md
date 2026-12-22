Curated by Paata Ivanisvili

# Blind statements B — bounded orthonormal bases for arbitrary frequency sets (problem N187), level 2

Only definitions, hypotheses and conclusions. Prove or refute each statement from this file alone (statements from `blind_statements_A.md` of the same folder may be used as proved; the ones that are needed are repeated below).

## Conventions

- I = [0,1], 3I = [−1,2]. Lebesgue measure, complex scalars, ⟨f,g⟩ = ∫ f ḡ.
- Ξ is a finite multiset of N ≥ 1 real numbers (points ξ with multiplicities m(ξ), Σ m(ξ) = N), and
  H(Ξ) = span_ℂ{ x^r e^{iξx} : ξ ∈ Ξ, 0 ≤ r < m(ξ) }, dim H(Ξ) = N. The elements are entire functions of x. Note the normalization e^{iξx} (no factor 2π).
- diam Ξ = max Ξ − min Ξ. "Absolute constant" means: a finite number that depends on nothing (not on N, not on Ξ, not on the multiplicities).
- If Ξ = Ξ_1 ∪ … ∪ Ξ_r is a partition such that equal numbers belong to the same part, then H(Ξ) = H(Ξ_1) ⊕ … ⊕ H(Ξ_r) (algebraic direct sum), and v_i denotes the component of v ∈ H(Ξ) in H(Ξ_i).

## Statements

**Theorem 5 (all frequency sets, general inner product).** There is an absolute constant C_5 with the following property. For every N ≥ 1 and every multiset Ξ of N real numbers there are an inner product ⟨·,·⟩_* on H(Ξ) with

C_5^{−1} ∫_I |v|² dx ≤ ⟨v,v⟩_* ≤ C_5 ∫_{3I} |v|² dx for all v ∈ H(Ξ),

and a basis u_1,…,u_N of H(Ξ) that is orthonormal for ⟨·,·⟩_* and satisfies sup_{x∈I} |u_j(x)| ≤ C_5 for j = 1,…,N.

Moreover, ⟨·,·⟩_* can be chosen of the form ⟨v,u⟩_* = Σ_{i=1}^r ∫_{I_1} v_i ū_i dx, where I_1 is an interval with I ⊂ I_1 ⊂ 3I that does not depend on Ξ, and Ξ = Ξ_1 ∪ … ∪ Ξ_r is a partition with max Ξ_i < min Ξ_{i+1}.

**Theorem 6 (splitting a frequency set into groups).** There is an absolute constant C_6 with the following property. Let 0 < ε ≤ 1 and let Ξ be a multiset of N ≥ 1 real numbers. Then there is a partition Ξ = Ξ_1 ∪ … ∪ Ξ_r with max Ξ_i < min Ξ_{i+1} for 1 ≤ i < r such that

(a) Σ_{i=1}^r diam Ξ_i ≤ C_6 N/ε;

(b) for every Borel set J ⊂ ℝ and every v ∈ H(Ξ), with J^ε = J + [−ε,ε],

Σ_{i=1}^r ∫_J |v_i|² dx ≤ C_6 ∫_{J^ε} |v|² dx and ∫_J |v|² dx ≤ C_6 Σ_{i=1}^r ∫_{J^ε} |v_i|² dx

(the right-hand sides may be +∞).

**Theorem 7 (few groups, no change of density needed).** For every K ≥ 1 there is C_7(K), depending only on K, such that: if N, k ≥ 1 and Ξ is a multiset of N real numbers contained in a union of k intervals of total length at most KN, then H(Ξ) has a basis u_1,…,u_N, orthonormal in L²(3I), with sup_{x∈I} |u_j(x)| ≤ C_7(K)·k for all j.

**Corollary 8 (two polynomial clusters at any distance).** There is an absolute constant C_8 such that for all integers n, m ≥ 1 and all real D ≠ 0 the space { p(x) + e^{iDx}q(x) : p, q polynomials, deg p < n, deg q < m } has a basis that is orthonormal in L²(3I) and bounded by C_8 on I.

## What may be used

Any theorem published in a refereed journal or in a standard book, with exact citation and a check of its hypotheses; standard facts on subharmonic functions (for example T. Ransford, *Potential Theory in the Complex Plane*, Cambridge Univ. Press 1995), the Paley–Wiener theorem, the Herglotz representation of positive harmonic functions in a half-plane. In addition, from `blind_statements_A.md`:

- *Theorem 1 with a bound for the constant.* If ℋ is a Hilbert space of dimension N, a_y ∈ ℋ (y in a finite set Y), |a_y| ≤ 1 and Σ_y |⟨v,a_y⟩|² ≤ B|v|² for all v ∈ ℋ, where B ≥ 1, then ℋ has an orthonormal basis v_1,…,v_N with |⟨v_j,a_y⟩| ≤ C_1(B)N^{−1/2} for all j, y; one can take C_1(B) ≤ C (1+log B)^4 with an absolute constant C.
- *Theorem 2 (absorption).* If f_1,…,f_D is an orthonormal basis of a D-dimensional inner product space of bounded functions on a set X and (1/D)Σ_j sup_X|f_j|² ≤ A², then the space has an orthonormal basis g_1,…,g_D with sup_X|g_j| ≤ C_2 A, C_2 absolute.
- *Theorem 3 in the form with the distance to the end points.* If diam Ξ ≤ KN, K ≥ 1, then H(Ξ) has a basis u_1,…,u_N, orthonormal in L²(3I), with d(x)|u_j(x)| ≤ C_3(K) for x ∈ 3I, where d(x) = min(x+1, 2−x); one can take C_3(K) ≤ C (1+log K)^4 with an absolute constant C.

## What is not claimed

- Theorem 5 is not claimed for inner products of the special form ⟨v,u⟩_* = ∫ v ū w dx with a weight C^{−1}1_I ≤ w ≤ C1_{3I}. (Theorem 7 and Corollary 8 are statements of this form, with w = 1_{3I}.)
- No explicit or good values of the constants; no explicit description of the bases or of the partition.
- In Theorem 6 the constants are not claimed to be sharp, and nothing is claimed for single terms of the partition beyond (a) and (b).

For each statement report: proved (with your proof), false (with a counterexample), or not reconstructed. State every extra hypothesis that you need.
