# Curated by Paata Ivanisvili
# Paper audit 2, evidence only; no proof depends on this file.  Equation numbers of main.tex, md5 63da7878e1b57bd3c8294f5d276ff497.
# (1) (1.4) against the definition of the kernel by gradients, and Proposition 1.4(a), at random triangles (40 digits).
# (2) Lemma 2.2 through a power series in c:  E = d^2/dt^2 log(2cosh t - 2c) = sum_n c^n e_n(t),  int e_n e^(-i tau t) dt = tau^2 2^(n-1) |Gamma((n+i tau)/2)|^2 / n!  (> 0),
#     so  hat E_l = sum_n mu_{n,l} tau^2 2^(n-1) |Gamma((n+i tau)/2)|^2 / n!,  mu_{n,l} = int_S c^n P_l >= 0;  compared with the closed formula.
# (3) (1.9) against a combination of the closed formula of Lemma 2.2.
# (4) Lemma 5.2: largest quotient of both sides over random triangles, also nearly degenerate ones, for several n.
# (5) Section 7, reduction of 1 < s < 3 to s+2: int_{R^2} K'(u,w) dw for an odd harmonic polynomial of degree 3 is a combination of odd harmonics of degree 1 and 3.
import numpy as np
from math import pi, factorial
from mpmath import mp, mpf, gamma as G, sin, cos, sqrt, log, cosh, diff, acos
from scipy.special import loggamma, gammaln, eval_gegenbauer
from scipy.integrate import quad
print('Curated by Paata Ivanisvili')
mp.dps = 40; rng = np.random.default_rng(7)
V = lambda n=3: [mpf(str(v)) for v in rng.normal(size=n)]
dot = lambda a, b: sum(x * y for x, y in zip(a, b)); sub = lambda a, b: [x - y for x, y in zip(a, b)]
def B(x, y, z, s):
    u, v, w = sub(y, x), sub(z, x), sub(z, y); p, q, r = sqrt(dot(u, u)), sqrt(dot(v, v)), sqrt(dot(w, w))
    ca, cb, cg = dot(u, v) / (p * q), -dot(u, w) / (p * r), dot(v, w) / (q * r); sa, sb, sg = [sqrt(1 - c * c) for c in (ca, cb, cg)]
    return 4 * (p * q * sa) ** (3 - s) * ca * (cb * cg + sb * sg) / (p * q * r) ** 2, (p, q, r, ca, cb, cg)
e1 = e2 = 0
for _ in range(60):
    x, y, z = V(), V(), V(); s = mpf(str(rng.uniform(3.01, 40)))
    b, (p, q, r, ca, cb, cg) = B(x, y, z, s); GG = lambda c: 4 * c * (1 - c * c) ** (-(s - 3) / 2)
    S = b + B(y, x, z, s)[0] + B(z, x, y, s)[0]; R = (p * q) ** -s * GG(ca) + (p * r) ** -s * GG(cb) + (q * r) ** -s * GG(cg)
    e1 = max(e1, abs(S - R) / (abs(b) + abs(R)))
    u, v = sub(y, x), sub(z, x); L = lambda a, c: log(dot(sub([a * i for i in u], [c * i for i in v]), sub([a * i for i in u], [c * i for i in v])))
    E = -diff(L, (1, 1), (1, 1)); e2 = max(e2, abs(2 * (p * q) ** -s * ca * (1 - ca * ca) ** ((3 - s) / 2) * E - b) / abs(b))
print('(1) vertex sum: %.1e;   B = 2 (pq)^-s cos a (sin a)^(3-s) E: %.1e' % (float(e1), float(e2)))
A = lambda n: 2 * pi ** (n / 2) / float(G(mpf(n) / 2))
def Ehat(d, l, t): return 2 * pi ** d / A(d) * t * t * np.exp(2 * (loggamma((l + 1j * t) / 2) - loggamma((l + d + 1j * t) / 2)).real)
def mu(n, l, d):  # int_S c^n P_l d omega, by the formula of Rodrigues: (n!/(n-l)!) * const * Beta
    if n < l or (n - l) % 2: return 0.0
    lam = (d - 3) / 2; k = gammaln(d / 2 - .5) - gammaln(l + d / 2 - .5) - l * np.log(2.0)
    return A(d - 1) * np.exp(k + gammaln(n + 1) - gammaln(n - l + 1) + gammaln((n - l + 1) / 2) + gammaln(l + lam + 1) - gammaln((n + l) / 2 + lam + 1.5))
print('(2) hat E_l by the power series / closed formula - 1;  l = 0..4')
for d, t in [(4, .7), (5, 2.0), (8, 3.5), (11, 1.2)]:
    out = []
    for l in range(5):
        n = np.arange(l, 60001, 2); f = np.array([mu(k, l, d) for k in n]) * t * t * np.exp((n - 1) * np.log(2.0) + 2 * loggamma((n + 1j * t) / 2).real - gammaln(n + 1.0))
        tail = f[-1] * n[-1] / (2 * ((d + 1) / 2 - 1))                      # terms ~ n^(-(d+1)/2), step 2
        out.append((f.sum() + tail) / Ehat(d, l, t) - 1)
    print('    d=%2d tau=%.1f  ' % (d, t) + ' '.join('%8.1e' % o for o in out))
w = 0
for _ in range(400):
    d, l, t = int(rng.integers(4, 40)), int(rng.integers(0, 12)), rng.uniform(.05, 12); Em = Ehat(d, l - 1, t) if l else 0.0
    b = pi ** (d / 2 - 1) * np.exp(gammaln(d / 2)) / 4 * t * t * (t * t + l * (l + d - 2) + 1) * np.exp(2 * (loggamma((l - 1 + 1j * t) / 2) - loggamma((l + d + 1 + 1j * t) / 2)).real)
    w = max(w, abs(((l + d - 2) * Ehat(d, l + 1, t) + l * Em) / (pi * (2 * l + d - 2)) / b - 1))
print('(3) (1.9): largest relative error %.1e' % w)
print('(4) Lemma 5.2: sup of |Sigma_G-Sigma_Gn| n^(1/2) (pq)^s (q/p) (sin a)^(s-2), n = 1, 4, 16, 64, 256')
N = 200000
for s in (3.3, 4.5, 7.5, 15.5):
    a = (s - 3) / 2; al = np.where(rng.random(N) < .5, rng.random(N) * pi, 10.0 ** (-4 * rng.random(N))); al = np.where(rng.random(N) < .5, al, pi - al); q = 10.0 ** (3 * rng.random(N)); p = np.ones(N)
    r = np.sqrt((q - 1) ** 2 + 4 * q * np.sin(al / 2) ** 2); k = r >= 1; al, q, p, r = al[k], q[k], p[k], r[k]
    be = np.arctan2(q * np.sin(al), 1 - q * np.cos(al)); ga = pi - al - be; out = []
    ga = np.arctan2(np.sin(al), q - np.cos(al))
    for n in (1, 4, 16, 64, 256):
        def Dn(x):
            c, sn = np.cos(x), np.sin(x); tot, ck = np.zeros_like(x), 1.0
            for i in range(n): tot += ck * c ** (2 * i + 1); ck *= (a + i) / (i + 1)
            return 4 * (c * sn ** (-2 * a) - tot)
        D = (p * q) ** -s * Dn(al) + (p * r) ** -s * Dn(be) + (q * r) ** -s * Dn(ga)
        v = abs(D) * n ** .5 * (p * q) ** s * (q / p) * np.sin(al) ** (s - 2); out.append(v[np.sin(al) > 3e-4].max())
    print('    s=%4.1f  ' % s + ' '.join('%7.2f' % o for o in out))
# (5) d = 3, s = 1.6: Y(u,w) = harmonic polynomials of degree 3 on R^5; Omega(omega) = int (1+|w|^2)^(-(s+5)/2) Y(omega,w) dw
s = 1.6; I0 = 2 * pi / (s + 3); I2 = pi * quad(lambda x: x ** 3 * (1 + x * x) ** (-(s + 5) / 2), 0, np.inf)[0]
om = rng.normal(size=(200, 3)); om /= np.linalg.norm(om, axis=1)[:, None]
P1 = om[:, 0] * (om[:, 0] ** 2 - 3 * om[:, 1] ** 2) * I0                                   # u1^3 - 3 u1 u2^2 : no w
P2 = om[:, 0] ** 3 * I0 - 3 * om[:, 0] * I2                                                # u1^3 - 3 u1 w1^2
M = np.column_stack([om, om[:, 0] ** 3 - .6 * om[:, 0], om[:, 0] * om[:, 1] ** 2 - .2 * om[:, 0], om[:, 0] * om[:, 2] ** 2 - .2 * om[:, 0]])
print('(5) distance of int K\' dw from the span of odd harmonics of degree <= 3: %.1e, %.1e' % tuple(np.linalg.norm(P - M @ np.linalg.lstsq(M, P, rcond=None)[0]) for P in (P1, P2)))
