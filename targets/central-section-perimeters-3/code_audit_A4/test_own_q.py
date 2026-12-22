# Curated by Paata Ivanisvili
# Audit: soundness test of own_q.cpp. Random cells; at random points of the cell and random beta the left sides of (Q0), (Q1), (Q2) are computed with other code
# (coeffs.py, FFT, exact U = min over lambda of Theorem U) and must be >= the bound that own_q.cpp proves for the cell.
import numpy as np, subprocess, sys, re, os
from coeffs import *
here = os.path.dirname(os.path.abspath(__file__)); CF = os.path.join(here, '../code_Q2/certificate_56c.txt'); TF = os.path.join(here, '../code_Q2/lower_target_56.txt'); MUS, MS = .56, np.sqrt(np.pi ** 2 / 4 - 1); EL = .06
cert56 = lambda: certificate_y(CF)
T = np.array([l.split()[:2] for l in open(TF) if l[0] != '#' and l.strip()], float); gx, gw = np.polynomial.legendre.leggauss(40); LA = np.linspace(.44, 2.8, 473)
S0 = np.array([l * sum((np.pi / 8) * (gw * np.exp(l * np.sin(m)) * np.sin(m)).sum() for m in [np.pi / 4 * (q + (gx + 1) / 2) for q in range(4)]) for l in LA])
def U(rho, x):       # exact minimum over lambda of the bound (a), (b) of Theorem U; x array
    x = np.abs(x)[:, None]; t = x * (gx + 1) / 2; J = (np.sinh(LA[:, None, None] * (t / np.sqrt(1 + t * t))[None]) * (gw * x)[None]).sum(2); S = S0[:, None] + J; A = x[:, 0] * np.exp(LA[:, None] * x[:, 0] / np.sqrt(1 + x[:, 0] ** 2))
    with np.errstate(all='ignore'): u = np.where(S > 2 * A, LA[:, None] * np.pi - 2 * rho * np.log(S), np.where(S > A, LA[:, None] * np.pi - rho * np.log(4 * A * (S - A)), np.inf))
    k = np.clip(u.argmin(0), 1, len(LA) - 2); j = np.arange(u.shape[1]); a, b, c = u[k - 1, j], u[k, j], u[k + 1, j]; d = a - 2 * b + c; return np.where((d > 0) & np.isfinite(d), b - (a - c) ** 2 / (8 * np.where(d > 0, d, 1)), b)
def G(M, rho, X, be):
    N = 2048; ps = np.arange(N) * np.pi / N; zz, ll = zl(M, np.log(rho), X, ps); H = hat(zz); hs = np.arange(0, N // 2 + 1, 16); Uc = U(rho, np.sqrt(X) * np.cos(ps[hs])); u = np.interp(np.minimum(ps, np.pi - ps), ps[hs], Uc)
    from scipy.interpolate import CubicSpline
    u = CubicSpline(ps[hs], Uc)(np.minimum(ps, np.pi - ps)); W = u - (np.interp(rho, T[:, 0], T[:, 1]) - EL); Nn = lambda h: -(W * np.maximum(-h, 0)).mean(-1); c, s = np.cos(be), np.sin(be)
    return ll[0] + Nn(H[0]) + (1 + M.mu) * (rho - 1) ** 2 / X, ll[1] * c * c + ll[2] * s * s + Nn(H[1] * c * c + H[2] * s * s + H[3] * s * c), ll[3] + Nn(H[4])
def beta(v):
    b = np.sqrt(max(np.pi ** 2 / 4 - v * v, 1)); K = np.pi / 2 * (1 - 1 / b); lo, hi = 0, np.pi / 2
    for _ in range(60):
        m = (lo + hi) / 2; lo, hi = (m, hi) if m - np.sin(m) < K else (lo, m)
    return b * np.cos(hi)
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1])); n = int(sys.argv[2]); exe = sys.argv[3]; M = cert56(); dif = [[], [], []]; bad = 0
    for t in range(n):
        r = rng.uniform(.565, MS - .004); Xm = min(r * r / MUS ** 2 - 1, (r / beta(r)) ** 2 if r >= 1 else 9); hr, hx = 10 ** rng.uniform(-3.3, -2.3), 10 ** rng.uniform(-3, -1.8); i = np.searchsorted(T[:, 0], r); r2 = min(r + hr, T[i, 0]); x1 = rng.uniform(.001, max(.002, Xm - hx)); x2 = x1 + hx
        o = subprocess.run([exe, CF, TF, str(EL), str(MUS), repr(r), repr(r2), repr(x1), repr(x2), '1', '1', '-100', '0'], capture_output=True, text=True).stdout; m = re.findall(r'Q\d >= (-?[\d.]+) \(rho', o)
        if len(m) != 3 or 'X [%.4f' % x1 not in o: continue
        b = list(map(float, m))
        if b[0] > 8: continue
        xe = float(re.search(r'X \[[\d.]+,([\d.]+)\]', o)[1])
        for _ in range(3):
            q = G(M, rng.uniform(r, r2), rng.uniform(x1, min(x2, xe)), rng.uniform(0, np.pi))
            for k in range(3): dif[k].append(q[k] - b[k]); bad += q[k] < b[k] - 1e-5
    for k in range(3): d = np.array(dif[k]); print('Q%d: %d comparisons, smallest (value - bound) %.6f, median %.5f' % (k, len(d), d.min(), np.median(d)))
    print('violations', bad)
