Curated by Paata Ivanisvili

# Blind statements D (level 1): bases that are orthonormal on an interval and bounded inside it, for every finite set of frequencies (problem N187)

Only definitions, hypotheses and conclusions. Prove or refute the statements from this file alone.

## Conventions

- Complex scalars. For a finite multiset Z of N ≥ 1 complex numbers ζ with multiplicities m(ζ), Σ m(ζ) = N, let
  H(Z) = span_ℂ{ x^r e^{iζx} : ζ ∈ Z, 0 ≤ r < m(ζ) }, dim H(Z) = N.
- J = (a,b) is a bounded interval, d(x) = min(x−a, b−x) for x ∈ J. L²(J) is taken with Lebesgue measure.
- An absolute constant is a number that depends on nothing.

## Statements

**Theorem U.** There is an absolute constant C_U such that for every finite multiset Z of complex numbers and every bounded interval J the space H(Z) has a basis u_1,…,u_N which is orthonormal in L²(J) and satisfies

|u_j(x)| ≤ C_U d(x)^{−1/2} for all x ∈ J and j = 1,…,N.

**Corollary.** For every finite multiset Ξ of real numbers the space H(Ξ) has a basis u_1,…,u_N which is orthonormal in L²([−1,2]) and satisfies sup_{x∈[0,1]}|u_j(x)| ≤ C_U.

## What may be used

Any theorem published in a refereed journal or in a standard book, with exact citation and a check of its hypotheses; and the following statement, which was proved and checked in an earlier part of this project.

**(Abs)** If f_1,…,f_N is an orthonormal basis of an N-dimensional inner product space of bounded functions on a set X and N^{−1}Σ_j sup_X|f_j|² ≤ M², then the space has an orthonormal basis g_1,…,g_N with sup_X|g_j| ≤ 8M.

## What is not claimed

- No explicit constant and no explicit basis.
- It is not claimed that [−1,2] can be replaced by [0,1] in the Corollary. (It cannot: take one frequency of multiplicity N.)
- It is not claimed that the inner product of L²(J) can be replaced by other inner products.

Report: proved (with your proof), false (with a counterexample), or not reconstructed. State every extra hypothesis that you need.
