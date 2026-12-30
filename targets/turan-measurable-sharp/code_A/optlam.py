# Curated by Paata Ivanisvili
# For a fixed set E (union of intervals) and the point x = 0 maximize K_{Lambda,E}(0,0) over Lambda (n real frequencies).
# Compare with the best arithmetic progression (step d, d -> 0 allowed = polynomials).
import sys, numpy as np
from flint import acb, arb, acb_mat, ctx
from scipy.optimize import minimize, minimize_scalar
ctx.prec = 260

def K_and_grad(lam, ivs, grad=True):
    n = len(lam)
    L = [arb(float(v)) for v in lam]
    A = [arb(float(a)) for a, b in ivs]; B = [arb(float(b)) for a, b in ivs]
    G = acb_mat(n, n)
    H = acb_mat(n, n)  # H_ij = int_E t e^{i(l_j-l_i)t} dt
    for i in range(n):
        for j in range(i, n):
            d = L[j] - L[i]
            s = acb(0); h = acb(0)
            for a, b in zip(A, B):
                if i == j:
                    s += acb(b - a); h += acb((b * b - a * a) / 2)
                else:
                    ea = acb(0, d * a).exp(); eb = acb(0, d * b).exp()
                    s += (eb - ea) / acb(0, d)
                    h += (eb * b - ea * a) / acb(0, d) + (eb - ea) / (d * d)
            G[i, j] = s; H[i, j] = h
            if i != j:
                G[j, i] = s.conjugate(); H[j, i] = h.conjugate()
    c = G.solve(acb_mat(n, 1, [acb(1)] * n))
    K = sum((c[i, 0] for i in range(n)), acb(0)).real
    if not grad:
        return K
    g = []
    # dK/dlam_j = 2 Im [ c_j int_E t e^{i lam_j t} conj(p(t)) dt ],  int = sum_i conj(c_i) H_ij
    for j in range(n):
        s = acb(0)
        for i in range(n):
            s += c[i, 0].conjugate() * H[i, j]
        g.append(float((2 * (c[j, 0] * s).imag / K).mid()))
    return K, np.array(g)

def best(n, ivs, tries, seed, lmax):
    rng = np.random.default_rng(seed)
    N = n - 1
    def f(z):
        lam = np.array(z)
        try:
            K, g = K_and_grad(lam, ivs)
            v = float(K.log().mid())
        except Exception:
            return 1e3, np.zeros(n)
        if not np.isfinite(v):
            return 1e3, np.zeros(n)
        return -v / (2 * N), -g / (2 * N)
    res = []
    for t in range(tries):
        typ = rng.integers(0, 3)
        if typ == 0:
            z = np.sort(rng.uniform(0, lmax, size=n))
        elif typ == 1:
            z = np.arange(n) * rng.uniform(0.2, 2 * lmax / n) + rng.normal(size=n) * 0.1
        else:
            z = np.sort(rng.choice(rng.uniform(0, lmax, size=3), size=n) + rng.normal(size=n) * 0.3)
        r = minimize(f, z, jac=True, method='L-BFGS-B', options=dict(maxiter=200, ftol=1e-10, gtol=1e-7))
        lam = np.sort(r.x) - np.min(r.x)
        res.append((-r.fun, lam))
    res.sort(key=lambda q: -q[0])
    return res

def bestAP(n, ivs, dmax, m=400):
    N = n - 1
    ds = np.linspace(1e-2, dmax, m)
    vals = []
    for d in ds:
        K = K_and_grad(np.arange(n) * d, ivs, grad=False)
        vals.append(float(K.log().mid()) / (2 * N))
    i = int(np.argmax(vals))
    lo, hi = ds[max(i - 1, 0)], ds[min(i + 1, m - 1)]
    r = minimize_scalar(lambda d: -float(K_and_grad(np.arange(n) * d, ivs, grad=False).log().mid()) / (2 * N), bounds=(lo, hi), method='bounded')
    return vals[0], -r.fun, r.x

if __name__ == '__main__':
    n = int(sys.argv[1]); tries = int(sys.argv[2]); seed = int(sys.argv[3])
    sets = [
        [(0.4, 0.5), (0.9, 1.0)],
        [(0.3, 0.5), (0.8, 1.0)],
        [(0.2, 0.3), (0.6, 0.7), (0.9, 1.0)],
        [(0.1, 0.3), (0.5, 0.7), (0.9, 1.0)],
        [(0.5, 0.55), (0.8, 1.0)],
        [(0.5, 0.7), (0.95, 1.0)],
        [(-1.0, -0.8), (0.5, 0.7)],
        [(0.05, 0.45), (0.55, 1.0)],
    ]
    for ivs in sets:
        pol, ap, d = bestAP(n, ivs, 40.0)
        res = best(n, ivs, tries, seed, 12.0 * n)
        print('n', n, 'E', ivs, 'poly %.5f  bestAP %.5f (step %.4f)' % (pol, ap, d))
        for v, lam in res[:3]:
            print('    opt %.5f' % v, np.round(lam, 3))
        sys.stdout.flush()
