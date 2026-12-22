# Curated by Paata Ivanisvili
# Check of Section 5 of second_check_supplements.md: the single steps of the proof, not only the final norms.
# (1) Lemma S1, Step 1: formula for H psi and the bound 3;  quotient of Lemma S1 for concentrated and random f.
# (2) Lemma S2, (4a): max over J_I of |sum_Q h_Q| / (8^k (1 + eta (N-k))),  and h_Q = (7/8)(N-j) g_Q + O(8^j).
# (3) Lemma S2: coefficients in the sums (2), (3), (4): exact geometric series.
# (4) norms: |H|_{rho->lambda}/N^(1/2) and |H|_{L^2(w)}/N, code independent of code_second_check/ (from code_audit_A/).
# Floating point, evidence only.
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import quad

rng = np.random.default_rng(1)
print("(1) psi")
L = lambda y: quad(lambda x: np.log(abs(y - x)), 1/3, 2/3, points=[y] if 1/3 < y < 2/3 else None, limit=200)[0]
worst = max(abs(3 * L(y)) for y in np.linspace(0.001, 0.999, 999))
print("    max over (0,1) of |3 int_{1/3}^{2/3} log|y-x| dx| = %.4f (claimed <= 3)" % worst)


def Hpsi(y):          # p.v. int psi(x)/(y-x) dx, by subtraction of psi(y)
    psi = lambda x: 0 if x < 1/3 else (3 * x - 1 if x < 2/3 else 1.0)
    f = lambda x: (psi(x) - psi(y)) / (y - x)
    pts = [p for p in (1/3, 2/3) if abs(p - y) > 1e-9]
    v = quad(f, 0, y - 1e-12, points=[p for p in pts if p < y] or None, limit=400)[0] + quad(f, y + 1e-12, 1, points=[p for p in pts if p > y] or None, limit=400)[0]
    return v + psi(y) * np.log(y / (1 - y))


err = max(abs(Hpsi(y) - (np.log(1 / (1 - y)) + 3 * L(y))) for y in (0.05, 0.2, 0.31, 0.4, 0.55, 0.7, 0.9, 0.98))
print("    max error of the formula for H psi at 8 points: %.1e" % err)

M = 600
x = (np.arange(M) + .5) / M
D = np.arange(M)[:, None] - np.arange(M)[None]
with np.errstate(divide='ignore', invalid='ignore'):
    K = np.where(D == 0, 0.0, np.log(np.abs((D + .5) / (D - .5))))      # H of an indicator of a cell at a midpoint


def quotient(f):
    F = np.concatenate([[0], np.cumsum(f)]) / M
    Mf = np.zeros(M)
    for r in range(1, M + 1):                 # centred averages over [x-(r-.5)/M, x+(r-.5)/M]
        lo, hi = np.clip(np.arange(M) - r + 1, 0, M), np.clip(np.arange(M) + r, 0, M)
        Mf = np.maximum(Mf, (F[hi] - F[lo]) / ((2 * r - 1) / M))
    return Mf.mean() / (np.abs(K @ f).mean() + f.mean())


q = []
for a in (0.0, 0.25, 0.5, 0.9):                  # concentration at the ends and inside
    for e in (1, 3, 10, 30, 100):
        f = np.zeros(M); i = min(int(a * M), M - e); f[i:i + e] = 1; q.append(quotient(f))
for s in range(60):
    f = np.exp(rng.standard_normal(M) * rng.uniform(0, 4)); q.append(quotient(f))
    g = np.exp(np.cumsum(rng.standard_normal(M)) * rng.uniform(0, 1)); q.append(quotient(g))
print("    largest quotient int_I Mf/(int_I|Hf|+int_I f): %.3f over %d functions" % (max(q), len(q)))


def tree(N):
    lev = [[(0.0, 1.0)]]
    for k in range(N): lev.append([c for p, l in lev[-1] for c in ((p + l / 4, l / 16), (p + 3 * l / 4, l / 16))])
    return lev


def setup(N, eta):
    lev = tree(N); T = np.array(lev[N]); l0 = T[0, 1]; c = T[:, 0] + l0 / 2
    Hg = lambda x, i=slice(None): 8.0**N * np.sum(np.log(np.abs((x - c[i] + l0 / 2) / (x - c[i] - l0 / 2))))
    zeta = {}
    for k in range(N):
        for n, (p, l) in enumerate(lev[k]): zeta[k, n] = brentq(Hg, p + 3 * l / 8, p + 5 * l / 8, xtol=1e-17, rtol=1e-15)
    return lev, Hg, zeta


print("(2) Lemma S2, (4a);  eta = 1/(32 sqrt N)")
for N in range(2, 10):
    eta = 1 / (32 * N**.5); lev, Hg, zeta = setup(N, eta); T = lev[N]
    a = {}                                      # int_{Q} rho/(x-y) dy for Q in C_j: recursive
    def hQ(j, n, x):
        if j == N: return 0.0
        p, l = lev[j][n]; s = np.log(abs((x - p) / (x - p - l))) * 8.0**j
        for m in (2 * n, 2 * n + 1):
            q, r = lev[j + 1][m]; s += hQ(j + 1, m, x) - 8.0**j * np.log(abs((x - q) / (x - q - r)))
        return s
    def gQ(j, n, x): return Hg(x, slice(n * 2**(N - j), (n + 1) * 2**(N - j)))
    w1 = w2 = 0
    for k in range(N):
        for n in range(0, 2**k, max(1, 2**k // 8)):
            for t in (-1, -.5, 0, .5, 1):
                x = zeta[k, n] + t * eta * lev[k][n][1]; tot = 0
                Q = [(k + 1, 2 * n), (k + 1, 2 * n + 1)] + [(l, (n >> (k - l)) ^ 1) for l in range(1, k + 1)]
                for j, m in Q:
                    h, g = hQ(j, m, x), gQ(j, m, x); tot += h
                    w2 = max(w2, abs(h - 7 / 8 * (N - j) * g) / 8.0**j)
                w1 = max(w1, abs(tot) / (8.0**k * (1 + eta * (N - k))))
    print("    N=%d: max |sum h_Q|/(8^k(1+eta(N-k))) = %.3f,  max |h_Q-(7/8)(N-j)g_Q|/8^j = %.4f" % (N, w1, w2))

print("(3) geometric series: sum_s 2^s 128^(-s/2) = %.4f, sum_s 16^(-s) = %.4f" % (sum(2.0**s * 128**(-s / 2) for s in range(60)), 16 / 15))
print("    sum_{k<N} ((N-k)^{-1} + eta^2 (N-k)) / N for N = 1, 10, 100, 1000:", ["%.4f" % (sum(1 / (N - k) + (N - k) / (1024 * N) for k in range(N)) / N) for N in (1, 10, 100, 1000)])
