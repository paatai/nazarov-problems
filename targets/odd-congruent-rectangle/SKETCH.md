Curated by Paata Ivanisvili

# SKETCH — an odd number of congruent convex pieces in a rectangle (22 December 2026, begun 07:20 PT, final version 08:14 PT)

By-product of the work on N230 (folder `targets/congruent-pieces-small-n`). The question is not on a sheet: Yuan, Zamfirescu and Zamfirescu (Discrete Math. 339 (2016), Problem 4) and Rao, Ren and Wang (arXiv:2001.03289, Conjecture 1, Question 2) ask whether the pieces must be rectangles if a square (a rectangle) is divided into an odd number of congruent convex pieces.

## Ideas

1. *Characters with values in the roots of unity of 2-power order.* For the equilateral triangle a character chi of the group of directions with chi(-1) = -1 gives P*l + R*conj(l) = 3L. For a rectangle the right side is 0, because opposite sides cancel. P and R are congruent to the numbers of direct and of reversed pieces modulo the prime over 2; so for an odd number of pieces |P| = |R| is impossible, and l = 0 for every such character. **Survives; this is the main tool.** Separating the characters gives signed linear relations between the sides, one for each class of sides whose directions differ by a root of unity of odd order (up to sign).
2. *Quadrilaterals* (the case left open by Rao, Ren, Wang): two lines from idea 1. Survives.
3. *Pentagons.* Idea 1 leaves two shapes of classes (2 + 3 sides). Then counting of angles, 2-adic parity of the angles, and two elementary comparisons of angles in the pentagon (first version: signs in the closing equation). Survives, by hand; the grid control in code_A finds no exception.
4. *Opposite direction: a tiling with an odd number of non-rectangular convex pieces.* Excluded by the theorem; for even numbers right trapezoids exist, and in a regular hexagon three pentagons exist, so the relations of idea 1 cannot be improved in general.
5. *Area arguments and a 2-adic valuation of coordinates (Monsky).* Not needed; for quadrilaterals they do not see congruence.
