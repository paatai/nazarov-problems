# Curated by Paata Ivanisvili
# Illustration of Proposition 4 of constructor_A3.md with UNRELATED random profiles a_t, b_t at every scale and the absolute value inside the
# integral over t: J(mu) = int_{delta e^mu}^infty |E_{a_t,b_t}(t, t e^{-mu})| dt/t. Claim: J(mu) <= C (1+mu)^2 e^{-mu} Q.
# (1) self-similar measure of dimension s = 1.5 in the plane (five generations, asymmetric); (2) the unit sphere in R^3, s = 2 (one-dimensional
# integrals), where E(t,t') is of the exact order t t'. Numerical evidence only: few scales, nothing about large mu.
import numpy as np
rng = np.random.default_rng(11); bump = lambda x: np.where((x > .5) & (x < 2), np.exp(-1/np.maximum(1-(np.log(np.maximum(x, 1e-300))/np.log(2))**2, 1e-12)), 0)
def prof(): k, f = 3*rng.random(), 2*np.pi*rng.random(); return lambda x: bump(x)*np.cos(k*np.log(np.maximum(x, 1e-300))+f)
s, G = 1.5, 5; r = 4**(-1/s); pts = np.zeros((1, 2)); side = 1.0; cor = np.array([[0, 0], [1, 0], [0, 1], [1, 1.]])
for g in range(G): c = cor*(1-r)*side*(1-0.12*rng.random((4, 2))); pts = (pts[:, None, :]+c[None]).reshape(-1, 2); side *= r
N = len(pts); nu = np.full(N, 1/N); delta = 2*side; D = pts[:, None]-pts[None]; rr = np.hypot(D[..., 0], D[..., 1]); np.fill_diagonal(rr, 1e9); z = (D[..., 0]+1j*D[..., 1])/rr
Lam = max((rr < q).sum(1).max()/N/q**s for q in delta*2.0**np.arange(8)); Q = np.sum(np.abs((np.where(rr > delta, rr**-s, 0)*z)@nu)**2*nu)+Lam**2
h = np.log(2)/4; ts = delta*np.exp(h*np.arange(40)); ts = ts[ts < 8]
for n in (1, 3):
    zn = z**n; T = [[(t**-s*prof()(rr/t)*zn)@nu for _ in range(6)] for t in ts]            # six random profiles at every scale
    print('(1) n=%d:  mu, J/Q averaged over 36 pairs of profile families, J e^mu/((1+mu)^2 Q), the same with |T_a||T_b| instead of E' % n)
    for j in range(0, len(ts)-3, 3):
        mu = j*h; J = A = 0
        for i in range(j, len(ts)):
            for a in T[i]:
                for b in T[i-j]: J += h*abs(np.sum((a*b.conj()).real*nu))/36; A += h*np.sum(np.abs(a)*np.abs(b)*nu)/36
        print('     %.2f  %.2e  %.2e  %.2e' % (mu, J/Q, J/Q*np.exp(mu)/(1+mu)**2, A/Q))
# (2) sphere: for y at distance q from x, (x-y).x/q = q/2, dsigma = 2 pi q dq, q in (0,2); only the normal component of T survives, value P_n(q/2)
q, w = np.polynomial.legendre.leggauss(4000); q = q+1
for n in (1, 3):
    P = np.polynomial.legendre.legval(q/2, [0]*n+[1]); dl = .001; tt = dl*np.exp(np.log(2)/4*np.arange(60)); tt = tt[tt < 4.1]
    Tt = np.array([[np.sum(w*2*np.pi*q*t**-2*prof()(q/t)*P) for _ in range(6)] for t in tt])
    out = []
    for j in range(0, len(tt)-4, 6):
        mu = j*np.log(2)/4; J = np.log(2)/4*sum(np.mean(np.abs(np.outer(Tt[i], Tt[i-j]))) for i in range(j, len(tt))); out.append('%.2f: %.3f' % (mu, J*np.exp(mu)))
    print('(2) sphere, n=%d: mu: J(mu) e^mu (not divided by (1+mu)^2)  ' % n, '  '.join(out))
