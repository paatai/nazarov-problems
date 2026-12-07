"""Killer search for growth of (LT)/(X) beyond Q on self-similar two-child 2x2 weights (see ifs_testing.py).

For a target Q, maximize the exact local testing constant T = max(T_W, T_V) at I0 (= T_loc of the infinite self-similar
family, both directions) subject to [W]^dy <= Q (soft penalty), over 20 real parameters:
  A_i = R(a) diag(e^s, e^t) R(b)   (i = 1, 2; general invertible 2x2 up to sign),
  gadget j: w_j = B^T B, B = diag(e^x, e^y) R(c);  w_j^{1/2} v_j w_j^{1/2} = R(psi) diag(1+e^m1, 1+e^m2) R(psi)^T.
Reported: T/Q, the diagonal part D/Q^2 and the cross part Z/Q^2 (sup over e of the (X) terms / (Q^2 <V>_{I0} e.e)).
Linear conjecture <=> T/[W]^dy bounded.  Single-threaded; ~0.5 ms per evaluation.
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import sys
import time
import numpy as np
from scipy.optimize import minimize
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ifs_testing import analyse, gadget


def R(t):
    c, s = np.cos(t), np.sin(t)
    return np.array([[c, -s], [s, c]])


def build(p):
    A1 = R(p[0]) @ np.diag(np.exp(p[1:3])) @ R(p[3])
    A2 = R(p[4]) @ np.diag(np.exp(p[5:7])) @ R(p[7])
    gs = []
    for j in range(2):
        q = p[8 + 6 * j: 14 + 6 * j]
        B = np.diag(np.exp(q[0:2])) @ R(q[2])
        gs.append(gadget(B, 1 + np.exp(q[3]), 1 + np.exp(q[4]), q[5]))
    return A1, A2, gs[0], gs[1]


def evaluate(p):
    try:
        r = analyse(*build(p))
    except np.linalg.LinAlgError:
        return None
    if r is None or not np.isfinite(r['T']) or not np.isfinite(r['a2']):
        return None
    return r


def obj(p, Q):
    r = evaluate(p)
    if r is None:
        return 50.0
    over = max(0.0, np.log(r['a2'] / Q))
    return -np.log(r['T'] / Q) + 200.0 * over ** 2


def report(p, tag):
    r = evaluate(p)
    a2 = r['a2']
    print(f"  {tag}: [W]^dy={a2:9.3f}  T_W/[W]={r['TW']/a2:.4f}  T_V/[W]={r['TV']/a2:.4f}  "
          f"diag_W/[W]^2={r['DW']/a2**2:.4f}  cross_W/[W]^2={r['ZW']/a2**2:+.4f}  "
          f"diag_V/[W]^2={r['DV']/a2**2:.4f}  cross_V/[W]^2={r['ZV']/a2**2:+.4f}  rho(W,V)=({r['rhoW']:.5f},{r['rhoV']:.5f})",
          flush=True)
    return r


def starts(rng, k):
    out = []
    # commuting baseline: diagonal A_i, diagonal gadgets
    p = np.zeros(20); p[1:3] = [0.3, -0.3]; p[5:7] = [0.3, -0.3]
    p[8:14] = [0, 0, 0, 0.5, 0.5, 0]; p[14:20] = [0, 0, 0, 0.5, 0.5, 0]
    out.append(p)
    # DPTV-like: A_pm = R(+-theta) diag(stretch), mirror-symmetric gadgets
    for th in (0.05, 0.2):
        p = np.zeros(20); p[0] = th; p[4] = -th; p[1:3] = [0.3, -0.3]; p[5:7] = [0.3, -0.3]
        p[8:14] = [0, 0, th, 0.5, -1.0, 0.0]; p[14:20] = [0, 0, -th, 0.5, -1.0, 0.0]
        out.append(p)
    while len(out) < k:
        p = rng.normal(0, 0.6, 20)
        p[[0, 3, 4, 7, 10, 13, 16, 19]] = rng.uniform(-np.pi, np.pi, 8)
        out.append(p)
    return out


def search(Q, rng, k=8, maxfev=3000, extra=()):
    best = (np.inf, None)
    for p0 in list(extra) + starts(rng, k):
        # first push [W]^dy up to ~Q along the start (the stretch exponents control rho -> 1)
        res = minimize(obj, p0, args=(Q,), method='Nelder-Mead',
                       options=dict(maxfev=maxfev, xatol=1e-6, fatol=1e-9, adaptive=True))
        res = minimize(obj, res.x, args=(Q,), method='Powell', options=dict(maxfev=maxfev, xtol=1e-6, ftol=1e-10))
        if res.fun < best[0]:
            best = (res.fun, res.x)
    return best


if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
    Qs = [float(x) for x in (sys.argv[2].split(',') if len(sys.argv) > 2 else ['10', '30', '100', '300', '1000'])]
    k = int(sys.argv[3]) if len(sys.argv) > 3 else 6
    prev = None
    for Q in Qs:
        t0 = time.time()
        f, p = search(Q, rng, k=k, extra=[] if prev is None else [prev])
        print(f"Q={Q:g}: best objective {f:.4f} (T/Q={np.exp(-f):.4f} if constraint active)  [{time.time()-t0:.0f}s]", flush=True)
        report(p, 'best')
        print("  params:", np.array2string(p, precision=4, max_line_width=250), flush=True)
        prev = p
