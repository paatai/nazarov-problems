"""Hostile audit C: Lemma M (endpoint model) and the small facts of sec. 5 (Propositions 5.1-5.3).
Output: lemmaM_small_facts.txt"""
import numpy as np
from mpmath import mp, mpf, mpc, gamma, sqrt, exp, sinh, coth, pi, quad, inf, findroot, log

mp.dps = 30
out = open("lemmaM_small_facts.txt", "w")


def F(x):
    x = mpf(x)
    if x == 0:
        return mpf(1)
    return sqrt(2 * pi * x / (1 - exp(-2 * pi * x)))


# (ii), (iii) identities at random points
rng = np.random.default_rng(1)
err2 = err3 = 0
for x in rng.uniform(-6, 6, 200):
    x = mpf(x)
    err2 = max(err2, abs(F(x) * F(-x) - pi * x / sinh(pi * x)))
    err3 = max(err3, abs((F(x) + F(-x)) ** 2 - 2 * pi * x * coth(pi * x / 2)))
out.write("Lemma M (ii) max err %.1e ; (iii) max err %.1e (200 random x in [-6,6])\n" % (err2, err3))
# (i) monotone: min of derivative on a grid
xs = np.linspace(-8, 8, 3201)
Fv = np.array([float(F(x)) for x in xs])
out.write("(i) F increasing on grid [-8,8]: %s (min increment %.3e)\n" % (bool(np.all(np.diff(Fv) > 0)), np.diff(Fv).min()))
# convexity of F: where does F'' change sign?
d2 = np.diff(Fv, 2)
sgn = np.where(np.diff(np.sign(d2)) != 0)[0]
out.write("    F'' changes sign at x ~ %s (F is NOT convex on R)\n" % (xs[sgn + 1].round(3).tolist()))
# (iv) min over gamma of F(g)+F(tau-g), tau >= 0; location of the minimiser vs tau/2
out.write("(iv)/(v) min_gamma [F(gamma)+F(tau-gamma)]:\n")
gs = np.linspace(-12, 12, 4801)
for tau in [-6.283, -3.1416, -1.0, -0.2, 0.0, 0.2, 0.5, 1.0, 3.1416, 6.283]:
    vals = np.array([float(F(g) + F(tau - g)) for g in gs])
    k = np.argmin(vals)
    out.write("   tau=%7.4f  min=%.6f at gamma=%7.3f   value at gamma=tau/2: %.6f   2F(tau/2)=%.6f\n" %
              (tau, vals[k], gs[k], float(F(tau / 2) * 2), float(2 * F(tau / 2))))
# model transform |Gamma(1+i g)(2 pi i (w - i0))^{-1-i g}| vs F(+-g)/(2 pi |w|)
e = 0
for g in [-3, -1, 0.5, 2]:
    for w in [0.01, 0.3, -0.05, -0.4]:
        p = 2j * mp.pi * mpc(w, -1e-25)
        A = gamma(1 + 1j * g) * p ** (-1 - 1j * g)
        pred = (F(g) if w > 0 else F(-g)) / (2 * pi * abs(w))
        e = max(e, abs(abs(A) / pred - 1))
out.write("model |A(w)| = F(+-gamma)/(2 pi |w|): max rel err %.1e\n" % e)
# discrete germ vs continuum model: sum_n n^{i g} e(-n (w - i sig)) vs Gamma(1+ig) (2 pi (sig + i w))^{-1-ig}
nn = np.arange(1, 400001, dtype=float)
for g in [-1.0, 0.0, 1.3]:
    for w in [0.02, -0.02, 0.005, -0.005]:
        sig = 2e-5
        disc = np.sum(np.exp(1j * g * np.log(nn)) * np.exp(-2j * np.pi * nn * w) * np.exp(-2 * np.pi * nn * sig))
        cont = complex(gamma(1 + 1j * g) * (2 * pi * (sig + 1j * w)) ** (-1 - 1j * g))
        out.write("   discrete germ gamma=%4.1f w=%6.3f: |sum|=%9.4f  |model|=%9.4f  F(+-g)/(2 pi|w|)=%9.4f  |diff|=%.3f\n" %
                  (g, w, abs(disc), abs(cont), float((F(g) if w > 0 else F(-g)) / (2 * pi * abs(w))), abs(disc - cont)))
out.write("model constants: F(pi*kappa)/pi at kappa=-1/2: %.5f ; kappa=-1: %.3e\n" % (float(F(-pi / 2) / pi), float(F(-pi) / pi)))

# ---------------- Proposition 5.1 ----------------
from numpy.polynomial.legendre import leggauss

xg, wg = leggauss(40)


def l1(lam, a, panels=None):
    lam = np.asarray(lam, float)
    panels = panels or int(8 * (lam.max() - lam.min())) + 64
    e_ = np.linspace(-0.5, 0.5, panels + 1)
    tt = ((e_[:-1] + e_[1:]) / 2)[:, None] + ((e_[1:] - e_[:-1]) / 2)[:, None] * xg[None, :]
    ww = ((e_[1:] - e_[:-1]) / 2)[:, None] * wg[None, :]
    tt, ww = tt.ravel(), ww.ravel()
    c = 0.5 * (lam.max() + lam.min())
    vals = np.abs(np.exp(2j * np.pi * np.outer(tt, lam - c)) @ a)
    return float(ww @ vals)


worst = np.inf
for N in [64, 256]:
    j = np.arange(1, N + 1)
    D = l1(j, np.ones(N))
    for V in [0.25, 1.0, 3.0]:
        for prof in ["step at 2", "log", "random steps", "linear"]:
            if prof == "step at 2":
                th = np.where(j >= 2, V, 0.0)
            elif prof == "log":
                th = V * np.log(j) / np.log(N)
            elif prof == "linear":
                th = V * (j - 1) / (N - 1)
            else:
                th = np.sort(rng.uniform(0, V, N)); th -= th[0]; th *= V / th[-1]
            val = l1(j + th, np.ones(N))
            worst = min(worst, val - (D - np.pi * V))
out.write("Prop 5.1: min over tests of int|f| - (||D_N||_1 - pi V) = %.4f (>= 0 required)\n" % worst)

# ---------------- Proposition 5.2 ----------------
N = 64
lam = np.sort(rng.choice(np.arange(0, 400), N, replace=False)) / 2.0
a = rng.normal(size=N) + 1j * rng.normal(size=N)
Wa = np.sum(np.abs(a) / np.arange(1, N + 1))
r0 = l1(lam, a) / Wa
r1 = l1(lam, a * np.exp(2j * np.pi * lam)) / Wa
# integer-frequency comparison: int_0^1 |sum a e(2 lam s)| ds
s_int = l1(2 * lam, a) / Wa  # over I, period 1 => same as over T
out.write("Prop 5.2 (q=2): rho(a)+rho(a') = %.5f ;  2*int_T|f(2 lam)|/W = %.5f (must be equal)\n" % (r0 + r1, 2 * s_int))

# ---------------- Proposition 5.3 ----------------
out.write("Prop 5.3: alternating runs of length L in Z and Z+1/2 (g = 2L+1), Moore-Penrose V+:\n")
for L in [1, 2, 4, 8, 16]:
    g = 2 * L + 1
    r = np.concatenate([np.arange(L), L + 0.5 + np.arange(L)])
    Mr = int(np.floor(g))
    zz = np.exp(2j * np.pi * r / g)
    V = zz[None, :] ** np.arange(Mr)[:, None]
    Vp = np.linalg.pinv(V)
    n11 = np.abs(Vp).sum(axis=0).max()  # ||.||_{1->1} = max column sum
    # test the key inequality sum_i ||P_i||_1 <= g ||V+|| int_I |f| with random coefficients, 6 periods
    K = 6
    lam = (r[:, None] + g * np.arange(K)[None, :]).ravel()
    coef = rng.normal(size=(len(r), K)) + 1j * rng.normal(size=(len(r), K))
    lhs = sum(l1(np.arange(K), coef[i]) for i in range(len(r)))
    rhs = g * n11 * l1(lam, coef.ravel())
    out.write("   L=%2d  g||V+||_{1->1} = %.2f   test: sum||P_i||_1 = %.3f <= %.3f\n" % (L, g * n11, lhs, rhs))
out.close()
print(open("lemmaM_small_facts.txt").read())
