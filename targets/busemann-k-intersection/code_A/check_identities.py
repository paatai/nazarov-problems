# Curated by Paata Ivanisvili
r"""Numerical checks (evidence only) of the two identities used in constructor_A.md, for n = 6, k = 2, on
O(3)xO(3)-invariant functions f(|y|,|z|), x = (y,z) in R^3 x R^3.

(P)  int_S (T_k f)^3 dsigma = int_S f (F*F) dsigma,  F(x) = |x|^{-4} f(x/|x|)      (product formula, l = n/k = 3)
(H)  \hat F(eta, e) = c_{3,2} int_{R^3} |eta-w|^{-2} phi(w) dw,  phi(w) = F(e,w)     (reduction to the HLS kernel)

T_k f is computed from the zonal expansion with the multipliers
 lambda_{2j} = (-1)^j pi^{n/2-k} Gamma(j+k/2)/Gamma(j+(n-k)/2).
"""
import numpy as np
from scipy.special import roots_jacobi, eval_jacobi, gammaln, gamma
from scipy.integrate import quad

n, k, m = 6, 2, 3
al, be = (n - m) / 2 - 1, m / 2 - 1
J, Q = 80, 400
x, w = roots_jacobi(Q, al, be)
w = w / w.sum()
P = np.array([eval_jacobi(j, al, be, x) for j in range(J)])
nr = np.sqrt((P ** 2 * w).sum(axis=1))
jj = np.arange(J)
lam = (-1.0) ** jj * np.pi ** (n / 2 - k) * np.exp(gammaln(jj + k / 2) - gammaln(jj + (n - k) / 2))


def f(c):
    """test function of c = cos(2 phi) = (|y|^2-|z|^2)/(|y|^2+|z|^2); positive, not an ellipsoid"""
    return np.exp(0.9 * c + 0.8 * np.cos(3 * c)) + 0.3 * c ** 4


coef = np.array([(f(x) * P[j] * w).sum() / nr[j] ** 2 for j in range(J)])


def Tf(c):
    return sum(coef[j] * lam[j] * eval_jacobi(j, al, be, c) for j in range(J))


lhs = (Tf(x) ** 3 * w).sum()

# ---- (P): Monte Carlo for the right-hand side
rng = np.random.default_rng(7)
M = 4_000_000


def sph(M):
    g = rng.normal(size=(M, 6))
    return g / np.linalg.norm(g, axis=1)[:, None]


def hom(v):
    y2 = (v[:, :3] ** 2).sum(1)
    z2 = (v[:, 3:] ** 2).sum(1)
    r2 = y2 + z2
    return r2 ** (-2.0) * f((y2 - z2) / r2)


om = np.pi ** 3            # |S^5|
# proposal: v = r*omega with density q(v) = r^{-4}(1+r^2)^{-2} * 2/om  (radial law 2 r dr/(1+r^2)^2)


def q(v):
    r2 = (v ** 2).sum(1)
    return 2 / om * r2 ** (-2.0) * (1 + r2) ** (-2.0)


vals = []
for rep in range(5):
    th = sph(M)
    u = rng.uniform(size=M)
    r = np.sqrt(u / (1 - u))
    v = r[:, None] * sph(M)
    swap = rng.uniform(size=M) < 0.5
    v[swap] = th[swap] - v[swap]
    dens = 0.5 * q(v) + 0.5 * q(th - v)
    y2 = (th[:, :3] ** 2).sum(1)
    val = f(2 * y2 - 1) * hom(v) * hom(th - v) / dens
    vals.append(val.mean())
vals = np.array(vals)
print("(P) lhs = %.6f   rhs(MC) = %.6f +- %.6f" % (lhs, vals.mean(), vals.std() / np.sqrt(len(vals))))

# ---- (H)
c32 = np.pi ** (1.5 - 2) * gamma(1.0) / gamma(0.5)
phi = lambda s: (1 + s * s) ** (-2) * f((1 - s * s) / (1 + s * s))
for a in (0.3, 0.8, 1.7, 4.0):
    ker = lambda s: 4 * np.pi * s * s * phi(s) * np.log((a + s) / abs(a - s)) / (2 * a * s)
    I = quad(ker, 0, a, limit=400)[0] + quad(ker, a, 2 * a, limit=400)[0] + quad(ker, 2 * a, np.inf, limit=400)[0]
    rhs = c32 * I
    r2 = 1 + a * a
    left = r2 ** (-1.0) * Tf((a * a - 1) / r2)
    print("(H) |eta| = %.1f: expansion %.10f   HLS kernel %.10f" % (a, left, rhs))
