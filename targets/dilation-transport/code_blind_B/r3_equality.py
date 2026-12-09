"""Equality structure in R1 (statement R3).

(1) Exact equality examples for the two-sided model ('tent') density p(x) = p_kappa(|x|)/2 (exact CDF, no truncation),
    kappa in {-0.5, 0, 0.5}:
    C1 = (al,-L] u [L,be)            (K minus C has ONE component)
    C2 = (al,-L] u {0} u [L,be)      (K minus C has TWO components; 0 is the common transport centre)
    B  = (-dL, 0) u (0, dL).
    We check (I2) on a fine grid of core points x and segment points y, and compare mu(A) with phi(s).
(2) Adding one more isolated core point -c (three components) breaks (I2) for this B, and the LP optimum drops below 1-phi(s).
(3) LP ratios for the configurations of (1)-(2) on refining grids.
"""
import numpy as np
from r1_lp import phi, solve

def tent(kap):
    if kap > 0:
        al, be = -1 / kap, 1 / kap
    else:
        al, be = -12.0, 12.0          # truncation (normalized restriction is still kappa-concave)
    def p(x):
        t = np.abs(x)
        if kap == 0:
            return np.exp(-t)
        return np.maximum(1 - kap * t, 1e-300) ** (1 / kap - 1)
    return al, be, p

def model_tail(kap):
    if kap == 0:
        return (lambda xi: np.exp(-xi)), (lambda u: -np.log(u))
    return (lambda xi: np.maximum(1 - kap * xi, 0.0) ** (1 / kap)), (lambda u: (1 - u ** kap) / kap)

def check_I2(kap, dl, L, extra_pts=(), M=4001):
    S, Sinv = model_tail(kap)
    cK = 1 / kap if kap > 0 else np.inf
    al, be = -cK, cK
    F = lambda x: np.where(np.asarray(x) <= 0, 0.5 * S(np.abs(x)), 1 - 0.5 * S(np.abs(x)))
    Finv = lambda u: np.where(np.asarray(u) <= 0.5, -Sinv(np.clip(2 * np.asarray(u), 1e-300, 1)),
                              Sinv(np.clip(2 * (1 - np.asarray(u)), 1e-300, 1)))
    s = F(-L) + 1 - F(L)
    def muC_left(x):            # mu(C cap (al,x)) for C = (al,-L] u pts u [L,be)
        return np.where(x <= -L, F(x), np.where(x <= L, F(-L), F(-L) + F(x) - F(L)))
    T = lambda x: Finv(muC_left(x) / s)
    Bmeas = lambda u, v: (np.clip(np.minimum(v, 0), -dl * L, 0) - np.clip(np.minimum(u, 0), -dl * L, 0)
                          + np.clip(np.maximum(v, 0), 0, dl * L) - np.clip(np.maximum(u, 0), 0, dl * L))
    lo_end = al + 1e-6 if np.isfinite(al) else -60.0
    xs = np.concatenate([np.linspace(lo_end, -L, M), np.linspace(L, -lo_end, M), [0.0], list(extra_pts)])
    worst = -np.inf
    for x in xs:
        z = float(T(x))
        ys = np.linspace(x, z, 2001)[1:]
        lo, hi = np.minimum(x, ys), np.maximum(x, ys)
        viol = Bmeas(lo, hi) - dl * (hi - lo)
        worst = max(worst, viol.max() if len(viol) else -np.inf)
    muB = (F(0) - F(-dl * L)) + (F(dl * L) - F(0))
    return s, 1 - muB, float(phi(s, kap, dl)), worst

if __name__ == '__main__':
    print("(1) exact examples: kappa, delta, L, s, mu(A), phi(s), max violation of (I2) over sampled (x,y)")
    for kap in [-0.5, 0.0, 0.5]:
        for dl in [0.3, 0.7]:
            L = 0.8 if kap > 0 else 1.5
            s, muA, ph, w = check_I2(kap, dl, L)
            print(f"   kappa={kap:4} delta={dl} L={L}: s={s:.6f} mu(A)={muA:.6f} phi(s)={ph:.6f}  max(I2 excess)={w:.2e}")
    print("(2) extra isolated core point -c in (-L,0): (I2) excess at x=-c for the same B")
    for kap in [0.0, 0.5]:
        dl, L = 0.5, (0.8 if kap > 0 else 1.5)
        for c in [0.2 * L, 0.6 * L, 0.95 * L]:
            s, muA, ph, w = check_I2(kap, dl, L, extra_pts=(-c,))
            print(f"   kappa={kap} delta={dl} c={c:.3f}: max(I2 excess) = {w:.4f}  (> 0: B no longer admissible)")
    print("(3) LP optimum / (1-phi(s)) on grids (tent density); columns: N, one gap, two gaps (+point 0), three gaps (+points 0,-c)")
    for kap in [0.0, 0.5]:
        dl = 0.5
        al, be, p = tent(kap)
        for N in [200, 400, 800]:
            xs = np.linspace(al, be, N + 1)
            L = 0.8 if kap > 0 else 1.5
            iL = int(np.argmin(np.abs(xs + L))); iR = int(np.argmin(np.abs(xs - L))); i0 = int(np.argmin(np.abs(xs)))
            ic = int(np.argmin(np.abs(xs + 0.5 * L)))
            C = np.zeros(N, bool); C[:iL] = True; C[iR:] = True
            r = []
            for pts in [set(), {i0}, {i0, ic}]:
                lp, bd, pb, s, st = solve(kap, dl, al, be, p, N, C, pts, 'full')
                r.append(lp / bd)
            print(f"   kappa={kap} N={N}: one gap {r[0]:.5f}   two gaps {r[1]:.5f}   three gaps {r[2]:.5f}")
