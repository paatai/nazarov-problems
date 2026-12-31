# Curated by Paata Ivanisvili
# Levels of all components of a finite union (Chebyshev collocation), and the largest total gap G of failing-type arrangements to the right of J (floating point exploration).
import numpy as np, sys
from scipy.optimize import minimize
def ulev(iv, n=16):
    N = len(iv); iv = np.asarray(iv, float); c = iv.mean(1); h = (iv[:, 1]-iv[:, 0])/2; th = (np.arange(n)+.5)*np.pi/n; s = np.cos(th); j = np.arange(n)
    U = np.sin((j[None]+1)*th[:, None])/np.sin(th)[:, None]; X = (c[:, None, None]+h[:, None, None]*s[None, :, None]-c[None, None, :])/h[None, None, :]
    A = np.zeros((N, n, N, n))
    for i in range(N): A[i, :, i, :] = (j+1)*U/h[i]
    for i in range(N):
        for k in range(N):
            if i != k:
                x = X[i, :, k]; ax = np.abs(x); q = np.sqrt(ax*ax-1); A[i, :, k, :] = -(j+1)*(1/(ax+q))[:, None]**(j+1)/q[:, None]*np.where(x < 0, -1., 1.)[:, None]**j/h[k]
    co = np.linalg.solve(A.reshape(N*n, N*n), np.ones(N*n)).reshape(N, n); t = (np.arange(60)+.5)*np.pi/60; S = np.sin((j[None]+1)*t[:, None])
    u = co @ S.T; r = []
    for i in range(N):
        k = int(np.argmax(u[i])); 
        if 0 < k < 59: a, b, cc = u[i, k-1:k+2]; d = a-2*b+cc; r.append(b-(a-cc)**2/(8*d) if d != 0 else b)
        else: r.append(u[i, k])
    return 2*np.array(r)
def arrange(k, g):              # J of mass 1-sum(k), then gaps g_i and components k_i to the right
    x = 0.; iv = [(-(1-sum(k)), 0.)]
    for a, b in zip(g, k): iv.append((x+a, x+a+b)); x += a+b
    return iv
def supG(mu, n, lam, tries=6, seed=0):
    rng = np.random.default_rng(seed); best = (0, None)
    def unpack(p): f = np.exp(p[:n]); return mu*f/f.sum(), np.exp(p[n:])
    def cons(p):
        k, g = unpack(p); w = ulev(arrange(k, g))[1:]; return np.array([w[i:].max()-lam*(g[i:].sum()+k[i:].sum()) for i in range(n)])*20
    for _ in range(tries):
        p0 = np.concatenate([-np.arange(n)*rng.uniform(.3, 2, n), np.log(mu*rng.uniform(.3, 1.5, n)/n)])
        try: r = minimize(lambda p: -unpack(p)[1].sum()*20, p0, constraints=[{'type': 'ineq', 'fun': cons}], method='SLSQP', options={'maxiter': 150, 'ftol': 1e-8})
        except Exception: continue
        if cons(r.x).min() > -2e-4 and -r.fun/20 > best[0]: best = (-r.fun/20, unpack(r.x))
    return best
if __name__ == '__main__':
    lam = .89/1.08
    for mu in [.005, .015, .03, .045, .06, .1, .15]:
        print('mu', mu, [(n, round(float(supG(mu, n, lam)[0]), 5)) for n in (1, 2, 3)], flush=True)
    b = supG(.045, 3, lam); print('best n=3 at .045: masses', np.round(b[1][0], 5), 'gaps', np.round(b[1][1], 5))
