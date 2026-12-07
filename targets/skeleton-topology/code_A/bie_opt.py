"""Maximise U_nn at the GLOBAL boundary maximum s of the Neumann potential (zero-free, |D| = pi/2) over Fourier curves.
U_nn(s) > 0 at the global boundary maximum would force an interior maximum (counterexample to the hot-spot lemma).
U_nn from a fit U(s - d n) = U0 + U_nn d^2/2 + c3 d^3 (U_n(s) = 0) at three depths.
Shapes with necks narrower than 30 node spacings, or depth points outside D, are rejected; any positive value must still
be re-checked at higher N with check_bopt.py.
usage: bie_opt.py seed nstarts maxeval"""
import numpy as np, sys
from scipy.optimize import minimize
from neumann_bie import fourier_curve, is_simple, inside
from neumann_bie_sink import prepare_area, solve_sinks, U_at

N = 384
KS = [-3, -2, -1, 0, 2, 3, 4, 5]


def curve(x):
    c = {1: 1.0}
    for i, k in enumerate(KS):
        c[k] = x[2 * i] + 1j * x[2 * i + 1]
    return fourier_curve(c, N)


def Unn_at_max(x, j0=0):
    z0, dz0, d2z0 = curve(x)
    if np.min(np.abs(dz0)) < 0.05 or not is_simple(z0):
        return None
    z, dz, d2z, lam = prepare_area(z0, dz0, d2z0, np.pi / 2)
    hs = np.max(np.abs(dz)) * 2 * np.pi / N
    kap = (dz.conjugate() * d2z).imag / np.abs(dz) ** 3
    if np.max(np.abs(kap)) * hs > 0.15:
        return None
    # thin necks make the depth points cross to the other side (artefact found in the first runs)
    s = np.concatenate([[0], np.cumsum(np.abs(dz) * 2 * np.pi / N)])
    L = s[-1]; s = s[:-1]
    arc = np.abs(s[:, None] - s[None, :]); arc = np.minimum(arc, L - arc)
    Dm = np.abs(z[:, None] - z[None, :])
    if np.any((arc > 3 * Dm) & (Dm < 30 * hs)):
        return None
    S = solve_sinks(z, dz, d2z, j0, [])
    d = np.array([5, 9, 13]) * hs
    b1 = U_at(S, z - d[0] * S['n'])
    js = int(np.argmax(b1))
    P = z[js] - d * S['n'][js]
    if not inside(z, P).all() or np.any(np.min(np.abs(P[:, None] - z[None, :]), axis=1) < 0.8 * d):
        return None
    prof = U_at(S, P)
    M = np.stack([np.ones(3), d ** 2 / 2, d ** 3], 1)
    U0, unn, c3 = np.linalg.solve(M, prof)
    return unn, js


def obj(x):
    r = Unn_at_max(x)
    if r is None:
        return 10.0
    return -r[0]


if __name__ == "__main__":
    seed = int(sys.argv[1]); ns = int(sys.argv[2]); me = int(sys.argv[3])
    rng = np.random.default_rng(seed)
    best = (np.inf, None)
    for st in range(ns):
        x0 = rng.normal(size=2 * len(KS)) * 0.12 / np.repeat(np.abs(np.array(KS)) + 1, 2)
        if obj(x0) >= 10:
            continue
        res = minimize(obj, x0, method='Nelder-Mead', options=dict(maxfev=me, xatol=1e-4, fatol=1e-6))
        print("start %d: U_nn at global boundary max = %.4f (start %.4f)" % (st, -res.fun, -obj(x0)), flush=True)
        if res.fun < best[0]:
            best = (res.fun, res.x)
    print("best U_nn = %.4f (loop/hot spot needs > 0; disc: -1.5); x = %s" % (-best[0], np.round(best[1], 4)))
