"""(2.1) g(x+y)+g(x-y)-2g(x) <= kappa|y|^2 on R and on C, (2.2) equality -|y|^2 for |x|,|y|<=1; continuity, range and end value of phi."""
from common import *
from scipy.optimize import minimize
rng = np.random.default_rng(1)
for c in (1.0, .5, .1, .02):
    kap, rho = consts(c)
    e = 1e-9; cont = max(abs(phi(2+e, c)-phi(2-e, c)), abs(phi(rho+e, c)-phi(rho-e, c)))
    print('c=%.2f kappa=%.5f rho=%.1f: phi(2)=%.6f, phi(rho)+rho=%.1e, jumps %.0e, min/max on a grid: %.6f %.6f' % (c, kap, rho, phi(2., c), phi(rho*(1-1e-15), c)+rho, cont, phi(np.linspace(0, 2*rho, 200001), c).min(), phi(np.linspace(0, 2*rho, 200001), c).max()))
    for name, cplx in (('R', 0), ('C', 1)):
        def ratio(p):
            x = p[0]+1j*cplx*p[1]; y = p[2]+1j*cplx*p[3]
            return (g(x+y, c)+g(x-y, c)-2*g(x, c))/abs(y)**2
        n = 400000; R = np.concatenate([rng.uniform(0, 1.3*rho, n//2), rng.choice([0, 1, 2, rho], n//2)+rng.normal(0, .3, n//2)]); th = rng.uniform(0, 2*np.pi, n)
        x = R*(np.exp(1j*th) if cplx else np.sign(np.cos(th))); L = 10**rng.uniform(-2, np.log10(2*rho), n); th = rng.uniform(0, 2*np.pi, n)
        y = L*(np.exp(1j*th) if cplx else np.sign(np.cos(th))); q = (g(x+y, c)+g(x-y, c)-2*g(x, c))/np.abs(y)**2
        best = q.max()
        for i in np.argsort(-q)[:12]:
            r = minimize(lambda p: -ratio(p) if abs(p[2]+1j*cplx*p[3]) > 1e-3 else 0, [x[i].real, x[i].imag, y[i].real, y[i].imag], method='Nelder-Mead', options=dict(xatol=1e-10, fatol=1e-13, maxiter=4000)); best = max(best, -r.fun)
        W = 0                                # the largest ratios again with 60 digits
        for i in np.argsort(-q)[:400]:
            X, Y, C = mp.mpmathify(complex(x[i])), mp.mpmathify(complex(y[i])), mp.mpf(c); W = max(W, (phi_mp(abs(X+Y), C)+phi_mp(abs(X-Y), C)-2*phi_mp(abs(X), C))/abs(Y)**2/(C*C/8))
        x = rng.uniform(0, 1, n)**.5*(np.exp(2j*np.pi*rng.uniform(size=n)) if cplx else rng.choice([-1, 1], n)); y = rng.uniform(0, 1, n)**.5*(np.exp(2j*np.pi*rng.uniform(size=n)) if cplx else rng.choice([-1, 1], n))
        print('   E=%s: sup of the second difference / |y|^2 = %.8f = kappa*(1%+.1e); in 60 digits: kappa*(1%+.1e);  (2.2): max error %.1e' % (name, best, best/kap-1, W-1, np.abs(g(x+y, c)+g(x-y, c)-2*g(x, c)+np.abs(y)**2).max()))
