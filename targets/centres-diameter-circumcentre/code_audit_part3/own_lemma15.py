# Curated by Paata Ivanisvili
# N121 audit DO3: Step 2 of Lemma 15, numerically: the largest value of Phi(M)/m(M) for given (s,tau) over the extremal sets N(chi1,chi2) of Lemma H
# (and triangles) with the condition (C); it must be < 0 except at (s,tau) = (0,1), M = N_* (chi1 = arcsin h, chi2 = pi/2).
import numpy as np, math
c4 = 0.68964163521226; h = 1.25*c4; kap = 1.8437972; rho = kap-1; eps = 4*(1-h)
N = 4001; X = np.linspace(1e-6, math.pi-1e-6, N); dx = X[1]-X[0]; S = np.sin(X)
def best(s, tau):
    l = s*np.cos(X)+tau*S; ok = ~((l >= h) & ((1-kap*s*s)*np.cos(X) < kap*s*tau*S-1e-12)); jm = N if ok.all() else int(np.argmin(ok))    # directions of M: an interval from 0; first forbidden direction
    A = np.concatenate([[0], np.cumsum((S[1:]**2*(l[1:]-h)+S[:-1]**2*(l[:-1]-h))/2*dx)]); B = np.concatenate([[0], np.cumsum((S[1:]**2+S[:-1]**2)/2*dx)])
    T = S**3*((s/3+l)/4-h/3); mt = S**3/12; b = (-9, 0, 0)
    for i in range(0, jm, 8):
        V = A[i:jm]-A[i]+T[i]; m = 5*((B[i:jm]-B[i])/4+mt[i]); r = V/m; j = int(np.argmax(r))
        if r[j] > b[0]: b = (r[j], X[i], X[i+j])
    return b
print('h=%.5f arcsin h=%.4f eps=%.4f kappa^-1/2=%.4f' % (h, math.asin(h), eps, kap**-.5))
b = best(0, 1); print('s=0 tau=1: max Phi/m = %.2e at chi1=%.4f chi2=%.4f' % b)
for s in (-.55, -.5, -.4, -.3, -.2, -.1, -.05, -.02, .02, .05, .1, .2, .3, .4, .5, .57, .65, .73):
    c = math.sqrt(1-s*s); b = best(s, c); w = max((best(s, q*c)[0], q) for q in (.9, .95, .99, .999)); print('s=%+.2f: tau=max: %.5f (/s^2 = %.3f) chi1=%.3f chi2=%.3f; smaller tau: %.5f (at tau/max=%.3f)' % (s, b[0], b[0]/s/s, b[1], b[2], w[0], w[1]))
print('tau<1, s=0:', ' '.join('%.3f: %.5f' % (t, best(0, t)[0]) for t in (.999, .99, .95, .9, .8)))
# candidate for a quantitative form of Step 2 (numerical test only): Phi/m <= -min{ s^2/12 + (sqrt(1-s^2)-tau)/2 , 1/200 }
# the second alternative is decided near |(s,tau)| = h, s = kappa^(-1/2), where (C) is empty; so tau is also scanned near sqrt(h^2-s^2)
w = (9,); u = (-9,)
for s in np.concatenate([np.linspace(-.5515, .7364, 60), np.linspace(-.06, .06, 13), np.linspace(.70, .7364, 12)]):
    c = math.sqrt(1-s*s); r = math.sqrt(max(h*h-s*s, 0))
    for t in np.concatenate([c-np.array([0, .0005, .001, .002, .005, .01, .02, .05, .1, .2]), np.linspace(-c, c, 21), r+np.array([-.02, -.01, -.004, -.002, -.001, -.0003, 0, .0003, .001, .002, .004, .01, .02])]):
        if abs(t) > c+1e-12: continue
        v = best(s, t)[0]; bound = -min(s*s/12+(c-t)/2, 1/200); w = min(w, (bound-v, s, t, v, bound))
        if abs(s) >= .3: u = max(u, (v, s, t))
print('candidate -min{s^2/12+(sqrt(1-s^2)-tau)/2, 1/200}: smallest (bound minus Phi/m) = %.2e at s=%.4f tau=%.4f (Phi/m=%.6f, bound %.6f)' % w)
print('|s| >= .3: largest Phi/m found = %.5f at s=%.4f tau=%.4f' % u)
