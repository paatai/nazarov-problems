Curated by Paata Ivanisvili

# N162, second step: from exp(C log^C n) to a polynomial bound for convex polygons — sketch

Started 11:46 PT, 22 December 2026 (after the checks of Theorem A).

**Where the logarithms are lost in Theorem A.** References are tiny discs around all later nodes; costs are positive and are summed with Cauchy–Schwarz.

**New idea (deterministic Key Lemma, no local law).** x_0 on a side S of a convex polygon, at distance d_0 from the nearest vertex c. In `leja-complex-3` two references P_1, P_2 on S around x_0 at distances a, b fail, because a node y seen from x_0 under an angle in (pi/4, 3pi/4) costs about ab/(2|y-x_0|^2). Remedy: a third (fourth, ...) reference Q elsewhere on the polygon with a SMALL weight of order ab/d_0^2.
Second-order linear programme (a, b -> 0): find a positive measure c on Gamma \ {x_0} and a real number kappa_1 (shift along S) with
 G(y) = int log|(y-z)/(y-x_0)| dc(z) + kappa_1 Re 1/(y-x_0) - (1/2) Re 1/(y-x_0)^2 <= 0 on Gamma \ {x_0}.
Always solvable with c = C * (harmonic measure of Gamma \ D(x_0, eps d_0) seen from x_0): the pair gains 1/(2u^2) near x_0. For convex polygons a finite set at scale d_0 is enough: the barycentre of the references lies in x_0 + (cone of the polygon), so far nodes give a first-order gain.
Right angle, d_0 = 1, Q = 0.3 i on the other side, weight 0.85ab: all signs are right (hand computation).
Vertex as base point: two rays, triangle inequality, reduces to the real line for every angle.

**To do.** Strategy with incomplete reference sets (references may only be placed on nodes when they appear); transition from scale >> d_0 to scale << d_0 with O(1) switches; then I_tau <= C (D/Delta)^C for all points on the boundary of a convex polygon, hence polynomial Lambda_n for every uniformly perfect K on it.

## Outcome (12:17 PT)
Obstruction, written in `constructor_A2.md`. Proved: Lemma S (small modulus of continuity of log|w_m| along sides of polygons with interior angles < 3π/2, in the metric |dx|/d(x)) and Remark V (Key Lemma at a vertex). Missing for polynomial growth on the square: statement (P) on plateaus of log|w_m| near vertices. The deterministic Key Lemma with extra references of small weight (above) does not work: the references need not exist, and near a vertex their weights become too large.
