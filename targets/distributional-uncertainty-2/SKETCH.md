Curated by Paata Ivanisvili

# N130 (main), N131 (second): sketch of ideas

Constructor, wave 2, started 02:14 PT, Tuesday 22 December 2026. This file 04:02 PT.
**Main problem: N130**, one-sided uncertainty principle for decay in distribution. Earlier work: `targets/one-sided-distribution-uncertainty/` (Theorem M: one side pointwise, the other in distribution, sharp Morgan constant) and `targets/one-sided-distribution/NOTE.md` (obstruction report of tonight, idea list).

Notation: f in L^2(R), f^(xi) = int f e^{-2 pi i x xi} dx. alpha(a) = inf over E in R_-, |E| <= a, of int_{R_- minus E} |f|^2 (the best rearranged tail on R_-); tau(a) = int_{-inf}^{-a} |f|^2; beta, sigma the same for f^. Question (a): is there C with liminf e^{Cab}(alpha(a)+beta(b)) > 0 for every f not 0?

## Idea 1 (opposite direction): counterexamples from spiky functions
- Gaussian combs (self-dual, spikes on both sides): distribution order only 1 on each side. Spikes with fast profiles and shrinking widths give any time order, but every time spike spreads over all frequencies in R_-, and Morgan's theorem for the spike profile gives 1/p+1/q >= 1. No counterexample to (c). [heuristic]
- Hybrid case (f = 0 on R_- off a set of finite measure, f^ of distribution order q > 1): far pieces oscillate at different rates in xi and cannot cancel each other off a small set; the free half-line x > 0 adds an H^2(C_-) function. The finitely-many-pieces case seems impossible; infinitely many pieces: undecided. [heuristic]

## Idea 2: Nazarov's qualitative argument (one-sided Amrein-Berthier) made quantitative
After modulating (which only helps) and dilating, the frequency set can be taken of measure 1/7 while the time side gets a decay constant tending to infinity. The construction with an outer trigonometric polynomial then gives a uniformly bounded H^2 function of a half-disc that is close to f on (-1,0). [proved, but no contradiction] Reason: dilation squeezes the bulk of f to the origin, so the limit carries no information; and at a single scale no contradiction exists (outer functions can be tiny on most of R_- and large on a small set).

## Idea 3: use the free half-line as an analytic function, one side at a time
If f^ is small on (-inf,-b) (a tail condition), then e^{2 pi i b x} f is almost an H^2(C_+) function, whatever the exceptional set of f is. Evaluating the Poisson-Jensen inequality at height 1/b above a point where f is not 0 costs only a constant (e^{-2 pi}), and the harmonic measure of R_- minus any set of measure a is about 1/(pi a b). This gives the rate at most e^{-4 pi^2 ab} for EVERY f not 0. **Survives: Theorem 1.**

## Idea 4: is 4 pi^2 attained?
Given any F, multiply F^ by an outer function of modulus e^{-2 pi^2 ab} on (-inf,-b) and 1 elsewhere, and translate by a: the phase slope of the outer function near frequency 0 is exactly cancelled by the translation. The new function is close to F, vanishes on (-inf,-A-a), and has frequency tail e^{-4 pi^2 ab} beyond -b. Iterating over scales, or Baire category: **generic f attain the rate 4 pi^2** along a sequence. **Survives: Theorem 2.** So the constant in question (a) is at least 4 pi^2 (before: more than 2 pi, from the Gaussian).

## Idea 5: a superlinear gain from scattered exceptional sets?
Polynomial multipliers (no cost in time) and Chebyshev polynomials of e^{2 pi i xi/B} (translates of F) give at most a linear gain and constants below 2 pi^2 per unit. A far piece at distance X >> A cannot help the main piece; it only doubles the frequency exceptional set. So no refutation of (a) was found this way. [heuristic, partly proved]

**Target fixed at 03:50 PT:** Theorems 1 and 2 (sharp rate in question (a) when one of the two conditions is a tail condition). Both conditions in distribution: still open.
