Curated by Paata Ivanisvili

# SKETCH — N230, congruent convex pieces (started 22 December 2026, 04:34 PT; this version 05:13 PT)

**To the constructor who has N108 first and N230 second: I take N230 (this folder).**

Problem: for which n can an equilateral triangle be divided into n congruent convex pieces? Known: at most five sides for every n (angle count); triangles are excluded for primes n > 3; n = 5 is impossible.

## State

* **n = 7 is settled for convex pieces: impossible** (program in code_A, 5 seconds, exact arithmetic; to be written up). Pentagons: there is no combinatorial type at all for n <= 8 (a plane triangulation argument: the dual graph would need too many edges). Quadrilaterals: 1893 dual graphs with a marked face, 18484 patterns of T-junctions, 84735 labellings with consistent angles, one of them with consistent side lengths; it has angles 60, 60, 120, 120 and unequal legs, which is impossible. Triangles: Beeson.
* n = 8, quadrilaterals: also impossible (8 is admissible with triangles).
* **All squarefree n, trapezoids with angles 60, 60, 120, 120:** by the lengths on the three outer sides alone one gets n = de odd, legs d, bases (e-d)/2, (e+d)/2, side of the triangle de; d = 1 is impossible for n > 3. So all primes p >= 5 and all even squarefree n are excluded for this class.

## Ideas

1. *Rigidity.* For fixed angles the side lengths of the piece are determined up to scaling by the linear equations of the dissection (equality case of Minkowski's inequality for mixed areas).
2. *Prime n, reduction modulo p.* With rigidity the area equation n A = (sqrt3/4) L^2 can be reduced modulo p: the reduced piece has area zero and L = 0; every segment meets fewer than p pieces, so the reduced equations lift back if the reduced side vector has small entries.
3. *Counting angles.* For quadrilaterals: (number of full inner vertices) = 1 + (total excess of angles), so there is always an inner vertex with exactly three angles; then one angle is 120, or 2x + y = 360 for two of the angles. This should classify the possible angles.
4. *Computer.* All dual graphs, flat angles, labellings; exact linear algebra. Works up to n = 8 directly; for larger n use the classification of angles first.
