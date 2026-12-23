"""EVIDENCE ONLY (floating point): functions of the Hamming weight on large cubes. Level k = number of coordinates equal to 1.
Primal: minimise E|grad f|^p / (E|f|^p - |Ef|^p) for p = 4/3, 1.5, 1.8.  Dual: maximise (|Eg|^q + E|Tg|^q)/E|g|^q and E(|Eg|^2+|Tg|^2)^{q/2}/E|g|^q for q = 4, 3 (g not constant)."""
import numpy as np
from scipy.special import gammaln
from scipy.optimize import minimize
rng = np.random.default_rng(0)
def level(n):
    k = np.arange(n + 1); w = np.exp(gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n*np.log(2)); return k, w / w.sum()
def grad2(F, n):
    k = np.arange(n + 1); d = np.diff(F) / 2; dn = np.concatenate([[0], d]); up = np.concatenate([d, [0]]); return k*dn**2 + (n - k)*up**2
def lap(n):
    L = np.zeros((n + 1, n + 1))
    for k in range(n + 1):
        L[k, k] = n / 2
        if k > 0: L[k, k - 1] = -k / 2
        if k < n: L[k, k + 1] = -(n - k) / 2
    return L
def starts(n):
    k = np.arange(n + 1); x = (2*k - n) / np.sqrt(n)
    yield x; yield np.sign(x + 1e-9); yield np.tanh(3*x); yield x + 0.3*(x**2 - 1); yield np.maximum(x, 0); yield x + 1.0; yield x**2 - 1
    for _ in range(4): yield x*rng.normal() + sum(rng.normal()*np.sin((j + 1)*x/2 + rng.normal()) for j in range(3))
for n in (10, 30, 100):
    k, w = level(n); L = lap(n); P = np.linalg.pinv(np.diag(w**.5) @ L @ np.diag(w**-.5)); D = np.diag(w**-.5) @ P @ np.diag(w**.5)
    for p in (4/3, 1.5, 1.8):
        def f1(F): return (w @ (grad2(F, n) + 1e-14)**(p/2)) / max(1e-12, w @ (np.abs(F) + 1e-12)**p - abs(w @ F)**p)
        best = min(minimize(f1, F0/np.sqrt(w @ F0**2), method='L-BFGS-B', options=dict(maxiter=300, maxfun=60000)).fun for F0 in starts(n)); print('n', n, 'primal p %.3f' % p, 'min ratio %.6f' % best, flush=True)
    for q in (4.0, 3.0):
        def f2(G, strong):      # deficit normalised by the variance of the non-affine part is not needed: report the maximum over mean-free-normalised g
            m = w @ G; h = G - m; u = D @ h; t = grad2(u, n); s = (w @ h**2)**(q/2) + abs(m)**(q - 2)*(w @ h**2)
            return ((w @ np.abs(G)**q) - ((w @ (m*m + t)**(q/2)) if strong else abs(m)**q + w @ t**(q/2))) / s
        for strong in (0, 1):
            best = min(minimize(f2, G0/np.sqrt(w @ G0**2), args=(strong,), method='L-BFGS-B', options=dict(maxiter=300, maxfun=60000)).fun for G0 in starts(n)); print('n', n, 'dual q %.1f' % q, 'strong' if strong else 'weak', 'min normalised deficit %.6f' % best, flush=True)
