Curated by Paata Ivanisvili

Numerical evidence quoted in Section 7 of the paper. No proof depends on these files.

| File | Content |
|---|---|
| `planar_nu.cpp`, `planar_nu.out` | nu_rho(T): mean number per unit area of the components of diameter at most rho of {g + T cos(y_1 + phi) = 0}, six values of T, 20500 windows of area 10^4 |
| `sphere_reg.cpp`, `sphere_20.out`, `sphere_40.out`, `sphere_80.out` | joint samples of N_rho(f_n) and h_n for n = 20, 40, 80 |
| `fit_b.py`, `fit_b.out` | fit of b_rho from the planar data and comparison with the sphere: `python3 fit_b.py planar_nu.out sphere_20.out sphere_40.out sphere_80.out` |
| `sphere_level.cpp`, `sphere_level.out` | number of components of {f_n = l} on the sphere and its regression on |f|^2, n = 20, 40 (Section 7.2): `./sphere_level 20 4000 21`, `./sphere_level 40 1500 22` |
| `check_order4.py`, `check_order4.out` | best constant for functionals in the chaos of order 4 on the sphere (Section 7.3). The program prints 4 pi n^2 lambda; the paper divides by \|X\| = 4 pi n(n+1), so its numbers are larger by the factor (n+1)/n: 5.01 to 6.79 for K >= 3 |

`g++ -O2 -o planar_nu planar_nu.cpp && ./planar_nu 20500 1 planar_nu.out` (number of windows, seed, output file).
