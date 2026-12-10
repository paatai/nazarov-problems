"""Paper audit 2 (version 4): small independent checks of statements in Section 7 of main.tex.
(1) Remark 7.2(1): the square M = [-9/10, 9/10]^2 and U = (3/10, 127/100) give S_U(h-1) = 0, S_U(rho-1) = 2, and for the
    polar body (the diamond |x|+|y| <= 10/9) the counts (2, 0).  Checked with 60-digit interval endpoints and concavity.
(2) Equation (7.7): chi = h - 1 = -h eta(sin g) and chi' = -h^2 sin(2g) d/dt[eta(sqrt t)] at t = sin^2 g (sympy).
(3) Equation (7.5) operator identity 2 P_k(delta) W = 2 s d^k/dt^k [t^(k-1/2) W], t = s^2, delta = t d/dt = (s/2) d/ds,
    k <= 6, on a test function (sympy).
(4) Remark 7.14(i): |(1+phi)^(n-1) - 1| <= 2(n-1)|phi| fails at phi = 1/5 exactly for the even n >= 10 (n <= 40, exact).
(5) Lemma 7.3 sanity: 0 <= h - rho <= Lambda |h'|/h at the same angle, Lambda = Lipschitz constant of rho, for ellipses and
    a rounded square (float, 20000 angles each)."""
from fractions import Fraction as Fr
import mpmath as mp
import numpy as np
import sympy as sp

mp.mp.dps = 60
a, b, c = mp.mpf(3) / 10, mp.mpf(127) / 100, mp.mpf(9) / 10
# (1) h_M(t) = (9/10)(cos t + sin t) on [0, pi/2]; t + pi/4 in [a + pi/4, b + pi/4] subset (0, pi): concave, min at ends
hmin = min(c * (mp.cos(a) + mp.sin(a)), c * (mp.cos(b) + mp.sin(b)))
r1, r2 = mp.acos(c), mp.asin(c)
ok1 = (hmin > 1) and (a < r1 < mp.pi / 4 < r2 < b < mp.pi / 2) and (a + mp.pi / 4 > 0) and (b + mp.pi / 4 < mp.pi)
# rho_M = (9/10)/cos on (0, pi/4], (9/10)/sin on [pi/4, pi/2): rho - 1 < 0 on (a, r1), > 0 on (r1, r2), < 0 on (r2, b)
signs = [mp.sign(c / mp.cos(t) - 1) if t <= mp.pi / 4 else mp.sign(c / mp.sin(t) - 1)
         for t in [(a + r1) / 2, (r1 + mp.pi / 4) / 2, (mp.pi / 4 + r2) / 2, (r2 + b) / 2]]
print("(1) square: min_U (h-1) =", mp.nstr(hmin - 1, 8), "> 0; ordering a < arccos(9/10) < pi/4 < arcsin(9/10) < b:", ok1,
      "; signs of rho-1 on the four pieces:", [int(s) for s in signs], "-> S_U(rho-1) = 2, S_U(h-1) = 0;",
      "polar: h_{M°} = 1/rho_M, rho_{M°} = 1/h_M, so the polar counts are (2, 0)")

# (2) (7.7)
g, t = sp.symbols('g t', positive=True)
h = 1 + sp.Rational(1, 10) * sp.sin(3 * g) ** 2 + sp.Rational(1, 20) * sp.cos(g) ** 3
s_ = sp.symbols('s', positive=True)
H = h.subs(g, sp.asin(s_))
eta = 1 / H - 1
chi_formula = -h * eta.subs(s_, sp.sin(g))
dchi_formula = -h ** 2 * sp.sin(2 * g) * sp.diff(eta.subs(s_, sp.sqrt(t)), t).subs(t, sp.sin(g) ** 2)
vals = [0.2, 0.7, 1.1, 1.4]
e1 = max(abs(float((chi_formula - (h - 1)).subs(g, v).evalf(30))) for v in vals)
e2 = max(abs(float((dchi_formula - sp.diff(h, g)).subs(g, v).evalf(30))) for v in vals)
print("(2) (7.7) residuals at 4 angles:", e1, e2)

# (3) (7.5) operator identity
s = sp.symbols('s', positive=True)
W = sp.Function('W')
ok3 = True
for k in range(1, 7):
    expr = W(s)
    for j in range(k):
        expr = s / 2 * sp.diff(expr, s) + (j + sp.Rational(1, 2)) * expr
    lhs = 2 * expr
    T = sp.symbols('T', positive=True)
    Wt = sp.Function('Wt')
    rhs_t = 2 * sp.sqrt(T) * sp.diff(T ** (k - sp.Rational(1, 2)) * Wt(T), T, k)
    # substitute Wt(T) = W(sqrt T): compare after T = s^2 via a test function
    test = sp.exp(s) * sp.cos(s) + s ** 3
    lhs_v = lhs.subs(W(s), test).doit()
    lhs_v = sp.simplify(lhs.replace(W, sp.Lambda(s, test)).doit())
    rhs_v = rhs_t.replace(Wt, sp.Lambda(T, test.subs(s, sp.sqrt(T)))).doit().subs(T, s ** 2)
    diff = sp.simplify(sp.expand(lhs_v - rhs_v))
    num = max(abs(float(diff.subs(s, v).evalf(30))) for v in [0.3, 0.8, 1.7])
    ok3 = ok3 and num < 1e-20
print("(3) 2P_k(delta)W = 2s d^k/dt^k[t^(k-1/2)W] for k = 1..6:", ok3)

# (4) Remark 7.14(i)
fails = [n for n in range(4, 41, 2) if (Fr(6, 5) ** (n - 1) - 1) > 2 * (n - 1) * Fr(1, 5)]
print("(4) bound fails at phi = 1/5 for even n in", fails)

# (5) Lemma 7.3 sanity
def check_body(rad_fun, N=20000):
    th = np.linspace(0, 2 * np.pi, N, endpoint=False)
    P = np.stack([rad_fun(th) * np.cos(th), rad_fun(th) * np.sin(th)], axis=1)
    U = np.stack([np.cos(th), np.sin(th)], axis=1)
    hv = np.max(U @ P.T, axis=1)
    rho = rad_fun(th)
    dh = (np.roll(hv, -1) - np.roll(hv, 1)) / (2 * (th[1] - th[0]))
    lam = np.max(np.abs(np.diff(np.append(rho, rho[0]))) / (th[1] - th[0]))
    lhs = hv - rho
    rhs = lam * np.abs(dh) / hv
    return lhs.min(), np.max(lhs - rhs - 1e-6 * (1 + rhs))
worst = []
for (A, B) in [(1.0, 0.6), (1.3, 0.9), (2.0, 1.0)]:
    worst.append(check_body(lambda th, A=A, B=B: 1 / np.sqrt((np.cos(th) / A) ** 2 + (np.sin(th) / B) ** 2)))
worst.append(check_body(lambda th: (np.abs(np.cos(th)) ** 6 + np.abs(np.sin(th)) ** 6) ** (-1 / 6)))
print("(5) Lemma 7.3: min(h - rho) >= 0 and max(h - rho - Lambda|h'|/h) <= 0 (float tolerance):",
      all(m >= -1e-12 and v <= 0 for m, v in worst), [(float(f"{m:.2e}"), float(f"{v:.2e}")) for m, v in worst])
