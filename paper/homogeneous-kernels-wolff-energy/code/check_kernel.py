# Curated by Paata Ivanisvili
# Numerical evidence for the closed formulas of the kernel (s > 3). No proof uses it.
#  (1) 4 cos(alpha) cos(beta-gamma)/(pqr)^2 is the kernel of order 3 of "Riesz transforms of measures as sums of square functions", (1.2)
#  (2) vertex sum of B_x = 4 Delta^{3-s} cos(alpha) cos(beta-gamma)/(pqr)^2 is Sigma_G, G(c) = 4c(1-c^2)^{-(s-3)/2}
#  (3) transforms of E(t,c) = (1 - c cosh t)/(cosh t - c)^2 and of 2cE on R x S^{d-1}: quadrature against the Gamma function formulas
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import loggamma, gamma, eval_gegenbauer, eval_chebyt

rng = np.random.default_rng(2)
N = 20000
al = rng.uniform(.05, np.pi - .15, N); be = .05 + rng.random(N) * (np.pi - al - .1); ga = np.pi - al - be
lam = np.exp(rng.uniform(-1, 1, N)); p, q, r = lam * np.sin(ga), lam * np.sin(be), lam * np.sin(al)
D = p * q * np.sin(al)
def K3(p, q, r, cb, cg): return (r**-2. - q**-2.) / p**4 + (r**-2. - p**-2.) / q**4 + 2 * (cb / (p*r)**3 + cg / (q*r)**3)
closed = lambda a, b, g: 4 * np.cos(a) * np.cos(b - g) / (p * q * r) ** 2
print("(1) max error relative to 4/(pqr)^2: %.1e" % np.max(np.abs(K3(p, q, r, np.cos(be), np.cos(ga)) - closed(al, be, ga)) / (4 / (p*q*r)**2) * np.minimum(np.minimum(p, q), r)**4 / np.maximum(np.maximum(p, q), r)**4))
for s in (3.5, 4.5, 8.3, 15.5):
    G = lambda x: 4 * np.cos(x) * np.sin(x) ** (3 - s)
    T = [(p*q)**-s * G(al), (p*r)**-s * G(be), (q*r)**-s * G(ga)]
    V = D ** (3 - s) * (closed(al, be, ga) + closed(be, al, ga) + closed(ga, al, be))
    print("(2) s=%4.1f  max relative error %.1e" % (s, np.max(np.abs(V - sum(T)) / sum(abs(t) for t in T))))

gx, gw = leggauss(32)
def panels(e):
    u, v = e[:-1, None], e[1:, None]; return ((u + v) / 2 + (v - u) / 2 * gx).ravel(), ((v - u) / 2 * gw).ravel()
geo = lambda n: np.concatenate(([0.0], 2.0 ** -np.arange(n, -1.0, -1.0)))
def integrate(f, d, tmax=45):
    chi, wc = panels(np.pi / 2 * geo(12)); rho, wr = panels(geo(40)); R, X = np.meshgrid(rho, chi, indexing='ij')
    t, xi = R * np.cos(X), R * np.sin(X); tot = 2 * np.einsum('i,j,ij->', wr, wc, f(t, xi) * np.sin(xi) ** (d - 2) * R)
    g = geo(12)
    for e in (.5 * g, 1 - .5 * g[::-1], np.linspace(1, np.pi, 7)):
        x, wx = panels(e); t0 = np.sqrt(np.maximum(0, 1 - x * x)) * (x < 1); tt, wt = panels(np.arange(0.0, tmax + 1.0))
        XI = np.repeat(x[:, None], len(tt), 1); tot += 2 * np.einsum('i,j,ij->', wx, wt, f(t0[:, None] + tt[None, :], XI) * np.sin(XI) ** (d - 2))
    return tot
def E(t, xi):
    h1, h2 = 2 * np.sin(xi / 2) ** 2, 2 * np.sinh(t / 2) ** 2; return (h1 - np.cos(xi) * h2) / (h1 + h2) ** 2
area = lambda d: 2 * np.pi ** (d / 2) / gamma(d / 2)
def P(l, d, c): return eval_gegenbauer(l, d / 2 - 1, c) / eval_gegenbauer(l, d / 2 - 1, 1.0)
def ratio2(a, b, tau): return np.exp(2 * np.real(loggamma(a + .5j * tau) - loggamma(b + .5j * tau)))
print("(3) quadrature / formula, E and 2cE")
for d in (4, 5, 7, 12):
    m1 = m2 = 0
    for l in range(5):
        for tau in (.3, 1., 2.7, 6.):
            f = lambda t, x: E(t, x) * P(l, d, np.cos(x)) * np.cos(tau * t)
            e1 = area(d - 1) * integrate(f, d); e2 = 2 * np.pi ** d / area(d) * tau ** 2 * ratio2(l / 2, (l + d) / 2, tau)
            b1 = area(d - 1) * integrate(lambda t, x: 2 * np.cos(x) * f(t, x), d) / (2 * np.pi)
            b2 = np.pi ** (d / 2 - 1) * gamma(d / 2) / 4 * tau ** 2 * (tau ** 2 + l * (l + d - 2) + 1) * ratio2((l - 1) / 2, (l + d + 1) / 2, tau)
            m1 = max(m1, abs(e1 / e2 - 1)); m2 = max(m2, abs(b1 / b2 - 1))
    z = area(d - 1) * integrate(E, d) / (2 * area(d))
    print("    d=%2d  l=0..4, tau=0.3,1,2.7,6: max relative error %.1e (E), %.1e (b_l);   transform of E at l=0, tau=0 divided by 2|S|: %.10f" % (d, m1, m2, z))
