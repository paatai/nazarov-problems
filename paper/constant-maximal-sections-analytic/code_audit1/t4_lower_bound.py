# Curated by Paata Ivanisvili
# N110, paper audit 1. (1) Remark 4.10: V_phi(a_t) for phi = sinh(kappa z_1) against -2 (pi tanh t)^{(d-2)/2} N^{3-d/2} mu^2.
# (2) Prop. 4.1: a case where the integral of G^2 vanishes for b = 0, so that the other spheres g_b are needed: d = 3, small t,
#     phi = combination of sinh(kappa w.z) with G(xi) ~ (1 - 2 c xi^2) type factor. (3) the claim (int F)^2 = O(N^{4-d}) mu^2.
import numpy as np
from scipy.special import roots_jacobi, gammaln
def zonal_int(d, k=4000):                         # int over Sigma = S^{d-2} of functions of x_1 : nodes, weights
    y, w = roots_jacobi(k, (d-4)/2, (d-4)/2); return y, w*(2*np.pi**((d-2)/2)/np.exp(gammaln((d-2)/2)))/1.0
print("(1) d   t     kappa    V/(predicted)      |int F|^2/(N^{4-d} mu^2)")
for d in (3, 4, 5, 7, 9):
    y, w = zonal_int(d)
    for t in (0.2, 1.0, 3.0):
        for N in (2e2, 2e3):
            ka = N/np.sinh(t); C = np.cosh(t)
            # normalise by mu = e^{kappa cosh t}/2 : F/mu = i N (e^{-kappa C (1-x1)} + e^{-kappa C (1+x1)})
            F = 1j*N*(np.exp(-ka*C*(1-y))+np.exp(-ka*C*(1+y))); S = w.sum(); V = (w*F*F).sum()-(w*F).sum()**2/S
            pred = -2*(np.pi*np.tanh(t))**((d-2)/2)*N**(3-d/2)
            if t == 1.0 or N > 1e3: print("    %d  %.1f  %8.1f   %.4f              %.3f" % (d, t, ka, (V/pred).real, abs((w*F).sum())**2/N**(4-d)))
# (2) d=3: Sigma = circle, x = (cos a, sin a, 0). phi = Re-type sum A_j sinh(kappa w_j.z), w_j = (cos p_j, sin p_j, 0) with p_j of size N^{-1/2}
print("(2) d=3, t=0.2: |V(g_b)|/(N^{3/2} mu^2) for the spheres g_b, |b|<=1")
t = .2; N = 4e3; ka = N/np.sinh(t); lam = N**-.5; a = np.linspace(-np.pi, np.pi, 400001)[:-1]; da = a[1]-a[0]
def Vb(A, p, b, L):                                # k_b rotates e_2 -> cos eps e_2 + sin eps e_3 ; phi(z) = sum A_j sinh(kappa w_j.z) e^{-L}
    e = lam*b; at = np.array([[np.cosh(t), 0, 1j*np.sinh(t)], [0, 1, 0], [-1j*np.sinh(t), 0, np.cosh(t)]]); kb = np.array([[1, 0, 0], [0, np.cos(e), -np.sin(e)], [0, np.sin(e), np.cos(e)]]); g = at @ kb
    F = 0
    for Aj, pj in zip(A, p):
        wv = np.array([np.cos(pj), np.sin(pj), 0]) @ g; s = np.cos(a)*wv[0]+np.sin(a)*wv[1]; F = F + Aj*ka*wv[2]*.5*(np.exp(ka*s-L)+np.exp(-ka*s-L))
    return (F*F).sum()*da-(F.sum()*da)**2/(2*np.pi)
best = None
L = ka*np.cosh(t)
for c in np.linspace(.5, 3, 26):                   # two waves with opposite phase factors: G = cos-type function; look for int G^2 = 0 at b=0
    for ph in np.linspace(0, np.pi, 41):
        A = [1, np.exp(1j*ph)]; p = [c*lam*.35, -c*lam*.35]; v = abs(Vb(A, p, 0., L)); m = max(abs(sum(Aj*np.sinh(0)+Aj*.5*np.exp(ka*(np.cosh(t)*np.cos(q-pj)-np.cosh(t))) for Aj, pj in zip(A, p))) for q in np.linspace(-6*lam, 6*lam, 241))
        r = v/(N**1.5*m*m)
        if best is None or r < best[0]: best = (r, c, ph, m, A, p)
r, c, ph, m, A, p = best; print("    smallest value at b=0 in the family: %.4f ; for the same function over b in [-1,1]: %s" % (r, np.round([abs(Vb(A, p, b, L))/(N**1.5*m*m) for b in np.linspace(-1, 1, 9)], 3)))
