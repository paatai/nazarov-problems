# Curated by Paata Ivanisvili
# Test 12 (scope of Claim E): A=(2-y)^4(2+y)^2 has different multiplicities, so by Theorem III.1 no single exponent works.
# Candidate with several l^p conditions: (r2), dj in l^6, (S-1)^4 dj in l^4, i.e.
#   N(x)=||(S-1)^4(S+1)^2 x||_2^2+||x||_6^6+||(S-1)^4 x||_4^4 .
# Adversarial minimization / maximization of H_A/N as in test 4b (starts: solitons at 0, at pi, mixtures, waves).
import numpy as np
from scipy.optimize import minimize
from test4_claimF import HA
def poly_coeffs(roots):
    c = np.array([1.0])
    for r in roots: c = np.convolve(c, [1.0, -r])
    return c                                       # highest power first: (S-r1)(S-r2)...
def filt(c, x):
    m = len(c) - 1
    e = np.concatenate([np.zeros(m), x, np.zeros(m)])
    return np.convolve(e, c[::1], 'valid')         # sum c_i e_{j+m-i} = (c(S)e)_j
def filt_adj(c, y, n):
    m = len(c) - 1
    g = np.convolve(y, c[::-1], 'full')            # adjoint on the extended sequence
    return g[m:m + n]
B = poly_coeffs([1, 1, 1, 1, -1, -1]); C4 = poly_coeffs([1, 1, 1, 1])
def Nfun(x):
    y = filt(B, x); u = filt(C4, x)
    val = y @ y + np.sum(x ** 6) + np.sum(u ** 4)
    g = 2 * filt_adj(B, y, len(x)) + 6 * x ** 5 + 4 * filt_adj(C4, u ** 3, len(x))
    return val, g
def run(M, x0, kap, dl, sign=1, maxiter=2500):
    H = HA([2] * 4 + [-2] * 2, M)
    th = 2 * np.pi * np.fft.rfftfreq(M)
    mult = 1 / np.sqrt(np.abs(np.exp(1j * th) - 1) ** 8 * np.abs(np.exp(1j * th) + 1) ** 4 / 1.0 + np.where(th < np.pi / 2, kap ** 8, kap ** 4))
    P = lambda y: np.fft.irfft(np.fft.rfft(y) * mult, M)
    j = np.arange(M); win = np.minimum(1, np.minimum(j, M - 1 - j) / (0.12 * M)); win = win ** 2 * (3 - 2 * win)
    def obj(y):
        w = P(y); x = win * dl * np.tanh(w / dl)
        h, gh = H.val_grad(x); n, gn = Nfun(x)
        return sign * h / n, sign * P(win / np.cosh(np.clip(w / dl, -300, 300)) ** 2 * (gh - h / n * gn) / n)
    y0 = np.fft.irfft(np.fft.rfft(dl * np.arctanh(np.clip(x0 / dl, -0.98, 0.98))) / mult, M)
    v0 = sign * obj(y0)[0]
    r = minimize(obj, y0, jac=True, method='L-BFGS-B', options={'maxiter': maxiter, 'maxfun': 2 * maxiter, 'maxcor': 30})
    return v0, sign * r.fun, win * dl * np.tanh(P(r.x) / dl)
if __name__ == '__main__':
    x = 0.1 * np.random.default_rng(0).normal(size=20)
    n, g = Nfun(x); gn = np.array([(Nfun(x + 1e-6 * e)[0] - Nfun(x - 1e-6 * e)[0]) / 2e-6 for e in np.eye(20)])
    print('gradient check', np.max(np.abs(g - gn)))
    for amp in (0.1, 0.05):
        kap = np.sqrt(amp) / 2
        for L in (14, 28, 56):
            M = 2 * int(L / kap); j = np.arange(M) - M / 2; alt = (-1.0) ** np.arange(M)
            sol = amp / np.cosh(kap * j) ** 2; sol2 = amp / np.cosh(kap * (j - 4 / kap)) ** 2
            starts = {'soliton at 2': sol, 'soliton at -2': -alt * sol, 'opposite sign at -2': alt * sol, 'both': 0.6 * sol - 0.6 * alt * sol2,
                      'wave': 0.7 * amp * np.cos(2 * kap * j) * np.exp(-(2 * j / M) ** 4 * 4), 'wave at pi': 0.7 * amp * alt * np.cos(2 * kap * j) * np.exp(-(2 * j / M) ** 4 * 4)}
            lo = {k: run(M, v, kap, 1.3 * amp) for k, v in starts.items()}
            hi = {k: run(M, v, kap, 1.3 * amp, -1, 400) for k, v in starts.items()}
            print(f"amp={amp} M={M}: min H/N = {min(v[1] for v in lo.values()):.4f} (" + ", ".join(f"{k}:{v[1]:.4f}" for k, v in lo.items()) + f"); max H/N = {max(v[1] for v in hi.values()):.2f}", flush=True)
