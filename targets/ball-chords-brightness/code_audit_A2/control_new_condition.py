# Curated by Paata Ivanisvili
# Hostile audit A2: is the new condition a(1+x)^{-n/2} >= D (that is h_K >= min rho_K at N(theta)) really needed by the method?  Minimum over (a,x) of (Phi-2)/(upper bound of 2 varrho - 2)
# with the condition and with only a >= D = exp(-n c_n eta), floating point, eta in (0,n/(n+1)].  A value > 1 means contradiction, i.e. K is a ball.  c_n for n>=6 by quadrature.
import numpy as np
from scipy.integrate import quad
print('Curated by Paata Ivanisvili\n')
def c(n): return n*quad(lambda t: quad(lambda s: (np.sin(s)/np.sin(t))**(n-1), 0, t)[0], 1e-9, np.pi/2)[0]
for n in (2, 3, 4, 5, 6, 7):
    cn = c(n); best = {True: (9, 0, 0, 0), False: (9, 0, 0, 0)}
    for eta in np.r_[.001, .01, np.linspace(.03, n/(n+1), 90)]:
        D = np.exp(-n*cn*eta); a = np.exp(np.linspace(-n*cn*eta, 0, 700))[:, None]*(1-1e-12); xm = D**(-2/n)-1; x = np.concatenate([[0], np.geomspace(1e-9, 30*xm+1, 900)])[None]; q = 1-eta; b = 2-a; k = a/b; t = 1+k*k*x; A = 2-b*t**(-n/2); W = 1+(n+1)/n*k*x-q*a/2*(1+(n+1)/n*x)
        P = np.where((A < 1) & (W > 0), A/q**n+b**(n+1)*t**((n+2)/2)/(2*np.abs(W))**n, np.inf); ub = eta*np.log(2-np.exp(-n*eta))
        for new in (True, False):
            r = np.where(a*(1+x)**(-n/2) >= D*(1-1e-12), P, np.inf) if new else P; i, j = np.unravel_index(r.argmin(), r.shape); v = (r[i, j]-2)/ub
            if v < best[new][0]: best[new] = (v, eta, a[i, 0], x[0, j])
    print('d=%d: with the new condition min quotient %.3f (eta=%.3f, a=%.3f, x=%.3g);  without it %.3f (eta=%.3f, a=%.3f, x=%.3g)' % ((n+1,)+best[True]+best[False]))
