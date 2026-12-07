"""Optimise min U_tt over boundary LOCAL maxima of b (any number of them), and separately at the global max with
unimodality, over univalent polynomial maps of degree deg.  usage: neumann_opt.py seed deg mode(any|uni) iters"""
import numpy as np, sys, warnings
warnings.filterwarnings("ignore")
from scipy.optimize import minimize
from neumann import solve, univalent, T, M


def local_max_Utt(c):
    S = solve(c)
    b = S['b']; h = 2 * np.pi / M
    js = [j for j in range(2, M - 2) if b[j] >= b[j - 1] and b[j] >= b[j + 1]]
    out = []
    for j in js:
        b2 = (b[j + 1] - 2 * b[j] + b[j - 1]) / h ** 2
        out.append((b2 / np.abs(S['dz'][j]) ** 2, j))
    db = np.diff(b)
    ncrit = int(np.sum(np.sign(db[1:]) != np.sign(db[:-1])))
    return out, ncrit, S


def obj_factory(deg, mode):
    def obj(x):
        c = list(x[:deg - 1] + 1j * x[deg - 1:])
        if not univalent(c, nr=30, nt=360):
            return 5.0
        out, nc, S = local_max_Utt(c)
        if not out:
            return 5.0
        if mode == 'uni':
            if nc != 1:
                return 2.0 + 0.1 * nc
            return out[0][0]
        return min(o[0] for o in out)
    return obj


if __name__ == "__main__":
    seed = int(sys.argv[1]); deg = int(sys.argv[2]); mode = sys.argv[3]; iters = int(sys.argv[4])
    rng = np.random.default_rng(seed)
    obj = obj_factory(deg, mode)
    best = (np.inf, None)
    for rs in range(4):
        kk = np.arange(2, deg + 1, dtype=float)
        x0 = 0.15 * rng.normal(size=2 * (deg - 1)) / np.concatenate([kk, kk]) ** 2
        r = minimize(obj, x0, method='Nelder-Mead', options=dict(maxiter=iters, maxfev=iters, xatol=1e-5, fatol=1e-7))
        print("restart %d: U_tt = %.5f" % (rs, r.fun), flush=True)
        if r.fun < best[0]:
            best = (r.fun, r.x)
    x = best[1]; c = x[:deg - 1] + 1j * x[deg - 1:]
    print("BEST mode=%s deg=%d U_tt=%.5f coeffs=%s" % (mode, deg, best[0], np.array2string(c, precision=4, separator=',')))
