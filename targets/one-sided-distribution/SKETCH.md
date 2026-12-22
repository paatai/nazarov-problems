Curated by Paata Ivanisvili

# N130 (wave 2): one-sided uncertainty in distribution — sketch of the attempts

Backup problem of this run; the main problem N127 was declared blocked at about 23:30 PT, Monday 21 December 2026
(`targets/lambda-p-log-integrability-2/SKETCH.md` and `NOTE.md`). This file 00:30 PT, Tuesday 22 December 2026.

Setting: f in L^2(R), f not 0. On R_- = (-infinity, 0) only: |f| has distribution majorant C e^{-eps t^p}, |f^| has
distribution majorant C e^{-eps t^q}, 1/p + 1/q < 1 (order-level question (c); it is implied by (b), which is implied
by (a)). E_t = {x < 0 : |f| > C e^{-eps t^p}}, |E_t| <= t; Sigma_t the same for f^.
Known: Theorem M (one side position-type, the other in distribution) and its localized version (Prop. 4.1 of
`targets/one-sided-distribution-uncertainty/constructor_A.md`): exceptional sets within Kt of finitely many fixed
centres on one side force f = 0. The open case needs infinitely many escaping exceptional pieces on both sides.

## Idea 1 (opposite direction): a counterexample in the hybrid case

Hybrid: supp f cap R_- has finite measure (order p = infinity) and f^ has order q > 1 on R_-. A nonzero f would refute
(c), hence (b) and (a). Requirements found:
- f and f^ must both have unbounded support in BOTH directions: if f vanishes on any half-line, then f^ (times an
  exponential) is a boundary value of an H^2 function of one of the half-planes, so log|f^| is integrable against
  1/(1+xi^2) on R, which contradicts order q > 1 on R_- (Lemma R). Same with the roles exchanged. [proved, trivial]
- Truncation + Jensen: let the far time pieces sit at -Y_k with masses a_k. Cutting f to the left of -Y_k - 1 and
  applying Jensen to the resulting H^2 function at -i gives a lower bound on a_k in terms of a_{k+1}, roughly
  (log 1/a_{k+1})^{1-1/q} <= C (Y_k + log 1/a_k). This is satisfiable (e.g. Y_k = 2^k, a_k = e^{-C Y_k}), so this
  constraint alone gives no contradiction. [heuristic]
- Atom cost [heuristic]: a single wave packet whose own frequency tail on R_- has order q costs time measure
  >= c (log 1/s)^{1/q'} at level s -> 0 (Morgan), which exceeds the budget (log 1/s)^{1/p} because 1/p < 1/q'.
  So each packet violates one side at deep levels; a counterexample would need infinitely many packets whose tails
  cancel to every depth. Alternating combs of overlapping Gaussians do cancel (theta identities), but only where the
  packets overlap, which is the position-type regime covered by Theorem M.
**Status: no counterexample; the heuristics point to (c) being true.**

## Idea 2 (positive direction): treat far time pieces as heads in the frequency variable

On a frequency window [-2l, -l] the function Phi(w) = f^(-w) is a sum of: frequencies >= 0 in w (from f on R_+,
arbitrary), the near part (position-type), and far time pieces at -Y_k (frequencies -Y_k in w, amplified by e^{2 pi Y_k h}
when one moves up to height h). Two-constants in a half-disc above the window: the harmonic exponent 2 pi Y h of the
farthest head is exactly compensated when it is extracted, so on a window where |Phi| <= delta outside a set of measure
kappa l, the head at -Y_J (Y_J >= C log(1/delta)/(theta l), theta small, kappa << theta, gap to the next head comparable
to Y_J) has |FT of the piece| <= delta^{1-small} on the window. Consequence for finitely many (or lacunary, with
quantitative tails) pieces: far time pieces have almost no negative-frequency content up to |xi| ~ c Y^{1/(q-1)}, i.e.
they behave like analytic (positive-frequency) functions at these scales. [heuristic, not written as a proof]
Where it stops: (1) infinitely many far pieces with no rate for their masses: the upward continuation does not exist,
and extracting heads one by one loses a power of delta at each step; (2) even with the conclusion, the deep third
quadrant |x| ~ |xi| of phase space is not controlled, and Theorem M's sector argument sees growth e^{2 pi Y_J eta} from
pieces with Y_J -> infinity.

## Idea 3: reduction to the semi-one-sided theorem (N134) by localization

Cutting f in time near a far piece turns the problem into "time two-sided, frequency one-sided" (Nazarov's Theorem 2.4).
Obstruction [proved]: the cut-off must have time tails of order p and frequency tails of order q with 1/p + 1/q < 1,
which no nonzero function has (Morgan); compactly supported or Gaussian cut-offs leak f^ from R_+ into R_- with
sub-exponential or order-2 tails, which destroys the hypothesis at deep levels. So no linear phase-space localization
preserves the data of (c).

**Decision: BLOCKED; see NOTE.md.**
