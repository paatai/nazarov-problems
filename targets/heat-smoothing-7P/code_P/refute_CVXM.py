# Curated by Paata Ivanisvili
# (CVX-M) would give M_f(T) <= -d T for f in T_d, ||f||_p = 1. Test in 1D Gauss space, p = 4, alpha = 1/2:
# u = c cosh(beta x), ||u||_2 = 1, P_T u = c' cosh(e^{-T} beta x); (P_T u)^alpha has branch points at distance pi/(2 e^{-T} beta).
# f in span{h_d, h_{d+2}, ..., h_{d+2m}} maximises E f (P_T u)^{1/2} for ||f||_4 = 1.
import numpy as np, sys
from numpy.polynomial.hermite_e import hermegauss
def herm(x, K):
    H = np.zeros((K+1, len(x))); H[0] = 1; H[1] = x
    for k in range(1, K): H[k+1] = (x*H[k]-np.sqrt(k)*H[k-1])/np.sqrt(k+1)
    return H
def run(d, T, beta, m=25, al=.5, p=4):
    e = np.exp(-T); K = d+2*m; x, w = hermegauss(2*K+21); w = w/w.sum(); H = herm(x, K)
    c = np.sqrt(2/(1+np.exp(2*beta**2))); c1 = c*np.exp(beta**2*(1-e*e)/2); W = c1*np.cosh(e*beta*x)
    ix = np.arange(d, K+1, 2); A = H[ix]; b = A @ (w*W**al)
    # maximise <b,a> for E|A^T a|^4 = 1: minimise phi = E f^4/4 - <b,a>, damped Newton
    B = b/np.linalg.norm(b); a = B/np.linalg.norm(A.T @ B)*1e-3
    f = A.T @ a; a = a*(B @ a/(w*f**4).sum())**(1/3)
    for it in range(400):
        f = A.T @ a; g = A @ (w*f**3)-B; Hs = 3*(A*(w*f**2)) @ A.T; s = np.linalg.solve(Hs+1e-14*np.trace(Hs)*np.eye(len(a)), -g)
        phi = lambda a: (w*(A.T @ a)**4).sum()/4-B @ a
        t = 1.; p0 = phi(a)
        while phi(a+t*s) > p0+1e-4*t*(g @ s) and t > 1e-12: t /= 2
        a = a+t*s
        if abs(g @ s) < 1e-13: break
    f = A.T @ a; f = f/(w*f**4).sum()**.25
    lin = (w*f*W**al).sum()
    # full ||P_T(f W^al)||_2
    co = H[:] @ (w*f*W**al); full = np.sqrt(sum((np.exp(-T*k)*co[k])**2 for k in range(min(K, 120))))
    return np.log(lin), np.log(full), it, (w*W**2).sum(), np.linalg.norm(f*np.sqrt(w))
print('d  T  beta   log E f W^a   log||P_T(f W^a)||   -dT   (iterations, ||f||_2)')
for d in (4, 8, 12, 16, 20, 30, 40):
    for T in (.5, .8, 1.2):
        best = max(((run(d, T, be), be) for be in np.arange(1.5, 5.01, .25)), key=lambda z: z[0][1])
        r, be = best; print(f'{d:3d} {T:.1f} {be:.2f}  {r[0]:9.3f} {r[1]:9.3f}   {-d*T:8.2f}   ({r[2]}, {r[4]:.3f})', '  VIOLATION' if r[1] > -d*T else '', flush=True)
