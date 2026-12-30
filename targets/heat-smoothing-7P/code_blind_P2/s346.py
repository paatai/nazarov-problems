# Curated by Paata Ivanisvili
# N213, P2, blind reconstruction: numerical tests of S3 (pointwise inequality), S4 (convexity for f >= 0) and S6 (non-convexity).
import numpy as np
from math import comb, log
rng = np.random.default_rng(5)

# ---------- S3: (|a|^{p-2}a-|b|^{p-2}b)(a-b) >= (2/p)[(Ra-Rb)^2+al(|Ra|-|Rb|)^2]
print("S3 pointwise inequality: smallest normalised difference")
for p in (2.001, 2.5, 3, 4, 6, 10, 30):
    al = 1 - 2 / p; b = np.linspace(-1, 1, 2000001); R = np.sign(b) * np.abs(b) ** (p / 2)
    D = (1 - np.sign(b) * np.abs(b) ** (p - 1)) * (1 - b) - 2 / p * ((1 - R) ** 2 + al * (1 - np.abs(R)) ** 2)
    print("   p=%6.3f  min %.3e at b=%.4f" % (p, D.min(), b[D.argmin()]))


def Pmat(N, pi, sig):
    s = np.sqrt(pi); S = s[:, None] * N / s[None, :]; w, Q = np.linalg.eigh((S + S.T) / 2)
    return (Q * np.exp(-sig * w)) @ Q.T / s[:, None] * s[None, :]


def M(f, N, pi, al, sig, starts=6):
    P = Pmat(N, pi, sig); P[P < 0] = 0; n = len(pi); best = -np.inf
    nr = lambda w: np.sqrt(pi @ w ** 2)
    for st in range(starts):
        u = np.abs(f) ** (1 / (1 - al)) + 1e-9 if st == 0 else rng.random(n) ** rng.choice([0.3, 1, 4]) + 1e-9
        u /= nr(u); old = -1
        for k in range(4000):
            w = P @ u; v = P @ (f * w ** al); val = nr(v)
            if abs(val - old) < 1e-15 * val: break
            old = val; y = P @ v / val; g = P @ (f * w ** (al - 1) * y); g = np.maximum(g, 0); g /= nr(g)
            u = (u + g) / 2; u /= nr(u)
        best = max(best, log(val))
    return best


print("S4: smallest second difference of M_f over a grid (claim >= 0), f >= 0")
worst = 9
for t in range(60):
    n = int(rng.integers(2, 6)); pi = rng.random(n) + .05; pi /= pi.sum(); W = rng.random((n, n)) ** 3; W = np.triu(W, 1); W = W + W.T
    J = W / pi[:, None]; N = np.diag(J.sum(1)) - J; f = rng.random(n) ** rng.choice([1, 5]); al = rng.choice([0.1, 0.5, 0.9, 1 / 3])
    lam = np.linalg.eigvalsh(np.sqrt(pi)[:, None] * N / np.sqrt(pi)[None, :])[1]
    g = np.linspace(0, 3 / lam, 13); v = np.array([M(f, N, pi, al, s) for s in g]); worst = min(worst, np.diff(v, 2).min())
print("   smallest second difference in 60 random cases: %.3e" % worst)

# ---------- S6: f_k = normalised elementary symmetric polynomial on {-1,1}^n; symmetric u, v only (lower bound for M_f)
print("S6: f = e_k/binom(n,k)^{1/2}; largest value of  M_f(sigma) - (M_f(0) - k sigma)  (convexity forces <= 0); lower bounds for M_f")


def kraw(n):
    K = np.zeros((n + 1, n + 1))  # K[k,j] normalised, j = number of -1
    for j in range(n + 1):
        c = np.array([1.0])
        for _ in range(n - j): c = np.convolve(c, [1, 1])
        for _ in range(j): c = np.convolve(c, [1, -1])
        K[:, j] = c / np.sqrt([float(comb(n, k)) for k in range(n + 1)])
    return K


def s6(n, k, al, sigs):
    K = kraw(n); pi = np.array([comb(n, j) / 2.0 ** n for j in range(n + 1)]); f = K[k]; p = 2 / (1 - al)
    M0 = log((pi @ np.abs(f) ** p) ** (1 / p)); out = []
    x = (n - 2 * np.arange(n + 1)) / np.sqrt(n)
    for sig in sigs:
        P = (K.T * np.exp(-sig * np.arange(n + 1))) @ K * pi[None, :]; P = np.maximum(P, 0); nr = lambda w: np.sqrt(pi @ w ** 2)
        best = -np.inf
        for a in (0.3, 0.6, 1.0, 1.5, 2.2):
            u = np.cosh(a * x); u /= nr(u); old = -1
            for it in range(3000):
                w = P @ u; h = f * w ** al; v = P @ h; val = nr(v)
                if abs(val - old) < 1e-14 * val: break
                old = val; y = P @ v / val; g = np.maximum(P @ (f * w ** (al - 1) * y), 0); g /= nr(g); u = (u + g) / 2; u /= nr(u)
            best = max(best, log(val))
        out.append(best - (M0 - k * sig))
    return np.array(out)


for p in (3.0, 4.0, 8.0):
    al = 1 - 2 / p
    for (n, k) in ((2, 2), (4, 2), (4, 4), (6, 4), (10, 4), (20, 4), (12, 6), (30, 6), (40, 8)):
        sg = np.linspace(0.05, 2.5, 26); d = s6(n, k, al, sg)
        print("   p=%3.0f n=%2d k=%d: max excess %.4e at sigma=%.2f" % (p, n, k, d.max(), sg[d.argmax()]), flush=True)
