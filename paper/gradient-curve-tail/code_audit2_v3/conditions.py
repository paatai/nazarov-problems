# Curated by Paata Ivanisvili
"""Own checks: conditions (C1)-(C13) at L=1e12 and on a grid; Lemma 5.4(c),(d) on random samples."""
import numpy as np
from mpmath import mp, mpf, log, sqrt, pi, exp, quad, inf
mp.dps = 30

def cond(x):                      # x = log L
    L = exp(x); g = 2 * sqrt(x); b = g / (2 * pi); rin = exp(x / 4); rout = sqrt(g * L / pi); v = 1 / sqrt(g * L)
    thin = rin / b; sc = 2 * g; eta = L**-2
    kb = (1 + thin**-2) / rin; kbp = b * (1 + 4 * thin**-2) / rin**3
    e1 = v * g / (4 * pi) * log(rout / rin); e2 = kb**2 * sc**2 / 3 + kb / 2
    Om = 170 * g**2 * exp(mpf('.36') * (g - 1) - (g - 1)**2 / 2)
    a = 3 * g / 2
    S2 = 2 * (L + 3 * g + 3) * (3 * L + 3 * g + 2) * (a + 1)**2 * exp(mpf('.36') * (a - mpf('1.5')) - (a - mpf('1.5'))**2)
    eh = 60 * eta * (rout + mpf('4.5')) + S2
    # eps0 <= 2 int_{sc}^inf e^{v s - s^2/2} ds <= 2 e^{v sc - sc^2/2}/(sc - v)
    e0 = 2 * exp(v * sc - sc**2 / 2) / (sc - v)
    return [g / 10 >= 1, kb <= mpf('.002'), e2 <= mpf('.01'), v <= mpf('.01'), g <= mpf('.3') * rin and g**3 <= 16 * rin**2, thin >= 10,
            e1 <= mpf('.01'), mpf('51.2') * kbp <= v, 20 * Om <= v, 20 * eh <= v, e0 <= mpf(10)**-40, a + mpf('1.5') <= rout / 10**4,
            (rout + a)**2 + 1 <= mpf('1.001') * rout**2], (g, mpf('51.2') * kbp / v, log(20 * Om / v), log(20 * eh / v))
c, val = cond(12 * log(10))
print("L=1e12:", all(c), [mp.nstr(t, 6) for t in val])
ok = all(all(cond(12 * log(10) + mpf(k) / 5)[0]) for k in range(0, 3300))
print("grid log L from 27.63 to 687.4, step 0.2: all conditions hold:", ok)

rng = np.random.default_rng(1)
L = 1e6; x = np.log(L); g = 2 * np.sqrt(x); b = g / 2 / np.pi; rin = L**.25; rout = np.sqrt(g * L / np.pi)
A = lambda t: b / 2 * (t * np.sqrt(1 + t * t) + np.arcsinh(t))
th = np.linspace(rin / b, rout / b, 4_000_001); s = A(th[-1]) - A(th); p = b * th * np.exp(1j * th); ds = np.abs(np.diff(s)); pm = (p[1:] + p[:-1]) / 2
worst = 0
for _ in range(400):
    R = np.exp(rng.uniform(np.log(.05), np.log(3 * rout))); z = rng.uniform(0, 1.1 * rout) * np.exp(2j * np.pi * rng.uniform())
    worst = max(worst, ds[np.abs(pm - z) <= R].sum() / (30 * R * (R / g + 1)))
print("Lemma 5.4(d): max ratio measure/(30R(R/g+1)) =", worst)
g1 = g * (1 - g**2 / (32 * rin**2)); m = 1e9
for _ in range(300):
    i = rng.integers(0, len(p)) if rng.uniform() < .5 else len(p) - 1 - rng.integers(0, 60000)
    far = np.abs(s - s[i]) >= 2 * g
    m = min(m, np.abs(p[far] - p[i]).min())
print("Lemma 5.4(c): min distance %.4f >= g1 = %.4f (g = %.4f)" % (m, g1, g))
