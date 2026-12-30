# Curated by Paata Ivanisvili
# Fast test of (H'): P(w)=sum_{j<=n} c_j w^{d_j}; v = harmonic conjugate of log|P| on the circle (argument of the outer part).
# Claim: max v - min v <= pi (n-1).   Second claim (one-sided): |v - v(0)| <= pi (n-1)/2, where v(0)=0 (argument at the centre).
import sys, time
import numpy as np
from scipy.optimize import minimize


def conj_arg(d, c, M):
    co = np.zeros(M, complex)
    co[np.array(d)] = c
    P = np.fft.ifft(co) * M  # values at e^{2 pi i k/M}
    L = np.log(np.abs(P) + 1e-300)
    F = np.fft.fft(L)
    F[1:M // 2] *= 2
    F[M // 2] = 0
    F[M // 2 + 1:] = 0
    F[0] = F[0].real
    return np.fft.ifft(F).imag


def run(n, D, tries, seed, M=4096, verbose=True, tmax=60):
    rng = np.random.default_rng(seed)
    best = (0,)
    best1 = (0,)
    t0 = time.time()
    k = 0
    while k < tries and time.time() - t0 < tmax:
        k += 1
        d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
        g = np.gcd.reduce(d[1:])
        d = d // g

        def f(x):
            v = conj_arg(d, x[:n] + 1j * x[n:], M)
            return -(v.max() - v.min()) / np.pi

        def f1(x):
            v = conj_arg(d, x[:n] + 1j * x[n:], M)
            return -np.abs(v).max() / np.pi
        x0 = rng.normal(size=2 * n) * np.exp(rng.normal(size=2 * n) * 0.7)
        r = minimize(f, x0, method='Nelder-Mead', options=dict(maxiter=500, xatol=1e-6, fatol=1e-7))
        if -r.fun > best[0]:
            best = (-r.fun, d, r.x)
        r = minimize(f1, x0, method='Nelder-Mead', options=dict(maxiter=500, xatol=1e-6, fatol=1e-7))
        if -r.fun > best1[0]:
            best1 = (-r.fun, d, r.x)
    print('n %d deg<=%d tries %d: max osc/pi = %.5f (bound %d) at %s ; max |arg|/pi = %.5f (bound %.1f) at %s ; time %.0f' % (n, D, k, best[0], n - 1, best[1], best1[0], (n - 1) / 2, best1[1], time.time() - t0))
    sys.stdout.flush()
    return best, best1


if __name__ == '__main__':
    tm = float(sys.argv[1]) if len(sys.argv) > 1 else 15
    for n, D in ((2, 5), (3, 8), (3, 30), (3, 100), (4, 10), (4, 40), (5, 12), (5, 50), (6, 30)):
        run(n, D, 10 ** 6, n * 1000 + D, tmax=tm)
