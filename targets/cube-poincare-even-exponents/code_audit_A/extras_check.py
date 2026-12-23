# Curated by Paata Ivanisvili
"""Checks for the auditor's additions (section 7 of audit_hostile_A.md) and for P >= 0.
1. (exact) G_8 - 2^-7 I is positive definite is proved in certificate_check.py; here: the entries z^j b^(6-j), j = 0..6, are entries of v, and
   4(1+y+y^2) - 3(1+y)^2 = (1-y)^2, so  P >= (3/512) b^8.  Tested against P at random rational points, exactly.
2. (exact) direct test of P >= 0 at 20000 random rational points of different sizes, from the literal definition of P.
3. (floating point) the smallest value of b^4(1+x^2)^2 P / |v|^2 found by minimisation (must be at least the smallest eigenvalue of G).
4. (floating point) the pointwise identity int(g^q - m^q - b^q) = int P for smooth g, with the error of the quadrature.
5. (floating point) the bound |Bg| <= sqrt(pi/2) sup|g|: the exact norm is max_x 2 N(x)(1-N(x))/rho(x), attained at x = 0.
6. numbers: 8 + ln K/ln C with K = 1 + 3/512, C = sqrt(pi/2).
"""
import json, math, os, random
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import minimize
from scipy.special import ndtr
from certificate_check import P_literal, DATA

print("Curated by Paata Ivanisvili\nOutput of extras_check.py")
random.seed(1)
data = {}
for q in (6, 8):
    d = json.load(open(os.path.join(DATA, f"certificate_q{q}.json")))
    data[q] = ([(k, l, Fr(c)) for k, l, c in d["s"]], np.array([[float(Fr(t)) for t in r] for r in d["G"]]), d["vectors"])
v8 = data[8][2]
for j in range(7):
    assert [[[0, 0, j, 6 - j], 1]] in v8
def rnd():
    return Fr(random.randint(-60, 60), random.choice((1, 3, 7, 20, 50, 400)))
mn = None
for it in range(20000):
    q = 8 if it % 2 else 6
    g, m, b, x = rnd(), rnd(), rnd(), rnd()
    if it % 5 == 0:
        g = m + rnd() / 100
    if it % 7 == 0:
        b = b / 1000
    P = P_literal(q, data[q][0], g, m, b, x)
    assert P >= 0
    if q == 8:
        assert P >= Fr(3, 512) * b ** 8
print("1-2. P >= 0 (q = 6, 8) and P >= (3/512) b^8 (q = 8) at 20000 random rational points, exact arithmetic")
for q in (6, 8):
    s, G, V = data[q]
    lam = np.linalg.eigvalsh(G)
    ex = [(np.array([e for e, _ in v]), np.array([c for _, c in v], float)) for v in V]
    def f(y):
        y = y / np.linalg.norm(y)
        g, m, z, b = y
        w = np.array([(c * g ** e[:, 0] * m ** e[:, 1] * z ** e[:, 2] * b ** e[:, 3]).sum() for e, c in ex])
        n2 = w @ w
        return (w @ G @ w) / n2 if n2 > 1e-22 else 1.0
    best = min(minimize(f, np.random.default_rng(i).standard_normal(4), method="Nelder-Mead", options=dict(maxiter=600)).fun for i in range(25))
    print(f"3. q={q}: eigenvalues of G between {lam[0]:.5f} and {lam[-1]:.3f}; smallest <v,Gv>/|v|^2 found over (g,m,z,b): {best:.4f}")
# 4
from numpy.polynomial.legendre import leggauss
xg, wg = leggauss(16)
ed = np.linspace(-8, 8, 801)
h = (ed[1] - ed[0]) / 2
rho = lambda t: np.exp(-t * t / 2) / np.sqrt(2 * np.pi)
X = ((ed[:-1] + ed[1:]) / 2)[:, None] + h * xg[None, :]
W = h * wg[None, :] * rho(X)
def Bfield(gf):
    G = gf(X); m = (G * W).sum() / W.sum()
    cell = ((G - m) * W).sum(1); left = np.concatenate([[0], np.cumsum(cell)]); right = np.concatenate([np.cumsum(cell[::-1])[::-1], [0]])
    b = np.zeros_like(X)
    for j in range(16):
        a = X[:, j]; L = ed[1:] - a; t = a[:, None] + L[:, None] * (xg + 1) / 2
        r = ((gf(t) - m) * rho(t) * wg).sum(1) * L / 2 + right[1:]
        L2 = a - ed[:-1]; t2 = ed[:-1][:, None] + L2[:, None] * (xg + 1) / 2
        l = -(((gf(t2) - m) * rho(t2) * wg).sum(1) * L2 / 2 + left[:-1])
        b[:, j] = np.where(a >= 0, r, l) / rho(a)
    return G, m, b
tests = [("tanh(2x+0.3)+0.2", lambda t: np.tanh(2 * t + .3) + .2), ("sin(3x)+0.5", lambda t: np.sin(3 * t) + .5), ("exp(-(x-1)^2)", lambda t: np.exp(-(t - 1) ** 2)),
         ("5 tanh(x/5)", lambda t: 5 * np.tanh(t / 5)), ("1+0.05 sin(x)", lambda t: 1 + .05 * np.sin(t)), ("cos(6x)/(1+x^2)", lambda t: np.cos(6 * t) / (1 + t * t))]
sel = np.abs(X) < 6.5
for q in (6, 8):
    s = [(k, l, float(c)) for k, l, c in data[q][0]]
    out = []
    for name, gf in tests:
        G, m, b = Bfield(gf); w = np.where(sel, W, 0)
        den = 1 + X * X
        N = sum(c * b ** k * X ** l * m ** (q - k) for k, l, c in s); Nb = sum(c * k * b ** (k - 1) * X ** l * m ** (q - k) for k, l, c in s)
        Nx = sum(c * b ** k * l * X ** max(l - 1, 0) * m ** (q - k) for k, l, c in s if l)
        P = G ** q - b ** q - m ** q + Nb / den * (G - m - X * b) - (Nx / den - 2 * X * N / den ** 2) + X * N / den
        I1 = ((G ** q - b ** q - m ** q) * w).sum(); I2 = (P * w).sum()
        out.append(f"{name}: {I1:.9f} / {I2:.9f}, min P on the curve {P[sel].min():.1e}")
    print(f"4. q={q}: int(g^q-m^q-b^q) / int P:\n      " + "\n      ".join(out))
t = np.linspace(-6, 6, 120001)
k = 2 * ndtr(t) * ndtr(-t) / rho(t)
print(f"5. max of 2N(1-N)/rho = {k.max():.8f} at x = {abs(t[k.argmax()]):.4f}; sqrt(pi/2) = {math.sqrt(math.pi / 2):.8f}")
K = 1 + 3 / 512
qq = 8 + math.log(K) / math.log(math.sqrt(math.pi / 2))
print(f"6. K = 1+3/512: constant 1 persists up to q = {qq:.5f}, i.e. down to p = {qq / (qq - 1):.6f} < 8/7 = {8 / 7:.6f}")
