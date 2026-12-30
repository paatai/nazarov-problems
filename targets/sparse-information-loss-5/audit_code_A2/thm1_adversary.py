# Curated by Paata Ivanisvili
# Adversarial test of Theorem 1 (m = 2, n = 1): maximize over step functions f >= 0 on I* = (-2,2), N cells,
#     E(f) = int_I f log(e + f/<f>_{I*}) / ( int_{I*} |R(f,f)|^{1/2} + theta * int f ).
# If Theorem 1 were false, the maximum would grow without bound with N (int_I f log(...) can be as large as log N).
# R(f,f)(x) = d^T [arcsinh(b/|a|)] d, exact for step functions.
import sys
import numpy as np
from scipy.optimize import minimize
np.seterr(all='ignore')


def setup(N, sub=6):
    e = np.linspace(-2, 2, N + 1)
    h = 4/N
    # quadrature nodes: Gauss-Legendre in each cell
    g, wg = np.polynomial.legendre.leggauss(sub)
    X = (e[:-1, None] + h*(g + 1)/2).ravel(); W = np.tile(wg*h/2, N)
    D = np.zeros((N + 1, N))
    for k in range(N + 1):
        if k < N: D[k, k] += 1
        if k > 0: D[k, k - 1] -= 1
    K = np.empty((len(X), N, N))
    for i, x in enumerate(X):
        a = e - x
        M = np.arcsinh(a[None, :]/abs(a)[:, None])
        K[i] = D.T @ M @ D
    K = 0.5*(K + K.transpose(0, 2, 1))
    return e, h, X, W, K


def value(theta_, h, W, K, N, th, delta=1e-12):
    c = np.exp(theta_ - theta_.max())
    c = c/(h*c.sum())            # int f = 1
    Kc = K @ c                   # (nq, N)
    R = Kc @ c
    aR = np.sqrt(R*R + delta)
    I1 = W @ np.sqrt(aR)
    mask = np.zeros(N, bool); mask[N//4:3*N//4] = True
    lg = np.log(np.e + 4*c)
    num = h*(c*lg)[mask].sum()
    den = I1 + th
    # gradients with respect to c
    gI1 = (W*0.5*aR**-1.5*R) @ (2*Kc)
    gnum = np.where(mask, h*(lg + 4*c/(np.e + 4*c)), 0)
    g = (gnum*den - num*gI1)/den**2
    # chain rule: c = u/(h sum u), u = exp(theta)
    gth = c*(g - h*(g @ c))
    return num/den, gth, num, I1


if __name__ == '__main__':
    th = float(sys.argv[1]) if len(sys.argv) > 1 else 0.05
    rng = np.random.default_rng(0)
    for N in (16, 32, 64, 128):
        e, h, X, W, K = setup(N, 6 if N < 128 else 4)
        best = None
        for trial in range(12 if N < 128 else 6):
            xm = (e[:-1] + e[1:])/2
            kind = trial % 4
            if kind == 0: t0 = rng.normal(size=N)*2
            elif kind == 1: t0 = -((xm - rng.uniform(-1, 1))/0.1)**2
            elif kind == 2: t0 = 3*np.sin(2*np.pi*xm*rng.integers(1, 5)) + rng.normal(size=N)
            else: t0 = np.where(np.arange(N) % 4 < 2, 4., 0.) + np.where(np.arange(N) % 16 < 8, 3., 0.) + 0.1*rng.normal(size=N)
            f = lambda z: (lambda r: (-r[0], -r[1]))(value(z, h, W, K, N, th))
            res = minimize(f, t0, jac=True, method='L-BFGS-B', bounds=[(-40, 40)]*N, options=dict(maxiter=400))
            v = value(res.x, h, W, K, N, th)
            if best is None or v[0] > best[0]:
                best = (v[0], v[2], v[3], kind, res.x)
        c = np.exp(best[4] - best[4].max()); c /= h*c.sum()
        print('N=%4d theta=%.2f max quotient=%.4f  (entropy term=%.3f, int|R|^{1/2}=%.3f, start %d); largest cells: %s'
              % (N, th, best[0], best[1], best[2], best[3], np.round(np.sort(c*h)[::-1][:5], 3)), flush=True)
