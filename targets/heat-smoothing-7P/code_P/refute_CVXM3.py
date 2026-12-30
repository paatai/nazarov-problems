# Curated by Paata Ivanisvili
# Refutation of (CVX-M) in 1D Gauss space: f = cos(xi x) - (its Hermite part of level < d), even d; trapezoidal rule (integrands are entire and Gaussian).
# M_f(T) >= log [ E f (P_T u)^al / ||f||_p ] for u = c cosh(beta x), ||u||_2 = 1; convexity would force M_f(T) <= -d T.
import numpy as np
x = np.linspace(-40, 40, 160001); h = x[1]-x[0]; lw = -x*x/2-.5*np.log(2*np.pi)+np.log(h)
def run(d, th, T, p, betas):
    al = 1-2/p; xi = np.sqrt(d/th); low = np.zeros_like(x); a = np.ones_like(x); b = x.copy(); lc = -xi**2/2; low += np.exp(lc)*a; sg = 1
    ls = 0.
    for k in range(1, d):
        ls += .5*np.log(k)
        if k % 2 == 0: low += (-1)**(k//2)*np.exp(lc+k*np.log(xi)-ls)*b
        a, b = b, (x*b-np.sqrt(k)*a)/np.sqrt(k+1)
    f = np.cos(xi*x)-low; nrm = np.sum(np.exp(lw+p*np.log(np.abs(f)+1e-300)))**(1/p); e = np.exp(-T); best = (-1e9, 0)
    for be in betas:
        lc1 = .5*np.log(2)-.5*np.log1p(np.exp(-2*be*be))-be*be+be*be*(1-e*e)/2; lW = lc1+np.logaddexp(e*be*x, -e*be*x)-np.log(2)
        v = abs(np.sum(f*np.exp(lw+al*lW)))/nrm
        if v > 0 and np.log(v) > best[0]: best = (np.log(v), be)
    return best, nrm
if __name__ == '__main__':
    for p in (4., 3., 2.5, 6.):
        for d in (10, 16, 24, 40, 60):
            for T in (.5, .8, 1.2):
                r = max(((run(d, th, T, p, np.arange(1.5, 8, .25)), th) for th in (.15, .2, .25, .3, .35, .4, .5)), key=lambda z: z[0][0][0])
                (L, be), n = r[0]; print(f'p={p} d={d} T={T}: lower bound for M_f(T) = {L:8.3f}  (xi^2=d/{r[1]}, beta={be}, ||f||_p={n:.3f});  -dT = {-d*T:7.2f}', ' VIOLATION' if L > -d*T else '', flush=True)
