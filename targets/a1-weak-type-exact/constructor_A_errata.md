Curated by Paata Ivanisvili

# Errata to constructor_A.md (version with md5 0c3d8e58…)

**E1 (29 December 2026, 8:29 PM PT). Section 10, item 1, a NUMERICAL remark; no proof uses it.** The text says: "in all computations for a < b the jumps keep a, i.e. the smaller coordinate, fixed". This is false close to the diagonal. On a finer grid (Q = 2, mesh 0.015, 160 levels) the best jump from the points (a,b), a = 1.5, 1.57 ≤ b ≤ 1.65, keeps b fixed and goes to a₊ ≈ 1.22–1.25 and a₋ = 2a−a₊ > b, across the diagonal; the same for the other lines with a ≥ 1.5 that were tested up to a = 2.7, and for Q = 1.2 at a = 1.3. Away from the diagonal the statement agrees with the computations.
In the same item the sentence "on each line a = const curved pieces … alternate with affine pieces" agrees with the finer computation; more details are in `IDEAS_recursion.md`, Section 3.
Also new (NUMERICAL): for d = 1 the extremal lines below the top (x₄ < Qx₅) are not only the lines b = const of Theorem 3(c); in {a < b} there are points where W_p is affine in b and not in a.
