# Curated by Paata Ivanisvili
"""Checks of the algebra used in blind_reconstruction_A.md (symbolic, or with random numbers).  Not part of the proofs."""
import sympy as sp, random, math
# 1. separated equation: Laplacian of r^kap V(log r) Y and divergence of r^(kap-1)(gam Y e_r + bet grad Y/lam), Y an eigenfunction, lam^2 = j(j+d-2)
t, kap, j, d = sp.symbols('t kappa j d'); V, g, b = [sp.Function(n)(t) for n in ('V', 'g', 'b')]; r = sp.exp(t); lam = sp.sqrt(j * (j + d - 2))
dr = lambda f: sp.diff(f, t) / r
w = r ** kap * V; lap = dr(dr(w)) + (d - 1) / r * dr(w) - lam ** 2 / r ** 2 * w
D = lambda f, c: sp.diff(f, t) + c * f
P, Q = kap - j, kap + j + d - 2
print('Laplacian:', sp.simplify(sp.expand(lap / r ** (kap - 2) - D(D(V, Q), P))))
div = r ** (1 - d) * dr(r ** (d - 1) * r ** (kap - 1) * g) - lam / r * r ** (kap - 1) * b
print('divergence:', sp.simplify(sp.expand(div / r ** (kap - 2) - (D(g, kap + d - 2) - lam * b))))
# 2. partial fractions of the two multipliers
X = sp.symbols('X'); a_, b_ = (j + d - 2) / (2 * j + d - 2), j / (2 * j + d - 2)
print('partial fractions:', sp.simplify((X + kap + d - 2) / ((X + P) * (X + Q)) - a_ / (X + P) - b_ / (X + Q)), sp.simplify(1 / ((X + P) * (X + Q)) - (1 / (X + P) - 1 / (X + Q)) / (2 * j + d - 2)))
# 3. 2 lam_j <= 2j+d-2 and the elementary inequality L^m + L^-m >= L + 1/L for odd m
assert all(2 * math.sqrt(jj * (jj + dd - 2)) <= 2 * jj + dd - 2 + 1e-12 for jj in range(1, 200) for dd in range(2, 40))
assert all(L ** m + L ** -m >= L + 1 / L - 1e-12 for m in range(-41, 42, 2) for L in (1.01, 1.3, 1.7, 2.0))
# 4. derivative of the normal n(q)=(-q,1)/sqrt(1+|q|^2): |dn|^2 = |x|^2/(1+q^2) - (q.x)^2/(1+q^2)^2 <= |x|^2
for _ in range(2000):
    n = random.randint(1, 5); q = [random.gauss(0, 3) for _ in range(n)]; x = [random.gauss(0, 1) for _ in range(n)]; h = 1e-6
    nn = lambda q: [-c / math.sqrt(1 + sum(e * e for e in q)) for c in q] + [1 / math.sqrt(1 + sum(e * e for e in q))]
    A, B = nn([c + h * y for c, y in zip(q, x)]), nn([c - h * y for c, y in zip(q, x)]); num = sum(((u - v) / (2 * h)) ** 2 for u, v in zip(A, B))
    s = 1 + sum(c * c for c in q); ex = sum(c * c for c in x) / s - sum(c * y for c, y in zip(q, x)) ** 2 / s ** 2
    assert abs(num - ex) < 1e-5 * (1 + ex) and ex <= sum(c * c for c in x) + 1e-12
# 5. star-shapedness: gam(ty') - t gam(y') <= (1-t) gam(0) + 2 tau t(1-t)|y'| for Lipschitz functions (random piecewise linear, one variable)
for _ in range(3000):
    tau = random.random(); xs = sorted(random.uniform(-1, 1) for _ in range(12)); ys = [random.uniform(-1, 1)]
    for u, v in zip(xs, xs[1:]): ys.append(ys[-1] + random.uniform(-tau, tau) * (v - u))
    def gam(z):
        if z <= xs[0]: return ys[0]
        for u, v, p, q in zip(xs, xs[1:], ys, ys[1:]):
            if z <= v: return p + (q - p) * (z - u) / (v - u)
        return ys[-1]
    y, tt = random.uniform(-1, 1), random.random(); assert gam(tt * y) - tt * gam(y) <= (1 - tt) * gam(0) + 2 * tau * tt * (1 - tt) * abs(y) + 1e-12
# 6. numbers in Lemma C and in the choice of constants
l = math.log(2)
for tau in (1e-3, 5e-4, 1e-5):
    de = -math.log(1 - 32 * tau); assert 32 * tau <= de <= 34 * tau and 4 * de / (l - 2 * de) <= 300 * tau and (2 * de + math.log(1 + tau)) * l / (l - 2 * de) <= 3 * de and 2 * math.exp(-de) < 2 - 8 * tau
assert math.tan(.25) <= .5 and 1.5 * math.tan(.25) < .5 and all(-math.log(1 - 4 * a) <= 6 * a and (1 - 4 * a) * (1 + a) ** 2 <= 1 for a in [i / 1200 for i in range(1, 101)])
print('all checks passed')
