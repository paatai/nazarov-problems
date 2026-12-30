# Curated by Paata Ivanisvili
# Explicit odd test functions  phi'(x) = (1+a|x|)^(-k),  phi(x) = sign(x) (1-(1+a|x|)^(1-k)) / (a(k-1)),
# Gaussian ratio  R(p) = int|phi'|^p dgamma / int|phi|^p dgamma  (floating point; mpmath quadrature).
import mpmath as mp, sys
mp.mp.dps = 30
def R(p, a, k):
    g = lambda x: mp.exp(-x*x/2)
    num = mp.quad(lambda x: (1+a*x)**(-k*p)*g(x), [0, 1, 3, mp.inf])
    den = mp.quad(lambda x: ((1-(1+a*x)**(1-k))/(a*(k-1)))**p*g(x), [0, 1, 3, mp.inf])
    return num/den
if __name__ == '__main__':
    from scipy.optimize import minimize
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 1.115
    f = lambda z: float(R(p, mp.mpf(z[0]), mp.mpf(z[1])))
    r = minimize(f, [1.0, 9.0], method='Nelder-Mead', options=dict(xatol=1e-7, fatol=1e-12, maxiter=400))
    print('p=%.4f best (a,k)=(%.6f, %.6f) ratio=%.8f' % (p, r.x[0], r.x[1], r.fun))
