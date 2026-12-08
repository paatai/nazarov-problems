"""Constructor B, N064: numerical constants and the conditions (A1)-(A10) of constructor_B.md, section 1.3.

Parameters: g = 2 sqrt(log L), b = g/(2 pi), rho_in = L^(1/4), rho_out = sqrt(g L/pi), v = (g L)^(-1/2),
sigma_c = 2 g, W = 1/2, eta = L^(-2), a = 3 sqrt(log L).
Every condition is checked at L0 = 1e12 and on a logarithmic grid up to L = 1e300 (the proof also argues
monotonicity analytically). All quantities are computed in log-space where needed.
"""
import numpy as np
from scipy.integrate import quad

V, EPS2 = 0.01, 0.01
q = (1 - EPS2) / 2


def I(f):
    return 2 * quad(lambda s: f(s) * np.exp(V * s - q * s * s), 0, np.inf, limit=200)[0]


C1 = I(lambda s: s ** 2 / 4 + s ** 3 / 6)
C2 = I(lambda s: s ** 2 / 4 + 0.51 * s ** 3)
C3 = I(lambda s: s ** 2 / 2 + s ** 3 / 4 + s ** 4 / 6)
print(f"C1' = {C1:.4f}   (bound used: 1.4)")
print(f"C2' = {C2:.4f}   (bound used: 2.8)")
print(f"C3' = {C3:.4f}   (bound used: 3.7)")
J0min = np.sqrt(2 * np.pi) * np.exp(-1 / 8)
print(f"min |J0| over |y|<=1/2: sqrt(2pi) e^(-1/8) = {J0min:.5f}")

# tail-event constant
ks = np.arange(2, 10 ** 6)
logPtail = np.sum(np.log1p(-np.exp(-(1 + np.log(ks)) ** 2)))
print(f"-log prod_(k>=2) (1 - e^(-(1+log k)^2)) = {-logPtail:.5f}")

# crude analytic constants for S_1: G(x) = (1+x)^2 exp(0.36 x - x^2/2)
G = lambda x: (1 + x) ** 2 * np.exp(0.36 * x - x * x / 2)
xs = np.linspace(0, 10, 100001)
print(f"max G = {G(xs).max():.4f};  sum_(n>=1) G(n) = {sum(G(n) for n in range(1, 60)):.4f};"
      f"  sum_(n>=1) (n+1) G(n) = {sum((n + 1) * G(n) for n in range(1, 60)):.4f}")
# direct numerical sup over shifts of the lattice sums (check of the crude bounds C_a <= 28, C_b <= 62)
F = lambda u: (1 + 2 * abs(u) + u * u) * np.exp(0.36 * max(u, 0) - (1.0 if u >= 0 else 0.5) * u * u)


def Ftil(w):
    us = np.linspace(w, w + 1, 201)
    return max(F(u) for u in us)


best_a = best_b = 0
for phi in np.linspace(0, 1, 41)[:-1]:
    ws = [j - phi for j in range(-25, 26)]
    vals = [Ftil(w) for w in ws]
    best_a = max(best_a, sum(vals))
    best_b = max(best_b, sum(abs(w) * f for w, f in zip(ws, vals)))
print(f"numerical C_a = {best_a:.3f} (crude analytic bound 28),  C_b = {best_b:.3f} (crude analytic bound 77)")


def conds(L):
    lL = np.log(L)
    g = 2 * np.sqrt(lL)
    b = g / (2 * np.pi)
    rin = L ** 0.25
    rout = np.sqrt(g * L / np.pi)
    v = (g * L) ** -0.5
    th_in = rin / b
    sc = 2 * g
    a = 3 * np.sqrt(lL)
    kbar = (1 + th_in ** -2) / rin
    kpbar = b / rin ** 3 * (1 + 4 * th_in ** -2)
    eps2 = kbar ** 2 * sc ** 2 / 3 + kbar / 2
    eps1 = v * g / (4 * np.pi) * np.log(rout / rin)
    g1 = g * (1 - g ** 2 / (32 * rin ** 2))
    d0 = g1 - 0.5
    logPhibar = np.log(170) + 2 * np.log(g) + 0.36 * (g - 1) - (g - 1) ** 2 / 2
    logS1 = np.log(60 * (rout + 4.5)) - 2 * lL  # eta * S_1bar
    w0 = a - 1.5
    logS2 = (np.log(2) + np.log(L + 2 * a + 3) + np.log(3 * L + 2 * a + 2) + 2 * np.log(a + 1)
             + 0.36 * w0 - w0 ** 2)
    T0 = 2 * np.exp(-(sc - V) ** 2 / 2 + V * V / 2) / (sc - V)
    out = {
        "A1 g>=10": g >= 10,
        "A2 kbar<=0.002": kbar <= 0.002,
        "A3 eps2<=0.01": eps2 <= 0.01,
        "A4 v<=0.01": v <= 0.01,
        "A5 g/rin<=0.3, g^3<=16 rin^2, d0>=g-1": (g / rin <= 0.3) and (g ** 3 <= 16 * rin ** 2) and (d0 >= g - 1),
        "A6 th_in>=10": th_in >= 10,
        "A7 eps1<=0.01": eps1 <= 0.01,
        "A8 1.28 kpbar<=v/40": 1.28 * kpbar <= v / 40,
        "A9 Phibar<=v/20": logPhibar <= np.log(v / 20),
        "A10 eta S1+S2<=v/20": np.logaddexp(logS1, logS2) <= np.log(v / 20),
        "A11 T0<=1e-40": T0 <= 1e-40,
        "A12 (a+1/4)/rout<=1e-4": (a + 0.25) / rout <= 1e-4,
        "A13 K0+1<=1.001 rout^2": (rout + a) ** 2 + 1 <= 1.001 * rout ** 2,
    }
    nums = dict(g=g, rin=rin, rout=rout, v=v, kbar=kbar, kpbar=kpbar, eps2=eps2, eps1=eps1, logPhibar=logPhibar,
                log_v20=np.log(v / 20), logS1=logS1, logS2=logS2, a=a, th_in=th_in)
    return out, nums


L0 = 1e12
ok, nums = conds(L0)
print(f"\nAt L0 = {L0:.0e}:")
for k, val in nums.items():
    print(f"  {k} = {val:.6g}")
for k, val in ok.items():
    print(f"  {k}: {val}")
allok = True
for e in np.linspace(12, 300, 2881):
    o, _ = conds(10.0 ** e)
    if not all(o.values()):
        allok = False
        print("FAIL at L = 1e%.2f:" % e, [k for k, val in o.items() if not val])
        break
print(f"\nAll conditions hold on the grid L = 10^12 ... 10^300 (step 10^0.1): {allok}")
print(f"Asymptotic constant of Corollary 5.3': 4 (6 + 1/pi) = {4 * (6 + 1 / np.pi):.4f}")
