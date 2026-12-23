Curated by Paata Ivanisvili

# Programs of hostile audit A (N110; `../audit_hostile_A.md`, `../audit_hostile_A2.md`, `../audit_hostile_A3.md`, `../audit_hostile_A4.md`, `../audit_hostile_A5.md`)

Python 3 with numpy, scipy, sympy, mpmath; one core. Evidence only; the exceptions are the programs with exact arithmetic: `lemma6.py`, which recomputes the numbers of Lemma 6, and `a4_integrals_sym.py`, `a5_exact.py`, `a5_relation_exact.py`, `a5_ineq.py`. Notation of `constructor_A.md`; m = 1, 2, 4, 8, d = 3m+2, n = 3m+1.

| Program | What it does | Output |
|---|---|---|
| `lemma6.py` | exact: multipliers (2.1) and (E1) against recursions, Lemma 5, the bounds N_i, Θ_4, Θ_8 with a proof that the tails decrease; quadrature: Lemma 2 from the definitions; numerical: best constants for j ≤ 41 | `lemma6.out` |
| `best_const.py` | best constant of Lemma 6 for m = 1, up to j = 801 | `best_const.out` |
| `nonsmooth.py` | identity (6.2) for {λ_max ≤ 1} and {λ_max−λ_min ≤ 1} (30 digits), with a wrong pairing as a control | `nonsmooth.out` |
| `lemma7_8.py` | formulas (2.2) of `constructor_A2.md` for bodies with oscillating curvature; (6.2) for the hull of one orbit, left side = derivative of Vol(K+εL) | `lemma7_8.out` |
| `bodies.py seed list_of_m` | random invariant bodies: (6.2), and ℓ_m(P_K−A_K) with P_K and A_K by quadrature on the sphere, no multipliers | `bodies.out` |
| `second_order.py` | Proposition 3, the multipliers of m_φ and (2.3) for random φ, by quadrature on C_u | `second_order.out` |
| `ratio_far.py m seconds` | exact bodies: U/E with E = ∫(P_K−M_K)dσ, U = −ℓ_m(M_K−A_K); a counterexample in the class needs U/E = 1. Fixed bodies, then a random search for the maximum | `ratio_far.out` |
| `rough_m1.py` | Lemma 9 of `constructor_A2.md` for m = 1 and radii of curvature between 0.05 and 1.95 | `rough_m1.out` |
| `groups.py` | Corollary 4: orbits are symmetric under x → −x for even g | `groups.out` |
| `r8_check.py` | `constructor_A3.md`: (3.1), (4.1), Theorem 12 and the stronger statement of `../audit_hostile_A3.md`, Section 5, against direct geometry in ℝ⁸ | `r8_check.out` |
| `r8_hull.py` | `constructor_A3.md`: exact check in ℚ(√3) for hulls of one orbit | `r8_hull.out` |
| `a4_integrals_sym.py` | `constructor_A4.md`: the integrals (3.1) for symbolic a, b | `a4_integrals_sym.out` |
| `a4_moments.py` | the section formula (1.1), one orbit at a time: exact moments of order 0 to 5 against invariant theory, m = 2, 4 | `a4_moments.out` |
| `a4_expansion.py` | Lemma 22 for one orbit, 30 digits | `a4_expansion.out` |
| `a4_misc.py` | Lemma 24 from (1.1); all inequalities of Section 6 for 4000 random polygons | `a4_misc.out` |
| `a4_relation_polygons.py` | m = 4: Taylor coefficients of P_K and A_K at q for polygons, and ℓ_4(P_K−A_K) = 0 without smoothness; the expansion used in `../audit_hostile_A4.md`, Section 5 | `a4_relation_polygons.out` |
| `a5_exact.py` | `constructor_A5.md`, exact: all integrals by a second method; (3.2), (3.3), (3.5), (3.6), L_k, (5.3); f_ε(x) = E|⟨u_ε,g·x⟩| from the law of t, so (4.1) and the relation of order 8; writes its results to a file in the directory for temporary files | `a5_exact.out` |
| `a5_relation_exact.py` | exact: the relation of order m for every invariant convex body as a polynomial identity, m = 4, 8 (after `a5_exact.py`) | `a5_relation_exact.out` |
| `a5_ineq.py` | exact: p_1, …, p_4, positivity, Lemma 30, (6.1), (6.2), the last sum (after `a5_exact.py`) | `a5_ineq.out` |
| `a5_albert.py N` | explicit octonionic matrices: facts (i)–(iv), N random elements of F_4 against (1.1) | `a5_albert.out` |
| `a5_moments.py` | the section formula for m = 8, one orbit: exact moments of order 0 to 5 | `a5_moments.out` |
| `a5_expansion.py` | Lemma 29, part (k−p)_+³, for one orbit, 40 digits | `a5_expansion.out` |
| `a5_polygons.py` | 3000 random polygons: relation of order 8, expansion of the maximum, Lemma 31, all inequalities of Sections 4–7 (after `a5_exact.py`) | `a5_polygons.out` |
| `lemma6_f.py` | auxiliary: P_k′(0) in floating point | |

`bodies.out` was put together from several runs (different grids; the grid of the current program is the coarse one). The searches in `ratio_far.out` give lower bounds for the supremum of U/E, not upper bounds.
