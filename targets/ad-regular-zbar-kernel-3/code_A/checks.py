# Curated by Paata Ivanisvili
# Sanity checks (evidence only) for Theorems 1-3 of constructor_A.md.
import numpy as np, cmath, math, itertools
rng = np.random.default_rng(7)
K = lambda w: np.conj(w) / w ** 2; c = lambda w: 1 / w
def rc(n): return rng.normal(size=n) + 1j * rng.normal(size=n)

# (1) n-point identity: sum_i sum_{m!=i} K(x_i-x_m) prod_{k!=i,m} c(x_i-x_k) = 0
worst = 0.0
for n in range(2, 7):
    for _ in range(200):
        x = rc(n); S = 0; scale = 0
        for i in range(n):
            for m in range(n):
                if m == i: continue
                t = K(x[i] - x[m]) * np.prod([c(x[i] - x[k]) for k in range(n) if k not in (i, m)])
                S += t; scale += abs(t)
        worst = max(worst, abs(S) / scale)
print("(1) n-point identity, relative error:", "%.1e" % worst)

# (2) symbol of a line: Lambda(t) = R(t) dbar e^{tC}, R(t) = e^{-2i al}(s cot s - 1), s = pi th e^{-i al} t
def jump_ratio(th, al, t, c0):
    tau = cmath.exp(1j * al); n = 1j * tau                      # + side = left of tau
    Cp, Cm = c0 - 1j * math.pi * th * tau.conjugate(), c0 + 1j * math.pi * th * tau.conjugate()
    up, um = -1j * math.pi * th * tau.conjugate() ** 3, 1j * math.pi * th * tau.conjugate() ** 3   # u has principal value 0
    E = lambda C: cmath.exp(t * C)
    dbar = n / 2 * (E(Cp) - E(Cm))
    Lam = n.conjugate() / 2 * (E(Cp) - E(Cm)) + t * n / 2 * (up * E(Cp) - um * E(Cm))
    return Lam / dbar
w = 0.0
for _ in range(500):
    th, al = rng.uniform(.2, 2), rng.uniform(0, math.pi); t = complex(*rng.uniform(-1.5, 1.5, 2)) / th; c0 = complex(*rng.normal(size=2))
    s = math.pi * th * cmath.exp(-1j * al) * t; R = cmath.exp(-2j * al) * (s * cmath.cos(s) / cmath.sin(s) - 1)
    w = max(w, abs(jump_ratio(th, al, t, c0) - R) / max(abs(R), 1e-6))
print("(2) line symbol, relative error:", "%.1e" % w)

# (3) period formula for point masses: (1/2i) int_G [u C^(n-1) dz - C^n dzbar / n] = -(1/2i) int_G g' C^(n-1) dz, g' = -u - zbar C'
def loop_int(f, z): dz = np.roll(z, -1) - z; m = (z + np.roll(z, -1)) / 2; return np.sum(f(m) * dz)
w = 0.0
for _ in range(20):
    N = 6; a = rc(N); mass = rng.uniform(.5, 2, N); inside = a[:3]
    ctr = np.mean(inside); R0 = max(abs(inside - ctr)) + .15
    if min(abs(a[3:] - ctr)) < R0 + .15: continue
    th = np.linspace(0, 2 * np.pi, 200001)[:-1]; z = ctr + R0 * np.exp(1j * th)
    C = lambda z: sum(m / (z - p) for m, p in zip(mass, a)); Cp = lambda z: -sum(m / (z - p) ** 2 for m, p in zip(mass, a))
    u = lambda z: sum(m * K(z - p) for m, p in zip(mass, a)); g1 = lambda z: -u(z) - np.conj(z) * Cp(z)
    for n in (2, 3, 4):
        dzb = np.conj(np.roll(z, -1) - z); mid = (z + np.roll(z, -1)) / 2
        lhs = np.sum(u(mid) * C(mid) ** (n - 1) * (np.roll(z, -1) - z)) - np.sum(C(mid) ** n * dzb) / n
        rhs = -np.sum(g1(mid) * C(mid) ** (n - 1) * (np.roll(z, -1) - z))
        w = max(w, abs(lhs - rhs) / abs(rhs))
print("(3) period formula, relative error (discretised):", "%.1e" % w)

# (4) K*sigma = C + 2 i y C' for measures on the real line
w = 0.0
for _ in range(50):
    x, m = rng.normal(size=12), rng.uniform(.1, 1, 12); z = complex(rng.normal(), rng.uniform(.1, 2) * rng.choice([-1, 1]))
    lhs = np.sum(m * K(z - x)); rhs = np.sum(m * c(z - x)) + 2j * z.imag * (-np.sum(m / (z - x) ** 2))
    w = max(w, abs(lhs - rhs) / abs(lhs))
print("(4) K*sigma = C + 2iy C' on R, relative error:", "%.1e" % w)
