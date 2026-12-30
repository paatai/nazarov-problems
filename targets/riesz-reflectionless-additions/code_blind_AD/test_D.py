# Curated by Paata Ivanisvili
"""Numerical tests for D1 and D2 (Cauchy transform, atoms).

D-T1  identity (7.3) for random complex atomic measures, with the cutoff |a-b| > eps
D-T2  three atoms with C(nu) = 0 at the atoms: D1 and D2
D-T3  example (E2): atoms at +-1 and a continuous part on the segment [-i, i]
D-T4  the bound k_R <= 6 used for D2 without compact support
"""
import numpy as np

rng = np.random.default_rng(11)

print("D-T1: J_eps = 2 sum_a m_a C_eps(a)/(z-a), and the limit formula (7.2), relative errors")
for n in (3, 10, 40):
    a = rng.normal(size=n) + 1j * rng.normal(size=n)
    m = rng.normal(size=n) + 1j * rng.normal(size=n)
    z = rng.normal() + 1j * rng.normal()
    dif = a[:, None] - a[None, :]
    for eps in (0.0, 0.5):
        far = np.abs(dif) > eps
        inv = np.zeros_like(dif)
        inv[far] = 1 / dif[far]
        Ceps = inv @ m
        h = m / (z - a)
        J = np.sum(h[:, None] * h[None, :] * far)
        rhs = 2 * np.sum(Ceps * h)
        err = abs(J - rhs) / np.sum(np.abs(h)) ** 2
        line = f"  n={n} eps={eps}: {err:.1e}"
        if eps == 0.0:
            line += f", (7.2): {abs(J - (np.sum(h) ** 2 - np.sum(h**2))) / np.sum(np.abs(h)) ** 2:.1e}"
        print(line)

print("D-T2: atoms with masses 1/(z2-z3), 1/(z3-z1), 1/(z1-z2)")
for t in ((-1.0, 0.0, 1.0), tuple(rng.normal(size=3) + 1j * rng.normal(size=3))):
    z1, z2, z3 = (complex(s) for s in t)
    a = np.array([z1, z2, z3])
    m = np.array([1 / (z2 - z3), 1 / (z3 - z1), 1 / (z1 - z2)])
    Cn = np.array([sum(m[j] / (a[i] - a[j]) for j in range(3) if j != i) for i in range(3)])
    z = 0.3 + 0.7j
    print(
        f"  C(nu) at atoms {np.max(np.abs(Cn)):.1e}, D1 {abs(np.sum(m / (z - a)) ** 2 - np.sum(m**2 / (z - a) ** 2)):.1e},"
        f" D2 {abs(np.sum(m) ** 2 - np.sum(m**2)):.1e}, masses {np.round(m, 4)}"
    )

print("D-T3: nu = delta_1 + delta_{-1} - (sqrt2/pi) sqrt(1-t^2)/(1+t^2) dt on {it}")
n = 400
k = np.arange(1, n + 1)
t = np.cos(k * np.pi / (n + 1))
w = np.pi / (n + 1) * np.sin(k * np.pi / (n + 1)) ** 2  # int sqrt(1-t^2) h = sum w h
g = lambda s: 1 / (1 + s * s)
dens = -np.sqrt(2) / np.pi * w * g(t)
print(f"  total mass {2 + dens.sum():.12f}, sqrt2 = {np.sqrt(2):.12f}")


def cauchy(z):
    return 1 / (z - 1) + 1 / (z + 1) + np.sum(dens / (z - 1j * t))


err = 0
for _ in range(200):
    z = rng.normal() * 2 + 1j * rng.normal() * 2
    if abs(z.real) < 0.2:
        continue
    err = max(err, abs(cauchy(z) ** 2 - (1 / (z - 1) ** 2 + 1 / (z + 1) ** 2)))
print(f"  max |(C nu)^2 - sum m_j^2/(z-z_j)^2| at 200 random points: {err:.1e}")
at1 = 1 / 2 + np.sum(dens / (1 - 1j * t))
atm1 = -1 / 2 + np.sum(dens / (-1 - 1j * t))
print(f"  C(nu)(1) = {abs(at1):.1e}, C(nu)(-1) = {abs(atm1):.1e}")
mx = 0
for x in np.linspace(-0.97, 0.97, 41) + 1e-4:
    # pv int sqrt(1-t^2) g(t)/(ix - it) dt = -i [ int sqrt(1-t^2)(g(t)-g(x))/(x-t) dt + g(x) pi x ]
    pv = -1j * (np.sum(w * (g(t) - g(x)) / (x - t)) + g(x) * np.pi * x)
    val = 1 / (1j * x - 1) + 1 / (1j * x + 1) - np.sqrt(2) / np.pi * pv
    mx = max(mx, abs(val))
print(f"  max |C(nu)(ix)| on the segment (principal values): {mx:.1e}")

print("D-T4: k_R(w) = mean over R<|z|<2R of |w/(z-w)| (R = 1, Monte Carlo)")
u = rng.random(400000)
z = np.sqrt(1 + 3 * u) * np.exp(2j * np.pi * rng.random(u.size))
print("  " + ", ".join(f"k(|w|={s}) = {np.mean(np.abs(s / (z - s))):.3f}" for s in (0.01, 0.1, 0.5, 1, 1.5, 2, 3, 4, 10, 100)))
