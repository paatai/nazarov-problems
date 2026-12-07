"""Zero-free version of the inward-normal test of neumann_bie_sink.py (k = 0), at depths h..6h and 6h..12h."""
import numpy as np, sys
from neumann_bie import fourier_curve, is_simple, DESIGNS, smooth_polygon
from neumann_bie_sink import prepare_area, solve_sinks, U_at
rng = np.random.default_rng(int(sys.argv[1])); ntr = int(sys.argv[2]); N = 512
shapes = [(nm, *smooth_polygon([complex(*v) for v in V], N, keep=40)) for nm, V in DESIGNS.items()]
for it in range(ntr):
    K = rng.integers(2, 9); amp = rng.uniform(0.05, 0.45); c = {1: 1.0}
    for k in range(2, K + 1):
        c[k] = amp * (rng.normal() + 1j * rng.normal()) / k
    if rng.random() < 0.5:
        for k in range(2, K + 1):
            c[-k + 2 if -k + 2 != 1 else -1] = amp * (rng.normal() + 1j * rng.normal()) / k
    shapes.append(("rnd%d" % it, *fourier_curve(c, N)))
best = -np.inf; done = 0; fl = 0
for name, z0, dz0, d2z0 in shapes:
    if np.min(np.abs(dz0)) < 1e-3 or not is_simple(z0):
        continue
    z, dz, d2z, lam = prepare_area(z0, dz0, d2z0, np.pi / 2)
    hs = np.max(np.abs(dz)) * 2 * np.pi / N
    for j0 in range(0, N, N // 8):
        S = solve_sinks(z, dz, d2z, j0, [])
        L = [U_at(S, z - m * hs * S['n']) for m in (1.5, 3, 6)]
        js = int(np.argmax(L[1]))
        incr = max(L[1][js] - L[0][js], L[2][js] - L[1][js])
        done += 1; best = max(best, incr)
        if incr > 0:
            fl += 1; print(name, j0, "inward increase at boundary max", incr, flush=True)
print("done %d zero-free cases; max inward increment at boundary max = %.3e; flagged %d" % (done, best, fl))
