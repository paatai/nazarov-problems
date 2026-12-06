"""Anchor-chain lower bound for c (float optimisation; certification in chain_cert.py).

a_1 = 1, s_1 = 1/2;  a_k = M[a_{k-1}, y_k],  y_k >= sqrt3,
B(a_k) >= s_k := (s_{k-1} + c Phi(y_k))/2   (Bellman + B = c Phi on [sqrt3,inf)),
c Phi(a_i) >= B(a_i) >= s_i   (B/Phi <= c)   ==>   c >= 2^{-i} / D_i,
D_i = Phi(a_i) - sum_{k=2}^i 2^{k-i-1} Phi(y_k)   (needs D_i > 0).
"""
import numpy as np
from scipy.optimize import minimize
from explore1 import Phi, M

S3 = np.sqrt(3.0)


def chain_bound(ys):
    a = 1.0
    i = 1
    acc = 0.0  # sum_k 2^{k-i-1} Phi(y_k), updated recursively: acc_i = acc_{i-1}/2 + Phi(y_i)/2
    best = 0.5 / Phi(1.0)
    for y in ys:
        a = M(a, y)
        i += 1
        acc = acc / 2 + Phi(y) / 2
        D = Phi(a) - acc
        if D > 0:
            best = max(best, 2.0 ** (-i) / D)
    return best, a


def optimise(m, x0=None):
    # parametrise y_k = sqrt3 + exp(p_k)
    if x0 is None:
        x0 = np.log(np.array([0.9, 0.27, 0.065, 0.016, 0.004, 0.001, 2.5e-4, 6e-5, 1.5e-5, 4e-6][:m]))
    f = lambda p: -chain_bound(S3 + np.exp(p))[0]
    res = minimize(f, x0, method="Nelder-Mead", options=dict(xatol=1e-12, fatol=1e-16, maxiter=200000, maxfev=200000))
    res = minimize(f, res.x, method="Nelder-Mead", options=dict(xatol=1e-13, fatol=1e-17, maxiter=200000, maxfev=200000))
    return -res.fun, S3 + np.exp(res.x)


if __name__ == "__main__":
    prev = None
    for m in range(1, 11):
        val, ys = optimise(m, None if prev is None else np.log(np.concatenate([prev - S3, [(prev[-1] - S3) / 4]])))
        prev = ys
        b, a = chain_bound(ys)
        print(f"m={m}  c >= {val:.13f}   last anchor a={a:.10f}  ys={np.array2string(ys, precision=8)}")
