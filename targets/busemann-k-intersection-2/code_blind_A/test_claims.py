# Curated by Paata Ivanisvili
"""N118, blind reconstruction A: numerical tests of C1-C5 (evidence only).
1  n = 2: f = trigonometric polynomials in 2 phi; exact multipliers; C1 for several beta, equality for ellipses, the identity |u(.+y)-u|_2^2 = A_beta G_f(y)
2  n = 3, zonal f: C1 (0 < beta < 2), C3 (beta = 2), C4 also for k < n/2-1 (n = 5, 6)
3  C4 by multipliers: the comparison (mu_j/mu_0)^2 <= gamma_2j/gamma_0
4  constants in C5: ball in dimensions 3 and 5; C5 for zonal bodies in dimension 5"""
import numpy as np
from scipy.special import gamma, rgamma, gammaln, eval_gegenbauer, roots_gegenbauer
rng = np.random.default_rng(118)


def mult(n, k, j):                 # Fourier transform of |x|^(k-n) Y_2j : factor (-1)^j pi^(n/2-k) Gamma(j+k/2)/Gamma(j+(n-k)/2)
    return (-1.) ** j * np.pi ** (n / 2 - k) * gamma(j + k / 2) / gamma(j + (n - k) / 2)


# ------------------------------------------------------------------ 1
N = 4096; ph = 2 * np.pi * np.arange(N) / N; dph = 2 * np.pi / N
def T2(f, k):
    c = np.fft.rfft(f); l = np.arange(len(c)); m = np.zeros(len(c)); J = l[::2] // 2; J = J[J < 150]; m[2 * J] = [mult(2, k, j) for j in J]
    return np.fft.irfft(c * m, N)
def quot2(f, beta, order=6):
    k = 1 - beta / 2; u = T2(f, k); lam = .5 * np.sum(np.abs(u) ** (2 / k)) * dph
    c = np.fft.rfft(f ** 2); m = np.zeros(len(c)); J = np.arange(400)      # exact Fourier coefficients of |cos|^beta
    m[2 * J] = 2 * np.pi * gamma(beta + 1) / 2 ** beta * rgamma(1 + beta / 2 + np.minimum(J, 150)) * rgamma(1 + beta / 2 - np.minimum(J, 150)); G = np.fft.irfft(c * m, N); gam = .5 * np.sum(G ** (-2 / beta)) * dph
    return lam ** (2 * k) * gam ** beta
print('1. n = 2: max over random f of the quotient C1 (value for f divided by value for 1), and the quotient for an ellipse with axes 1, 3')
for beta in (.2, .5, 1., 1.5, 1.9):
    one = quot2(np.ones(N), beta); best = 0; k = 1 - beta / 2
    for _ in range(4000):
        J = rng.integers(1, 7); s = 10 ** rng.uniform(-2, 1); f = 1. * (rng.random() < .8) + s * sum(rng.normal() * np.cos(2 * j * ph) + rng.normal() * np.sin(2 * j * ph) for j in range(1, J + 1)) / J
        best = max(best, quot2(f, beta) / one)
    rho = (np.cos(ph) ** 2 + np.sin(ph) ** 2 / 9) ** -.5; print('   beta = %.1f: max %.6f, ellipse %.8f' % (beta, best, quot2(rho ** (2 - k), beta) / one))
# identity (I) by direct integration in the plane, beta = 1, k = 1/2, f = 1 + .7 cos 2phi - .4 sin 4 phi
f = 1 + .7 * np.cos(2 * ph) - .4 * np.sin(4 * ph); k = .5; Tu = T2(f, k); F = np.concatenate([Tu, Tu[:1]]); u = lambda x, y: np.hypot(x, y) ** -k * np.interp(np.arctan2(y, x) % (2 * np.pi), np.append(ph, 2 * np.pi), F)
y0 = np.array([.8, .6]); tot = 0
# polar coordinates about 0 and about -y0, separated by the bisector; r = exp-graded
g, w = np.polynomial.legendre.leggauss(40)
for c, o in ((np.zeros(2), -y0), (-y0, np.zeros(2))):
    e = np.concatenate([[0], np.geomspace(1e-7, 4e4, 60)]); r = ((e[1:, None] - e[:-1, None]) / 2 * g + (e[1:, None] + e[:-1, None]) / 2).ravel(); wr = ((e[1:, None] - e[:-1, None]) / 2 * w).ravel(); q = (np.arange(1200) + .5) * 2 * np.pi / 1200
    X = c[0] + r[:, None] * np.cos(q); Y = c[1] + r[:, None] * np.sin(q); near = (X - c[0]) ** 2 + (Y - c[1]) ** 2 < (X - o[0]) ** 2 + (Y - o[1]) ** 2
    with np.errstate(all='ignore'): V = np.where(near, (u(X + y0[0], Y + y0[1]) - u(X, Y)) ** 2, 0)
    tot += np.sum(V * r[:, None] * wr[:, None]) * 2 * np.pi / 1200
A1 = 4 * np.pi ** 2 / 2                                      # A_1 = 4 int_0^inf sin^2(pi r) r^(-2) dr = 2 pi^2
print('   identity (I), beta = 1: |u(.+y)-u|^2 = %.4f,  A_1 G_f(y) = %.4f' % (tot, A1 * np.sum(f ** 2 * np.abs(np.cos(ph) * y0[0] + np.sin(ph) * y0[1])) * dph))


# ------------------------------------------------------------------ 2
def zonal(n, M=400):
    a = (n - 2) / 2; t, w = roots_gegenbauer(M, a); w = w / w.sum()      # sigma-measure of the coordinate t
    P = np.array([eval_gegenbauer(2 * j, a, t) / eval_gegenbauer(2 * j, a, 1.) for j in range(40)]); return t, w, P, (P ** 2) @ w
def apply(m, f, Z):
    t, w, P, nn = Z; c = (P * f) @ w / nn; return (c * m[:len(c)]) @ P
def absm(n, beta, J=40):                                                  # multipliers of |theta.y|^beta on H_2j
    l = 2 * np.arange(J); return np.array([rgamma(beta / 2 - j + 1) for j in range(J)]) * np.exp(-gammaln((l + n + beta) / 2))      # up to a constant
for n in (3, 4, 5):
    Z = zonal(n); t, w, P, nn = Z
    for beta in (.4, 1., 1.6, 2.):
        if n - beta <= 0: continue
        k = (n - beta) / 2; mu = np.array([mult(n, k, j) for j in range(40)]); ab = absm(n, beta); ab = ab * (np.sum(w * np.abs(t) ** beta) / ab[0]); best = 0
        val = lambda f: np.sum(w * np.abs(apply(mu, f, Z)) ** (n / k)) ** (2 * k) * np.sum(w * apply(ab, f ** 2, Z) ** (-n / beta)) ** beta
        one = val(np.ones_like(t)); mx4 = 0
        for _ in range(3000):
            J = rng.integers(1, 6); f = 1. * (rng.random() < .8) + 10 ** rng.uniform(-2, 1) * rng.normal(size=J) @ P[1:J + 1]; G = apply(ab, f ** 2, Z)
            if G.min() <= 0: continue
            best = max(best, val(f) / one); mx4 = max(mx4, np.sum(w * np.abs(apply(mu, f, Z)) ** (n / k)) ** (k / n) / mu[0] / np.sqrt(np.sum(w * f * f)))
        el = (t ** 2 / 4 + 1 - t ** 2) ** -.5
        print('2. n = %d, beta = %.1f: C1/C3 max %.6f, ellipsoid %.7f;  C4 max %.6f' % (n, beta, best, val(el ** (n - k)) / one, mx4))
for n, k in ((5, .7), (6, 1.), (8, 1.5)):                                 # C4 for k < n/2 - 1
    Z = zonal(n); t, w, P, nn = Z; mu = np.array([mult(n, k, j) for j in range(40)]); mx4 = 0
    for _ in range(3000):
        J = rng.integers(1, 8); f = 1. * (rng.random() < .8) + 10 ** rng.uniform(-2, 1) * rng.normal(size=J) @ P[1:J + 1]; mx4 = max(mx4, np.sum(w * np.abs(apply(mu, f, Z)) ** (n / k)) ** (k / n) / mu[0] / np.sqrt(np.sum(w * f * f)))
    print('2. n = %d, k = %.1f < n/2-1: C4 max %.6f' % (n, k, mx4))
# ------------------------------------------------------------------ 3
bad = 0
for _ in range(20000):
    n = rng.integers(2, 30); k = rng.uniform(0, n / 2); d = k / n; m = np.arange(200); x = 2 * m + k; y = 2 * m + n - k
    bad += np.any((x - d) * (x + 1 - d) / ((y - 1 + d) * (y + d)) <= (x / y) ** 2)
print('3. violations of the multiplier comparison:', bad)
# ------------------------------------------------------------------ 4
om = lambda m: np.pi ** (m / 2) / gamma(m / 2 + 1)
for k in (1, 2, 3, 4):
    n = 2 * k + 1; rl = (om(n - k) / om(k)) ** (1 / k); direct = om(n - 1) * rl ** (n - 1) / 2                      # rho of I_1(I_k B)
    a = n - k; conv = np.pi ** (n / 2) * (gamma((n - a) / 2) / gamma(a / 2)) ** 2 * gamma(a - n / 2) / gamma(n - a)   # |x|^-a * |x|^-a at |x| = 1
    print('4. n = %d, k = %d: rho of I_1(I_k B) = %.6f, formula (1/(n-1))(k/(n-k))^2 F*F = %.6f' % (n, k, direct, conv * (k / (n - k)) ** 2 / (n - 1)))
n, k = 5, 2; Z = zonal(n); t, w, P, nn = Z; mu2 = np.array([mult(n, 2, j) for j in range(40)]); mu1 = np.array([mult(n, 1, j) for j in range(40)]); best = 0; ex = 0
vol = lambda r: np.sum(w * r ** n); one = vol(apply(mu1, apply(mu2, np.ones_like(t), Z) ** 2, Z)) / vol(np.ones_like(t)) ** ((n - k) * 2)
for _ in range(20000):
    J = rng.integers(1, 5); r = 1 + 10 ** rng.uniform(-2, .3) * rng.normal(size=J) @ P[1:J + 1]
    if r.min() < .05: continue
    u = apply(mu2, r ** (n - k), Z)
    if u.min() <= 0: continue
    ex += 1; best = max(best, vol(apply(mu1, u ** 2, Z)) / vol(r) ** (2 * (n - k)) / one)
el = (t ** 2 / 4 + 1 - t ** 2) ** -.5; print('4. n = 5, k = 2, %d zonal bodies with I_2 K: max |I(I_2K)|/|I(I_2B_K)| = %.6f; ellipsoid %.6f' % (ex, best, vol(apply(mu1, apply(mu2, el ** 3, Z) ** 2, Z)) / vol(el) ** 6 / one))
