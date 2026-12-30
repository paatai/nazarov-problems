# Curated by Paata Ivanisvili
# (CVX-M) for K = 3, alpha < 1, including active constraint u >= 0: global maximum by grid on the sphere octant + L-BFGS refinement; second differences of M.
import numpy as np, time, sys
from scipy.optimize import minimize
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0); np.set_printoptions(precision=4, suppress=True, linewidth=170)
G = 40; th = np.linspace(0, np.pi/2, G+1); A1, A2 = np.meshgrid(th, th); GU = np.stack([np.cos(A1).ravel(), (np.sin(A1)*np.cos(A2)).ravel(), (np.sin(A1)*np.sin(A2)).ravel()])
def M(w, V, f, s, a, extra=None):
    PP = V @ np.diag(np.exp(-s*w)) @ V.T; U = PP @ GU; Z = PP @ (f[:, None]*np.maximum(U, 0)**a); val = np.log((Z*Z).sum(0))/2; idx = np.argsort(-val)[:200]; starts = []
    for i in idx:
        if all(np.abs(GU[:, i]-x).max() > .15 for x in starts): starts.append(GU[:, i])
        if len(starts) >= 4: break
    if extra is not None: starts.append(extra)
    def fun(y): u = y*y; U = PP @ u+1e-300; W = U**a; g = PP @ (W*f); nu = u @ u; ng = g @ g; h = PP @ (g/ng); return -(.5*np.log(ng)-a/2*np.log(nu)), -(PP @ (a*W/U*f*h)-a*u/nu)*2*y
    b = (9, None)
    for x in starts:
        o = minimize(fun, np.sqrt(np.maximum(x, 0))+1e-4, jac=True, method='L-BFGS-B', options=dict(ftol=1e-16, gtol=1e-11, maxiter=500))
        if o.fun < b[0]: b = (o.fun, o.x**2/np.linalg.norm(o.x**2))
    return -b[0]+(1-a)/2*np.log(3)*0, b[1]
if __name__ == '__main__':
    t0 = time.time(); res = {}
    while time.time()-t0 < 240:
        c = np.exp(rng.normal(size=3)*2); L = np.array([[c[0]+c[1], -c[0], -c[1]], [-c[0], c[0]+c[2], -c[2]], [-c[1], -c[2], c[1]+c[2]]]); w, V = np.linalg.eigh(L); L /= w[-1]; w /= w[-1]; w[0] = 0; f = rng.normal(size=3); a = float(rng.choice([.3, .6, .9])); s = np.exp(rng.uniform(-2.5, 1.3)); d = .03*s
        m0, u0 = M(w, V, f, s, a)
        act = u0.min() < 1e-5
        if not act and rng.random() < .8: continue
        m1, m2 = M(w, V, f, s-d, a, u0)[0], M(w, V, f, s+d, a, u0)[0]; D = (m1+m2-2*m0)/d**2; k = (a, act); r = res.setdefault(k, [0, 0, 9, None]); r[0] += 1; r[1] += D < -1e-6
        if D < r[2]: r[2] = D; r[3] = (round(s, 3), u0, f, c)
    for k in sorted(res): print('alpha', k[0], 'active' if k[1] else 'interior', 'cases', res[k][0], 'negative', res[k][1], 'min second derivative', f'{res[k][2]:+.5f}', res[k][3], flush=True)
