Curated by Paata Ivanisvili

# SKETCH: positive three-point forms and N051, N052(b)

Constructor A, Tuesday 22 December 2026. Written at 08:26 PT, after the first complete version of `constructor_A.md`; it records in which order the ideas were tried.
Main problem: N051 (with N052(b), the same question). Question (1) of the task first, then (2).

## (1) Do the results for good pairs extend to all pairs with a positive three-point form?

1. *Read all uses of "good".* They all go through the form with the kernel B of the paper at one fixed point x of the support. For the new pairs the positive kernel is B + N with a null form N, and N cancels only after integration over x. **Fails** as a direct extension.
2. *Another kernel that the reflectionless condition controls at one point and that is positive for more pairs?* The candidates are combinations of the transport kernel, the potential kernel and K(y).K(z), a two-parameter family. The multipliers of the transport kernel at frequency 0 have opposite signs for degree 0 and degree 2, so only multiples of B can be positive. **Survives as a negative answer:** Theorem 1.
3. *Average the base point.* The null forms cancel only if the base point ranges over a region much larger than the scales. This gives uniform rectifiability, which is known, and loses the single point. **Fails.**
4. *Cones: split off a line.* Blow-ups of a cone away from the vertex are products with a line, and the cross-section has an affine potential on its support; its pair is (n-1,d-1). **Survives:** Theorem 2.

## (2) The open case

5. *A quantity that is monotone in the scale.* For good pairs the truncated form at x is almost monotone; if it is bounded at one point, the measure is flat. For a measure that is not flat it tends to infinity at every point, although its averages over large balls stay bounded. **Survives only as a description:** Proposition 6.
6. *Weiss and Almgren formulas* for the degenerate equation div(s^{n-d} grad u) = 0 of the extension: the boundary terms diverge, because n-d <= -2. **Fails.**
7. *Green's formula on (support) x (0,infinity)* with the function s|X|^{-n-1} (positive, zero on the boundary, a supersolution for all tangent planes). First only for cones over minimal links; then it turned out that no cone structure, no condition on the singular set and only ONE minimal sheet is needed. **Survives:** Theorem 3, for all pairs.
8. *Supports with locally finite first variation.* Two blow-ups at a typical point of S; the direction of the first variation becomes constant, so that the monotonicity formula, averaged over S, controls the non-radial part. The limit is a union of half-planes with a common edge, which is excluded by Theorem 3 or by the touching lemma (F4). **Survives:** Theorem 4, for all pairs.
9. *What is missing for the full question:* control of the first-variation term in Green's formula for a suitable weight, or of the form at one single point. See Section 9 of the report.

Nothing here settles the open case.
