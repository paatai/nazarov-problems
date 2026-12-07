"""(Q-b) U_nn at the GLOBAL boundary maximum of the Neumann potential with k interior sinks (|D| = pi/2 + k pi),
over Fourier curves and sink positions. U_nn > 0 there means a saddle-type boundary maximum (a loop around zeros if b
is unimodal). Same guards as bie_opt.py (curvature resolution, necks, fit points inside); sinks at distance >= 0.3
from the boundary.
usage: bie_opt_sink.py mode seed n k   (mode = sample: n random cases; mode = opt: n Nelder-Mead starts of 800 evals)"""
import numpy as np, sys
from scipy.optimize import minimize
from neumann_bie import fourier_curve, is_simple, inside
from neumann_bie_sink import prepare_area, solve_sinks, U_at
from bie_opt import KS

N = 384


def evaluate(x, k):
    c = {1: 1.0}
    for i, kk in enumerate(KS):
        c[kk] = x[2 * i] + 1j * x[2 * i + 1]
    z0, dz0, d2z0 = fourier_curve(c, N)
    if np.min(np.abs(dz0)) < 0.05 or not is_simple(z0):
        return None
    z, dz, d2z, lam = prepare_area(z0, dz0, d2z0, np.pi / 2 + k * np.pi)
    hs = np.max(np.abs(dz)) * 2 * np.pi / N
    kap = (dz.conjugate() * d2z).imag / np.abs(dz) ** 3
    if np.max(np.abs(kap)) * hs > 0.15:
        return None
    s = np.concatenate([[0], np.cumsum(np.abs(dz) * 2 * np.pi / N)]); L = s[-1]; s = s[:-1]
    arc = np.abs(s[:, None] - s[None, :]); arc = np.minimum(arc, L - arc)
    Dm = np.abs(z[:, None] - z[None, :])
    if np.any((arc > 3 * Dm) & (Dm < 30 * hs)):
        return None
    bs = [lam * complex(x[16 + 2 * j], x[17 + 2 * j]) for j in range(k)]
    B = np.array(bs)
    if not inside(z, B).all() or np.min(np.abs(B[:, None] - z[None, :])) < 0.3:
        return None
    if k == 2 and abs(bs[0] - bs[1]) < 0.3:
        return None
    S = solve_sinks(z, dz, d2z, 0, bs)
    d = np.array([5, 9, 13]) * hs
    js = int(np.argmax(U_at(S, z - d[0] * S['n'])))
    P = z[js] - d * S['n'][js]
    if not inside(z, P).all() or np.any(np.min(np.abs(P[:, None] - z[None, :]), axis=1) < 0.8 * d):
        return None
    M = np.stack([np.ones(3), d ** 2 / 2, d ** 3], 1)
    unn = np.linalg.solve(M, U_at(S, P))[1]
    return unn, js, min(abs(z[js] - b) for b in bs)


def random_x(rng, k):
    x = rng.normal(size=2 * len(KS)) * 0.12 / np.repeat(np.abs(np.array(KS)) + 1, 2)
    return np.concatenate([x, rng.uniform(-0.6, 0.6, size=2 * k)])


if __name__ == "__main__":
    mode, seed, n, k = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rng = np.random.default_rng(seed)
    if mode == "sample":
        vals = []
        while len(vals) < n:
            r = evaluate(random_x(rng, k), k)
            if r is not None:
                vals.append(r)
        u = np.array([v[0] for v in vals]); dist = np.array([v[2] for v in vals])
        i = int(np.argmax(u))
        print("k=%d: %d cases; U_nn at global boundary max: max %.4f, median %.4f; best case: sink distance to s %.3f"
              % (k, n, u.max(), np.median(u), dist[i]))
        print("U_nn deciles:", np.round(np.quantile(u, np.linspace(0, 1, 11)), 3).tolist())
    else:
        best = (np.inf, None)
        for st in range(n):
            x0 = random_x(rng, k)
            if evaluate(x0, k) is None:
                continue
            f = lambda x: 10.0 if (r := evaluate(x, k)) is None else -r[0]
            res = minimize(f, x0, method='Nelder-Mead', options=dict(maxfev=800, xatol=1e-4, fatol=1e-6))
            r = evaluate(res.x, k)
            print("start %d: U_nn = %.4f (start %.4f), sink distance to s %.3f" % (st, -res.fun, -f(x0), r[2]),
                  flush=True)
            if res.fun < best[0]:
                best = (res.fun, res.x)
        print("best U_nn = %.4f; x = %s" % (-best[0], np.round(best[1], 4).tolist()))
