"""R5 exploration: minimise R_p over odd symmetric functions f(x)=F(k), k=#{i: x_i=+1},
on {-1,1}^n (n odd).  Floating point only; certification is done in r5_certify.py.

|grad f|^2(k) = k*((F(k)-F(k-1))/2)^2 + (n-k)*((F(k)-F(k+1))/2)^2.
Odd: F(n-k) = -F(k), so E f = 0 and R_p = E|grad f|^p / E|f|^p.
"""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.special import gammaln


def weights(n):
    k = np.arange(n + 1)
    lw = gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) - n * np.log(2.0)
    return np.exp(lw)


def full_from_half(h, n):
    # h = F(m+1..n) with m=(n-1)/2 ; F(n-k) = -F(k)
    m = (n - 1) // 2
    F = np.empty(n + 1)
    F[m + 1:] = h
    F[:m + 1] = -h[::-1]
    return F


def Rp(F, n, p, w):
    k = np.arange(n + 1)
    e = np.zeros(n + 2)
    e[1:n + 1] = (F[1:] - F[:-1]) / 2.0  # e[k] = (F(k)-F(k-1))/2, k=1..n
    G = k * e[k] ** 2 + (n - k) * e[k + 1] ** 2
    num = np.sum(w * G ** (p / 2))
    den = np.sum(w * np.abs(F) ** p)
    return num / den


def obj(h, n, p, w):
    F = full_from_half(h, n)
    return np.log(Rp(F, n, p, w))


def optimise(n, p, h0=None, iters=3000):
    w = weights(n)
    m = (n - 1) // 2
    if h0 is None:
        t = (2 * np.arange(m + 1, n + 1) - n) / np.sqrt(n)
        h0 = np.tanh(2.0 * t)
    res = minimize(obj, h0, args=(n, p, w), method="L-BFGS-B",
                   options={"maxiter": iters, "maxfun": 200000})
    h = res.x / np.max(np.abs(res.x))
    return np.exp(res.fun), h


if __name__ == "__main__":
    ps = [float(a) for a in sys.argv[2:]] if len(sys.argv) > 2 else [1.0, 1.05, 1.1, 1.1122, 1.12, 1.15]
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 101
    h = None
    for p in ps:
        r, h = optimise(n, p, h)
        print(f"n={n} p={p:.5f} min R_p ~ {r:.6f}", flush=True)
