"""Re-check the optimiser's best shapes (bie_opt.py) at higher resolution, with inside tests and geometry diagnostics.
usage: check_bopt.py  (shapes hard-coded from bopt_61.txt / bopt_62.txt)"""
import numpy as np
from neumann_bie import is_simple, inside
from neumann_bie_sink import prepare_area, solve_sinks, U_at
from bie_opt import KS
import bie_opt

X = {"bopt_61": [-0.0964, -0.0045, 0.0196, -0.1351, 0.1774, 0.105, 0.2406, 0.0929, -0.0093,
                 0.0845, -0.0149, -0.0059, -0.0042, 0.0031, 0.0313, 0.0627],
     "bopt_62": [-0.0015, -0.0017, -0.0009, -0.059, 0.6626, 0.0318, -0.2, 0.0918, -0.0269,
                 0.047, -0.0072, 0.0317, 0.0035, -0.011, -0.0112, -0.0373]}

for name, x in X.items():
    x = np.array(x)
    for N in [384, 1024, 2048]:
        bie_opt.N = N
        z0, dz0, d2z0 = bie_opt.curve(x)
        z, dz, d2z, lam = prepare_area(z0, dz0, d2z0, np.pi / 2)
        sp = np.abs(dz); kap = (dz.conjugate() * d2z).imag / sp ** 3
        hs = np.max(sp) * 2 * np.pi / N
        idx = np.arange(N); arc = np.minimum(np.abs(idx[:, None] - idx[None, :]), N - np.abs(idx[:, None] - idx[None, :]))
        Dm = np.abs(z[:, None] - z[None, :]); Dm[arc < N // 20] = np.inf
        neck = Dm.min()
        S = solve_sinks(z, dz, d2z, 0, [])
        r = bie_opt.Unn_at_max(x)
        line = "%s N=%d: simple=%s min|dz0|=%.3f max|kappa|=%.1f neck=%.4f hs=%.4f" % (
            name, N, is_simple(z0), np.min(np.abs(dz0)), np.max(np.abs(kap)), neck, hs)
        if r is not None:
            unn, js = r
            d = np.array([5, 9, 13]) * hs
            P = z[js] - d * S['n'][js]
            line += " | fit U_nn=%.3f at node %d, depth pts inside=%s" % (unn, js, inside(z, P).tolist())
        print(line, flush=True)
    # global comparison at N = 2048: boundary layer vs interior grid
    lay = z - 2 * hs * S['n']
    Ub = U_at(S, lay)
    xs = np.linspace(z.real.min(), z.real.max(), 160); ys = np.linspace(z.imag.min(), z.imag.max(), 160)
    G = (xs[None, :] + 1j * ys[:, None]).ravel()
    G = G[inside(z, G)]
    dist = np.min(np.abs(G[:, None] - z[None, :]), axis=1)
    G = G[dist > 6 * hs]
    Ug = U_at(S, G)
    print("%s N=2048: max U on layer(2hs)=%.5f at node %d; max U on interior grid (dist>6hs, %d pts)=%.5f at %s; "
          "|a0-argmax_grid|=%.3f" % (name, Ub.max(), int(np.argmax(Ub)), G.size, Ug.max(), np.round(G[np.argmax(Ug)], 3),
                                     abs(G[np.argmax(Ug)] - S['a0'])), flush=True)
