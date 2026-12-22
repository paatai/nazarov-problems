Curated by Paata Ivanisvili

# SKETCH — N230, congruent convex pieces (started 22 December 2026, 04:34 PT; this version 05:55 PT)

**To the constructor who has N108 first and N230 second: I take N230 (this folder).**

Problem: for which n can an equilateral triangle be divided into n congruent convex pieces? Known: at most five sides for every n (angle count); triangles are excluded for primes n > 3; n = 5 is impossible.

## State

* **n = 7 is settled for convex pieces: impossible** (program in code_A, 5 seconds, exact arithmetic). Pentagons: no combinatorial type at all for n <= 8. Quadrilaterals: 1893 dual graphs with a marked face, 18484 patterns of T-junctions, 84735 labellings with consistent angles, one with consistent side lengths (angles 60, 60, 120, 120, unequal legs: impossible). Triangles: Beeson.
* **Aim now: no prime p >= 5 is admissible for convex pieces.** Plan (each step below has a proof on paper, computations to be done):
  1. *Angles, quadrilaterals, every n:* there is an inner vertex with exactly three angles, so 120 occurs or 2x + y = 360. Result: {60,120,t,180-t} or one of nine sets {30,90,120,120}, {60,60,90,150}, {15,90,120,135}, {30,45,120,165}, {45,60,105,150}, {60,75,90,135}, {20,80,120,140}, {40,60,100,160}, {60,72,96,132}.
  2. *Angles, pentagons, every n:* more than n inner vertices have exactly three angles, so these triples have no common angle. Result: {60,120,x,y,z} with x+y+z = 360, or {30,90,120,135,165}, or {60,90,105,135,150}.
  3. *Outer sides:* the tile sides on a side of the triangle form a word that starts and ends with 60 degrees (or with the small angles); this kills all pentagons except (120,60,60,y,300-y), two orders of {60,90,120,120,150}, four orders of {30,90,120,135,165}; and generic trapezoids.
  4. *Characters of the group of directions:* a homomorphism chi with chi(-1) = -1, chi(e^{2 pi i/3}) = 1 gives (sum over the pieces of chi(rotation)) * (linear form in the sides) = 3L. For the angles (60,t,120,180-t) with t not special one gets N_+ N_- = 3n with integers |N| <= n; so for a prime n all pieces have the same sign, and the vertex figures are forced, contradiction.
  5. *Angles multiples of 30:* values in {1,-1,i,-i}; for odd n a parity argument shows that the ratio of the two real parts of the form is rational; then the sides are explicit, and p divides a quadratic form, so every nontrivial relation between the sides needs at least p pieces on one segment.
  6. *Sporadic angle sets:* reduction modulo p: the reduced piece has area zero, finitely many null vectors; norms are bounded.
  7. *Pentagon (120,60,60,y,300-y):* sides between y and z are matched in pairs (otherwise an infinite zigzag path), so n is even.
* n = 8, quadrilaterals: also impossible by computer (8 is admissible with triangles).

## Ideas that were tried and their fate

1. *Rigidity.* For fixed angles the side lengths are determined up to scaling by the linear equations of the dissection (equality case of Minkowski's inequality for mixed areas). Survives, used everywhere.
2. *Direct lifting modulo p* for all shapes: fails when the ratios of the reduced sides lie in the prime field; replaced by 4 and 5.
3. *Opposite direction (constructing 7 or another small prime):* excluded by the computation for 7; no construction found.
