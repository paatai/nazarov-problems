# Curated by Paata Ivanisvili
# Evidence only.
# 1. Exact identities between the exponents used in Sections 4, 5, 7 and 8 (sympy).
# 2. Sign of beta_l on random parameters with s <= 3, or s' >= d-3, or d <= 11 (Theorem 7(c)),
#    and one pair outside this range where beta_0 < 0.
# 3. The second order terms in Lemma 10.10(ii) on the unit sphere of R^k, k = 2,3,4.
import random
import numpy as np
import sympy as S
from scipy.special import loggamma

s, k, kap, tau, kp = S.symbols('s k kappa tau kappa_prime', positive=True)
sp, sig, kc, g = s+kap, s+kap/2, 2*(k-s), 2*k/3
b = (2-kap)/(s+1)
bk = 2-2*kap+kp
Z = lambda e: S.simplify(e) == 0
checks = {
 'sigma-s = kappa/2, 1-kappa/2-sigma = 1-s\'': Z(1-kap/2-sig-(1-sp)),
 '1-s\'+s = 1-kappa': Z(1-sp+s-(1-kap)),
 'second term of (5.6): R-exponent': Z(-1+(1-sp)-(-kap-s)),
 'eta = a^{1/(s+1)}: both terms a^b': Z((2-kap)/(s+1)-b) and Z(1-(sp-1)/(s+1)-b),
 'g_tau -> (kappa+2s)/(s+3-kappa)': Z((kap+s*b)/(1+b)-(kap+2*s)/(s+3-kap)),
 'at kappa_c: 2k/(3s+3-2k)': Z(((kap+2*s)/(s+3-kap)).subs(kap, kc)-2*k/(3*s+3-2*k)),
 '3g-2s = kappa_c': Z(3*g-2*s-kc),
 'Prop. 8.2: -1+(b-kappa\')/2 = -kappa': Z(-1+(bk-kp)/2+kap),
 'Prop. 8.4, Step 4: exponent kappa_c-kappa': Z(-1+(kc-kp)/2+(kc+bk)/2-(kc-kap)),
 'Prop. 8.4, Step 3: exponent kappa_c-kappa': Z(g+2*(g-s)-kap-(kc-kap)),
 'Theorem 8.5: g+2(g-k) = 0 and 2k = 3g': Z(g+2*(g-k)) and Z(2*k-3*g),
 'Cor. 4: a > s/2 iff 3s^2+(3-2k)s-4k < 0': Z(S.expand((2*k)*2-s*(3*s+3-2*k)+(3*s**2+(3-2*k)*s-4*k))),
}
for n, v in checks.items(): print('OK ' if v else 'BAD', n)
x = S.symbols('x')
for kk in (2, 3, 4): print('k =', kk, 'root', [r for r in S.solve(3*x**2+(3-2*kk)*x-4*kk, x) if r > 0], float(max(S.solve(3*x**2+(3-2*kk)*x-4*kk, x))))

random.seed(7); neg = 0; mn = 9.0
def im_k(l, xi, s, kap, d):
    sig = s+kap/2; e = xi/2
    A = lambda a: loggamma(a+1j*e).imag
    th = A((l+sig)/2)+A((l+d-sig)/2)-A((l-1+kap/2)/2)-A((l+d+1-kap/2)/2)
    return th
for _ in range(300000):
    kap = 2*random.random()
    d = random.choice([2, 3, 4, 5, 6, 8, 10, 11, 12, 16, 25, 60])
    s = 1+(d-1)*random.random()
    if s+kap >= d or not (s <= 3 or s+kap >= d-3 or d <= 11): continue
    l = random.choice([0, 0, 0, 1, 2, 3, 7]); xi = 10**random.uniform(-2, 2.5)
    th = im_k(l, xi, s, kap, d)
    m = min(th, np.pi-th)/min(xi, 1/xi); mn = min(mn, m)
    if not 0 < th < np.pi: neg += 1
print('argument outside (0,pi):', neg, ' min of min(theta,pi-theta)/min(xi,1/xi): %.4f' % mn)
print('outside the range, d=16, s=8, kappa=0.02, l=0, xi=0.3: pi - theta = %.4f' % (np.pi-im_k(0, 0.3, 8, 0.02, 16)))

rng = np.random.default_rng(3)
for kk in (2, 3, 4):
    w = rng.normal(size=(4000000//kk, kk)); w /= np.linalg.norm(w, axis=1)[:, None]
    m22 = np.mean(w[:, 0]**2*w[:, 1]**2); m4 = np.mean(w[:, 0]**4)
    print('k =', kk, ' mean w1^2 w2^2 = %.4f (exact %.4f), mean w1^4 - w1^2 w2^2 = %.4f (exact %.4f)' % (m22, 1/(kk*(kk+2)), m4-m22, 2/(kk*(kk+2))))
