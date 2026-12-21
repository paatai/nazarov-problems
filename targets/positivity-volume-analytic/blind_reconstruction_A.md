Curated by Paata Ivanisvili

# Blind reconstruction A (level 1) — target `positivity-volume-analytic` (N084, N227)

**EARLY VERSION (to be refined).** Written before the preprint arXiv:2609.11444 was opened.

| Claim | Verdict (preliminary) | Status of the proof |
|---|---|---|
| P2 harmonic functions | VALID | own complete proof (outline below, details follow) |
| P1 analytic manifolds | VALID | same proof, almost monotone frequency + analytic extension |
| P3 harmonic polynomials | VALID | lower bound from P2; example by pole pushing |
| P4 spheres | VALID | example of P3 transplanted by scaling at the north pole |
| P5 literature | not yet checked | |

## Route (outline)
1. Frequency N(r) is (almost) nondecreasing. With delta = c/log(Lambda), Lambda = N(1), at least 3/4 of the ~1/delta annuli of width delta
   satisfy N(outer) <= 2 N(inner). It is enough to find volume >= c delta^n of {u>0} in each good annulus: the sum is c delta^{n-1}.
   If N(1/2) < (log Lambda)^3, pass to the ball of half the radius (the loss 2^{-n} is compensated by the drop of log Lambda).
2. In a good annulus take x_0 with |u(x_0)| about the L^2 norm on the sphere |x| = r_j. On B(x_0, c delta), Q = 3 N delta >> log(1/delta):
   |u| <= e^Q |u(x_0)| (also for the holomorphic extension), and |u| <= e^{-aQ}|u(x_0)| on the part that lies c' delta deeper inside.
3. F = Q^{-1} log|u| is plurisubharmonic, F <= 1, F(0) = 0. If {u>0} has very small proportion in the ball, then at most points
   |grad log|u|| <= eta Q: at most points the function has bounded doubling at scale K/Q (one-variable lemma, weak type (1,1)), and there the mean
   value property together with the small measure of {u>0} gives |grad u(x)| <= C (Q/K)|u(x)|.
4. One-variable flatness lemma: a subharmonic F on the disc, F <= 1, F(0) >= -1, symmetric, with |F'| <= eta on the real segment outside a set of
   measure eps, is almost constant on the segment. This contradicts step 2 (F(0) = 0 but F <= -a on a fixed part of the segment).
