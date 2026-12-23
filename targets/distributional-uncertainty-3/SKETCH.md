Curated by Paata Ivanisvili

# N130, form (a) with both conditions in distribution: sketch

Started 04:17 PT, 22 December 2026. Nothing in this file is a claim.
Result (05:55 PT): form (a) is blocked, see `NOTE.md` (it contains the open problem N134); by-product for N131 in `constructor_A.md`.
The text below is the state at 04:30 PT.

Question. R_- = (-infinity,0), alpha_f(a) = inf { int_{R_- \ E} |f|^2 : E in R_-, |E| <= a }, beta_f(b) = the same for the
Fourier transform. Is there a finite C such that, for every f != 0, liminf_{a,b -> infinity} exp(C a b) (alpha_f(a)+beta_f(b)) > 0?

Known from `targets/distributional-uncertainty-2/` (under audit): if one of the two exceptional sets is the interval next to 0, the
sharp constant is 4 pi^2. So C >= 4 pi^2 is necessary here, and the open point is two fragmented exceptional sets.

## Ideas (04:17-04:30 PT)

1. Duality. It is enough to approximate, for phi in a total set, by u with small L^2 norm of u^ on R_+ + Sigma, small L^2 norm of
   phi - u on R_+ + E, and ||u|| = exp(O(ab)). Only errors tending to 0 are needed.
2. Counterexamples. By density and category it is enough to spoil one pair of levels at a time, near a given f.
3. If |f| <= A exp(-c x^2) and |f^| <= A exp(-c xi^2) on R_-, the statement holds with C = C(c). So a counterexample needs heavy tails.
4. Finitely many components: constants that depend on the number of components (heuristic).
5. Random periodization (the two-sided proof) needs that the period times the measure of the exceptional spectrum is < 1; the free
   half-line of frequencies destroys the finite number of terms; the Zak transform keeps "almost anti-analytic" in one variable.

## Numerics (only as a guide)

`rate_hp.py` (400 bits, 192 points, x in (-5,5)): the largest amplitude exponent M over f with <f, Gaussian at 0> = 1, ||f|| <= 10.

| exceptional sets | product of measures | M |
|---|---|---|
| intervals (0,.7), (0,.7) | 0.49 | 26.3 |
| intervals (0,1), (0,1) | 1 | 44.1 |
| both (0,.5)+(1.5,2) | 1 | 25.9 |
| both (0,.5)+(1,1.5) | 1 | 40.0 |

So in these small cases scattered sets are weaker than intervals: no sign of a counterexample.

## Plan

(i) proof by a choice of a good level or by an iteration; (ii) dual interpolation; (iii) counterexample by sets matched to a lattice;
(iv) if nothing works by about 08:00 PT, write the exact obstruction in NOTE.md.
