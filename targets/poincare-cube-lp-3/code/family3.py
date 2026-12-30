# Curated by Paata Ivanisvili
# Three-parameter odd test functions: phi'(x) = (1+a|x|)^(-k) (1+b|x|), 0 <= b <= k a (so 0 < phi' <= 1),
# phi(x) = (b/a)(1-(1+ax)^(2-k))/(a(k-2)) + (1-b/a)(1-(1+ax)^(1-k))/(a(k-1)) for x >= 0. Floating point (mpmath).
import mpmath as mp, sys
mp.mp.dps = 30
def R(p, a, k, b):
    g = lambda x: mp.exp(-x*x/2)
    phi = lambda x: (b/a)*(1-(1+a*x)**(2-k))/(a*(k-2)) + (1-b/a)*(1-(1+a*x)**(1-k))/(a*(k-1))
    num = mp.quad(lambda x: ((1+a*x)**(-k)*(1+b*x))**p*g(x), [0, 0.5, 1, 3, mp.inf])
    den = mp.quad(lambda x: phi(x)**p*g(x), [0, 0.5, 1, 3, mp.inf])
    return num/den
if __name__ == '__main__':
    from scipy.optimize import minimize
    p = float(sys.argv[1]) if len(sys.argv) > 1 else 1.1155
    def f(z):
        a, k, b = z
        if a <= 0 or k <= 3 or b < 0 or b > k*a: return 9.0
        return float(R(p, mp.mpf(a), mp.mpf(k), mp.mpf(b)))
    best = None
    for z0 in ([0.2683, 23.17, 0.0], [0.3, 30.0, 1.0], [0.5, 20.0, 3.0], [0.8, 15.0, 5.0]):
        r = minimize(f, z0, method='Nelder-Mead', options=dict(xatol=1e-9, fatol=1e-14, maxiter=1500))
        print('start %s -> (a,k,b) = (%.6f, %.5f, %.6f), ratio %.9f' % (z0, r.x[0], r.x[1], r.x[2], r.fun), flush=True)
