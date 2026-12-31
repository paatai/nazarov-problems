# Curated by Paata Ivanisvili
# Test of the systems (G_N^del) of constructor_B_components.md, 0.2.  X = unit disc, one end at 0, natural coordinate q = z+c z^2+...
# t = 1/z-c+b_1 z+... leaves |w| < del free  <=>  f = 1/z+b_1 z+... leaves |w-c| < del free.
# Exact (Pick): possible iff del <= 1-|c|/2.  Here: largest del for which the system of order N has a solution (real unknowns).
import numpy as np
from math import comb
from scipy.optimize import minimize
def mat(N, b, dl, c):
    L = 3*N+3; q = np.zeros(L+1); q[0] = 1
    for k in range(1, len(b)+1):
        if k+1 <= L: q[k+1] = b[k-1]
    p = np.zeros(L+1); p[0] = 1; S = np.zeros((N, N)); A = np.zeros((N, N)); B = np.zeros((N, N))
    for d in range(1, N+1):
        p = np.convolve(p, q)[:L+1]
        for n in range(1, d+1): S[n-1, d-1] = p[d-n]
        for k in range(1, N+1): A[k-1, d-1] = p[d+k]
        for k in range(1, d+1): B[k-1, d-1] = comb(d, k)*c**(d-k)*dl**k
    w = np.sqrt(np.arange(1, N+1))[:, None]
    M = (w*S).T @ (w*S)-(w*A).T @ (w*A)-(w*B).T @ (w*B)
    D = np.diag(1/np.sqrt(np.arange(1, N+1)*4.0**np.arange(N)))
    return D @ M @ D
def extremal(c, K):
    # exterior of the disc of radius 1-c/2 about c with a radial slit: coefficients b_1..b_K of the exact extremal map (0 <= c < 2)
    s = (c/2)/(1-c/2); n = 4096; R = 1.3; z = R*np.exp(2j*np.pi*np.arange(n)/n)
    u = (1+s)*(-z-1/z)+2*s; r = np.sqrt(u*u-4); v = (u+r)/2; v = np.where(abs(v) > 1, v, (u-r)/2)
    f = -v/(1+s); a = np.fft.fft(f)/n
    return np.array([(a[n-k]*R**k).real for k in range(1, K+1)])
def best(N, c, starts=6, seed=0):
    rng = np.random.default_rng(seed); top = 0
    con = lambda x: np.linalg.eigvalsh(mat(N, x[:-1], x[-1], c))
    for s in range(starts):
        cc = min(c, 1.9)
        x0 = np.concatenate([extremal(cc, 2*N-1)*(1-0.02*s), [max(1e-3, (1-cc/2)*(1-0.05*s))]])
        o = minimize(lambda x: -x[-1], x0, method='SLSQP', options={'maxiter': 200, 'ftol': 1e-11}, constraints=[{'type': 'ineq', 'fun': con}])
        for x in (x0, o.x):
            if con(x).min() > -1e-8: top = max(top, x[-1])
    return top
if __name__ == '__main__':
    for c in (0.0, 0.5, 1.0, 1.5, 1.9, 2.2, 3.0):
        print('c =', c, ' exact', max(0, 1-c/2), ' N = 1..5:', [round(best(N, c), 5) for N in range(1, 6)], flush=True)
