# Curated by Paata Ivanisvili
# Own test for Section 2-5 (rough curves): the sign needed inside of the cut-off.
# Curve gamma(s) = s + i lam sum_{k<=K} 2^-k cos(2^k s + th_k): oscillation of relative size lam on all scales 1 ... 2^-K, smooth below.
# (a) second derivative: q_z(X)|X-z|^2 = -(d/ds)^2 log|gamma(s)-X| |X-z|^2, minimum over z and over X with 2^-K << |X-z| < 1 (= 1 for a line).
# (b) scale by scale: I = r^a int_{h > r/C0} h^{-1-a} Q_h(X) dh, Q_h(X) = -(1/2) log( |gamma(s+h)-X||gamma(s-h)-X|/|gamma(s)-X|^2 ), r = |s_X-s|, 1 < a < 2.
import numpy as np
rng = np.random.default_rng(3); K = 16; th = rng.uniform(0, 2*np.pi, K+1); k = np.arange(K+1)
def G(s, lam, m=0):
    p = np.multiply.outer(s, 2.0**k)+th
    if m == 0: return s+1j*lam*(np.cos(p)*2.0**-k).sum(-1)
    if m == 1: return 1-1j*lam*np.sin(p).sum(-1)
    return -1j*lam*(np.cos(p)*2.0**k).sum(-1)
def arc2(s, lam):                                                      # unit tangent and second derivative in arclength
    a, b = G(s, lam, 1), G(s, lam, 2); v = abs(a); t = a/v; return t, 1j*(b/a).imag/v*t
for lam in (0, .01, .03, .1, .3, 1):
    s = rng.uniform(0, 6, 3000); r = 2.0**-rng.uniform(0, 9, 3000); sg = rng.choice([-1, 1], 3000); z = G(s, lam); X = G(s+sg*r, lam)
    t, g2 = arc2(s, lam); q = (t*t/(z-X)**2-g2/(z-X)).real*abs(z-X)**2
    out = []
    for a, C0 in ((1.3, 16), (1.5, 8), (1.7, 8)):
        n = 3000; u = (np.arange(n)+.5)/n                                # h = r x, x in (1/C0,1) and (1,64), graded at x = 1
        x1 = 1-(1-1/C0)*u**2; w1 = (1-1/C0)*2*u/n; x2 = 1+63*u**4; w2 = 63*4*u**3/n; x = np.r_[x1, x2]; w = np.r_[w1, w2]*x**(-1-a); I = np.empty(600)
        for i in range(600):
            h = r[i]*x; I[i] = -.5*np.sum(w*np.log(np.maximum(abs(G(s[i]+h, lam)-X[i])*abs(G(s[i]-h, lam)-X[i]), 1e-300)/abs(z[i]-X[i])**2))
        out.append(f'a={a},C0={C0}: min I = {I.min():6.2f} (median {np.median(I):5.2f})')
    print(f'lam={lam:5.2f}: (a) min q|X-z|^2 = {q.min():10.1f}, wrong sign for {100*np.mean(q<0):4.1f}% | (b) '+'; '.join(out))
