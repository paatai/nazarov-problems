# Curated by Paata Ivanisvili
"""[A], fix F1: nu = t_+^sigma dt with the kernel K(t)=sign(t)|t|^(-1-beta) (the measure (x_1)_+^sigma H^(d-1) on a hyperplane, after integration over
d-2 variables).  The pairing l(g) = (1/2) iint K(t-u)(g(u)-g(t)) dnu dnu for a Lipschitz g with g(0) != 0 and int g dnu = 0; zero is expected exactly
for sigma=(1+beta)/2.  The scale is given by the same double integral with absolute values."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np
def l(b, s):
    """same pairing on a graded grid with the far part in closed form after the use of int g dnu = 0"""
    n = 4000; x = (np.arange(n)+.5)/n*2.; h = 2./n; ds = x**s*h
    h1 = np.maximum(0, 1-x); h2 = np.maximum(0, 1-np.abs(x-1.5)/.5); c = np.sum(h1*ds)/np.sum(h2*ds); g = h1-c*h2
    D = x[:, None]-x[None, :]; np.fill_diagonal(D, 1.)
    K = np.sign(D)*np.abs(D)**(-1-b)*(g[None, :]-g[:, None]); np.fill_diagonal(K, 0.)
    near = .5*ds@K@ds; sc = .5*ds@np.abs(K)@ds
    e = np.log(2.)+(np.arange(20000)+.5)/20000*(np.log(1e8)-np.log(2.)); t = np.exp(e); dt = t*(np.log(1e8)-np.log(2.))/20000
    far = sum(np.sum(t[k:k+500]**s*dt[k:k+500]*(((t[k:k+500, None]-x[None, :])**(-1-b)-t[k:k+500, None]**(-1-b))@(g*ds))) for k in range(0, 20000, 500))
    return near+far, sc
print("beta sigma-(1+beta)/2 | pairing | scale")
for b in (.3, .6):
    for d in (-.2, -.1, 0., .1, .2):
        s = (1+b)/2+d
        if s < 1+b-1e-9:
            v, sc = l(b, s); print("%.1f %+.1f | %+.5f | %.3f" % (b, d, v, sc), flush=True)
