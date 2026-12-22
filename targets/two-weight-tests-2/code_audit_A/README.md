Curated by Paata Ivanisvili

# Programs of the hostile audit A (N017, `../audit_hostile_A.md`)

Evidence only; no proof depends on them. Python 3 with numpy and scipy, floating point unless stated otherwise, one core, each run below 5 minutes. All in dimension n = 2.

| Program | What it tests | Output |
|---|---|---|
| `lemma1_lp.py` (`fine` for the grid 17 × 17) | Lemma 1 (ε = 1/16) and Lemma 6 as linear programmes: smallest possible value of the largest test term over all ν on a grid | `lemma1_lp.out`, `lemma1_lp_fine.out` |
| `lemma1_rotation.py` | the same for e^{iNθ}/r², N = 1, …, 12, and with one truncation only | `lemma1_rotation.out` |
| `ratio_search.py 1 3` | search for large 𝒜/(𝒯+𝒯^t), 2 to 10 atoms, common atoms allowed, p = 2, 1.3, 4 | `ratio_search.out` |
| `ratio_grid.py 60` | the same with both measures on a 4 × 4, 5 × 5, 6 × 6 grid, p = 2; `inf` = all tests vanish (one Riesz kernel) | `ratio_grid.out` (overflow warnings removed) |
| `check_parts.py` | exact: Lemma 5 (one coordinate), Lemma 1 Step 4; numerical: the identity in the remark, the example of Theorem 2, example O2 | `check_parts.out` |
| `remark_axes.py` | fix F3: one-sided limits of f; exact check of the example with the Beurling–Ahlfors kernel | `remark_axes.out` |
| `haar_o4.py` | the pointwise claim in O4 for random and optimized dyadic doubling measures (upper bounds for the minimum) | `haar_o4.out` |

"riesz1" = one Riesz kernel y_1/|y|³, "rot7" = e^{7iθ}/r², "spiral" = e^{i(3θ+4log r)}/r². In `ratio_*` the tests and 𝒜 are computed with one square for each set of atoms that a square can cut out, and with 9 truncations; so the printed ratio is an approximation, not a bound, and a search gives no upper bound for the supremum.
