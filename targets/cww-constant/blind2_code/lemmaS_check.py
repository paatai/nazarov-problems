"""Numerical sanity check (mpmath, 40 digits) of Lemma S:
F(y,tau) >= phi(y) tau^2 [ y eps/(2(1+eps)) - K(y,ts) tau^2/4 ]  for 0 < tau <= ts, y in [1, sqrt3],
and of the identity F_0 = -int_0^tau E (sinh v - u cosh v)(1-s^2)^{-3/2} ds used in its proof."""
import random
import mpmath as mp

mp.mp.dps = 40
Phi = lambda x: mp.sqrt(mp.pi / 2) * mp.erfc(x / mp.sqrt(2))
phi = lambda x: mp.exp(-x * x / 2)
X = lambda y, t: (y + t) / mp.sqrt(1 - t * t)


def K(y, ts):
    om = 1 - ts * ts
    return (y * mp.cosh(y * ts / om) / om - y ** 3 / 3) / om ** 1.5


random.seed(7)
worst = mp.inf
for _ in range(2000):
    y = mp.mpf(1 + random.random() * (float(mp.sqrt(3)) - 1))
    ts = mp.mpf(10 ** random.uniform(-4, -0.5))
    tau = ts * mp.mpf(random.random())
    eps = mp.mpf(10 ** random.uniform(-9, -1))
    m = y / mp.sqrt(1 + eps * tau ** 2)
    F = Phi(m) - (Phi(X(y, -tau)) + Phi(X(y, tau))) / 2
    lb = phi(y) * tau ** 2 * (y * eps / (2 * (1 + eps)) - K(y, ts) * tau ** 2 / 4)
    worst = min(worst, F - lb)
    assert F >= lb, (y, ts, tau, eps, F, lb)
print('Lemma S: 2000 random cases, min (F - bound) = %s  (>= 0 expected)' % mp.nstr(worst, 5))

for (y, tau) in [(1.2, 0.1), (1.7, 0.05), (1.0, 0.3)]:
    y, tau = mp.mpf(y), mp.mpf(tau)
    F0 = Phi(y) - (Phi(X(y, -tau)) + Phi(X(y, tau))) / 2

    def g(s):
        E = mp.exp(-(y * y + s * s) / (2 * (1 - s * s)))
        v, u = y * s / (1 - s * s), y * s
        return E * (mp.sinh(v) - u * mp.cosh(v)) / (1 - s * s) ** 1.5
    print('F_0 identity at y=%s tau=%s: direct %s, integral %s' % (
        y, tau, mp.nstr(F0, 15), mp.nstr(-mp.quad(g, [0, tau]), 15)))
