"""Small checks for paper audit 1 (evidence only; the paper contains no computation)."""
import numpy as np, itertools, math
import sympy as sp
rng = np.random.default_rng(214)

# 1. Section 4, Step 4: total variation distance <= exp(-S/8) + Pi(sum o_i < S)^(1/2) for every S
def chain_test(m, n, conc):
    P = [rng.dirichlet(np.full(m, conc), size=m) for _ in range(n)]
    mu, nu = rng.dirichlet(np.full(m, 0.3)), rng.dirichlet(np.full(m, 0.3))
    a, b = mu.copy(), nu.copy()
    # joint law of (z, z~, sum o) by enumeration of paths (small m, n)
    O = [np.minimum(p[:, None, :], p[None, :, :]).sum(-1) for p in P]
    states = {(i, j): [(mu[i] * nu[j], 0.0)] for i in range(m) for j in range(m)}
    dist = [(mu[i] * nu[j], i, j, 0.0) for i in range(m) for j in range(m)]
    for k in range(n):
        new = []
        for w, i, j, s in dist:
            s2 = s + O[k][i, j]
            if k == n - 1:
                new.append((w, 0, 0, s2))
            else:
                for i2 in range(m):
                    for j2 in range(m):
                        new.append((w * P[k][i, i2] * P[k][j, j2], i2, j2, s2))
        dist = new
    for p in P:
        a, b = a @ p, b @ p
    tv = 0.5 * np.abs(a - b).sum()
    w = np.array([d[0] for d in dist]); s = np.array([d[3] for d in dist])
    best = min(math.exp(-S / 8) + math.sqrt(w[s < S].sum()) for S in np.linspace(0.01, n, 60))
    return tv, best
worst = -1
for _ in range(60):
    tv, bd = chain_test(3, 4, rng.choice([0.05, 0.2, 1.0]))
    worst = max(worst, tv - bd)
print("Step 4 of Proposition 4.2: max(TV - bound) = %.3f (must be <= 0)" % worst)
# one-step identities used there
k, o, x, y = sp.symbols('kappa o x y', positive=True)
print("mean of G_i:", sp.simplify((1 - k*o)**2/(1 - k*o)), "; second moment bound <= 1 iff", sp.simplify((1 - k*o) - (1 - 2*k*o + k**2*o)), ">= 0")

# 2. constants
print("sum of 2^(-l/4): %.3f <= 7" % (1/(1 - 2**-0.25)))
print("(1+2^(-1/2))^2 = %.4f <= 3" % (1 + 2**-0.5)**2)
print("delta0 - (1-1/e)/32 = %.5f <= -0.01" % (1/200 - (1 - math.exp(-1))/32))
print("1-exp(-2)-9/30 = %.4f >= 1/2" % (1 - math.exp(-2) - 0.3))
print("delta0*n + n/8 = %.3f n <= n/4" % (1/200 + 1/8))

# 3. cross ratio (6.1)
A1, A2, B1, B2, P1, P2, Q1, Q2, ka = sp.symbols('A1 A2 B1 B2 P1 P2 Q1 Q2 kappa', positive=True)
w1, w2 = 1/(B1*Q1), ka/(B2*Q2)
quo = (w1*A1*P1 + w2*A2*P2)*(w1*B1*Q1 + w2*B2*Q2)/((w1*A1*Q1 + w2*A2*Q2)*(w1*B1*P1 + w2*B2*P2))
al, ze = A2*B1/(A1*B2), P2*Q1/(P1*Q2)
print("(6.1):", sp.simplify(quo - (1 + ka*al*ze)*(1 + ka)/((1 + ka*al)*(1 + ka*ze))) == 0)

# 4. shear identities (2.3) and the one behind (5.2), Lemma 5.4
d = 3
for _ in range(5):
    X, Y, a, v = rng.normal(size=(4, d)); s, t, s0 = -2.3, 1.1, 0.4
    lp = lambda z, T: -z @ z/(2*T)
    xh, yh = X - a*(s - s0), Y - a*(t - s0)
    e1 = lp(Y - X, t - s) - (lp(yh - xh, t - s) - a @ (yh - xh) - a @ a*(t - s)/2)
    e2 = (-v @ X + v @ v*s/2 + lp(Y - X, t - s)) - (-v @ Y + v @ v*t/2 + lp(X - v*s - (Y - v*t), t - s))
    D0 = 7.0; e3 = (-(Y + D0*v) @ (Y + D0*v)/(2*(D0 + t)) + D0*v @ v/2) - ((-Y @ v + v @ v*t/2)*D0/(D0 + t) - Y @ Y/(2*(D0 + t)))
    assert max(abs(e1), abs(e2), abs(e3)) < 1e-10
print("identities (2.3), (5.2), Lemma 5.4: ok")

# 5. Section 3.4: the inequality G^2 <= (4/rho) gamma G' for a toy model (n = 1, V takes two values)
from numpy.polynomial.hermite_e import hermegauss
xg, wg = hermegauss(200); wg = wg/wg.sum()
def G_and_rho(gam, vals, q):
    lnF = np.log(sum(qi*np.exp(gam*V*xg - gam**2*V**2/2) for V, qi in zip(vals, q)))
    return -(wg @ lnF), wg[lnF >= math.log(0.5)].sum(), wg @ (lnF**2) - (wg @ lnF)**2
for vals, q in (((3.0, -1.0), (0.5, 0.5)), ((6.0, 5.0), (0.3, 0.7))):
    for gam in (0.5, 1.0, 2.0):
        h = 1e-4; G, rho, var = G_and_rho(gam, vals, q); dG = (G_and_rho(gam + h, vals, q)[0] - G_and_rho(gam - h, vals, q)[0])/(2*h)
        assert var <= gam*dG + 1e-6 and (G < 2*math.log(2) or G**2 <= 4*gam*dG/rho + 1e-6)
print("Var ln F <= gamma G' and G^2 <= 4 gamma G'/rho: ok in the toy models")
