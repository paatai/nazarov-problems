Curated by Paata Ivanisvili

# N130 (wave 2): obstruction report for the doubly distributional problem

Constructor, wave 2; 00:50 PT, Tuesday 22 December 2026. Backup problem, attempted after N127 was blocked
(`targets/lambda-p-log-integrability-2/NOTE.md`).
**Status: OBSTRUCTION.** Questions (a)-(c) stay open; no new theorem is claimed. The verified results of
`targets/one-sided-distribution-uncertainty/` (Theorem M, localized versions) are not repeated here.

Notation: f in L^2(R), f^(xi) = int f(x) e^{-2 pi i x xi} dx, R_- = (-infinity,0); |f| has order p on R_- if
|{x < 0 : |f(x)| > C e^{-eps t^p}}| <= t for t >= t_0; the same for f^. Question (c): orders p, q with 1/p + 1/q < 1
on R_- for f and f^ imply f = 0.

## Small facts used below [proved]

(F1) If f^ has order q > 1 on R_- and f vanishes a.e. on some half-line (left or right), then f = 0. Proof: if f = 0 on
(-infinity,-R) (resp. (A,infinity)), then e^{-2 pi i R xi} f^ (resp. e^{2 pi i A xi} f^) is a boundary value of an H^2
function of the lower (resp. upper) half-plane, so int log|f^| dxi/(1+xi^2) > -infinity unless f = 0; but order q > 1 on
R_- gives int_{R_-} log^-|f^| dxi/(1+xi^2) >= int_{t_0}^infinity (eps t^q - log C)_+ dt/(1+t^2) = infinity by
rearrangement (the weight decreases in |xi|, and log^-|f^| is less than eps t^q - log C only on a set of measure <= t).
[] So a counterexample to (c) must have f and f^ (exchange the roles) with unbounded support in both directions, and by
Proposition 4.1 of the earlier report its exceptional sets on both sides must not stay within K t of finitely many fixed
centres, for any K.

(F2) No linear localization in phase space preserves the hypotheses of (c). Precisely: let 1/p + 1/q < 1, p, q > 1.
There is no function phi with |phi| <= C e^{-eps x^p} for x > 0, |phi - 1| <= C e^{-eps |x|^p} for x < 0 and
|phi^(xi)| <= C e^{-eps |xi|^q} for |xi| >= 1. Proof: phi is entire and bounded on |Im z| <= 1 (its Fourier transform
decays super-exponentially away from 0, and phi is bounded on R). By the two-constants theorem in discs around real
points the decay in x persists on |Im z| <= 1/2 with a smaller eps, so by Cauchy's estimates |phi'(x)| <= C' e^{-eps' |x|^p};
and phi'^(xi) = 2 pi i xi phi^(xi) is O(e^{-eps' |xi|^q}) for |xi| >= 1 and bounded for |xi| <= 1. By Morgan's theorem
(two-sided orders p, q with 1/p + 1/q < 1, any constants) phi' = 0; but phi'^(0) = int phi' = -1. []
In particular one cannot cut f near a far exceptional piece and apply the semi-one-sided theorem (N93, Theorem 2.4):
compactly supported cut-offs leak f^ from R_+ to R_- with sub-exponential tails, Gaussian ones with tails of order 2.

## Where each approach stops

1. **Counterexample in the hybrid case** (supp f cap R_- of finite measure, f^ of order q > 1 on R_-; a nonzero f would
   refute (c), (b) and (a)). A nonzero function g with pointwise |g^(xi)| <= C e^{-eps |xi|^q} on R_- has
   |{x < 0 : |g| > s}| >= c (log 1/s)^{1/q'} for a sequence s -> 0 [proved: Theorem M with the roles exchanged and
   arbitrarily large time constants], more than the budget (log 1/s)^{1/p}, since 1/p < 1/q'. So every single wave packet
   breaks one of the two conditions at deep levels, and a counterexample needs infinitely many packets whose tails cancel
   to every depth. The only cancellations I found (alternating combs of overlapping Gaussians, i.e. theta identities)
   need overlapping packets, that is, the position-type regime of Theorem M. Quantitative constraints from truncation and
   Jensen's inequality on the masses of the far pieces are satisfiable, so they do not decide the hybrid case. [heuristic]
2. **Far time pieces as "heads" in the frequency variable.** On a frequency window where |f^| <= delta outside a set of
   relative measure kappa, a two-constants argument (harmonic measure is insensitive to the fragmentation of the bad set)
   can extract the farthest of finitely many separated far time pieces and shows that its Fourier transform is at most
   delta^{1-small} there: far pieces at -Y look analytic (positive frequencies) up to |xi| ~ c Y^{1/(q-1)}. [heuristic,
   for finitely many pieces] It does not pass to infinitely many pieces: their masses have no a priori rate, the upward
   continuation of f^ does not exist, and extracting pieces one at a time loses a power of delta at every step. The
   region |x| ~ |xi| -> infinity of the third quadrant stays uncontrolled.
3. **Removing the free half-line x > 0.** Multipliers from H^infinity of the upper half-plane keep "f^ small on R_-", but
   they can be small on R_+ only up to log-integrability (order < 1), so they never produce two-sided time decay of order
   p > 1; multipliers of exponential type (Beurling-Malliavin) fatten every component of the scattered exceptional sets
   (route F6 of the earlier note).

## Smallest missing statement

(R) Let f in L^2(R), f not 0, and let f^ have order q > 1 on R_-. Then limsup_{s -> 0} |{x < 0 : |f(x)| > s}| /
(log 1/s)^{1/q'} > 0, q' = q/(q-1).
(R) says that the far pieces of f cannot conspire to beat the time cost (log 1/s)^{1/q'} of a single wave packet. It is
known if the level sets L_s = {x < 0 : |f| > s} stay within K |L_s| of finitely many fixed centres as s -> 0 (Proposition 4.1
and Theorem M with arbitrarily large time constants), so it is open only for escaping pieces. (R) implies (c): order p on R_- with 1/p < 1/q'
gives |{x < 0 : |f| > s}| = O((log 1/s)^{1/p}) = o((log 1/s)^{1/q'}). Conversely (b) with a finite constant K(q') implies
(R). Evidence for (R): the packet count above and Remark 4.4 of the earlier report (p = 2); evidence against: none found.

References: N93 = F. L. Nazarov, St. Petersburg Math. J. 5 (1994), 663-717. Morgan's theorem as quoted on the sheet N130.
