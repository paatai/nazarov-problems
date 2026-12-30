# Curated by Paata Ivanisvili
# Tests of the verifier: (a) J formula against quadrature, (b) (6.5) and the bound at random points for one certificate, (c) spoiled certificates must be rejected.
import numpy as np, ctypes, gen_T6 as G
rng = np.random.default_rng(5)
def phi(F, E, m):
    m = np.asarray(m, float); L = 20.; p = np.interp(np.minimum(np.abs(m), L), G.AL, F / 2**30); q = np.interp(np.minimum(np.abs(m), L), G.BE, E / 2**30)
    s = np.maximum(1, np.abs(m) / L); return np.where(m >= 0, p, q) * s
x, w = np.polynomial.legendre.leggauss(400000 // 400)
def Jq(F, E, tau, pieces=2000):
    ed = np.linspace(-np.pi/2, np.pi/2, pieces + 1); y, v = np.polynomial.legendre.leggauss(12); th = (ed[:-1, None] + ed[1:, None])/2 + (ed[1] - ed[0])/2*y; c = np.cos(th)
    return .25*np.sum(phi(F, E, tau + np.sqrt(1 - tau*tau)*np.tan(th))*c*v)*(ed[1] - ed[0])/2
for a in ((10, 10000, 10200, 11123000, 11126000), (11, 60000, 61000, 10300000, 10330000)):
    d, T0, T1, Z0, Z1 = a; n = d - 1; a_, ex, F, E, C = G.work(a); Cc = C/2**30; c = (d - 2)/n*Z0/1e7; th = G.theta(d)
    nod = np.concatenate([E[:0:-1], F])/2**30; taus = np.linspace(-T1/1e5, 1, 41); J1 = G.Jrows(taus) @ nod; J2 = np.array([Jq(F, E, t) for t in taus]); print(a, 'excess %.3e' % ex, 'max |J formula - quadrature| = %.1e' % np.abs(J1 - J2).max())
    tt = np.linspace(-T1/1e5, 1, 20001); mn = (G.Jrows(tt) @ nod - Cc*tt).min() + T0/1e5/(2*n) - Z1/1e7/(1 - th); print('   min over 20001 tau of the excess %.4e (must be >= the proved excess)' % mn)
    al = np.exp(rng.uniform(np.log(1e-3), np.log(300), 4000000)); be = np.exp(rng.uniform(np.log(1e-3), np.log(300), 4000000))
    g = ((al + be)*(np.maximum(al, c + be/n) + (1 - 1/n)*be) - be*phi(F, E, al) - al*phi(F, E, -be))/(al + be); print('   min of (6.5) at 4e6 random points %.2e' % g.min())
    chk = lambda F, E, C, Z0=Z0, Z1=Z1: G.lib.check(d, *map(ctypes.c_longlong, (T0, T1, Z0, Z1)), G.ptr(F), G.ptr(E), ctypes.c_longlong(C))
    rej = 0; tot = 0
    for k in range(0, G.NA):
        F2 = F.copy(); F2[k] += 2**30//200; E2 = E.copy(); E2[0] = F2[0]; r = chk(F2, E2, C); al2 = al; g2 = ((al + be)*(np.maximum(al, c + be/n) + (1 - 1/n)*be) - be*phi(F2, E2, al) - al*phi(F2, E2, -be))/(al + be)
        tot += 1; rej += r < 0
        if g2.min() < 0 and r > 0: print('   UNSOUND at', k)
    print('   phi(alpha_k) raised by 0.005: rejected %d of %d, never accepted when a random point violates (6.5)' % (rej, tot))
    print('   target raised (Z1 + 20000):', chk(F, E, C, Z0, Z1 + 20000), ' zeta lowered (Z0 - 100000):', chk(F, E, C, Z0 - 100000, Z1), flush=True)
