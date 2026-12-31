# Curated by Paata Ivanisvili
# N213, line Q: numerical check of the counterexample to the general conjecture (all reversible chains).
# Biased walk on {0,...,M}, up q/(q+1), down 1/(q+1), reflected at both ends, pi(k) = q^k. Spec[d,oo) = span of the eigenvectors with eigenvalue >= d.
# Prints min over f in Spec[d,oo) of  A = E f_p N f/(d E|f|^p)  and of  B = (E f_p N f + C E|f|^{p/2} N |f|^{p/2})/(d E|f|^p), C = 2(p-1)(p-2)/p^2 (constant of the common order).
# Coordinates v = pi^{1/p} f (then E|f|^p = sum |v|^p). Null space of the low modes by QR with 80+ digits. usage: biasedwalk.py q p theta0 M1,M2,...   (d = 1 - 2 sqrt(q)/(q+1) cos(theta0))
import numpy as np, sys, mpmath as mp
from scipy.optimize import minimize
q, p, th0 = [float(x) for x in sys.argv[1:4]]; Ms = [int(x) for x in sys.argv[4].split(',')]; C = 2 * (p - 1) * (p - 2) / p**2; rng = np.random.default_rng(0)
s = 2 * np.sqrt(q) / (q + 1); d = 1 - s * np.cos(th0); lp = 1 - (q**(1 / p) + q**(1 - 1 / p)) / (q + 1)
print("q %g p %g: L2 spectrum [%.4f, %.4f], d = %.4f, predicted limit of A: %.4f, of B (positive test function): <= %.4f" % (q, p, 1 - s, 1 + s, d, lp / d, (lp + C * (1 - s)) / d), flush=True)
for M in Ms:
    mp.mp.dps = int(40 + M * np.log10(q) * .5); n = M + 1; Q = mp.mpf(q); low = [j for j in range(1, n) if 1 - s * np.cos(np.pi * j / n) < d]
    W = mp.matrix(n, len(low) + 1)
    for k in range(n):
        g = Q**(k * (mp.mpf(1) / 2 - 1 / mp.mpf(p))); W[k, 0] = g * Q**(mp.mpf(k) / 2)
        for i, j in enumerate(low):
            t = mp.pi * j / n; W[k, i + 1] = g * (mp.sqrt(Q) * mp.sin((k + 1) * t) - mp.sin(k * t))
    for i in range(len(low) + 1):
        c = mp.norm(W[:, i]); 
        for k in range(n): W[k, i] /= c
    # Gram-Schmidt twice in high precision, then complete by projecting the unit vectors
    cols = [[W[k, i] for k in range(n)] for i in range(len(low) + 1)]; O = []
    def orth(v):
        for _ in range(2):
            for o in O:
                c = mp.fdot(o, v); v = [a - c * b for a, b in zip(v, o)]
        return v
    for v in cols: v = orth(v); c = mp.sqrt(mp.fdot(v, v)); O.append([a / c for a in v])
    Om = np.array([[float(a) for a in o] for o in O]); P = np.eye(n) - Om.T @ Om; w, V = np.linalg.eigh(P); B = V[:, w > .5]
    a = np.ones(n); a[0] = q / (q + 1); a[M] = 1 / (q + 1); up = q / (q + 1) * q**(-1 / p); dn = q**(1 / p) / (q + 1); h = np.sqrt(q) / (q + 1)
    Np = np.diag(a) - np.diag(np.full(M, up), 1) - np.diag(np.full(M, dn), -1); N2 = np.diag(a) - np.diag(np.full(M, h), 1) - np.diag(np.full(M, h), -1)
    def ob(c, U):
        v = B @ c; av = abs(v) + 1e-300; S = (av**p).sum(); vp = av**(p - 2) * v; Nv = Np @ v; E = vp @ Nv; gE = (p - 1) * av**(p - 2) * Nv + Np.T @ vp
        if U: H = av**(p / 2); NH = N2 @ H; E = E + C * (H @ NH); gE = gE + C * 2 * NH * (p / 2) * av**(p / 2 - 1) * np.sign(v)
        return E / S / d, B.T @ (gE / S - E / S**2 * p * vp) / d
    res = []
    for U in (0, 1):
        best = 9e9
        for i in range(8):
            k = np.arange(n); L = rng.uniform(3, max(4, .5 * M)); v0 = np.where(k < L, np.sin(np.pi * (k + 1) / (L + 1)), 0) if i < 6 else rng.normal(size=n)
            o = minimize(ob, B.T @ v0 + 1e-9, args=(U,), jac=True, method='L-BFGS-B', options=dict(maxiter=20000, maxfun=40000, ftol=1e-15, gtol=1e-12)); best = min(best, o.fun)
        res.append(best)
    print("  M = %3d (%d low modes removed): min A = %.4f   min B = %.4f" % (M, len(low) + 1, *res), flush=True)
