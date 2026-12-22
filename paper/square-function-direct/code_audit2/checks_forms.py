"""Independent checks for the audit (evidence only).
(1) Sections 3 and 4: symmetrization of the Riesz form, Prat's inequality, Lemma 3.2 for one eps, Lemma 3.3,
    Sym B = kappa^2, closed form of B, expansion, Fourier transforms (4.4), lower bound (4.5).
(2) Proposition 4.3: the identity (4.6) in the version with lambda < 1, for a small atomic measure in R^3."""
import numpy as np
from scipy.integrate import quad

rng = np.random.default_rng(3)
K = lambda u, s: u / np.linalg.norm(u) ** (s + 1)


def sides(x, y, z):
    return np.linalg.norm(x - y), np.linalg.norm(x - z), np.linalg.norm(y - z)


def triples(n, d):
    for i in range(n):
        x, y, z = rng.normal(size=(3, d))
        m = i % 4
        if m == 1:                                   # nearly collinear
            z = x + (y - x) * rng.uniform(-3, 3) + 1e-3 * rng.normal(size=d)
        if m == 2:                                   # one short side
            z = y + 10.0 ** rng.uniform(-6, -1) * rng.normal(size=d)
        if m == 3:                                   # exactly collinear
            z = x + (y - x) * rng.uniform(-3, 3)
        yield x, y, z


def riesz_sym(x, y, z, s):
    return K(y - x, s) @ K(z - x, s) + K(z - y, s) @ K(x - y, s) + K(x - z, s) @ K(y - z, s)


def B(x, y, z):
    p, q, r = sides(x, y, z)
    return np.log(q / r) / p ** 2 + np.log(p / r) / q ** 2 + K(y - x, 1) @ K(y - z, 1) + K(z - x, 1) @ K(z - y, 1)


def kappa(x, y, z):
    p, q, r = sides(x, y, z)
    c = np.clip((p * p + q * q - r * r) / (2 * p * q), -1, 1)
    # Heron in a stable form for the area
    a, b, c2 = sorted((p, q, r), reverse=True)
    A = 0.25 * np.sqrt(max((a + (b + c2)) * (c2 - (a - b)) * (c2 + (a - b)) * (a + (b - c2)), 0))
    return 4 * A / (p * q * r)


for d in (2, 3, 5):
    e1 = e2 = 0
    for x, y, z in triples(4000, d):
        L = max(sides(x, y, z)); a = min(sides(x, y, z))
        k2 = kappa(x, y, z) ** 2
        scale = 1 / a ** 2
        e1 = max(e1, abs(riesz_sym(x, y, z, 1) - k2 / 2) / scale)
        e2 = max(e2, abs(B(x, y, z) + B(y, z, x) + B(z, x, y) - k2) / (scale * (1 + np.log(L / a))))
    print(f'd={d}: |Sym Riesz - kappa^2/2|, |Sym B - kappa^2| relative to a^-2: {e1:.1e} {e2:.1e}')

for s in (0.1, 0.5, 0.9, 0.99):
    lo = min(riesz_sym(x, y, z, s) * max(sides(x, y, z)) ** (2 * s) for x, y, z in triples(8000, 3))
    print(f's={s}: min L^2s Sym(Riesz) = {lo:.4f}  (2-2^s) = {2 - 2 ** s:.4f}  bound of Lemma 3.1 = {(2 - 2 ** s) / 2:.4f}')

# Lemma 3.2 with g = bump, a small eps
g0 = lambda t: np.exp(-1 / (1 - t * t)) if abs(t) < 1 else 0.0
nrm = quad(g0, -1, 1)[0]
tt, ww = np.polynomial.legendre.leggauss(80)
gw = np.array([g0(t) for t in tt]) * ww / nrm
h = lambda a: float(np.sum(gw * np.cos(tt * a)))
for s, eps in ((0.5, 0.2), (0.9, 0.05)):
    def F(x, y, z):
        p, q, r = sides(x, y, z)
        return K(y - x, s) @ K(z - x, s) * h(eps * np.log(p / q))
    lo = min((F(x, y, z) + F(y, z, x) + F(z, x, y)) * max(sides(x, y, z)) ** (2 * s) for x, y, z in triples(6000, 2))
    print(f's={s}, eps={eps}: min L^2s Sym F_eps = {lo:.4f} (> 0)')

# closed form, expansion, Fourier transforms
beta = lambda t, c: t * np.sinh(t) + np.cosh(t) - np.cosh(t) * np.log(2 * (np.cosh(t) - c)) - np.sinh(t) ** 2 / (np.cosh(t) - c)
b0 = lambda t: t * np.sinh(t) - np.cosh(t) * np.log(2 * np.cosh(t)) + 1 / np.cosh(t)
bn = lambda n, t: b0(t) if n == 0 else np.cosh(t) ** (-n - 1) - (n - 1) / n * np.cosh(t) ** (1 - n)
err = 0
for x, y, z in triples(3000, 3):
    p, q, r = sides(x, y, z)
    if r < 1e-3 or min(p, q) < 1e-3:
        continue
    t = np.log(p / q); c = (y - x) @ (z - x) / (p * q)
    err = max(err, abs(B(x, y, z) - beta(t, c) / (p * q)) / (1 / p ** 2 + 1 / q ** 2 + 1 / (r * r)))
print('closed form of B: relative error', f'{err:.1e}')
err = 0
for _ in range(300):
    t, c = rng.uniform(-3, 3), rng.uniform(-0.9, 0.9)
    err = max(err, abs(sum(c ** n * bn(n, t) for n in range(400)) - beta(t, c)))
print('expansion of beta: error', f'{err:.1e}')
Theta = lambda n, tau: 2 * quad(lambda t: np.cosh(t) ** (-n) * np.cos(tau * t), 0, 60, limit=400)[0]
err = 0; low = np.inf
for tau in (0.0, 0.3, 1.0, 2.5, 4.0):
    for n in range(0, 9):
        num = 2 * quad(lambda t: bn(n, t) * np.cos(tau * t), 0, 18, limit=400)[0]
        f = tau ** 2 / (1 + tau ** 2) * Theta(1, tau) if n == 0 else Theta(2, tau) if n == 1 else tau ** 2 / (n * (n - 1)) * Theta(n - 1, tau)
        err = max(err, abs(num - f))
        if n >= 1:
            low = min(low, Theta(n, tau) / (np.sqrt(2 * np.pi / n) * np.exp(-1.5 * tau ** 2 / n)))
print('Fourier transforms (4.4): error', f'{err:.1e}', '; min Theta_n / ((2pi/n)^(1/2) exp(-3tau^2/2n)) =', f'{low:.4f} (>= 1)')

# (4.6) with lambda = 0.6 for an atomic measure in R^3
lam = 0.6
pts = rng.normal(size=(7, 3)); m = rng.uniform(0.2, 1, size=7)
p = np.linalg.norm(pts, axis=1); om = pts / p[:, None]
lhs = sum(m[i] * m[j] / (p[i] * p[j]) * beta(np.log(p[i] / p[j]), lam * (om[i] @ om[j])) for i in range(7) for j in range(7))
taus = np.linspace(-40, 40, 16001); dt = taus[1] - taus[0]
G = om @ om.T
rhs = 0.0
from scipy.special import loggamma
def Th(n, tau):
    return np.exp((n - 1) * np.log(2) + 2 * np.real(loggamma((n + 1j * tau) / 2)) - loggamma(n).real)
for n in range(0, 60):
    bh = taus ** 2 / (1 + taus ** 2) * Th(1, taus) if n == 0 else Th(2, taus) if n == 1 else taus ** 2 / (n * (n - 1)) * Th(n - 1, taus)
    ph = np.exp(-1j * np.outer(np.log(p), taus)) * (m / p)[:, None]
    A2 = np.real(np.einsum('it,ij,jt->t', ph, G ** n, np.conj(ph)))
    rhs += lam ** n / (2 * np.pi) * np.sum(bh * A2) * dt
print('(4.6), lambda = 0.6, seven atoms:', f'{lhs:.10f} {rhs:.10f}')
