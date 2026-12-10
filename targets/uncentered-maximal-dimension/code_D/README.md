Constructor D (fourth pass), numerics. Evidence only, not proof.

- `cube_coverage.py`: coverage function rho_U of the average of maximal centred cubes for U = (0,1)^n, K = [-1,1]^n, computed by the
  coarea formula and Gauss-Legendre quadrature in log r between breakpoints. Checks the centre value (= kappa_n), the n = 1 closed form
  1/2 log(1/(y(1-y))), and Monte Carlo statistics of rho over uniform y in U for n = 1, 2, 3, 5, 10, 20, 40.
- `cube_coverage_out.txt`: output of `OMP_NUM_THREADS=1 python3 cube_coverage.py` (single thread, about 39 s; seed 12345).

- `check_D2_1d.py`: sanity check, in dimension 1, of the transport inequality int (f-t)+ rho <= int (t-f)+ rho and of the first
  inequality of Proposition D2 (kappa_1 Phi(t)/t <= int over U minus E of rho), for random f on a grid; levels whose set {Mf > t}
  reaches the edge of the grid are skipped. Output `check_D2_1d_out.txt` (about 2 s; seed 7).

Requires Python 3 with NumPy and SciPy.
