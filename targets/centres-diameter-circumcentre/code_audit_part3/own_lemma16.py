# Curated by Paata Ivanisvili
# N121 audit DO3: numerical attack on Lemma 16 (a), (b), (c): maximize the mean of nu.x over S in S(mu,sigma) with the density (r-mu)^2
import numpy as np, math
from scipy.optimize import minimize
c4 = 0.68964163521226; rng = np.random.default_rng(3)
gx, gw = np.polynomial.legendre.leggauss(400)
def mean(poly_right, poly_left, mu, top, nu):
    r = mu+(top-mu)*(gx+1)/2; w = (r-mu)**2*gw
    R = np.interp(r, poly_right[:, 1], poly_right[:, 0]); L = np.interp(r, poly_left[:, 1], poly_left[:, 0]); d = np.maximum(R-L, 0)
    return (nu[0]*np.sum(w*d*(R+L)/2)+nu[1]*np.sum(w*d*r))/np.sum(w*d)
def value(par, mu, sig, nu, x0=None):
    """S = conv( base [-(x1),x2] x {mu}, unit arc between the angles f1 <= f2 ), x1,x2 in [1-sig, sqrt(1-mu^2)]"""
    f1, f2, b1, b2 = par; f1 = min(max(f1, 0.0), math.pi); f2 = min(max(f2, f1), math.pi); xm = math.sqrt(1-mu*mu)
    x2 = 1-sig+(xm-1+sig)*min(max(b1, 0), 1); x1 = 1-sig+(xm-1+sig)*min(max(b2, 0), 1)
    t = np.linspace(f1, f2, 401); a, r = np.cos(t), np.sin(t); k = np.argmax(r); top = r[k]
    right = np.vstack([[x2, mu], np.c_[a[:k+1], r[:k+1]]]); left = np.vstack([[-x1, mu], np.c_[a[k:][::-1], r[k:][::-1]]])
    if right[1, 1] <= mu or left[1, 1] <= mu: return -9
    return mean(right, left, mu, top, nu)
def sup(mu, sig, nu):
    best = -9
    for s in ([1.04, 2.1, 0, 0], [1.0, 2.14, .5, .5], [1.2, 1.9, 0, 0]):
        q = minimize(lambda p: -value(p, mu, sig, nu), s, method='Nelder-Mead', options={'xatol': 1e-7, 'fatol': 1e-12, 'maxiter': 1500}); best = max(best, -q.fun)
    return best
print('mu=sigma=0, nu=(0,1): sup - c_4 = %.2e' % (sup(0, 0, (0, 1))-c4))
mn = 9
for mu in (-1e-4, -1e-3, -.005, -.01, -.02):
    for sig in (0, 1e-3, .01, .02):
        for n1 in (0, .005, -.005):
            for q in (1., .9951):
                n2 = math.sqrt(1-n1*n1)*q; n2 = max(n2, .995); v = sup(mu, sig, (n1, n2)); m = c4*math.hypot(n1, n2)-abs(mu)/10+sig-v
                if n1 == 0 and q == 1: print('mu=%.4f sigma=%.3f: sup-c_4 = %+.6f, bound of (b) minus sup = %.6f, slope in |mu| (sigma=0): %s' % (mu, sig, v-c4, m, '%.3f' % ((c4-v)/abs(mu)) if sig == 0 else '-'))
                mn = min(mn, m)
print('smallest reserve in (b): %.2e' % mn)
# (a): slopes in |mu|, sigma for nu in the half plane nu_2 >= 0
C = 0
for it in range(150):
    mu = (rng.random()*2-1)*.02; sig = rng.random()*.02; th = rng.random()*math.pi; nu = (math.cos(th), math.sin(th)); best = -9
    for k in range(3):
        s = [rng.random()*2, rng.random()*3, rng.random(), rng.random()]; q = minimize(lambda p: -value(p, mu, sig, nu), s, method='Nelder-Mead', options={'maxiter': 600}); best = max(best, -q.fun)
    C = max(C, (best-c4)/(abs(mu)+sig))
print('(a): largest (sup-c_4)/(|mu|+sigma) found: %.3f (C_1 >= 1 is assumed in the text)' % C)
