Curated by Paata Ivanisvili

# Statements only (target `heat-smoothing-p4`, second result; problem N213, p = 4, Gauss space)

Prove or refute each claim from this file alone. No proof is given here. If you are stuck, `blind_hints_A2.md` contains hints and the location of data files; please say in your report whether you opened it.
(The claims of `blind_statements_A.md` are a separate result; they are not needed here.)

## Setting
γ_m is the standard Gaussian measure on R^m, E the expectation with respect to it, He_n the monic Hermite polynomials of one variable, He_α(x) = ∏_i He_{α_i}(x_i), |α| = Σα_i. L = -Laplacian + x·grad, so L He_α = |α| He_α; S_t = e^{-tL}; ||f||_4 = (E f^4)^{1/4}.
V_{[d,D]}(R^m) is the real linear span of the He_α with d <= |α| <= D.

## Claims

**Theorem 1.** For every m >= 1 and every real f in V_{[d,D]}(R^m),
   E f^3 Lf >= λ E f^4,   and   ||S_t f||_4 <= e^{-λ t} ||f||_4 for all t >= 0,
for each of the following (d, D; λ):
(1,3; 23/25), (1,5; 89/100), (2,4; 44/25), (2,6; 42/25), (3,5; 257/100), (3,7; 243/100), (4,6; 84/25), (5,7; 41/10).

**Proposition 2.** The largest λ for which Theorem 1 holds for a window (d,D), for all m, is at most r, where r is the exact ratio E g^3 Lg / E g^4 of the following one-variable polynomials g:
(1,3) g = He_1 - (41/1000)He_3, r = 181358491957/196645919319 (0.92226);   (1,5) g = He_1 - (49/1000)He_3 + (29/10000)He_5, r = 0.89403...;
(2,4) g = He_2 - (6/125)He_4, r = 1063497898/602122037 (1.76625);   (2,6) g = He_2 - (611/10000)He_4 + (3/1250)He_6, r = 1.68923...;
(3,5) g = He_3 - (29/625)He_5, r = 798409945/308145739 (2.59101);   (3,7) g = He_3 - (79/1250)He_5 + (19/10000)He_7, r = 2.45594...;
(4,6) g = He_4 - (21/500)He_6, r = 3.42039...;   (5,7) g = He_5 - (47/1250)He_7, r = 4.26005....
So in every dimension the best constant for each window is within 4% of the best constant for functions of one variable.

## What is NOT claimed
- Not claimed: the inequality for other windows or for all tail functions; the heat smoothing conjecture for p = 4 in Gauss space or on the cube; that the λ are optimal.

## What to deliver
For each claim: VALID (with your own complete proof; a computer-assisted proof must be exact or use rigorous error bounds, and the program must be saved), VALID WITH FIXES, INVALID (counterexample or exact failing step), or NOT RECONSTRUCTED (name the smallest missing step). A floating point semidefinite program alone is not a proof.
