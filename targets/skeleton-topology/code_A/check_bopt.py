"""Re-check the optimiser's best shapes (bie_opt.py) at higher resolution, with inside tests and geometry diagnostics.
usage: check_bopt.py [names]  (shapes hard-coded from bopt_6*_unguarded.txt / bopt_6*.txt)"""
import sys
import numpy as np
from neumann_bie import is_simple, inside
from neumann_bie_sink import prepare_area, solve_sinks, U_at
from bie_opt import KS
import bie_opt

X = {"unguarded_61": [-0.0964, -0.0045, 0.0196, -0.1351, 0.1774, 0.105, 0.2406, 0.0929, -0.0093,
                      0.0845, -0.0149, -0.0059, -0.0042, 0.0031, 0.0313, 0.0627],
     "unguarded_62": [-0.0015, -0.0017, -0.0009, -0.059, 0.6626, 0.0318, -0.2, 0.0918, -0.0269,
                      0.047, -0.0072, 0.0317, 0.0035, -0.011, -0.0112, -0.0373],
     "guarded_61": [-0.0289, -0.1182, 0.0003, 0.0213, 0.0656, -0.0019, -0.0074, 0.003, 0.0047,
                    -0.0534, -0.01, -0.0426, 0.0413, 0.0992, 0.0151, 0.0045],
     "guarded_62": [0.0084, 0.0367, -0.0249, -0.1545, -0.1229, 0.0163, 0.0135, 0.0412, 0.0999,
                    0.0282, 0.0187, 0.0532, 0.0495, -0.0061, 0.057, 0.0091],
     "kguard_61": [-0.0038, -0.1079, 0.0012, -0.0123, 0.0722, 0.0011, -0.0242, 0.0055, 0.0099,
                   -0.0769, 0.0031, 0.0267, 0.0287, 0.0769, -0.0018, 0.0123],
     "kguard_62": [0.0209, 0.0272, -0.0022, -0.0604, -0.0353, 0.0385, 0.3013, -0.0719, 0.1983,
                   -0.0037, 0.0096, -0.0368, 0.0269, -0.0719, 0.0119, -0.0628]}
if len(sys.argv) > 1:
    X = {k: v for k, v in X.items() if k in sys.argv[1:]}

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
