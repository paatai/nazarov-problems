Curated by Paata Ivanisvili

# Hostile audit B of `targets/quasiperiodic-halos/lead_level_sets.md` (Theorem L, problem N223)

**EARLY VERSION (01:25 PT, 22 December 2026).** Audited file: md5 a93b0c95fa08109b9019b1dd3ff103a6. No `blind_*` file was opened.

## Preliminary verdict

**Theorem L: VALID.** Every step was checked line by line: the interval f_i ∈ (u−M^{−β_i}, u+2M^{−β_i}] on the cube, the exceptional set of levels (depends on the dyadic M only, so it serves all real N ∈ [M,2M)), Borel–Cantelli, Step 2, the recursion β_{i−1}/2 = β_i/2+2β_i/a, |T_n| < 1, and Step 4 (only the number of bad sections is used, so their position in the order does not matter).

In preparation (first derivations done, being checked):
1. Simplification: for almost every u the monotone functions G_i(u) = |{f_i ≤ u}| are differentiable at u; this replaces Chebyshev and Borel–Cantelli and gives thin sections ≤ C_u N^{n−i}δ^a at once. Consequence: the exceptional set of levels has Hausdorff dimension 0.
2. A criterion ("thin sections are rare, with a power rate, at every scale") that implies the bound for all large N, and three classes for which it holds at *every* level, resp. for the set itself: domains with Hölder (in particular Lipschitz) boundary in every dimension; bounded semialgebraic and globally subanalytic sets with interior points, in particular all polyhedra; superlevel sets of semialgebraic and subanalytic functions.
3. Stability: N^{n−ε} additional or missing lattice points are harmless (a coset of qℤ^n avoids them).
4. L_N(W)/ln N → ∞ for every bounded connected open W, unconditionally.
5. Finite perimeter: no result is possible for sets defined up to null sets, by item (i) of the sheet.
6. Literature.
