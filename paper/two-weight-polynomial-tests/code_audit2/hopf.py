# Curated by Paata Ivanisvili
# Corollary 1.5: the construction of the zero of order one (Hopf's lemma), started at singular zeros. Evidence only.
import sympy as sp, numpy as np
from scipy.optimize import minimize
rng = np.random.default_rng(1)
x = sp.symbols('x1:5')
r2 = lambda n: sum(t**2 for t in x[:n])
Ys = {'x1x2x3 (n=3), start at e1': (3, x[0]*x[1]*x[2], [1, 0, 0]),
      'x1x2(x1^2-x2^2) (n=3), start at e3': (3, x[0]*x[1]*(x[0]**2-x[1]**2), [0, 0, 1]),
      'Re(x1+ix2)^5 (n=4), start at e3': (4, sp.expand(sp.re(sp.expand((x[0]+sp.I*x[1])**5, complex=False))).subs({}), [0, 0, 1, 0])}
Ys['Re(x1+ix2)^5 (n=4), start at e3'] = (4, x[0]**5-10*x[0]**3*x[1]**2+5*x[0]*x[1]**4, [0, 0, 1, 0])
for name, (n, Y, zeta) in Ys.items():
    v = x[:n]; assert sp.expand(sum(sp.diff(Y, t, 2) for t in v)) == 0
    f = sp.lambdify(v, Y); g = sp.lambdify(v, [sp.diff(Y, t) for t in v]); m = sp.Poly(Y, *v).total_degree(); zeta = np.array(zeta, float); slopes = []
    for _ in range(20):
        while True:
            z = zeta+rng.normal(size=n)*.08
            if f(*z) > 1e-12 and np.linalg.norm(z-zeta) < .25: break
        best = None                                               # nearest zero of Y to z
        for _ in range(30):
            o = minimize(lambda p: np.sum((p-z)**2), z+rng.normal(size=n)*.1, constraints={'type': 'eq', 'fun': lambda p: 1e3*f(*p)}, method='SLSQP', options={'ftol': 1e-15, 'maxiter': 400})
            if abs(f(*o.x)) < 1e-11 and (best is None or o.fun < best.fun): best = o
        x0 = best.x; G = np.array(g(*x0), float); assert np.linalg.norm(x0) > .5 and np.linalg.norm(G) > 0
        th = x0/np.linalg.norm(x0); e = G-(G @ th)*th; e /= np.linalg.norm(e); t = np.array([1e-3, 1e-4])
        w = np.array([abs(f(*(np.cos(s)*th+np.sin(s)*e))) for s in t]); slopes.append(np.log(w[0]/w[1])/np.log(10))
    print(f"{name}: degree {m}, order of the zero found: {min(slopes):.4f} .. {max(slopes):.4f}")
