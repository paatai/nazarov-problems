# Curated by Paata Ivanisvili
# Paper audit 1: formula (5.2) with the constants in (5.1), tested against the printed definition of B_x(y,z).
# For x = 0, y = p e_1, z = q w, p q = 1, t = log(p/q), the function h_l(t) is the Funk-Hecke coefficient of B_0
# in degree l; (5.2) says beta_l(xi) = (1/2 pi) int h_l(t) exp(-i xi t) dt.
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import gamma, loggamma, eval_gegenbauer
def beta(l, xi, d, s, ka):
    sp, sg, a = s+ka, s+ka/2, 1-ka/2
    k = np.exp(loggamma((l+sg+1j*xi)/2) + loggamma((l-a-1j*xi)/2) - loggamma((l+d-sg-1j*xi)/2) - loggamma((l+d+a+1j*xi)/2))
    return np.pi**(d/2-1)*gamma((d+1-sp)/2)/(2*(sp-1)*gamma((sp-1)/2))*xi*k.imag
xg, wg = leggauss(400)
u = (xg+1)/2; th = np.pi*u**5; wth = wg/2*np.pi*5*u**4; c, sn = np.cos(th), np.sin(th)
def h(t, l, d, s, ka):
    sp, a, e = s+ka, 1-ka/2, np.exp(-t)
    R2 = (1-e)**2 + 4*e*np.sin(th/2)**2; R = np.sqrt(R2)          # R = |y-z|/p
    first = R**(-sp-1)*((1-e*c)*np.exp(-(s+sp)*t/2) - (c-e)*np.exp((s-sp)*t/2))
    second = R**(1-sp)*np.exp(-(s+sp)*t/2) - np.exp((sp-2-s)*t/2) + np.expm1((1-sp)/2*np.log(R2))*np.exp((2-ka)*t/2)
    B = first/2 + a/(2*(sp-1))*second
    lam = (d-2)/2; P = eval_gegenbauer(l, lam, c)/eval_gegenbauer(l, lam, 1.0) if l else 1.0
    return 2*np.pi**((d-1)/2)/gamma((d-1)/2)*np.sum(wth*B*P*sn**(d-2))
worst = 0
for d, s, ka in [(4, 2.1, 1.5), (4, 2.02, 1.9), (5, 3.1, 1.6), (5, 2.1, 1.2), (6, 2.0, 1.0)]:
    a = 1-ka/2; T = min(25/a, 60); V = T**(1/3)
    xv, wv = leggauss(1500); v = (xv+1)/2*V; tt = v**3; wt = wv/2*V*3*v**2
    for l in range(4):
        H = np.array([h(t, l, d, s, ka) for t in tt]); row = []
        for xi in (0.3, 1.0, 2.5):
            num = np.sum(wt*H*np.cos(xi*tt))/np.pi
            if l == 0:                                              # tail of h_0: const*exp(-a t)
                z = a-1j*xi; num += (H[-1]*np.exp(a*tt[-1])*np.exp(-z*T)/z).real/np.pi
            row.append((num, beta(l, xi, d, s, ka))); worst = max(worst, abs(row[-1][0]-row[-1][1]))
        print("d=%d s=%.2f kappa=%.1f l=%d  numeric/formula:" % (d, s, ka, l), "  ".join("%.5f/%.5f" % r for r in row))
print("largest difference: %.1e" % worst)
