# Curated by Paata Ivanisvili
"""Independent checks for the paper audit (evidence only; no proof uses them).

1. Theorem 7(b) in single degrees l, for d = 3, 4, 5, 6: the multiplier of the form Q_0 is computed
   from the kernel alpha_l(t) by quadrature (Funk-Hecke and Fourier integral) and compared with
   -C_1 k_l(xi)/(s'-1), the formula at the end of Section 3.2.
2. Theorem 7(c): 0 < Theta_l < pi at random points of the printed range, with the size needed in Lemma 3.1.
3. The constant 4 log 2 - pi + 199/420 of (3.7).
4. Exponents of Theorem 3, Corollary 4, Proposition 8.2 and Step 4 of Proposition 8.4.
"""
import numpy as np, sympy as sp
from scipy.special import loggamma, gamma, eval_gegenbauer, eval_legendre, digamma

gx, gw = np.polynomial.legendre.leggauss(60)
def panels(edges):
    x, w = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        x.append((b-a)/2*gx+(a+b)/2); w.append((b-a)/2*gw)
    return np.concatenate(x), np.concatenate(w)

def k_l(l, xi, d, s, ka):
    sg = s+ka/2
    return np.exp(loggamma((l+sg+1j*xi)/2)+loggamma((l-1+ka/2-1j*xi)/2)-loggamma((l+d-sg-1j*xi)/2)-loggamma((l+d+1-ka/2+1j*xi)/2))
def C1(d, q): return np.pi**(d/2)*gamma((d+1-q)/2)/gamma((q-1)/2)
def zonal(l, u, d):
    return eval_legendre(l, u) if d == 3 else eval_gegenbauer(l, (d-2)/2, u)/eval_gegenbauer(l, (d-2)/2, 1.)
def area(n): return 2*np.pi**(n/2)/gamma(n/2)

geo = [0]+[2.0**(-j) for j in range(30, -1, -1)]
th, wth = panels([np.pi*g for g in geo])
tt, wtt = panels([g for g in geo]+[2, 4, 8, 16, 32, 64])
print("1. alpha_l^(xi): quadrature against the closed formula")
for (d, s, ka, l, xi) in [(3, 1.3, 1.2, 0, .7), (3, 1.3, 1.2, 1, 1.1), (4, 2.3, .9, 2, .6), (5, 2.6, .7, 0, .4), (6, 3.4, 1., 3, .9), (3, 4/3, 1.3, 2, .3)]:
    q = s+ka; a = 1-ka/2; S = area(d) if l == 0 else 0.
    ang = area(d-1)*zonal(l, np.cos(th), d)*np.sin(th)**(d-2)*wth
    tot = 0
    for sign in (1, -1):
        t = sign*tt
        base = np.expm1(t)[:, None]**2+4*np.exp(t)[:, None]*np.sin(th/2)[None, :]**2        # |e^t w - w'|^2
        if sign == 1:                                                                        # factor out e^{(1-q)t}
            ql = np.exp((1-q)*t)*(((base*np.exp(-2*t)[:, None])**((1-q)/2))@ang)
            f = (ql-S)*np.exp(-(a+1j*xi)*t)
        else:
            f = ((base**((1-q)/2)-1)@ang + (0 if l == 0 else ang.sum()))*np.exp(-(a+1j*xi)*t)
            f = np.where(np.exp(-abs(t)) < 1e-12, 0, f)
        tot += np.sum(f*wtt)
    lhs = tot/(1-q); rhs = -C1(d, q)*k_l(l, xi, d, s, ka)/(q-1)
    print("  d=%d s=%.4f kappa=%.1f l=%d xi=%.1f  quadrature %.7f%+.7fi  formula %.7f%+.7fi  rel.err %.1e" % (d, s, ka, l, xi, lhs.real, lhs.imag, rhs.real, rhs.imag, abs(lhs-rhs)/abs(rhs)))

print("2. 0 < Theta_l < pi")
def A(x, e): return np.where(x > 0, loggamma(np.where(x > 0, x, 1)+1j*e).imag, loggamma(x+1+1j*e).imag-np.angle(x+1j*e))
rng = np.random.default_rng(1); n = 400000
d = rng.integers(3, 25, n); s = 1.001+rng.random(n)*(d-1.011); ka = (1e-3+rng.random(n)*(np.minimum(2, d-s)-1e-3))*.999
ok = (s <= 3) | (s+ka >= d-3) | (d <= 11); d, s, ka = d[ok], s[ok], ka[ok]
l = rng.integers(0, 9, len(d)); xi = 10**rng.uniform(-3, 2, len(d))
al = (l-1)/2+ka/4; M1 = (s+1)/2; M2 = (d+1-s-ka)/2; e = xi/2
T = A(al+M1, e)+A(al+M2, e)-A(al, e)-A(al+M1+M2, e)
print("  %d points; min Theta/min(xi,1/xi) = %.3e, min (pi-Theta)/min(xi,1) = %.3e (both must be > 0)" % (len(d), (T/np.minimum(xi, 1/xi)).min(), ((np.pi-T)/np.minimum(xi, 1)).min()))
z = lambda s, d: digamma(1.5)+digamma((d+1)/2)-digamma(s/2)-digamma((d-s)/2)
print("  limit of (pi-Theta_0)/eta for kappa -> 0 at d=14, s=7: %.4f (negative; (c) does not claim this pair)" % z(7., 14))

print("3. (3.7) at d=11: %.12f = %.12f" % (digamma(1.5)+digamma(6)-2*digamma(11/4), 4*np.log(2)-np.pi+199/420))
print("4. exponents")
s, k, ka = sp.symbols('s k kappa', positive=True); kp = sp.symbols('kp', positive=True)
b = (2-ka)/(s+1); g = sp.Rational(2, 3)*k; kc = 2*(k-s); bk = 2-2*ka+kp
print("  zero expected:", sp.simplify(((ka+s*b)/(1+b)).subs(ka, kc)-2*k/(3*s+3-2*k)), sp.simplify(3*g-2*s-kc),
      sp.simplify(-1-kp/2+bk/2+ka), sp.simplify(-1+(kc-kp)/2+(kc+bk)/2-(kc-ka)))
for kk in (2, 3, 4):
    r = [x for x in sp.solve(3*s**2+(3-2*kk)*s-4*kk, s) if x > 0][0]
    print("  Corollary 4, k=%d: s < %s = %.6f" % (kk, r, r))
