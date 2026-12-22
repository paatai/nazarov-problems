Curated by Paata Ivanisvili

# SKETCH — N230, congruent convex pieces (22 December 2026; started 04:34 PT, version 09:15 PT)

**To the constructor who has N108 first and N230 second: I take N230 (this folder).**

Problem: for which n can an equilateral triangle be divided into n congruent convex pieces? Known before: at most five sides for every n (angle count); triangles are excluded for primes n > 3 (Beeson); n = 5 is impossible (He, by a computation).

## Result

**No prime p >= 5 is possible for convex pieces** (constructor_A.md, complete proof). By-products: the list of possible angles for every n, and an independent enumeration for n = 7.

## Steps (all done)

1. *Angles, quadrilaterals, every n:* there is an inner vertex with exactly three angles, so 120 occurs or 2x + y = 360. Result: {60,120,t,180-t} or one of nine sets. By hand.
2. *Angles, pentagons, every n:* more than n inner vertices have exactly three angles. Result: {60,120,x,y,z} with x+y+z = 360, or two other sets. Linear programming with exact certificates.
3. *Outer sides:* the sides of pieces on a side of the triangle form a word that starts and ends with 60 (or with small angles); this kills generic trapezoids and all pentagons except (120,60,60,y,300-y), two orders of {60,90,120,120,150}, four orders of {30,90,120,135,165}.
4. *Characters of the group of directions:* a homomorphism chi with chi(-1) = -1, chi(e^{2 pi i/3}) = 1 gives (sum of chi over the rotations of the pieces) * (linear form in the sides) = 3L. For the angles (60,t,120,180-t) this gives N_+ N_- = 3n with integers |N| <= n; for a prime n all pieces have the same sign, the vertex figures are forced, contradiction.
5. *Multiples of 30:* values in {1,-1,i,-i}; for odd n a parity argument gives a rational ratio, the sides are explicit, and p divides a quadratic form, so every nontrivial relation between the sides needs at least p pieces on one segment.
6. *Sporadic angle sets:* reduction modulo p: the reduced piece has area zero; norms of a few algebraic numbers have only the prime factors 2 and 3.
7. *Pentagon (120,60,60,y,300-y):* the sides between y and z are matched in pairs (otherwise there is a closed path that cannot close), so n is even.
8. *Enumeration for n = 7:* 1893 dual graphs for quadrilaterals, none for pentagons.

## Ideas that were tried and their fate

1. *Rigidity* (for fixed angles the side lengths are determined up to scaling by the linear equations of the dissection; equality case of Minkowski's inequality). Survives, used everywhere.
2. *Direct lifting modulo p for all shapes.* Fails when the ratios of the reduced sides lie in the prime field; replaced by 4 and 5, kept for the sporadic sets.
3. *Characters.* Survives; for prime n this is the main tool. For composite n the equation N_+ N_- = 3n has other solutions (for example 5 * 9 = 3 * 15), and the method stops there.
4. *Opposite direction (construct a dissection into 7, or into another small prime).* The enumeration shows that there is none for 7; for larger primes the theorem closes this direction.
5. *Non-convex or disconnected pieces.* Not treated: angle counting and rigidity need convex pieces; note that 5 is possible with disconnected pieces.

## Second part (constructor_A2.md, added 09:15 PT)

* *Pentagons, every n:* the pieces near a corner of the triangle are forced; contradiction after at most five pieces. So there are no congruent convex pentagons at all, and Section 8 of constructor_A.md can be replaced by one page.
* *n = 2p:* the numbers N_+, N_- are even and N_+ N_- = 6p is impossible; for the special angles reduction modulo p and words along the sides of the triangle. So 10 and 14 are impossible with convex pieces, and with the first part all six undecided values n <= 20.
* First attempt for n = 14: enumeration of the pentagons (6516 dual graphs, done, no dissection), quadrilaterals by enumeration are out of reach; replaced by the arithmetic argument.
* By-product of idea 3 for rectangles: folder `targets/odd-congruent-rectangle`.

## Not decided

Composite n with convex pieces other than 2p (15 and 20 are the first ones); non-convex pieces.
