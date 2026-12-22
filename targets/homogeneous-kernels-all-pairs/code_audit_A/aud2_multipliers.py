# Curated by Paata Ivanisvili
# Hostile audit A (evidence only): multipliers of the kernel B = A^(3-s) B^(3) of order s in R^d, by direct quadrature on the cylinder, against
# the closed form of the multipliers of B^(3) in R^d derived in the report:
#   b_l^(3)(tau) = c * 2(d-2) tau^2 (l(l+d-2)+1+tau^2)/16 * |Gamma((l-1+i tau)/2)/Gamma((l+d+1+i tau)/2)|^2,  c = pi^(d/2-1) Gamma(d/2-1).
import numpy as np
from scipy.special import loggamma, gamma, eval_gegenbauer
x, w = np.polynomial.legendre.leggauss(40)
def b3(d, l, t):
    return np.pi**(d/2-1)*gamma(d/2-1)*2*(d-2)*t*t*(l*(l+d-2)+1+t*t)/16*np.exp(2*(loggamma((l-1+1j*t)/2)-loggamma((l+d+1+1j*t)/2)).real)
def direct(d, l, taus, a):            # multipliers of the kernel with beta(t,c)(1-c^2)^(-a), order 3+2a
    lam = d/2-1; om = 2*np.pi**((d-1)/2)/gamma((d-1)/2); out = np.zeros(len(taus))
    ed = [0]+list(2.0**np.arange(-22, 6)); 
    for t0, t1 in zip(ed[:-1], ed[1:]):
        T = (t0+t1)/2+(t1-t0)/2*x; WT = (t1-t0)/2*w; vals = np.zeros(len(T))
        for k, tt in enumerate(T):
            e2 = [0]+[tt*2.0**j for j in range(-3, 60) if tt*2.0**j < np.pi]+[np.pi]
            e2 = sorted(set(e2+[np.pi-2.0**-j for j in range(1, 20)]))
            for u0, u1 in zip(e2[:-1], e2[1:]):
                xi = (u0+u1)/2+(u1-u0)/2*x; c = np.cos(xi); R = 4*np.sinh(tt/2)**2+4*np.sin(xi/2)**2
                # beta^(3) = 4cosh2t/R - 2cosh t - 8 sinh^2 t cosh t/R^2, written without cancellation for large t (PQ = 1)
                P, Q = np.exp(tt), np.exp(-tt); num = (P+Q)*(2*R*(P+Q)-(P-Q)**2-R*R)-4*R
                S = 4*np.sin(xi)**2                      # 2PQ+2PR+2QR-P^2-Q^2-R^2 = 4 sin^2 (16 area^2, pq = 1)
                beta = ((P+Q)*S-4*R)/R**2
                vals[k] += (u1-u0)/2*np.sum(w*beta*np.sin(xi)**(d-2-2*a)*eval_gegenbauer(l, lam, c)/eval_gegenbauer(l, lam, 1.0))
        for j, tau in enumerate(taus): out[j] += 2*np.sum(WT*vals*np.cos(tau*T))
    return om*out/(2*np.pi)
taus = (0.3, 1.0, 2.5)
print('check of the quadrature: order 3 (a = 0), relative deviation from the closed form')
for d in (4, 7, 12): print('   d=%d:'%d, ' '.join('%.1e'%abs(v/b3(d, l, t)-1) for l in (0, 1, 2, 5) for v, t in zip(direct(d, l, taus, 0.), taus)))
print('multipliers of A^(3-s)B^(3), order s, divided by those of B^(3) (Proposition 3(ii) says: >= 1); l = 0,1,2,3,6; tau = 0.3, 1, 2.5')
for s, d in ((3.5, 4), (3.9, 4), (4.5, 6), (6.5, 12), (9.5, 11), (20.5, 30)):
    a = (s-3)/2; print(f'   s={s} d={d}: ', '  '.join('/'.join('%.3g'%(v/b3(d, l, t)) for v, t in zip(direct(d, l, taus, a), taus)) for l in (0, 1, 2, 3, 6)), flush=True)
