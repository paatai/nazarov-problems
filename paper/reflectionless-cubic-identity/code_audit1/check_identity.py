# Curated by Paata Ivanisvili
"""Independent checks for the paper audit (evidence only; no proof uses them).

1. Theorem 7(b) in every degree l separately, for d = 3, 4, 5, 6: the multiplier of the
   form Q_0 is computed directly from the kernel alpha(t,u) by quadrature (Funk-Hecke and
   Fourier integral) and compared with -C_1 k_l(xi)/(s'-1).
2. Theorem 7(c): 0 < Theta_l < pi and beta_l > 0 on a grid of (d,s,kappa,l,xi) inside the
   printed range, and the sign of the limit at xi -> 0 for l = 0 outside of it.
3. The constant 4 log 2 - pi + 199/420 of (3.7).
4. Exponents of Theorem 3, Corollary 4, (8.2), (8.10) and Step 4 of Proposition 8.4.
"""
import numpy as np
from mpmath import mp, mpf, gamma, loggamma, quad, pi, exp, log, psi, inf, mpc, legendre, gegenbauer, im, re
import sympy as sp

mp.dps = 20

def k_l(l, xi, d, s, ka):
    sg = s + ka/2
    i = mpc(0, 1)
    return gamma((l+sg+i*xi)/2)*gamma((l-1+ka/2-i*xi)/2)/(gamma((l+d-sg-i*xi)/2)*gamma((l+d+1-ka/2+i*xi)/2))

def C1(d, sp_):
    return pi**(mpf(d)/2)*gamma((d+1-sp_)/mpf(2))/gamma((sp_-1)/mpf(2))

def zonal(l, u, d):
    if d == 3:
        return legendre(l, u)
    lam = mpf(d-2)/2
    return gegenbauer(l, lam, u)/gegenbauer(l, lam, 1)

def area(n):                     # surface of S^{n-1} in R^n
    return 2*pi**(mpf(n)/2)/gamma(mpf(n)/2)

def ql(l, t, d, sp_):            # Funk-Hecke coefficient of |e^t w - w'|^{1-s'}
    f = lambda th: (exp(2*t)-2*exp(t)*mp.cos(th)+1)**((1-sp_)/2)*zonal(l, mp.cos(th), d)*mp.sin(th)**(d-2)
    return area(d-1)*quad(f, [0, 0.02, 0.2, 1, pi])

print("1. multiplier of Q_0: quadrature against the closed formula")
for (d, s, ka, l, xi) in [(3, 1.3, 1.2, 0, 0.7), (3, 1.3, 1.2, 1, 1.1), (4, 2.3, 0.9, 2, 0.6), (5, 2.6, 0.7, 0, 0.4), (6, 3.4, 1.0, 3, 0.9)]:
    s, ka, xi = mpf(str(s)), mpf(str(ka)), mpf(str(xi))
    sp_ = s+ka; a = 1-ka/2
    S = area(d) if l == 0 else mpf(0)
    F = lambda t: (ql(l, t, d, sp_)-S)*exp(-(a+mpc(0, 1)*xi)*t)
    lhs = quad(F, [-30, -8, -3, -1, -0.2, 0, 0.2, 1, 3, 8, 30], maxdegree=5)/(1-sp_)
    # tails: q_l - S = O(e^t) resp. O(e^{(1-s')t}) - S, integrated in closed form for l = 0 at +infinity
    if l == 0:
        lhs += (-S)*exp(-(a+mpc(0, 1)*xi)*30)/(a+mpc(0, 1)*xi)/(1-sp_)
    rhs = -C1(d, sp_)*k_l(l, xi, d, s, ka)/(sp_-1)
    print("  d=%d s=%s kappa=%s l=%d xi=%s  quadrature %s  formula %s  rel.err %.1e" % (d, s, ka, l, xi, mp.nstr(lhs, 8), mp.nstr(rhs, 8), abs(lhs-rhs)/abs(rhs)))

print("2. sign of beta_l")
def Theta(l, xi, d, s, ka):
    e = xi/2; al = (l-1)/2+ka/4; M1 = (s+1)/2; M2 = (d+1-s-ka)/2
    A = lambda x: np.imag(complex(loggamma(mpc(x, e)))) if x > 0 else np.imag(complex(loggamma(mpc(x+1, e))))-np.angle(complex(x, e))
    return A(al+M1)+A(al+M2)-A(al)-A(al+M1+M2)
rng = np.random.default_rng(1)
mp.dps = 15
lo, hi, n = 9, -9, 0
for _ in range(6000):
    d = int(rng.integers(3, 25)); s = rng.uniform(1.001, d-0.01); ka = rng.uniform(1e-3, min(2, d-s))*0.999
    if not (s <= 3 or s+ka >= d-3 or d <= 11): continue
    l = int(rng.integers(0, 9)); xi = 10**rng.uniform(-3, 2)
    th = Theta(l, xi, d, s, ka); lo = min(lo, th/min(xi, 1/xi)); hi = max(hi, (th-np.pi)/min(xi, 1)); n += 1
print("  %d random points in the printed range: min Theta/min(xi,1/xi) = %.3e > 0, max (Theta-pi)/min(xi,1) = %.3e < 0" % (n, lo, hi))
print("  outside, d=14, s=7, kappa->0, l=0, xi small: (pi-Theta)/xi =", (np.pi-Theta(0, 1e-3, 14, 7., 1e-6))/1e-3, "(negative: (c) is not claimed there)")

print("3. (3.7) at d = 11:", mp.nstr(psi(0, mpf(3)/2)+psi(0, 6)-2*psi(0, mpf(11)/4), 12), "=", mp.nstr(4*log(2)-pi+mpf(199)/420, 12))

print("4. exponents")
s, k, ka, t, R = sp.symbols('s k kappa tau R', positive=True)
b = (2-ka)/(s+1)
print("  Theorem 3(a):", sp.simplify(((ka+s*b)/(1+b)).subs(ka, 2*(k-s))-2*k/(3*s+3-2*k)))
g = sp.Rational(2, 3)*k; kc = 2*(k-s)
print("  3g-2s-kappa_c:", sp.simplify(3*g-2*s-kc))
kp = sp.symbols("kappa'", positive=True); bk = 2-2*ka+kp
print("  Prop. 8.2, exponent of R:", sp.simplify(-1-kp/2+bk/2+ka), " Prop. 8.4, Step 4:", sp.simplify(-1+(kc-kp)/2+(kc+bk)/2-(kc-ka)))
for kk in (2, 3, 4):
    r = [x for x in sp.solve(3*s**2+(3-2*kk)*s-4*kk, s) if x > 0][0]
    print("  Corollary 4, k=%d: s < %s = %.6f" % (kk, r, r))
