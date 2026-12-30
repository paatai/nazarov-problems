# Curated by Paata Ivanisvili
# Random tests of the elementary inequalities of paper/leja-planar-sets: Lemma 4.1 (a)-(c), (4.6) for segments, Step 2 of Lemma 4.3, (7.5).
# Evidence only.
import numpy as np
rng = np.random.default_rng(3); n = 2000000
lu = lambda lo, hi: np.exp(rng.uniform(np.log(lo), np.log(hi), n))
P = lambda a, b: -np.log(a) - np.log(b) - np.log(np.minimum(a, b))
def Phi(a, b, x): return (b * np.log(abs(x + a)) + a * np.log(abs(x - b))) / (a + b) - np.log(abs(x))
b = np.ones(n); a = lu(1e-4, 1e4); t = .8 * (1 + lu(1e-6, 1e4)) ; ph = np.where(rng.random(n) < .3, 0, rng.uniform(-1, 1, n) / 200)
x = t * (np.sqrt(1 - ph ** 2) + 1j * ph); ok = x.real >= .8 * b
print('Lemma 4.1(a): max Phi t(t+a)/(ab) = %.4f (must be <= -0.05)' % (Phi(a, b, x) * t * (t + a) / (a * b))[ok].max())
x = lu(1e-5, 1) * np.exp(2j * np.pi * rng.random(n)); x[: n // 2] = abs(x[: n // 2])
print('Lemma 4.1(b): max Phi - P(a,t) + P(a,b) = %.4f (must be <= log 4 = 1.3863)' % (Phi(a, b, x) - P(a, abs(x)) + P(a, b)).max())
x = lu(1e-3, 1e4) * np.exp(2j * np.pi * rng.random(n))
ok = a * b / abs(x) ** 2 > 1e-8   # otherwise the quotient is dominated by rounding errors
print('Lemma 4.1(c): max Phi 2t^2/(ab) = %.6f (must be <= 1)' % (Phi(a, b, x) * 2 * abs(x) ** 2 / (a * b))[ok].max())
# corner with straight sides: e2 = 1, e1 = exp(i om); x = t exp(i phi), 0 <= phi <= 2 theta
om = rng.uniform(.02, np.pi - .02, n); chi = 1 + np.cos(om); eps = a * b / (a + b); c5 = np.minimum(chi / 4, 1 / 40)
def Psi(x): return (b * np.log(abs(x - a * np.exp(1j * om))) + a * np.log(abs(x - b))) / (a + b) - np.log(abs(x))
t = .8 * (1 + lu(1e-6, 1e4))
print('(4.6), segments: max [Psi - Phi + chi eps s/(s+a)^2] = %.2e (must be <= 0 up to rounding)' % (Psi(t + 0j) - Phi(a, b, t + 0j) + chi * eps * t / (t + a) ** 2).max())
print('Lemma 4.3, Step 2: max Psi s/(c5 eps) = %.4f (must be <= -1 for segments)' % (Psi(t + 0j) * t / (c5 * eps)).max())
th = np.minimum(1 / 400, np.sqrt(c5 / 40)); ph = np.minimum(2 * th, om) * rng.random(n)
print('(7.5): max 4 t Psi/(c5 eps) = %.4f (must be <= -1)' % (4 * t * Psi(t * np.exp(1j * ph)) / (c5 * eps)).max())
s = .81; r = rng.uniform(.98, 1.0203, n)
print('slack: max %.4f (must be <= 0.95)' % (s * (1 + r) / (s + r) / .99).max())
