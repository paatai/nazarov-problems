import numpy as np
from neumann_bie import fourier_curve, is_simple, DESIGNS, smooth_polygon
from neumann_bie_sink import prepare_area, solve_sinks, U_at
rng = np.random.default_rng(51); ntr = 80
shapes = [(nm, None) for nm in DESIGNS]
target = None
for it in range(ntr):
    K = rng.integers(2, 9); amp = rng.uniform(0.05, 0.45); c = {1: 1.0}
    for k in range(2, K + 1):
        c[k] = amp * (rng.normal() + 1j * rng.normal()) / k
    if rng.random() < 0.5:
        for k in range(2, K + 1):
            c[-k + 2 if -k + 2 != 1 else -1] = amp * (rng.normal() + 1j * rng.normal()) / k
    if it == 20:
        target = dict(c); break
print({k: np.round(v, 3) for k, v in target.items()})
for N in (512, 1024, 2048):
    z0, dz0, d2z0 = fourier_curve(target, N)
    z, dz, d2z, lam = prepare_area(z0, dz0, d2z0, np.pi / 2)
    sp = np.abs(dz); kap = (dz.conjugate() * d2z).imag / sp ** 3
    hs = np.max(sp) * 2 * np.pi / N
    S = solve_sinks(z, dz, d2z, 0, [])
    lay = z - 0.05 * S['n']
    Ul = U_at(S, lay); js = int(np.argmax(Ul))
    depths = np.array([0.02, 0.03, 0.05, 0.08, 0.12, 0.2, 0.3])
    prof = U_at(S, z[js] - depths * S['n'][js])
    print(N, "hs=%.4f" % hs, "js", js, "kappa(s)=%.3f" % kap[js], "min|dz|=%.3f" % np.min(sp), "profile:", np.round(prof - prof[0], 5))
