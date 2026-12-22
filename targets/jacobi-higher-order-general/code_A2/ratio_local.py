# Curated by Paata Ivanisvili
# Evidence only: two-sided test of the local form (Theorem D') for A = (x-2c)^4, finitely supported x with |x_j| <= delta:
#   R(x) = H_A(x) / ( |b_A(S)(x-B(x))|_2^2 + |x|_6^6 ),   b_A(z) = (z^2-2cz+1)^2,
# minimized and maximized by L-BFGS-B; for comparison the same ratio without the correction B.
import sys, numpy as np
from numpy.polynomial import polynomial as P
from scipy.optimize import minimize
c = float(sys.argv[1]); delta = float(sys.argv[2]); L = int(sys.argv[3]); seeds = int(sys.argv[4])
A = P.polypow([-2 * c, 1], 4); s4 = (1 - c * c) ** 2; pad = 8; N = L // 2 + 2 * pad
M = 512; t = 2 * np.pi * np.arange(M) / M; w = 4 * np.sin(t) ** 2 * P.polyval(2 * np.cos(t), A); K = len(A) + 1
s = [np.mean(w)] + [2 * np.mean(w * np.cos(k * t)) for k in range(1, K + 1)]
J0 = np.diag(np.ones(N - 1), 1) + np.diag(np.ones(N - 1), -1)
def Tk(J):
    T = [2 * np.eye(N), J]
    for k in range(2, K + 1): T.append(J @ T[-1] - T[-2])
    return T
T0 = [np.trace(m) for m in Tk(J0)]
def H(x):
    p, q = np.ones(N), np.zeros(N); p[pad:pad + L // 2] = 1 + x[0::2] / 2; q[pad:pad + L // 2] = x[1::2]
    J = np.diag(q) + np.diag(p[1:], 1) + np.diag(p[1:], -1); T = Tk(J)
    val = -s[0] * np.sum(np.log(p)) - 0.5 * sum(s[k] / k * (np.trace(T[k]) - T0[k]) for k in range(1, K + 1))
    U = [np.zeros((N, N)), np.eye(N)]                       # U_k = T_k'/k
    for k in range(2, K + 1): U.append(J @ U[-1] - U[-2])
    F = -0.5 * sum(s[k] * U[k] for k in range(1, K + 1))    # Phi'(J)
    gq = np.diag(F); gp = np.concatenate([[0], 2 * np.diag(F, 1)]) - s[0] / p
    g = np.zeros(L); g[0::2] = gp[pad:pad + L // 2] / 2; g[1::2] = gq[pad:pad + L // 2]
    return val, g
b = P.polypow([1, -2 * c, 1], 2)
def G(x, corr):
    X = np.concatenate([np.zeros(6), x, np.zeros(6)]); n = len(X); j = np.arange(n) - 6
    co = np.where(j % 2 == 0, 2 * (1 + c * c), 4 * c) / (8 * s4) * corr
    d = np.zeros(n); d[:-1] = X[1:] - c * X[:-1]; y = X + co * d ** 2
    z = sum(b[i] * y[i:n - 4 + i] for i in range(5)); gy = np.zeros(n)
    for i in range(5): gy[i:n - 4 + i] += 2 * b[i] * z
    gX = gy.copy(); gd = gy * 2 * co * d; gX[1:] += gd[:-1]; gX[:-1] -= c * gd[:-1]
    return np.sum(z ** 2) + np.sum(x ** 6), gX[6:-6] + 6 * x ** 5
def ratio(x, corr, sign):
    h, gh = H(x); g, gg = G(x, corr); return sign * np.log(h / g), sign * (gh / h - gg / g)
rng = np.random.default_rng(0); jj = np.arange(L); th = np.arccos(c)
for corr in (1, 0):
    lo, hi = np.inf, 0
    for sd in range(seeds):
        env = np.sin(np.pi * (jj + 1) / (L + 1)) if sd % 2 == 0 else np.minimum(1, np.minimum(jj + 1, L - jj) / 8)
        x0 = delta * (0.35 * env * np.cos(th * jj + rng.uniform(0, 6)) + 0.1 * rng.normal(size=L) * env); x0 = np.clip(x0, -delta, delta)
        for sign in (1, -1):
            r = minimize(ratio, x0, args=(corr, sign), jac=True, method="L-BFGS-B", bounds=[(-delta, delta)] * L, options=dict(maxiter=600, maxfun=900))
            R = np.exp(sign * r.fun); lo, hi = min(lo, R), max(hi, R)
    print(f"c={c} delta={delta} L={L} {'with B' if corr else 'without B'}: inf R = {lo:.4f}, sup R = {hi:.4f}", flush=True)
