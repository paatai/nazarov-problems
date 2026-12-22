Curated by Paata Ivanisvili

# Statements for a blind reconstruction (level 1): tilings by straight polyiamonds

Only definitions, hypotheses and claims. Please prove or refute from this file alone.

## Definitions

* All polygons are closed and non-degenerate. A polygon Q is *tiled by copies of P* if Q is the union of finitely many polygons with pairwise disjoint interiors, each congruent to P (all isometries of the plane, including reflections, are allowed).
* `T_N` (N ≥ 1 an integer) is the equilateral triangle with side N.
* Let m ≥ 3 be odd and k = (m−1)/2 (so k ≥ 1). `P_m` is the union of m consecutive unit equilateral triangles in a row, that is, the isosceles trapezoid with parallel sides k+1 and k, legs of length 1 and angles 60°, 60°, 120°, 120°.
* For integers R ≥ 1 and L ≥ 1, `D(R,L)` is the isosceles trapezoid with parallel sides L and L+R, legs of length R and angles 60°, 60°, 120°, 120°. (So P_m = D(1,k). In units of the area of the unit equilateral triangle, the areas are |P_m| = m, |D(R,L)| = R(R+2L), |T_N| = N².)
* λQ denotes the copy of Q scaled by the factor λ.
* `S` is the set of all integers n ≥ 1 for which an equilateral triangle can be written as a union of n pairwise congruent sets with disjoint interiors, each of which is a finite union of closed polygons (a piece need not be connected; one isometry moves a whole piece).

## Claims

**Theorem 1 (trapezoids).** For every odd m ≥ 3 there are integers R_0 = R_0(m) and L_0 = L_0(m) such that for all integers R ≥ R_0 and L ≥ L_0:
D(R,L) is tiled by copies of P_m if and only if m divides R(R+2L).

**Theorem 2 (triangles).** For every odd m ≥ 3 there is an integer N_0 = N_0(m) such that for all integers N ≥ N_0:
T_N is tiled by copies of P_m if and only if m divides N².

**Theorem 3 (scaled copies).** For every odd m ≥ 3 there is an integer λ_0 = λ_0(m) such that for every integer λ ≥ λ_0 the polygon λP_m is tiled by λ² copies of P_m.

**Corollary 4 (congruent dissections of the equilateral triangle).** For every integer n ≥ 1 there is an integer k_0(n) such that for every integer j ≥ k_0(n) an equilateral triangle can be divided into exactly n·j² pairwise congruent convex polygons (each with at most four sides). In particular n·j² ∈ S for every n ≥ 1 and all j ≥ k_0(n): for every n, all but finitely many of the numbers n·j², j = 1, 2, 3, …, belong to S.

## Black boxes

Only standard textbook facts are used. No theorem from the research literature on tilings is needed, and none should be assumed.

## Not claimed

* No bound for R_0, L_0, N_0, λ_0, k_0(n) is claimed.
* The set S is not determined; in particular it is not claimed that 7 ∈ S, nor that any specific number n < n·k_0(n)² belongs to S.
* Nothing is claimed about N < N_0(m), and nothing about polyiamonds with an even number of cells.
