# Curated by Paata Ivanisvili
"""N121 A3: search for polynomial certificates by a cone program (floating point, NOT part of the proof; the proof is verify_certificates.py).
Fields on the unit ball, x = (t, z), R = |z|, w = R^2:  alpha(t,w), beta = beta1(t,w) v + bb(t,w) z, multipliers lam1, lam2 >= 0.
Wanted for all unit q with s1^2 <= <q,v>^2 <= s2^2:  <q, D beta q> - d alpha - x.grad alpha >= t - gamma,  alpha >= |beta|."""
import json, sys
import numpy as np, cvxpy as cp


def mons(D): return [(i, j) for i in range(D + 1) for j in range((D - i) // 2 + 1)]
def feat(t, w, ms):
    V = np.array([t ** i * w ** j for i, j in ms]).T; Vt = np.array([i * t ** max(i - 1, 0) * w ** j for i, j in ms]).T; Vw = np.array([j * t ** i * w ** max(j - 1, 0) for i, j in ms]).T; return V, Vt, Vw


def fit(d, gamma, s1sq, s2sq, D, nt=48, nR=32):
    f = np.linspace(0, np.pi, nt + 1); r = np.sin(np.linspace(0, np.pi / 2, nR + 1)); F, Rr = np.meshgrid(f, r); t = (Rr * np.cos(F)).ravel(); R = (Rr * np.sin(F)).ravel(); w = R ** 2
    ms = mons(D); V, Vt, Vw = feat(t, w, ms); n = len(ms); a, b1, bb, l1, l2 = (cp.Variable(n) for _ in range(5)); dl = cp.Variable()
    al = V @ a; B1 = V @ b1; E = cp.multiply(t, Vt @ a) + cp.multiply(2 * w, Vw @ a); L1 = V @ l1; L2 = V @ l2 if s2sq < 1 else 0 * (V @ l2)
    base = -d * al - E - t + gamma + s1sq * L1 - s2sq * L2; P = Vt @ b1 - L1 + L2; X = cp.multiply(R, 2 * Vw @ b1 + Vt @ bb); W = V @ bb; Y = W + cp.multiply(2 * w, Vw @ bb)
    con = [cp.SOC(al - dl, cp.vstack([B1, cp.multiply(R, W)]), axis=0), W + base >= dl, cp.SOC(P + Y + 2 * base - 2 * dl, cp.vstack([P - Y, X]), axis=0), L1 >= dl]
    if s2sq < 1: con.append(L2 >= dl)
    cp.Problem(cp.Maximize(dl), con).solve(solver=cp.CLARABEL); z = np.zeros(n)
    return float(dl.value), ms, [a.value, b1.value, bb.value, l1.value, l2.value if s2sq < 1 else z]


if __name__ == '__main__':
    jobs = json.loads(sys.argv[1]); out = sys.argv[2]; res = []
    for d, g_num, g_den, s1sq, s2sq, D in jobs:                   # s1sq, s2sq as [num, den]
        m, ms, cs = fit(d, g_num / g_den, s1sq[0] / s1sq[1], s2sq[0] / s2sq[1], D); print('d', d, 'gamma', g_num / g_den, 's^2 in', s1sq, s2sq, 'degree', D, 'margin %.5f' % m, flush=True)
        if m > 0: res.append(dict(d=d, gamma=[g_num, g_den], s1sq=s1sq, s2sq=s2sq, mons=ms, den_log2=30, coeff=[[int(round(x * 2 ** 30)) for x in c] for c in cs]))
    json.dump(res, open(out, 'w'))
