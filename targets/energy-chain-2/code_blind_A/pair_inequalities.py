"""Curated by Paata Ivanisvili
Checks of the two-variable inequalities used in blind_reconstruction_A.md (evidence; the proofs are in the report).
Level c = 1 (homogeneity).  rho(u) = exp(-kappa(u^2-c^2)/2).
(Q)   Qt(a,b) = a^2 b + c^3/2 + (3c/4)(a^2+b^2) - 3c a b - (c^2/2)(a-b) >= 0.
(P2)  Pi2(a,b) = rho(a)[kappa(a^2 b-c^3)(b-c)+a^2+k(b)] - a b - k(a) >= (a-b)^2/4 + kappa(a-c)^4/8   for kappa max(a,b,c)^2 <= eps0.
(P1)  the truncated version Pi1 with the cut l, kappa = delta0/l^2: -Pi1 <= bad_l(a,b), and sum over dyadic l of (-Pi1)_+ <= C (a-b)^2."""
import numpy as np
np.seterr(all="ignore")
c = 1.
def k_low(u, kap): return -c**2+np.expm1(kap*(u*u-c*c)/2)/kap-kap*((u**4-c**4)/2-c*(u**3-c**3)/3-c**3*(u-c))
def rho(u, kap): return np.exp(-kap*(u*u-c*c)/2)
def Pi2(a, b, kap): return rho(a, kap)*(kap*(a*a*b-c**3)*(b-c)+a*a+k_low(b, kap))-a*b-k_low(a, kap)
def parts(u, l, kap):
    rl = rho(l, kap); r = rho(u, kap); hi = u > l
    m = np.where(hi, l+(1-r/rl)/(kap*l), u); mp = np.where(hi, u/l*r/rl, 1.)
    k = np.where(hi, k_low(l, kap)*r/rl, k_low(np.minimum(u, l), kap)); return m, mp, k, r
def Pi1(a, b, l, kap):
    ma, mpa, ka, ra = parts(a, l, kap); mb, mpb, kb, rb = parts(b, l, kap)
    return ra*(kap*(a*a*b-c**3)*(mb-c)+mpb*a*a+kb)-mpa*a*b-ka
if __name__ == '__main__':
    g = np.concatenate([np.linspace(0, 4, 401), np.geomspace(4, 4000, 500)]); a, b = np.meshgrid(g, g, indexing='ij')
    Q = a*a*b+.5+.75*(a*a+b*b)-3*a*b-.5*(a-b); print('(Q) min', Q.min(), ' min of Q/(a^2+b^2) for a^2+b^2 >= 100:', (Q/(a*a+b*b+1e-300))[a*a+b*b >= 100].min())
    for eps0 in (.3, .1, .03, .01):
        w = 9.; v = 9.
        for Am in (1., 1.5, 3., 10., 100., 1000.):
            kap = eps0/Am**2; x = np.unique(np.concatenate([np.linspace(0, Am, 600), np.linspace(.9, min(1.1, Am), 200)])); aa, bb = np.meshgrid(x, x, indexing='ij')
            P = Pi2(aa, bb, kap); den = (aa-bb)**2/4+kap*(aa-c)**4/8; ok = den > 1e-9*Am**2; w = min(w, (P/np.maximum(den, 1e-300))[ok].min()); v = min(v, (P/Am**2).min())
        print(f'(P2) eps0={eps0}: min Pi2/[(a-b)^2/4+kappa(a-c)^4/8] = {w:.4f}   min Pi2/A^2 = {v:.2e}')
    for d0 in (.1, .03, .01):
        tot = np.zeros_like(a); low = 9.; desc = 9.; nb = 0.
        for i in range(5, 12):
            l = 2.**i; kap = d0/l**2; P = Pi1(a, b, l, kap); bad = np.maximum(-P, 0); tot += bad
            low = min(low, (P[(a <= l) & (b <= l)]/l**2).min()); desc = min(desc, (P[(a >= l) & (b <= l)]).min()); nb = max(nb, bad[b <= 1.4*a].max()/l**2)
        r = tot/np.maximum((a-b)**2, 1e-300)
        print(f'(P1) delta0={d0}, l = 2^5..2^11: min of Pi1/l^2 for a,b<=l: {low:.2e};  min of Pi1 for a>=l>=b: {desc:.2e};  largest bad/l^2 with b<=1.4a: {nb:.2e};  max of sum_l bad/(a-b)^2 = {r[tot > 0].max():.3f}')
