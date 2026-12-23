# Third reading: exact (non-Monte-Carlo) tests of  P(E_1 n ... n E_j) >= prod P(E_i)^(c2/c1)  for increasing events,
# when c1*K0 <= K <= c2*K0 and K0 has nonnegative entries; and of the matrix condition used in the proof.
import numpy as np
from scipy.linalg import eigh
from scipy.stats import norm
from scipy.integrate import quad

rng = np.random.default_rng(7)


def upper(a, b, r):
    """P(X>a, Y>b), correlation r, by one-dimensional quadrature"""
    s = np.sqrt(1 - r * r)
    return quad(lambda x: norm.pdf(x) * norm.sf((b - r * x) / s), a, max(a, 0) + 12, epsabs=0, epsrel=1e-10, limit=200)[0]


# (A) two points, K = [[1,-r],[-r,1]], K0 = identity: c1 = 1-r, c2 = 1+r
worst = np.inf
for r in (0.1, 0.3, 0.5, 0.7, 0.9):
    C = (1 + r) / (1 - r)
    for a in np.linspace(-2.5, 2.5, 11):
        for b in np.linspace(a, 2.5, 6):
            q = np.log(upper(a, b, -r)) / (C * (norm.logsf(a) + norm.logsf(b)))
            worst = min(worst, 1 / q)
print("(A) half lines, 5 correlations, 11x6 levels: min of log(product)/log(P) = %.3f  (>= 1 required)" % worst)
assert worst >= 1

# (B) three events {X_i>0}: P = 1/8 + (arcsin r12 + arcsin r13 + arcsin r23)/(4 pi); random K, K0 with K0 >= 0 entrywise
worst, neg, n = np.inf, 0, 0
while n < 4000:
    A = rng.standard_normal((3, 4)); K = A @ A.T
    d = 1 / np.sqrt(np.diag(K)); K = K * d[:, None] * d[None, :]
    B = np.abs(rng.standard_normal((3, 5))) if n % 2 else np.eye(3) + 0.3 * rng.random() * (1 - np.eye(3))
    K0 = B @ B.T if n % 2 else B
    ev = eigh(K, K0, eigvals_only=True)
    if ev[0] < 1e-3:
        continue
    n += 1; neg += K.min() < 0
    P = 1 / 8 + (np.arcsin(K[0, 1]) + np.arcsin(K[0, 2]) + np.arcsin(K[1, 2])) / (4 * np.pi)
    worst = min(worst, (ev[-1] / ev[0]) * 3 * np.log(2) + np.log(P))
print("(B) 4000 random triples (%d with a negative correlation): min of log P - (c2/c1) log(1/8) = %.3f  (>= 0 required)" % (neg, worst))
assert worst >= 0

# (C) the matrix condition T >= p*diag(K,...,K), T = [K on the diagonal, K2 = K - c1*K0 elsewhere], p = c1/c2
worst = np.inf
for _ in range(500):
    m, j = rng.integers(2, 6), rng.integers(2, 5)
    A = rng.standard_normal((m, m + 1)); K = A @ A.T
    B = np.abs(rng.standard_normal((m, m + 2))); K0 = B @ B.T
    ev = eigh(K, K0, eigvals_only=True); c1, c2 = ev[0], ev[-1]
    K2 = K - c1 * K0
    T = np.kron(np.eye(j), K - K2) + np.kron(np.ones((j, j)), K2)
    worst = min(worst, eigh(T - c1 / c2 * np.kron(np.eye(j), K), eigvals_only=True)[0] / np.abs(T).max())
print("(C) 500 random cases: smallest eigenvalue of T - p diag(K..K), relative = %.1e  (>= 0 up to rounding)" % worst)
assert worst > -1e-10

# (D) b = 2, covariance (2-|x|^2)exp(-|x|^2/2): X+- = int F psi_e (1 +- cos(w0.x)) dx = Y0 +- Y1 with nonnegative weights;
# correlation (V0-V1)/(V0+V1); Psi = 1_{B(0,e/2)} * 1_{B(0,e/2)}, supported in B(0,e)
from numpy.polynomial.legendre import leggauss
x, w = leggauss(200)


def lens(d, a):
    d = np.minimum(d, 2 * a)
    return 2 * a * a * np.arccos(d / (2 * a)) - d / 2 * np.sqrt(np.maximum(4 * a * a - d * d, 0))


for b in (2.0, 2.5):
    f = lambda s2: (b - 2 + s2) * np.exp(-s2 / 2)
    out = []
    for e in (0.4, 0.2, 0.1, 0.05):
        s, ws = (x + 1) / 2 * e, w / 2 * e
        ph, wp = (x + 1) * np.pi, w * np.pi
        Psi2 = lens(s, e / 2) ** 2
        V0 = 2 * np.pi * np.sum(ws * s * Psi2 * f(s**2))
        S2 = s[:, None] ** 2 + 1 + 2 * s[:, None] * np.cos(ph)[None, :]          # |w0 + eta|^2, |w0| = 1
        V1 = 0.5 * np.sum(ws[:, None] * wp[None, :] * s[:, None] * Psi2[:, None] * f(S2))
        out.append("%+.4f" % ((V0 - V1) / (V0 + V1)))
    print("(D) b=%.1f: corr(X+,X-) for eps=0.4,0.2,0.1,0.05: %s" % (b, " ".join(out)))

# (E) the same with the weights used on the sheet: psi(eps x) >= 0 with a compactly supported transform (here Psi above), |w0| = 1,
# b = 2: V0/V1 ~ eps^2, so P(X+>0, X->0) = 1/4 + arcsin(corr)/(2 pi) -> 0 although both events have probability 1/2
f = lambda s2: s2 * np.exp(-s2 / 2)
out = []
for e in (0.2, 0.05, 0.0125):
    s, ws = (x + 1) / 2 * e, w / 2 * e
    ph, wp = (x + 1) * np.pi, w * np.pi
    Psi2 = lens(s, e / 2) ** 2
    V0 = 2 * np.pi * np.sum(ws * s * Psi2 * f(s**2))
    S2 = s[:, None] ** 2 + 1 + 2 * s[:, None] * np.cos(ph)[None, :]
    V1 = 0.5 * np.sum(ws[:, None] * wp[None, :] * s[:, None] * Psi2[:, None] * f(S2))
    r = (V0 - V1) / (V0 + V1)
    out.append("%.4f" % (0.25 + np.arcsin(r) / (2 * np.pi)))
print("(E) b=2: P(both events) for eps=0.2,0.05,0.0125: %s" % " ".join(out))
