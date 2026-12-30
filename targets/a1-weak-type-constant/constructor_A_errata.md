Curated by Paata Ivanisvili

# Errata to constructor_A.md (version with md5 e282ed41…)

**E1 (29 December 2026, 22:10 PT). Sections 5 and 6, item 1: a NUMERICAL remark; no proof uses it.** The text says that the power 2 in (1) and the rate K^{−1/2} are "probably not the best". This is not supported well enough. On my grids (160 levels) the local power D′²/(D′²−DD″) of D(c) = U(c,c,Q) goes from 1.98 at c/C = 0.5 to about 1.5 at 0.93 for Q = 2, and from 1.94 to about 1.8 for Q = 1.2; but for c/C > 0.93 D is smaller than or comparable with the error bound Q(Q−1)/160 = 0.0125 (Q = 2) of the computation. Constructor F sees a quadratic behaviour on a finer lattice near C. *Correct statement: whether 2 is the best power is not known.* The text for the sheet (SHEET_TEXT_A.tex) is changed.

**E2. Section 5: "C ≈ 4.56" for Q = 2 is the value on a grid.** Lattice values are lower bounds up to rounding; F's finer lattice suggests that C(2) is a little larger (4.58–4.60, NUMERICAL). The inequality (1) was tested with 4.56; with 4.60 the right side of (1) changes only slightly (0.0009 in place of 0.0006 at c = 4.33, where D ≈ 0.0157), so the test is not affected.
