# Curated by Paata Ivanisvili
# Hostile audit of constructor_A2.md: independent numerical checks (evidence only, not used in any proof).
#  T1  law on closed curves (3.1) and gamma = -G/P for a row of equal point masses (gamma known in closed form)
#  T2  zeta-derivative of I_j (Lemma 4.1) for arbitrary single valued C, g
#  T3  Section 4.3: value of G_l behind the crossings = sum of eps_k g(Z_k)^l with ONE sign convention for all l
#  T4  Section 4.3 on an example where all moments vanish, C is unbounded inside AND outside b, and (C,g) is NOT
#      injective (g = C^2): the net signs must cancel branch by branch, so Lemma 4.2 is really needed
import numpy as np
rng = np.random.default_rng(20261222)
n = 6000
th = 2 * np.pi * np.arange(n) / n
k = np.fft.fftfreq(n, 1 / n)
def D(f): return np.fft.ifft(1j * k * np.fft.fft(f))
def closed(f): return np.sum(f) * 2 * np.pi / n

# ---- T1
z = .31 * np.exp(1j * th) * (1 + .15 * np.cos(3 * th) + .1 * np.sin(2 * th)); dz = D(z)
C = np.pi / np.tan(np.pi * z); Cp = -(np.pi / np.sin(np.pi * z)) ** 2
u = C + 2j * z.imag * Cp                      # sum over n of conj(z-n)/(z-n)^2, lambda = 0
gp = -u - np.conj(z) * Cp                     # must be holomorphic: compare with -(zC)'
err_h = np.max(np.abs(gp + C + z * Cp)) / np.max(np.abs(gp)); w1 = w2 = 0
for _ in range(30):
    t = complex(*rng.normal(size=2)) * .6
    P = closed(np.exp(t * C) * dz); G = closed(np.exp(t * C) * gp * dz); g0 = np.pi / np.tan(np.pi * t) - 1 / t
    w1 = max(w1, abs(P - 2j * np.sin(np.pi * t)) / abs(P)); w2 = max(w2, abs(-G / P - g0) / max(1, abs(g0)))
print('T1 g\' = -(zC)\': %.1e;  P(t) = 2i sin(pi t): %.1e;  -G/P = pi cot(pi t) - 1/t: %.1e' % (err_h, w1, w2))

# ---- T2
worst = 0
for trial in range(10):
    b = np.exp(1j * th) * (1 + .2 * np.cos(3 * th + trial)); db = D(b)
    a = (rng.normal(size=3) + 1j * rng.normal(size=3)) * .2; m = rng.normal(size=3) + 1j * rng.normal(size=3); q = rng.normal(size=3) + 1j * rng.normal(size=3)
    Cc = sum(x / (b - p) for x, p in zip(m, a)); Cd = -sum(x / (b - p) ** 2 for x, p in zip(m, a))
    gg = sum(x / (b - p) ** 2 for x, p in zip(q, a)) + .3 * b ** 3; gd = -2 * sum(x / (b - p) ** 3 for x, p in zip(q, a)) + .9 * b ** 2
    J = lambda j, ze, t: closed((gg + ze * Cc) ** j * np.exp(t * Cc) * (gd + ze * Cd) * db)
    for j in (1, 2, 3, 4):
        ze = complex(*rng.normal(size=2)) * .5; t = complex(*rng.normal(size=2)) * .3 + .2; e = 1e-4
        c4 = lambda f: (8 * (f(e) - f(-e)) - (f(2 * e) - f(-2 * e))) / (12 * e)
        l = c4(lambda x: J(j, ze + x, t)); r = j * c4(lambda x: J(j - 1, ze, t + x)) - j / t * J(j - 1, ze, t)
        worst = max(worst, abs(l - r) / max(abs(l), abs(r)))
print('T2 dI_j/dzeta = j dI_{j-1}/dt - (j/t) I_{j-1}, j <= 4: relative error %.1e' % worst)

# ---- T3, T4: follow all branches of C^{-1} along a path w(tau) = C(p(tau))
def crossings(poly_roots, inside, w_of, Z0_all, taus, bcurve):
    """track every branch along the path; returns the branches at the end with the net sign of their passages through b
       (+1: from outside to inside).  Leaving b gives -1.  This is the rule eps_k of Section 4.3."""
    Z = list(Z0_all); net = [0] * len(Z); ins = [inside(x) for x in Z]
    for t in taus[1:]:
        r = list(poly_roots(w_of(t))); newZ = []
        for x in Z:
            i = int(np.argmin([abs(y - x) for y in r])); newZ.append(r.pop(i))
        Z = newZ
        for i, x in enumerate(Z):
            s = inside(x)
            if s != ins[i]: net[i] += 1 if s else -1; ins[i] = s
    return Z, net

# T3: C cubic polynomial, g entire, b a circle; |w(0)| > max_b|C|, end point w(1) anywhere off C(b)
worst = 0; cnt = 0
for trial in range(12):
    c = rng.normal(size=4) + 1j * rng.normal(size=4); R = 1.0; b = R * np.exp(1j * th); db = D(b)
    Cb = np.polyval(c, b); dC = np.polyval(np.polyder(c), b) * db; g = lambda x: np.exp(.7 * x) + .3 * x ** 2
    M = np.max(np.abs(Cb)); w0 = 1.3 * M * np.exp(1j * rng.uniform(0, 6.28)); w1 = np.polyval(c, .6 * R * np.exp(1j * rng.uniform(0, 6.28)))
    bend = M * complex(*rng.normal(size=2)) * .5; w_of = lambda s: w0 * (1 - s) + w1 * s + bend * np.sin(np.pi * s)
    roots = lambda w: np.roots(c - np.array([0, 0, 0, w])); taus = np.linspace(0, 1, 20001)
    Z, net = crossings(roots, lambda x: abs(x) < R, w_of, roots(w0), taus, b)
    if np.min(np.abs(Cb - w1)) < .02 * M: continue
    for l in range(4):
        Gl = closed(g(b) ** l * dC / (Cb - w1)) / (2j * np.pi); S = sum(e * g(x) ** l for e, x in zip(net, Z))
        worst = max(worst, abs(Gl - S)); cnt += 1
print('T3 G_l(w(1)) = sum eps_k g(Z_k)^l, l = 0..3, %d values: max error %.1e' % (cnt, worst))

# T4: C = 1/z + 1/(z-3), b = circle |z| = 1.2 (pole 0 inside, pole 3 outside), g = C^2
b = 1.2 * np.exp(1j * th); db = D(b); Cf = lambda x: 1 / x + 1 / (x - 3)
Cb = Cf(b); dC = D(Cb); mom = max(abs(closed(Cb ** i * (Cb ** 2) ** j * dC)) for i in range(4) for j in range(4)); M = np.max(np.abs(Cb))
p0, p1 = .12 + .05j, 3.1 + .06j
p = lambda s: p0 * (1 - s) + p1 * s + .9j * np.sin(np.pi * s); w_of = lambda s: Cf(p(s))
roots = lambda w: np.roots([w, -3 * w - 2, 3])                     # w z(z-3) = 2z-3
Z, net = crossings(roots, lambda x: abs(x) < 1.2, w_of, sorted(roots(w_of(0)), key=lambda x: abs(x - p0)), np.linspace(0, 1, 20001), b)
print('T4 moments %.1e; |C(p0)|/m = %.2f, |C(p1)|/m = %.2f; the branch P ends at p1 (error %.1e) with net sign %+d; the other branch ends at %s with net sign %+d'
      % (mom, abs(Cf(p0)) / M, abs(Cf(p1)) / M, abs(Z[0] - p1), net[0], np.round(Z[1], 3), net[1]))
