# Curated by Paata Ivanisvili
# As refute_CVXM.py, but with an explicit f = part of level >= d of cos(xi x), xi^2 = d/theta (mpmath, 60 digits, exact E f^4 by Gauss-Hermite).
# Lower bound M_f(T) >= log E f (P_T u)^{1/2} - log||f||_4, u = c cosh(beta x), ||u||_2 = 1.  Compare with -d T.
import numpy as np, mpmath as mp, sys
mp.mp.dps = 60
def nodes(N):
    x, _ = np.polynomial.hermite_e.hermegauss(min(N, 360)) if N <= 360 else (None, None)
    J = np.diag(np.sqrt(np.arange(1, N)), 1); x = np.linalg.eigvalsh(J+J.T)
    out = []
    for t in x[x > 1e-9]:
        t = mp.mpf(float(t))
        for it in range(6):
            a, b = mp.mpf(1), t
            for k in range(1, N): a, b = b, (t*b-mp.sqrt(k)*a)/mp.sqrt(k+1)
            t -= b/(mp.sqrt(N)*a)
        a, b = mp.mpf(1), t
        for k in range(1, N): a, b = b, (t*b-mp.sqrt(k)*a)/mp.sqrt(k+1)
        out.append((t, 2/(N*a*a)))
    if N % 2:
        a, b = mp.mpf(1), mp.mpf(0)
        for k in range(1, N): a, b = b, (0*b-mp.sqrt(k)*a)/mp.sqrt(k+1)
        out.append((mp.mpf(0), 1/(N*a*a)))
    return out
def run(d, th, Ts, K):
    xi = mp.sqrt(mp.mpf(d)/th); X = nodes(2*K+1); print('nodes', len(X), 'sum w', mp.nstr(sum(w for _, w in X), 15), flush=True)
    cf = {k: mp.exp(-xi**2/2)*(-1)**(k//2)*xi**k/mp.sqrt(mp.factorial(k)) for k in range(0, K+1, 2)}   # cos(xi x) = sum cf_k h_k
    F = []
    for x, w in X:
        a, b = mp.mpf(1), x; s = mp.mpf(0)
        for k in range(1, K+1):
            if k % 2 == 0 and k >= d: s += cf[k]*b
            a, b = b, (x*b-mp.sqrt(k)*a)/mp.sqrt(k+1)
        F.append(s)
    n4 = sum(w*f**4 for (x, w), f in zip(X, F))**mp.mpf('.25'); n2 = mp.sqrt(sum(w*f**2 for (x, w), f in zip(X, F)))
    print(f'd={d} theta={th} xi={mp.nstr(xi,5)} K={K}: ||f||_4={mp.nstr(n4,6)} ||f||_2={mp.nstr(n2,6)}  last coefficient {mp.nstr(cf[K-K%2],3)}', flush=True)
    for T in Ts:
        e = mp.exp(-T); best = None
        for be in np.arange(1.5, 6.01, .5):
            be = mp.mpf(float(be)); c1 = mp.sqrt(2/(1+mp.exp(2*be**2)))*mp.exp(be**2*(1-e*e)/2)
            v = sum(w*f*mp.sqrt(c1*mp.cosh(e*be*x)) for (x, w), f in zip(X, F))/n4
            L = float(mp.log(abs(v)))
            if best is None or L > best[0]: best = (L, float(be))
        print(f'   T={T}: log E f W^a/||f||_4 = {best[0]:.3f} (beta={best[1]}),  -dT = {-d*T:.2f}', ' VIOLATION' if best[0] > -d*T else '', flush=True)
d, th, K = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]); run(d, th, (.5, .8, 1.2, 1.6), K)
