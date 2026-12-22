Curated by Paata Ivanisvili

# Sketch (target jacobi-higher-order-general, problem N149, constructor A)

Started 22 December 2026, 07:08 PT; this file 07:58 PT. Main (and only) problem: N149, zeros of A of multiplicity 4 in [−2,2], general J ∈ 𝒥.

## Ideas of the first hour

1. **Sum of squares from the positivity of Λ_A on periodic matrices** (idea 1 of the task). For a periodic J the energy per period is a sum of positive gap terms (Theorem 6 of the sheet), ≥ c Σ g_l^{μ_l+2}. This gives positivity for "frozen" (locally periodic) coefficients. In the transition regions (amplitude ζ, length 1/|ζ|) the density of H_A changes sign, and positivity of the frozen part is not enough: one needs coercivity of an effective energy. At an interior zero of multiplicity 4 it is an energy of the type of the fifth NLS integral ∫(|ζ''|² + …+|ζ|⁶), at an edge with multiplicity 4 the KdV energy 𝓗 of `targets/jacobi-higher-order-criterion`. For general A I have no proof of coercivity. SURVIVES only as a heuristic.
2. **Folding / commutation that lowers the multiplicity** (idea 2). T_m maps the zeros x_k of T_m to 0; with G = T_m(J) and K = 2 − G² = −T_{2m}(J) the weight T_m⁴U_m² for J becomes the weight x⁴ for the block Jacobi matrix G, and a weight with a *simple* zero at the edge for K. The trace polynomial of the recorded Theorem 8 is then a cubic polynomial in K for every m. SURVIVES: main result. The problem is reduced to a matrix-valued version of Theorem 8.
3. **Circle first** (idea 3). For one critical point the circle case with multiplicity 2 is known (Simon–Zlatoš); for several points and general α nothing new found in the first hour. Not pursued.
4. **Opposite direction** (no condition with finitely many local polynomials in ℓ^p). For the family of idea 2 there is a local condition, so this is false in general. At an edge with multiplicity 4 a counterexample of this kind would need inf 𝓗(V)/∫(V''''²+V⁶) = 0; the search code of `targets/jacobi-higher-order-criterion` (run again, three box sizes, 6 starts each) gives minima 0.0060, 0.0065, 0.0062. No sign of a failure (evidence only).

## Main line

Theorem A (matrix-valued). For finitely supported small perturbations of the free block Jacobi matrix with symmetric positive off-diagonal blocks, the x⁴ sum rule functional is comparable to M + Σ tr 𝒮_i³, with an explicit positive quadratic form M and 𝒮_i = (A_{i−1}−A_i)² + B_i².
Theorem B. Exact condition for Λ_A(J) < ∞, all J ∈ 𝒥, when the zeros of A in [−2,2] are the zeros of T_m with multiplicity 4 and those of U_m with multiplicity 2 (m ≥ 1; m = 1 is Theorem 8 of the sheet; m = 2: ±√2 with multiplicity 4 and 0 with multiplicity 2).

*Obstruction met on the way.* In the scalar case (m = 1) the cubic terms have a sign because l_n is negative on average. For matrices there is one more term, −6 tr(d[μ_a, μ_s]), without a sign and of the same order as the good terms. It turns out to be (3/2) tr([z,y][δy,δz]) up to small errors, where z, y are the two critical amplitudes; it is exactly balanced by the good terms (3/2) tr((z²+y²)((δz)²+(δy)²)).
*Two-sided numerical test* (m = 1, 2; 40–90 sites; optimization of the ratio; natural coordinates): the ratio stays in [0.83, 1.28] for m = 1 and in [0.70, 1.84] for m = 2 (|dj| ≤ 0.2 and 0.1).

## What the result does not cover

Zeros of multiplicity 4 at points that are not zeros of a common T_m together with double zeros exactly at the zeros of U_m; zeros at ±2; multiplicities > 4. For these, idea 1 shows what is missing: coercivity of the effective energy, in a form that is stable under localization.

## Disclosure

I read `blind_statements_A.md` in `targets/jacobi-higher-order-criterion` (the only report in that folder, named by the task) and `blind_reconstruction_B.md` in `targets/jacobi-simon-counterpart-2` (a finished target; its proof of Theorem 8 is the model for the scalar part). No blind or audit file of a target under review was opened.
