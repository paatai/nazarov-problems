"""Re-check a bie_opt_sink.py optimum at higher N: U_nn fit at the global boundary maximum, number of local maxima of
U along a thin boundary layer (proxy for the modality of b), and interior grid maximum vs boundary-layer maximum.
usage: check_sink.py k x1 x2 ... (the printed parameter vector)"""
import sys
import numpy as np
import bie_opt_sink as B
from neumann_bie import fourier_curve, inside
from neumann_bie_sink import prepare_area, solve_sinks, U_at

k = int(sys.argv[1]); x = np.array([float(t) for t in sys.argv[2:]])
for N in [384, 1024, 2048]:
    B.N = N
    r = B.evaluate(x, k)
    print("N=%d: %s" % (N, "rejected by guards" if r is None else "U_nn=%.4f at node %d, sink distance %.3f" % r),
          flush=True)
c = {1: 1.0}
for i, kk in enumerate(B.KS):
    c[kk] = x[2 * i] + 1j * x[2 * i + 1]
z, dz, d2z, lam = prepare_area(*fourier_curve(c, 2048), np.pi / 2 + k * np.pi)
bs = [lam * complex(x[16 + 2 * j], x[17 + 2 * j]) for j in range(k)]
S = solve_sinks(z, dz, d2z, 0, bs)
hs = np.max(np.abs(dz)) * 2 * np.pi / 2048
Ub = U_at(S, z - 2 * hs * S['n'])
nmax = int(np.sum((Ub > np.roll(Ub, 1)) & (Ub > np.roll(Ub, -1))))
xs = np.linspace(z.real.min(), z.real.max(), 160); ys = np.linspace(z.imag.min(), z.imag.max(), 160)
G = (xs[None, :] + 1j * ys[:, None]).ravel(); G = G[inside(z, G)]
G = G[np.min(np.abs(G[:, None] - z[None, :]), axis=1) > 6 * hs]
G = G[np.min(np.abs(G[:, None] - np.array(bs)[None, :]), axis=1) > 0.05]
Ug = U_at(S, G)
print("N=2048: local maxima of U on the 2h layer: %d; layer max %.5f; interior grid max %.5f" % (nmax, Ub.max(), Ug.max()))
