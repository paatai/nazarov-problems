# Curated by Paata Ivanisvili
"""Lemma 7 of constructor_A4.md on true solutions.  Its proof does not use n >= 3; for n = 2 the equation h_K(u)|K cap u^perp| = const has many solutions,
the Radon curves (lambda_k = (-1)^(k/2), E_k = k^2, a(u) = r(u turned by 90 degrees)).  Test bodies with r_2 = 0:
 (A) hexagonal symmetry: h(theta) = 1+c cos 6 theta-type arcs: start with a support function on [0,pi/6] and continue by duality; here: the regular hexagon and
     its smoothings  K = {l_p arc in the sector of 60 degrees}: obtained as the l_p-l_q Radon curve, brought into the position r_2 = 0 by a linear map;
 (B) l_p-l_q Radon curves: |x|^p+|y|^p=1 for xy>=0, |x|^q+|y|^q=1 for xy<=0, 1/p+1/q=1 (p = infinity or 1: affine regular hexagon).
Printed: (a) identity (n-1)P = -sum E_k lam_k |r_k|^2 (difference), E[ra(1-e^-d)] <= P; (b), (c): quotient left/right (must be <= 1); the equation itself (oscillation of h*a).
usage: OPENBLAS_NUM_THREADS=1 python3 radon.py"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
N = 1 << 16
th = np.arange(N)*2*np.pi/N
def gauge(x, y, p):
    q = p/(p-1)
    s = np.where(x*y >= 0, p, q)
    ax, ay = np.abs(x), np.abs(y); M = np.maximum(ax, ay)+1e-300
    return M*((ax/M)**s+(ay/M)**s)**(1/s)
def body(p, t):
    """gauge of the image of the l_p-l_q curve under the map with the factors e^t, e^-t along the diagonals"""
    c, s = np.cos(th), np.sin(th); u, v = (c+s)/np.sqrt(2)*np.exp(-t), (s-c)/np.sqrt(2)*np.exp(t)
    return gauge((u-v)/np.sqrt(2), (u+v)/np.sqrt(2), p)
def support(rho):
    """h(theta) = max over the boundary points; exact maximum over a fine polygon, refined by a parabola"""
    X, Y = rho*np.cos(th), rho*np.sin(th); h = np.empty(N)
    # the maximiser moves monotonically: two-pointer method
    j = int(np.argmax(X)); best = j
    for i in range(N):
        c, s = np.cos(th[i]), np.sin(th[i]); val = X[best]*c+Y[best]*s
        while True:
            k = (best+1) % N; w = X[k]*c+Y[k]*s
            if w >= val: best, val = k, w
            else: break
        a, b = X[best-1]*c+Y[best-1]*s, X[(best+1) % N]*c+Y[(best+1) % N]*s
        den = a-2*val+b; h[i] = val-(a-b)**2/(8*den) if den < 0 else val
    return h
def coef(f):
    F = np.fft.rfft(f)/N; return F
print("   p      r_2       osc(h a)    osc rho   (a) identity   E[ra(1-e^-d)]/P   (b) left/right   (c) left/right")
for p in (1.0005, 1.05, 1.2, 1.5, 1.8, 1.95):
    lo, hi = -1., 1.
    g2 = lambda t: (lambda r: (r*np.sin(2*th)).mean()/r.mean())(1/body(p, t))
    a0, b0 = g2(lo), g2(hi)
    for _ in range(60):
        mid = (lo+hi)/2; v = g2(mid)
        if v*a0 > 0: lo, a0 = mid, v
        else: hi = mid
    rho = 1/body(p, (lo+hi)/2); r = rho/rho.mean(); a = np.roll(r, -N//4); h = support(rho)
    n = 2; phi, psi = np.log(rho), np.log(h); d = psi-phi; D = lambda f: (np.roll(f, -1)-np.roll(f, 1))*N/(4*np.pi)
    P = (r*a*D(psi)*D(phi)).mean(); c = coef(r); k = np.arange(len(c)); w2 = 2*np.abs(c)**2; w2[0] = 0
    lam = np.where(k % 2 == 0, (-1.)**(k//2), 0.)
    iden = -(k**2*lam*w2).sum(); tau = np.log(rho.max()/rho.min()); om = (n-1)*tau; m = r.min()
    ell = 1+np.exp(tau/2)*(n*np.exp(2*tau)-1); L = (r*a*(1-np.exp(-d))).mean()
    bl, br = (k**2*w2).sum(), (n-1)**2*np.exp(om)*ell*P
    cl, cr = np.exp(-om-tau)*w2.sum(), -m*(n-1)*(lam*w2).sum()+(1-m)*np.exp(tau)*(n-1)*P
    print("%6.4f %9.1e %10.1e %10.4f   %12.3e   %12.4f    %12.4f   %12.4f" % (p, abs(c[2]), (h*a).max()/(h*a).min()-1, tau, (n-1)*P/iden-1, L/P, bl/br, cl/cr))
