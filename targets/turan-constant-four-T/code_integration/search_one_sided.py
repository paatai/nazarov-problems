# Curated by Paata Ivanisvili
# Local search for large values of D_E(p;0)/m - log(4/|E|), sums of order m = 2..6, spread S in [0, 12 m]; evidence only.
import numpy as np, sys
from scipy.optimize import minimize

rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
def nodes(E, N=600):
    a = np.array([e[0] for e in E]); b = np.array([e[1] for e in E]); d = (b-a).sum()
    y = np.cos((np.arange(N)+.5)*np.pi/N); X = []; W = []
    for yy in y:
        r = np.sort(np.roots((yy-1)*np.poly(a)-(yy+1)*np.poly(b)).real)
        T = np.array([np.prod((x-a)/(x-b)) for x in r]); dT = np.array([t*np.sum(1/(x-a)-1/(x-b)) for x, t in zip(r, T)])
        X += list(r); W += list(2/(d*(-2*dT/(T-1)**2))/N)
    return np.array(X), np.array(W), d
def val(v, m, X, W, smax):
    lam = np.concatenate([[0.], np.cumsum(np.abs(v[:m]))]); S = lam[-1]
    pen = 10*max(0, S/(smax*m)-1)
    c = v[m:2*m+1]+1j*v[2*m+1:]
    p0 = abs(c.sum()); q = np.abs(np.exp(1j*np.outer(X, lam)) @ c)
    if p0 < 1e-12: return 50.
    return -(np.log(p0)-np.sum(W*np.log(q+1e-14)))/m+pen
Es = [[(0.,1.)], [(.5,1.)], [(0.,.25),(.75,1.)], [(.25,.5),(.75,1.)], [(.1,.4),(.6,.9)], [(.02,.35),(.5,.6),(.8,1.)], [(.3,1.)], [(.0,.1),(.2,1.)]]
worst = -9
for E in Es:
    X, W, d = nodes(E); L = np.log(4/d); bst = (-9,)
    for m in (2, 3, 4, 6):
        for tr in range(6):
            smax = rng.choice([1., 3., 6., 12.])
            gaps = rng.exponential(1., m)*rng.uniform(.1, 1)*smax; tz = rng.uniform(0, 1, m)
            lam = np.concatenate([[0.], np.cumsum(gaps)])
            # start: function with m zeros in E
            z = rng.choice(X, m); A = np.exp(1j*np.outer(z, lam)); u, s, vh = np.linalg.svd(A); c = vh[-1].conj()
            v0 = np.concatenate([gaps, c.real, c.imag])
            r = minimize(val, v0, args=(m, X, W, smax), method='Powell', options={'maxiter': 6, 'maxfev': 2500})
            f = -r.fun-L
            if f > bst[0]: bst = (f, m, np.sum(np.abs(r.x[:m]))/m)
    print(E, 'best D/m - log(4/|E|) = %.4f, m = %d, S/m = %.2f' % bst, flush=True)
