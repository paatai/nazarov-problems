# Curated by Paata Ivanisvili
# Audit of constructor_A.md: the properties of the dual certificates that Theorem 1 uses, with an own program.
# Only the coefficients kappa_t are read. (1) exponents a_j in (0,delta/2), sum delta; (2) multipliers from Gamma functions, 60 digits:
# zero at (l,tau)=(1,0), positive elsewhere on a grid; (3) the same multipliers for l=0,1 by direct integration over the cylinder.
import json, mpmath as mp
from fractions import Fraction as Fr
mp.mp.dps = 60
data = json.load(open('../../riesz-null-forms-integer/code_A2/certificates_dual.json'))
for D in data:
    s, d, sh = D['s'], D['d'], D['sh']; dl = d-s; u0 = (Fr(dl+3, 2)-sh)/3; T = [(tuple(map(int, k.split(','))), Fr(v)) for k, v in D['kappa'].items()]
    m = lambda x: mp.mpf(x.numerator)/x.denominator
    ex = [[Fr(dl+1, 2)-(u0+i) for i in t] for t, _ in T]; ok = all(sum(a) == dl and all(0 < x < Fr(dl, 2) for x in a) for a in ex)
    De = mp.mpf(d)/2+1; c = lambda n: mp.gamma(De-n)/mp.gamma(n-1); idx = sorted({i for t, _ in T for i in t})
    cc = {(i, j): c(m(2*u0+i+j)) for i in idx for j in idx}
    def psi(l, tau):
        x, e = mp.mpf(l-1)/2, mp.mpf(tau)/2; ref = None; G = {}
        for i in idx:
            u = m(u0+i); G[i] = mp.loggamma(mp.mpc(x+u, e))-mp.loggamma(mp.mpc(x+De-u, -e))
        r = max(g.real for g in G.values()); G = {i: mp.exp(g-r) for i, g in G.items()}; val = ab = mp.mpf(0)
        for t, k in T:
            rot = {(t[0], t[1]), (t[1], t[2]), (t[2], t[0])} if len(set(t)) > 1 else {(t[0], t[1])}
            rots = [(t[0], t[1]), (t[1], t[2]), (t[2], t[0])] if len(set(t)) > 1 else [(t[0], t[1])]
            for i, j in rots: y = m(k)*cc[i, j]*(mp.conj(G[i])*G[j]).real; val += y; ab += abs(y)
        return val, ab, r
    v0, a0, _ = psi(1, 0); low = None
    for l in list(range(0, 41))+[50, 70, 100, 150, 250, 400, 1000]:
        for tau in [0]+[mp.mpf(10)**(mp.mpf(j)/8) for j in range(-16, 29)]:
            if (l, tau) == (1, 0): continue
            v, a, _ = psi(l, tau); q = v/a/(min(1, tau**2) if l == 1 else 1)
            if low is None or q < low[0]: low = (q, l, tau)
    print('(s,d)=(%d,%d): %d triples; exponents admissible: %s; |value|/sum|terms| at (1,0): %s; minimum of value/sum|terms| elsewhere (for l=1 divided by min(1,tau^2)): %s at l=%d, tau=%s'
          % (s, d, len(T), ok, mp.nstr(abs(v0)/a0, 3), mp.nstr(low[0], 3), low[1], mp.nstr(low[2], 3)), flush=True)
    if d == 202:                                                                  # (3)
        import numpy as np
        g, w = np.polynomial.legendre.leggauss(300); fa = [([float(x) for x in a], float(k)*(1 if len(set(t)) < 3 else .5), t) for a, (t, k) in zip(ex, T)]
        from itertools import permutations
        tt = (g+1)*6; wt = w*6; th = (g+1)*np.pi/2; wh = w*np.pi/2; TT, H = np.meshgrid(tt, th, indexing='ij'); C = np.cos(H); R = 4*np.sinh(TT/2)**2+4*np.sin(H/2)**2
        F = 0
        for a, k, t in fa:
            for p in set(permutations(zip(a, t))): e = [q[0] for q in p]; F = F+k*np.exp(-(e[0]-e[1])*TT)*R**(-e[2])
        out = []
        for l in (0, 1):
            for tau in (0., 2., 5., 9.):
                dq = 2*np.einsum('ij,i,j->', F*(C if l else 1)*np.sin(H)**(d-2)*np.cos(tau*TT), wt, wh); v, a, r = psi(l, tau)
                cs = mp.gamma(mp.mpf(d-1)/2)/(2*mp.pi**(mp.mpf(d-1)/2)); out.append((l, tau, dq, float(v*mp.exp(2*r)*mp.pi**(mp.mpf(d)/2)*cs)))
        print('    direct integration against Gamma functions (l, tau, direct, formula):'); [print('     ', o[0], o[1], '%.8e  %.8e' % o[2:]) for o in out]
