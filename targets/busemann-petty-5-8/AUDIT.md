# AUDIT — busemann-petty-5-8 (N112 = fifth, N113 = eighth Busemann–Petty problem)

Curated by Paata Ivanisvili.

## Claims under audit (constructor A, finished 2026-12-09 16:00 PT; `constructor_A.md`, 457 lines)
Both problems OPEN; no counterexample. [proved]: Lemma 1.1, Thm 1.2 (kink balance: every face of a BP5 body is a point or an (n−1)-dimensional strictly convex
zonoid facet; no faces of dimension 1..n−2), Cors 1.4–1.6 (no polytopes, cylinders, double cones; C¹ ⟹ strictly convex; ℝ³ bodies of revolution: polar-disc formula);
Prop. 2.1 (BP8 solutions C^∞₊, given Caffarelli), Prop. 2.2 / Cor. 2.3 (BP5 ∧ BP8 ⟹ ellipsoid, given Petty), Cor. 2.4 (K and K° both BP5 ⟹ ellipsoid, given MSY);
Prop. 2.7 (formal second-order Santaló increase); Lemmas 3.1–3.3, Prop. 3.4, Thm 3.5 (ℝ⁴ bodies of revolution: no ridge, strictly convex, endpoint curvature radii
Z²/R and R²/Z), Thm 3.6 (ℝ⁴: infinite-order contact with the ellipse E_(R,Z); real-analytic ⟹ ellipsoid), Prop. 3.8 (Radon meridians). [numerical]: Conjecture S
(Santaló monotonicity of I) in 271/271 tests; iteration and Newton searches find only the ball. Missing: Lemma F.

## Hostile audit A (bc-2c39682a…, `audit_hostile_A.md`), finished 2026-12-09 16:42 PT — recorded by the coordinator
VALID WITH FIXES; every [proved] claim survives; no fatal or serious mathematical error. Lemma 1.1's kink formula confirmed numerically; Thm 3.6's jet recursion
confirmed exactly to order 22; all six scripts rerun identically. Serious (novelty/attribution): no polytopes for n = 3 is Campi 1999 (n ≥ 4 Zhang 1999); no double
cones is Martini–Mustafaev 2012, Thm 8; no cylinders follows from Brunn in two lines; Thm 1.2 + Alfonseca–Kim 2015 makes BP5 bodies of revolution strictly convex for
all n ≥ 4 (not only n = 4), and "the equator is not a ridge" is known in substance. Minor: c₃ ≈ 0.62 should be 0.67; Conjecture S implies MSY only for convex bodies;
one-line gaps in Thm 1.2(ii), Thm 3.5(c), Cor. 1.6. Novelty: Thm 1.2, the remaining face exclusions, Cors 1.5–1.6, Lemmas 3.2–3.3, Prop. 3.4, the exact n = 4 radii,
Thm 3.6, Prop. 3.8, Prop. 2.7 and Conjecture S NEW AS FAR AS WE CAN TELL; Props 2.1–2.2, Cors 2.3–2.4 KNOWN IN SUBSTANCE (Caffarelli; Petty 1985; MSY).

## Blind reconstruction A (bc-512be65a…, `blind_reconstruction_A.md`), finished 2026-12-09 16:38 PT — recorded by the coordinator
R1, R3, R4, R5 proved from scratch, no extra hypotheses (R4's jet recursion also by exact computer algebra); R2 proved given Caffarelli, Marini–De Philippis 2014 and
MSY Thm 1.1 (hypotheses checked); R6 holds as a formal second-order statement. Discrepancies: R4's positive-curvature hypothesis is redundant; the regularity-free
form of Petty's theorem is Marini–De Philippis 2014 (Petty covered C² bodies).

## Coordinator's verdict (2026-12-09 16:43 PT)
**VERIFIED (hostile audit + blind reconstruction, level 1) for N112 (BP5):**
- every face of a convex body solving BP5 is a point or an (n−1)-dimensional strictly convex facet (a translate of an explicit zonoid); no faces of dimension 1..n−2;
  hence no body with a non-strictly-convex facet, a segment in the boundary, etc. solves BP5 (no polytopes: Campi 1999, Zhang 1999; no double cones:
  Martini–Mustafaev 2012; no cylinders: Brunn — credited); C¹ solutions are strictly convex — Thm 1.2 NEW AS FAR AS WE CAN TELL;
- BP5 bodies of revolution are strictly convex for every n ≥ 4 (Thm 1.2 + Alfonseca–Kim 2015);
- in ℝ⁴, a BP5 body of revolution has the endpoint curvature radii of the ellipse with the same axes, and (smooth near the pole and equator) contact of infinite order
  with it there; real-analytic BP5 bodies of revolution in ℝ⁴ are ellipsoids; a BP5 body of revolution in ℝ⁴ with a Radon meridian is an ellipsoid — NEW AS FAR AS
  WE CAN TELL;
- formal second-order increase of the Santaló functional under I near the ball (new; Conjecture S numerical).
**N112 → PARTIAL (modest).** **N113 (BP8): no progress claimed** — the BP8 statements (regularity; BP5 ∧ BP8 ⟹ ellipsoid; K, K° both BP5 ⟹ ellipsoid) are known in
substance. Apply the hostile's fixes (attributions; c₃; Conjecture S ⟹ MSY for convex bodies only; the three one-line gaps) and the blind's (redundant hypothesis;
Marini–De Philippis). Open: Lemma F (smooth meridians in ℝ⁴), odd n and n ≥ 6, the general problem. Paper: `paper/busemann-petty-5/` (version 1).

## Coordinator's note after the paper audits (2026-12-09 18:59 PT)
Both paper audits of `paper/busemann-petty-5/` (version 1) found the ℝ³ values of Ψ(IK) for bodies that are not of revolution biased upward (the support
function of IK was taken as a maximum over grid points, wrong at first order at ridges and conical points of IK). Corrected by two independent methods:
c₃ ≈ 0.69 (not 0.67 as recorded above); octahedron deficit ratio 0.691, exponent 0.635; Conjecture S still holds in every computed case. The verdict is
unchanged. Both audits also reproduced the least-squares restart and found the multipliers of Proposition D already in ANRY21 §9 (spectral gap in an
unrefereed 2026 preprint); the second-order expansion of the volume product remains new.
