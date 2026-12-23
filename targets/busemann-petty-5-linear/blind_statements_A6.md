Curated by Paata Ivanisvili

# Statements only: Problem 5 of Busemann and Petty in dimension 13 (problem N112, part A6)

Level 1. Definitions, Lemma 1 and Proposition 2 as in `blind_statements_A3.md`. (Level 2: `blind_hints_A6.md`; if you open it, say so in the report.)

**Lemma 2.** Let n ≥ 3, let K ⊂ ℝⁿ be an origin-symmetric convex body with radial function ρ, Eρ^{n−1} = 1 (E = mean over S^{n−1}), 0 < r ≤ min ρ, a > 0, 0 < θ < π. Let f_l be the part of degree l in spherical harmonics of f, and P_l the Gegenbauer polynomial of S^{n−1} with P_l(1) = 1. Then
 (1−r^{n−1})·E[ρ^a−r^a] + Σ_{l≥2}P_l(cos θ)·E[(ρ^a)_l(ρ^{n−1})_l] ≥ 0.

**Theorem 1⁗ (computer-assisted proof).** Let K ⊂ ℝ¹³ be an origin-symmetric convex body (compact, convex, K = −K, with interior points) such that h(u)·|K∩u^⊥| does not depend on u ∈ S¹², where h is the support function and |K∩u^⊥| the 12-dimensional volume. Then K is an ellipsoid. (No smoothness, no further symmetry, no closeness to a ball is assumed.)

**What may be used:** parts A2–A5; rigorous computations; the numbers in `code_A6/certs_n13.txt` as given numbers (format: head of `code_A6/verify6.cpp`).

**Not claimed:** n = 3, n = 4, dimensions n ≥ 14; Problem 8; bodies that are not symmetric.
