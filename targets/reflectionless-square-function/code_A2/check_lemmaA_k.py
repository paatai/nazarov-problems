# Curated by Paata Ivanisvili
# Lemma A for k-planes (constructor_A2.md, 2.1): the two partial integrals of k_t(y,z)=chi_t(y)[chi_t(y-z)-chi_{2t}(z)] over a k-plane L, compared with the closed formulas.
import numpy as np
rng = np.random.default_rng(3)
def chi(v, t, k): return (4*np.pi*t)**(-k/2)*np.exp(-np.sum(v**2, axis=-1)/(4*t))
for (k, d) in [(2, 3), (3, 5), (4, 6)]:
    t = 0.7
    pts, w = np.polynomial.hermite.hermgauss(24)
    grid = np.stack(np.meshgrid(*[pts]*k, indexing='ij'), -1).reshape(-1, k); gw = np.prod(np.stack(np.meshgrid(*[w]*k, indexing='ij'), -1).reshape(-1, k), axis=1)
    sc = np.sqrt(8*t)
    L = np.zeros((len(grid), d)); L[:, :k] = grid*sc
    ex = np.exp(np.sum(grid**2, axis=1))*sc**k*gw      # weights for int over L of a function g: sum ex*g(L)
    for _ in range(3):
        y = rng.normal(size=d); z = rng.normal(size=d)
        a = np.sum(ex*chi(y, t, k)*(chi(y-L, t, k)-chi(L, 2*t, k)))
        A = chi(y, t, k)*(np.exp(-np.sum(y[k:]**2)/(4*t))-1)
        b = np.sum(ex*chi(L, t, k)*(chi(L-z, t, k)-chi(z, 2*t, k)))
        B = (8*np.pi*t)**(-k/2)*np.exp(-np.sum(z[:k]**2)/(8*t))*(np.exp(-np.sum(z[k:]**2)/(4*t))-np.exp(-np.sum(z[k:]**2)/(8*t)))
        print('k=%d d=%d  dz-integral %.10f vs %.10f   dy-integral %.10f vs %.10f' % (k, d, a, A, b, B))
