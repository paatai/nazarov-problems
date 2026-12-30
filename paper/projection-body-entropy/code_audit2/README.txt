Curated by Paata Ivanisvili
Programs of paper auditor 2 (N108). Evidence only; floating point, no error bounds.
identity3.py    test of Theorem 1.2(a) for d = 3 (three densities)
counter_S.py    S(K), S(Pi K) for bodies of revolution in R^3 with narrow polar bumps (one-dimensional quadrature)
counter_S2.py   run of counter_S.py for eps = 1e-2 ... 1e-12: S(Pi K) > S(K) for eps <= 1e-8
cross.py        cross-check of counter_S.py with the spectral method of the integrator's program
counter_zonoid.py, counter_zonoid2.py   the same for zonoids K = Z(f0), f0 > 0 with a thin equatorial band
lemmas.py       Lemma 4.1, (3.2), (6.4), Remark 3.2, Proposition 10.1(c)
thin.py         sign and size of Delta(N) in the thin limit (d = 3, Gaussian heights), minimised over the shapes
R_all_d.py      R(f) >= 0 for zonal f, 3 <= d <= 8 (3593 densities, no violation), R from (10.4) with d+1 in place of 4
Rnarrow.py      R(f) for d = 3 with a polar bump and an equatorial band of widths down to 1e-6 (12 densities, all values positive)
poly_tv.py, poly_ratio.py   polytopes in R^3: m_i against q_i, and how narrow the bumps must be for S(Pi K) > S(K) (formal leading term)
jac.py          Jacobian of the map vertices -> facets, d = 3, 4, 5 (used in improvement 1)
