# Curated by Paata Ivanisvili
"""Floating point checks of the formulas used in blind_reconstruction_A.md (evidence only, nothing here is used in the proof).

(1) beta_{l,m}^2 = g((l-|m|)/2) g((l+|m|)/2)/pi,  g(x)=Gamma(x+1/2)/Gamma(x+1)      (Lemma 2)
(2) R^{-1} X((d_tau f)^2/2) = H,  (Delta+2) H = |grad f|^2 - det Hess f                (Lemma 3), f = random even polynomial
(3) E = R f + X(a f) + X((d_tau f)^2/2) + X(Qtilde)                                    (Lemma 4), smooth pair, one random u
"""
import numpy as np
from math import lgamma, factorial, exp, pi, sqrt
from scipy.special import lpmv

rng = np.random.default_rng(3)

# (1)
g = lambda x: exp(lgamma(x + 0.5) - lgamma(x + 1))
worst = 0
for l in range(0, 41):
    for m in range(0, l + 1):
        b2 = factorial(l - m) / factorial(l + m) * lpmv(m, l, 0.0) ** 2
        f = g((l - m) / 2) * g((l + m) / 2) / pi if (l + m) % 2 == 0 else 0.0
        worst = max(worst, abs(b2 - f))
print("(1) max |beta^2 - formula| for l <= 40: %.1e" % worst)


# (2) even polynomial f = x.A x + (x.B x)(x.C x) on the sphere; derivatives from the 0-homogeneous extension
def sym(M):
    return (M + M.T) / 2


A, B, C = (0.3 * sym(rng.normal(size=(3, 3))) for _ in range(3))


def poly(x):
    return (x @ A * x).sum(-1) * (x * x).sum(-1) + (x @ B * x).sum(-1) * (x @ C * x).sum(-1)      # homogeneous of degree 4


def grad_hess(x):
    """tangential gradient and covariant Hessian of f at one point x of the sphere (f is 4-homogeneous)"""
    a, b, c = x @ A @ x, x @ B @ x, x @ C @ x
    r2 = x @ x
    G = 2 * A @ x * r2 + 2 * a * x + 2 * B @ x * c + 2 * b * C @ x
    H = 2 * A * r2 + 4 * np.outer(A @ x, x) + 4 * np.outer(x, A @ x) + 2 * a * np.eye(3) \
        + 2 * B * c + 4 * np.outer(B @ x, C @ x) + 4 * np.outer(C @ x, B @ x) + 2 * b * C
    P = np.eye(3) - np.outer(x, x)
    return P @ G, P @ H @ P - (x @ G) * P


# Gauss-Legendre x uniform grid on S^2, exact for polynomials of low degree
nt, nph = 24, 48
t, wt = np.polynomial.legendre.leggauss(nt)
ph = 2 * pi * np.arange(nph) / nph
X = np.array([[sqrt(1 - s * s) * np.cos(p), sqrt(1 - s * s) * np.sin(p), s] for s in t for p in ph])
W = np.repeat(wt, nph) * 2 * pi / nph
rhs = np.empty(len(X))
for i, x in enumerate(X):
    gr, He = grad_hess(x)
    ev = np.linalg.eigvalsh(He)
    k = np.argmin(abs(ev))                       # the eigenvalue 0 of the normal direction
    ev = np.delete(ev, k)
    rhs[i] = gr @ gr - ev[0] * ev[1]


def P(l, z):
    return np.polynomial.legendre.legval(z, [0] * l + [1])


def H_times_R(u, L=20):
    """R H (u) with H = (Delta+2)^{-1} rhs, by projection on degree l: multiplier 2 pi P_l(0)/(2-l(l+1))"""
    z = X @ u
    return sum((2 * l + 1) / (4 * pi) * (W * rhs * P(l, z)).sum() * 2 * pi * P(l, 0.0) / (2 - l * (l + 1)) for l in range(0, L, 2))


def circle(u, N=400):
    e = np.linalg.svd(u[None])[2][1:]
    if np.linalg.det(np.vstack([e, u])) < 0:
        e = e[::-1]
    s = 2 * pi * np.arange(N) / N
    x = np.cos(s)[:, None] * e[0] + np.sin(s)[:, None] * e[1]
    v = -np.sin(s)[:, None] * e[0] + np.cos(s)[:, None] * e[1]
    return x, v, 2 * pi / N


err = 0
for _ in range(20):
    u = rng.normal(size=3); u /= np.linalg.norm(u)
    x, v, ds = circle(u)
    lhs = sum(0.5 * (grad_hess(x[i])[0] @ v[i]) ** 2 for i in range(len(x))) * ds
    err = max(err, abs(lhs - H_times_R(u)))
print("(2) max |X((d_tau f)^2/2) - R H| over 20 random u: %.1e (size of the left side %.2f)" % (err, lhs))

# (3)
L1 = lambda a, b: a / np.hypot(a, b)
L11 = lambda a, b: b * b / np.hypot(a, b) ** 3
L12 = lambda a, b: -a * b / np.hypot(a, b) ** 3
L22 = lambda a, b: a * a / np.hypot(a, b) ** 3
A1 = 0.05 * sym(rng.normal(size=(3, 3)))
err = 0
for _ in range(20):
    u = rng.normal(size=3); u /= np.linalg.norm(u)
    x, v, ds = circle(u)
    r1 = 1 + (x @ A1 * x).sum(1); d1 = 2 * (x @ A1 * v).sum(1); dd1 = 2 * (v @ A1 * v).sum(1) - 2 * (x @ A1 * x).sum(1)
    f = 0.05 * poly(x); df = np.array([0.05 * grad_hess(x[i])[0] @ v[i] for i in range(len(x))])
    E = (np.hypot(r1 + f, d1 + df) - np.hypot(r1, d1)).sum() * ds
    a = L1(r1, d1) - 1 - L12(r1, d1) * d1 - L22(r1, d1) * dd1
    tt, wq = np.polynomial.legendre.leggauss(20); tt = (tt + 1) / 2; wq = wq / 2
    Q = sum(w * (1 - s) * (L11(r1 + s * f, d1 + s * df) * f ** 2 + 2 * L12(r1 + s * f, d1 + s * df) * f * df + (L22(r1 + s * f, d1 + s * df) - 1) * df ** 2) for s, w in zip(tt, wq))
    err = max(err, abs(E - (f + a * f + df ** 2 / 2 + Q).sum() * ds))
print("(3) max error of the expansion of E over 20 random u: %.1e (E = %.2e)" % (err, E))
