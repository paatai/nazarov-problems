# Curated by Paata Ivanisvili
# Independent tests of Theorem 1.3 for unions of intervals, of the weighted inequality (1.5), of the remark on u_E
# with b(theta_i - theta_j) an integer, and of Corollaries 1.6, 1.7, 1.9.
import numpy as np
from scipy.linalg import eigh
from numpy.polynomial.legendre import leggauss

rng = np.random.default_rng(8)
gx, gw = leggauss(60)


def nodes(I):
    """Gauss nodes after x = m + h sin t (removes the inverse square roots at the end points)"""
    X, W = [], []
    for a, b in I:
        m, h = (a + b) / 2, (b - a) / 2
        t = gx * np.pi / 2
        X.append(m + h * np.sin(t)); W.append(gw * np.pi / 2 * h * np.cos(t))
    return np.concatenate(X), np.concatenate(W)


def top(b, I, weight=None):
    """largest eigenvalue of F -> int_E weight |F|^2 / int |F|^2 on the functions with spectrum in an interval of length b"""
    x, w = nodes(I)
    if weight is not None:
        w = w * weight(x)
    d = x[:, None] - x[None, :]
    A = np.sqrt(w)[:, None] * b * np.sinc(b * d) * np.sqrt(w)[None, :]
    return np.linalg.eigvalsh(A)[-1]


def vfun(I):
    L = sum(b - a for a, b in I)

    def v(x):
        q = np.ones_like(x)
        for a, b in I:
            q = q * (x - b) / (x - a)
        s = np.sqrt(np.abs(q))
        return L * s / (1 + s * s)
    return v, L


print("1. Theorem 1.3 and inequality (1.5), 3000 random unions of at most 4 intervals, 0.1 <= b|E| <= 8")
r1, r2 = 0, 9
eq = 0
for k in range(3000):
    N = int(rng.integers(1, 5))
    e = np.sort(rng.uniform(0, 1, 2 * N)) * rng.uniform(0.5, 5)
    if np.min(np.diff(e)) < 1e-3:
        continue
    I = [(e[2 * i], e[2 * i + 1]) for i in range(N)]
    v, L = vfun(I)
    b = rng.uniform(0.1, 8) / L
    l0 = top(b, I)
    if 1 - l0 > 1e-10:
        r1 = max(r1, 2 / (1 + np.exp(np.pi * b * L)) / (1 - l0))
    lam = top(b, I, lambda x: 1 / np.tanh(np.pi * b * v(x)))
    if N == 1:
        eq = max(eq, abs(lam - 1))
    else:
        r2 = min(r2, 1 - lam)
print("   max of (1-tanh)/(1-lambda) = %.6f (must be < 1); (1.5): |lambda-1| <= %.1e for one interval; smallest value of 1-lambda for two or more intervals: %.1e (must be >= 0 up to rounding 1e-11)" % (r1, eq, r2))

print("2. u_E in the place of v for E = (-0.54,-0.04) u (0.04,0.54): largest eigenvalue of the form int_E coth(pi b u_E)|F|^2")
al, be = 0.04, 0.54
tt, ww = leggauss(80)


def J(f, p0, p1):
    m, h = (al ** 2 + be ** 2) / 2, (be ** 2 - al ** 2) / 2
    s0, s1 = np.arccos(np.clip((m - p0 ** 2) / h, -1, 1)), np.arccos(np.clip((m - p1 ** 2) / h, -1, 1))
    s = (s0 + s1) / 2 + (s1 - s0) / 2 * tt
    y = np.sqrt(m - h * np.cos(s))
    return np.sum(ww * f(y) / (2 * y)) * (s1 - s0) / 2


c2 = J(lambda t: t * t, al, be) / J(lambda t: np.ones_like(t), al, be)
uE = lambda x: np.array([J(lambda t: c2 - t * t, al, abs(y)) for y in x])
ph = (tt + 1) * np.pi / 4
gap = 2 * np.sum(ww * np.pi / 4 * (c2 - (al * np.sin(ph)) ** 2) / np.sqrt(be ** 2 - (al * np.sin(ph)) ** 2))
I = [(-be, -al), (al, be)]
for b in (0.5 / gap, 1.0, 1 / gap, 2 / gap, 2.5 / gap):
    print("   b(theta_2-theta_1) = %.4f: %.6f" % (b * gap, top(b, I, lambda x: 1 / np.tanh(np.pi * b * uE(x)))))

print("3. Corollary 1.7: C = 1/(1-norm) against 1+e^{pi|E||Sigma|} (E random unions, Sigma an interval)")
r = 0
for k in range(500):
    N = int(rng.integers(1, 5))
    e = np.sort(rng.uniform(0, 1, 2 * N))
    I = [(e[2 * i], e[2 * i + 1]) for i in range(N)]
    L = sum(b - a for a, b in I)
    b = rng.uniform(0.05, 7) / L
    lam = top(b, I)
    if 1 - lam > 1e-9:
        r = max(r, 1 / (1 - np.sqrt(lam)) / (1 + np.exp(np.pi * b * L)))
print("   max quotient = %.5f (must be <= 1)" % r)

print("4. Corollary 1.6 (i) (powers) and the bounds for the maximum, random polynomials and near-extremal ones")
th = np.linspace(0, 2 * np.pi, 20001)[:-1]
w1 = w2 = 0
for k in range(400):
    n = int(rng.integers(2, 7))
    a = rng.uniform(0.2, 2.8)
    A = np.abs(((th + np.pi) % (2 * np.pi)) - np.pi) >= a
    if k % 2:
        x = np.cos(th / 2) / np.cos(a / 2)
        z = np.arccos(x.astype(complex))
        P = np.abs(np.cos((n - 1) * z))
    else:
        c = rng.normal(size=n) + 1j * rng.normal(size=n)
        P = np.abs(np.polyval(c, np.exp(1j * th)))
    g = A.mean()
    ct = 1 / np.tan(np.pi * g / 4)
    for kk in (1, 2, 3):
        w1 = max(w1, np.mean(P ** (2 * kk)) / (0.5 * (1 + ct ** (2 * kk * (n - 1) + 2)) * np.mean(P ** (2 * kk) * A)))
    w2 = max(w2, P.max() / (ct ** (n - 1) * P[A].max()))
print("   max quotients: %.5f (powers), %.5f (maximum) (must be <= 1)" % (w1, w2))

print("5. Corollary 1.9: A = periodic set with one arc of measure gamma in [0,1), spectrum in an interval of length b: by the proof the")
print("   best constant is 1/lambda_min for ceil(b) consecutive integers;  b = 2.3, gamma = 0.6:")
n, g = 3, 0.6
i = np.arange(n)
G = g * np.sinc(g * (i[:, None] - i[None, :]))
print("   1/lambda_min = %.4f <= %.4f" % (1 / np.linalg.eigvalsh(G)[0], 0.5 * (1 + (1 / np.tan(np.pi * g / 4)) ** (2 * n))))

print("6. where tanh(pi x/2) = x (for smaller x = b|E| the simple bound int_E|F|^2 <= b|E| int|F|^2 is better)")
lo, hi = 0.5, 0.99
for _ in range(80):
    m = (lo + hi) / 2
    if np.tanh(np.pi * m / 2) > m:
        lo = m
    else:
        hi = m
print("   x = %.6f" % lo)
