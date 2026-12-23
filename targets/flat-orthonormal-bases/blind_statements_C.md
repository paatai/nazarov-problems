Curated by Paata Ivanisvili

# Blind statements C — the version with a weight, up to a double logarithm (problem N187), level 3

Only definitions, hypotheses and conclusions. Prove or refute the statement from this file alone (statements from `blind_statements_A.md` and `blind_statements_B.md` of the same folder may be used as proved; the ones that are needed are repeated below).

## Conventions

- I = [0,1], 3I = [−1,2]. Complex scalars. For a weight w ≥ 0 on ℝ, L²(w) is L²(w(x)dx).
- Ξ is a finite multiset of N ≥ 1 real numbers (points ξ with multiplicities m(ξ), Σ m(ξ) = N), and
  H(Ξ) = span_ℂ{ x^r e^{iξx} : ξ ∈ Ξ, 0 ≤ r < m(ξ) }, dim H(Ξ) = N.
- An absolute constant is a number that depends on nothing. log is the natural logarithm.

## Statement

**Theorem 9.** There is an absolute constant C_9 with the following property. For every N ≥ 1 there is a weight w_N on ℝ, depending only on N, with

e^{−2} 1_I ≤ w_N ≤ 1_{3I},

such that for every multiset Ξ of N real numbers the space H(Ξ) has a basis u_1,…,u_N which is orthonormal in L²(w_N) and satisfies

sup_{x∈I} |u_j(x)| ≤ C_9 (1 + log(1 + log N))^4 for j = 1,…,N.

One can take w_N(x) = exp( −2e^{−2A} cosh(2A(x − ½)) ) for x ∈ 3I and w_N(x) = 0 for x ∉ 3I, with A = log(C_0 N) and a suitable absolute constant C_0.

## What may be used

Any theorem published in a refereed journal or in a standard book, with exact citation and a check of its hypotheses; for example Turán's lemma (sup_{J'}|f| ≤ (4e|J'|/|J|)^{N−1} sup_J|f| for f ∈ H(Ξ), bounded intervals J ⊂ J') and the Nikolskii-type inequality |f(x)|² ≤ (N/δ)∫_{x−δ}^{x+δ}|f|² for f ∈ H(Ξ), x ∈ ℝ, δ > 0 (P. Borwein, T. Erdélyi, Proc. Amer. Math. Soc. 134 (2006), 3243–3246). In addition, from the earlier files:

- *(from B, Theorem 6 with ε = ½.)* There is an absolute constant C_6 such that every multiset Ξ of N ≥ 1 real numbers has a partition Ξ = Ξ_1 ∪ … ∪ Ξ_r, max Ξ_i < min Ξ_{i+1}, with Σ_i diam Ξ_i ≤ 2C_6 N and Σ_i ∫_I |v_i|² dx ≤ C_6 ∫_{[−1/2,3/2]} |v|² dx for all v ∈ H(Ξ), where v = Σ v_i, v_i ∈ H(Ξ_i).
- *(from A, Theorem 1.)* If ℋ is a Hilbert space of dimension n, a_y ∈ ℋ (y in a finite set Y), |a_y| ≤ 1 and Σ_y |⟨v,a_y⟩|² ≤ B|v|² for all v ∈ ℋ, B ≥ 1, then ℋ has an orthonormal basis v_1,…,v_n with |⟨v_j,a_y⟩| ≤ C(1+log B)^4 n^{−1/2}, C absolute.
- *(from A, proof of Theorem 3.)* If Ξ' has n points and diam Ξ' ≤ Kn, K ≥ 1, and ℋ' = H(Ξ') with the inner product of L²(3I), then there are finitely many vectors a_y ∈ ℋ' with ‖a_y‖ ≤ 1, Σ_y |⟨f,a_y⟩|² ≤ C(K+1)‖f‖² and max_{x∈3I} d(x)|f(x)| ≤ max{ ‖f‖, 3n^{1/2} max_y |⟨f,a_y⟩| } for all f ∈ ℋ', where d(x) = min(x+1, 2−x).
- *(from A, Theorem 2, absorption.)* If f_1,…,f_D is an orthonormal basis of a D-dimensional inner product space of bounded functions on a set X and (1/D)Σ_j sup_X|f_j|² ≤ M², then the space has an orthonormal basis g_1,…,g_D with sup_X|g_j| ≤ C_2 M, C_2 absolute.

## What is not claimed

- It is not claimed that the factor (1 + log(1 + log N))^4 can be removed for an inner product given by a weight, nor that it is necessary. (For general inner products between C^{−1}‖·‖²_{L²(I)} and C‖·‖²_{L²(3I)} there is no loss: Theorem 5 of `blind_statements_B.md`.)
- No explicit constants, no explicit bases.

Report: proved (with your proof), false (with a counterexample), or not reconstructed. State every extra hypothesis that you need.
