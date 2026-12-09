"""Auditor 2: Lemma 4.1 (weight bounds) and the closing of Theorem A.

(1) Symbolic: k = (1+2p^2-q)/(1+p^2)^{3/2}; d_psi k = k_p p' + k_q (2r) equals the displayed formula.
(2) On an actual function on S^2 (rho = 1 + small even polynomial): p, p', q, r computed from
    finite differences along great circles; the fibre derivative of Phi(rho, rho_t, rho_tt), computed
    by differentiating in the fibre angle, agrees with the formula (checks d_psi p = p', d_psi q = 2r).
(3) The pointwise chain: |k-1| <= 0.0049+|q|, |d_psi k| <= 0.0065+2|r|, and the bound 0.04289;
    numerical maximum of (k-1)^2 + (d_psi k)^2 over p^2+p'^2 <= 0.01, q^2+r^2 <= 0.01.
(4) Closing constants of Section 4.2 and Remark 4.2.
"""
import math
import numpy as np
import sympy as sp
from scipy.optimize import minimize

# ---------- (1) ----------
p, pp, q, r = sp.symbols("p pp q r", real=True)
k = (1 + 2 * p ** 2 - q) / (1 + p ** 2) ** sp.Rational(3, 2)
dk = sp.diff(k, p) * pp + sp.diff(k, q) * 2 * r
claimed = (p * pp * (1 - 2 * p ** 2 + 3 * q) - 2 * r * (1 + p ** 2)) / (1 + p ** 2) ** sp.Rational(5, 2)
print("(1) d_psi k formula symbolic check:", sp.simplify(dk - claimed) == 0)
a_, b_, c_ = sp.symbols("a b c", positive=True)
Phi = a_ * (a_ ** 2 + 2 * b_ ** 2 - a_ * c_) / (a_ ** 2 + b_ ** 2) ** sp.Rational(3, 2)
print("    Phi(a, a p, a q) = k(p,q):", sp.simplify(Phi.subs({b_: a_ * p, c_: a_ * q}) - k) == 0)
# Phi = rho/L - (rho_t/L)_t with L = sqrt(rho^2+rho_t^2)
t = sp.symbols("t")
f = sp.Function("f")(t)
L = sp.sqrt(f ** 2 + sp.diff(f, t) ** 2)
expr = f / L - sp.diff(sp.diff(f, t) / L, t)
target = f * (f ** 2 + 2 * sp.diff(f, t) ** 2 - f * sp.diff(f, t, 2)) / L ** 3
print("    first variation weight rho/L - (rho_t/L)_t = Phi:", sp.simplify(expr - target) == 0)

# ---------- (2) ----------
rng = np.random.default_rng(12345)
# rho(x) = 1 + 0.05 * (even polynomial of degree 4 in x restricted to the sphere)
A2 = rng.normal(size=(3, 3)); A2 = (A2 + A2.T) / 2
A4 = rng.normal(size=(3, 3)); A4 = (A4 + A4.T) / 2


def rho(x):
    x = np.asarray(x)
    return 1 + 0.05 * (x @ A2 @ x) + 0.03 * (x @ A4 @ x) ** 2


def along(theta, tau, h, n):
    """n-th derivative at t=0 of rho(cos t theta + sin t tau) by central differences."""
    g = lambda s: rho(math.cos(s) * theta + math.sin(s) * tau)
    if n == 1:
        return (g(h) - g(-h)) / (2 * h)
    return (g(h) - 2 * g(0) + g(-h)) / h ** 2


def Phi_num(theta, tau, h=1e-4):
    a = rho(theta); b = along(theta, tau, h, 1); c = along(theta, tau, h, 2)
    return a * (a * a + 2 * b * b - a * c) / (a * a + b * b) ** 1.5


maxdiff = 0.0
for _ in range(200):
    th = rng.normal(size=3); th /= np.linalg.norm(th)
    ta = rng.normal(size=3); ta -= ta @ th * th; ta /= np.linalg.norm(ta)
    tp = np.cross(th, ta)
    al = rho(th)
    P = along(th, ta, 1e-4, 1) / al
    Pp = along(th, tp, 1e-4, 1) / al
    Q = along(th, ta, 1e-4, 2) / al
    e = (ta + tp) / math.sqrt(2); fvec = (ta - tp) / math.sqrt(2)
    Rr = 0.5 * (along(th, e, 1e-4, 2) - along(th, fvec, 1e-4, 2)) / al
    formula = (P * Pp * (1 - 2 * P ** 2 + 3 * Q) - 2 * Rr * (1 + P ** 2)) / (1 + P ** 2) ** 2.5
    hs = 1e-3
    kp = Phi_num(th, math.cos(hs) * ta + math.sin(hs) * tp)
    km = Phi_num(th, math.cos(-hs) * ta + math.sin(-hs) * tp)
    numeric = (kp - km) / (2 * hs)
    maxdiff = max(maxdiff, abs(numeric - formula))
print("(2) fibre derivative of Phi on an actual sphere function, 200 random (theta,tau): max |numeric - formula| = %.2e" % maxdiff)

# ---------- (3) ----------
x = 0.01
print("(3) (1+2x)(1+x)^{-3/2} - 1 at x=0.01: %.9f" % ((1 + 2 * x) * (1 + x) ** -1.5 - 1))
c1 = 0.0049; c2 = 0.0066
bound = 4 * 0.01 + 2 * math.sqrt(c1 ** 2 + (2 * c2) ** 2) * 0.1 + c1 ** 2 + c2 ** 2
print("    chain: 4(q^2+r^2) + 2 sqrt(0.0049^2+0.0132^2) sqrt(q^2+r^2) + 0.0049^2+0.0066^2 <= %.8f" % bound)
print("    |W-1| <= %.4f ; |d_psi W| <= 0.005*1.3 + 0.2 = %.4f" % (0.0049 + 0.1, 0.005 * 1.3 + 0.2))


def F(v, lam=0.1):
    r1, a1, r2, a2 = v
    r1 = lam * math.tanh(abs(r1)); r2 = lam * math.tanh(abs(r2))
    P, Pp = r1 * math.cos(a1), r1 * math.sin(a1)
    Q, Rr = r2 * math.cos(a2), r2 * math.sin(a2)
    kk = (1 + 2 * P * P - Q) / (1 + P * P) ** 1.5
    dkk = (P * Pp * (1 - 2 * P * P + 3 * Q) - 2 * Rr * (1 + P * P)) / (1 + P * P) ** 2.5
    return (kk - 1) ** 2 + dkk ** 2


def maxdelta2(lam):
    best = 0.0
    # grid
    for r1 in np.linspace(0, 1, 11):
        for a1 in np.linspace(0, 2 * math.pi, 25):
            for a2 in np.linspace(0, 2 * math.pi, 49):
                P, Pp = lam * r1 * math.cos(a1), lam * r1 * math.sin(a1)
                Q, Rr = lam * math.cos(a2), lam * math.sin(a2)
                kk = (1 + 2 * P * P - Q) / (1 + P * P) ** 1.5
                dkk = (P * Pp * (1 - 2 * P * P + 3 * Q) - 2 * Rr * (1 + P * P)) / (1 + P * P) ** 2.5
                best = max(best, (kk - 1) ** 2 + dkk ** 2)
    rs = np.random.default_rng(7)
    for _ in range(300):
        v0 = rs.normal(size=4) * [3, 3, 3, 3]
        res = minimize(lambda v: -F(v, lam), v0, method="Nelder-Mead", options={"xatol": 1e-12, "fatol": 1e-15, "maxiter": 4000})
        best = max(best, -res.fun)
    return best


m01 = maxdelta2(0.1)
print("    numerical max of (k-1)^2+(d_psi k)^2 over the region (lambda = 0.1): %.6f" % m01)

# ---------- (4) ----------
s2p = math.sqrt(2 / math.pi)
for d2, name in ((0.0429, "delta^2 = 0.0429 (paper)"), (0.045356, "delta^2 = 0.045356 (blind)"), (m01, "delta^2 = numerical max")):
    val = 1 / (2 * math.pi * (s2p - math.sqrt(1.103) * math.sqrt(d2)))
    print("(4) stability constant with K <= 1.103, %s: %.6f" % (name, val))
print("    sqrt(1.103*0.0429) = %.6f ; ratio to sqrt(2/pi) = %.4f" % (math.sqrt(1.103 * 0.0429), math.sqrt(1.103 * 0.0429) / s2p))
Cx = 4 * math.sqrt(math.pi * (2 * 2.612375348685488 - 1))
print("    Remark 4.2: C_X'(0.1049+0.2066) = %.4f vs 2 sqrt(2 pi) = %.4f ; stability then %.4f"
      % (Cx * 0.3115, 2 * math.sqrt(2 * math.pi), 1 / (2 * math.sqrt(2 * math.pi) - Cx * 0.3115)))
eta = 1.5 * 0.01 + 3 * 0.1 + 3 * 0.01 * 0.1
print("    original: eta = %.3f, C_F C_X' eta = %.6f, 0.2125/(1-that) = %.3f" % (eta, 0.2125 * Cx * eta, 0.2125 / (1 - 0.2125 * Cx * eta)))
# threshold lambda at which the argument stops closing with K <= 1.103 and the exact max
lo, hi = 0.1, 0.6
for _ in range(25):
    mid = (lo + hi) / 2
    if math.sqrt(1.103 * maxdelta2(mid)) < s2p:
        lo = mid
    else:
        hi = mid
print("    closing threshold for lambda (exact max of the weight, K <= 1.103): %.4f" % lo)
# without the computer-assisted part: K <= B(0) is useless, but the cheap analytic K <= 1.103 needs l<=200;
# with no computation at all, sup_l T_l <= max(B(l) for l>=0) = B(0):
B0 = 1 / math.tanh(math.pi / 2) + 2 / (math.pi * 0.5)
print("    analytic-only bound K <= B(0) = %.4f gives stability constant %.4f" % (B0, 1 / (2 * math.pi * (s2p - math.sqrt(B0 * 0.0429)))))
