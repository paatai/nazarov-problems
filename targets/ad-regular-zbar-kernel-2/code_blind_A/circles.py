# Curated by Paata Ivanisvili
# Theorem A: principal value of K*mu on circles |z| = r_i, K(z) = conj(z)/z^2 (evidence only; the proof is in blind_reconstruction_A.md).
# (1) direct quadrature against the closed formulas for one circle; (2) the measure mu_* with r_i = x^i, x = (3-sqrt5)/2;
# (3) random radii r_{i+1} <= q r_i with masses from the recursion (1/2) m_i r_i^2 = sum_{j>i} m_j (r_i^2 - 2 r_j^2).
import numpy as np
K = lambda z: np.conj(z) / z**2
def mean_circle(z, r, n=20000):                    # mean of K(z-w) over |w| = r, |z| != r (trapezoidal rule)
    w = r * np.exp(2j * np.pi * (np.arange(n) + .5) / n); return K(z - w).mean()
def pv_circle(z, n=20000):                         # principal value of the mean of K(z-w) over |w| = |z|: symmetric midpoint rule
    w = z * np.exp(2j * np.pi * (np.arange(n) + .5) / n); return K(z - w).mean()
rng = np.random.default_rng(1)
e1 = e2 = e3 = 0
for _ in range(200):
    r = rng.uniform(.2, 1); z = r * rng.uniform(1.1, 4) * np.exp(2j * np.pi * rng.random())
    e1 = max(e1, abs(mean_circle(z, r) - (abs(z)**2 - 2 * r * r) / z**3) * abs(z))
    z = r * rng.uniform(.1, .9) * np.exp(2j * np.pi * rng.random()); e2 = max(e2, abs(mean_circle(z, r)) * r)
    z = r * np.exp(2j * np.pi * rng.random()); e3 = max(e3, abs(pv_circle(z) + r * r / (2 * z**3)) * r)
print("one circle, relative errors: outside %.1e, inside %.1e, on the circle %.1e" % (e1, e2, e3))
x = (3 - 5**.5) / 2; I = 40; R = x**np.arange(I); worst = 0; scale = 0
for i in range(12):
    z = R[i] * np.exp(1j * rng.uniform(0, 2 * np.pi)); s = 2 * np.pi * R[i] * pv_circle(z); terms = [abs(s)]
    for j in range(I):
        if j != i: t = 2 * np.pi * R[j] * mean_circle(z, R[j]); s += t; terms.append(abs(t))
    worst = max(worst, abs(s)); scale = max(scale, max(terms))
print("mu_*: x/(1-x) - 2x^3/(1-x^3) = %.15f; max |pv| on circles 0..11: %.1e (largest single term %.2f)" % (x / (1 - x) - 2 * x**3 / (1 - x**3), worst, scale))
w2 = 0; pos = 0
for _ in range(300):                               # finite families: innermost circle must be compensated, so test the 'iff' through the residual formula
    n = 8; r = np.cumprod(np.r_[1, rng.uniform(.1, .6, n - 1)]); m = rng.uniform(.1, 1, n)
    for i in range(n):
        z = r[i] * np.exp(1j * rng.uniform(0, 2 * np.pi)); s = m[i] * pv_circle(z, 4000) + sum(m[j] * mean_circle(z, r[j], 4000) for j in range(n) if j != i)
        f = (-.5 * m[i] * r[i]**2 + sum(m[j] * (r[i]**2 - 2 * r[j]**2) for j in range(i + 1, n))) / z**3
        w2 = max(w2, abs(s - f) * r[i])
print("random families: max |pv - z^{-3}(sum_{j>i} m_j(r_i^2-2r_j^2) - m_i r_i^2/2)| r_i = %.1e" % w2)
