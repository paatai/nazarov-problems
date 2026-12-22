# Second check of the optional proof of Theorem 3 with C = pi^2: elementary formulas and constants.
# Evidence only; about ten seconds, one process.
import numpy as np
from math import pi, log, sqrt
from scipy.integrate import quad

rng = np.random.default_rng(5)


def sq(z):
    """square root with positive imaginary part (z not in [0, oo))"""
    r = np.sqrt(z + 0j)
    return np.where(r.imag < 0, -r, r)


# 1. the main term: pi a G_b - (1/2) pi^2 a b h_b = -pi a b Re g(-xi/b), g(t) = arcsin sqrt t - sqrt(t(1-t))
xi = rng.uniform(-3, 3, 20000) + 1j * rng.uniform(-3, 3, 20000)
b = rng.uniform(0.5, 5, 20000)
t = -xi / b
s, u = np.sqrt(t), np.sqrt(1 - t)
G = b * (s * u).real
h = 2 / pi * np.arcsin(s).real
g = np.arcsin(s) - s * u
print("1. identity, max error      : %.1e" % np.abs(pi * G - pi**2 / 2 * b * h + pi * b * g.real).max())
print("   0 <= h_b <= 1            :", h.min() >= 0 and h.max() <= 1)
t = 0.5 * np.sqrt(rng.uniform(0, 1, 40000)) * np.exp(1j * rng.uniform(-pi, pi, 40000))
s = np.sqrt(t)
g = np.arcsin(s) - s * np.sqrt(1 - t)
print("   |g - (2/3)t^(3/2)|/|t|^(5/2) <= %.3f for |t| <= 1/2" % (np.abs(g - 2 / 3 * s**3) / np.abs(t) ** 2.5).max())
print("   h_b/|xi/b|^(1/2)         <= %.3f for |xi| <= b/2" % (2 / pi * np.arcsin(s).real / np.abs(s)).max())

# 2. Step 4 of Lemma 5.2: int w log^+ w dt <= log^+(1/Im z) + log(1 + 1/|z|), z = sqrt(xi)
worst = 9.0
for _ in range(300):
    z = 10 ** rng.uniform(-2, 1) * np.exp(1j * rng.uniform(0.02, pi - 0.02))
    P = lambda v: z.imag / pi / ((v - z.real) ** 2 + z.imag**2)
    w = lambda v: (P(v) + P(-v)) / (2 * v)  # density of the harmonic measure at t = v^2
    f = lambda v: w(v) * max(log(w(v)), 0.0) * 2 * v
    pts = sorted({abs(z.real), abs(z), abs(z) / 10, abs(z.real) + z.imag, abs(abs(z.real) - z.imag)})
    val = quad(f, 1e-12, 50 * abs(z) + 5, points=[p for p in pts if p > 1e-12], limit=400)[0]
    worst = min(worst, max(log(1 / z.imag), 0) + log(1 + 1 / abs(z)) - val)
print("2. margin in Step 4         : %.4f (must be >= 0)" % worst)

# 3. Section 5.4: potential p of a closed set J in [2, T] with |J| >= T/9
F = lambda x: x * log(abs(x)) - x if x else 0.0
lo, hi = 9.0, 0.0
for _ in range(400):
    T = 10 ** rng.uniform(1, 3)
    m = rng.integers(1, 6)
    e = np.sort(rng.uniform(2, T, 2 * m))
    J = [(e[2 * i], e[2 * i + 1]) for i in range(m)]
    if sum(q - p for p, q in J) < T / 9:
        J = [(T - T / 9, T)]
    for tau in rng.uniform(1.01, 1.99, 5):  # exact integral of log(v+tau-2) - log(v-tau) over J
        val = sum(F(q + tau - 2) - F(p + tau - 2) - F(q - tau) + F(p - tau) for p, q in J)
        lo = min(lo, val / ((tau - 1) / 9))
    for tau in rng.uniform(2, T, 5):  # J = [2, T] gives the largest potential
        hi = max(hi, (F(T + tau - 2) - F(tau) - F(T - tau) + F(2 - tau)) / T)
r = np.linspace(1e-6, 1 - 1e-6, 100001)
top = ((1 + r) * np.log(1 + r) - (1 - r) * np.log(1 - r) - 2 * r * np.log(r)).max()
print("3. p(i tau)/((tau-1)/9)     >= %.3f (must be >= 1);  p(i tau)/T <= %.3f (upper bound: %.3f)" % (lo, hi, top))

# 4. the numbers of Section 5.4
print("4. pi^2/2 = %.4f > 4.9;  (2 pi/3)(3/2)^(3/2) = %.4f < 3.9;  1 + log 2 = %.4f < 2" % (pi**2 / 2, 2 * pi / 3 * 1.5**1.5, 1 + log(2)))
print("   (3/2)b - 4 - b - 1/4 >= b/3 for b >= %.1f" % (4.25 * 6))
w = rng.uniform(-3, 3, 1000) + 1j * rng.uniform(0.01, 3, 1000)
print("   Re(-w^2)^(3/2) = -Im w^3, max error: %.1e" % np.abs(((-w**2) ** 1.5).real + (w**3).imag).max())
y, x = rng.uniform(1e-3, 5, 10000), rng.uniform(-5, 5, 10000)
z = x + 1j * y
print("   Im sqrt(xi) |xi|^(1/2)/|y| >= %.3f (must be >= 1/2)" % (sq(z).imag * np.sqrt(np.abs(z)) / y).min())
