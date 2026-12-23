# Curated by Paata Ivanisvili
"""Rigorous failure of the constant 1 in Gauss space at p = 1.115 (ball arithmetic; auditor's addition).
Data: failure_data.json, integers k_0,...,k_{M-1} >= 0.  phi is the odd function on R with phi(0) = 0, slope k_i/2^30 on [i d,(i+1) d],
d = X/M, and constant on [X, infinity).  phi is Lipschitz and int phi = 0.
 int|phi'|^p dgamma = 2 sum_i (k_i/2^30)^p gamma([i d,(i+1) d])                                     (exact formula)
 int|phi|^p dgamma >= 2 sum_i gamma(I_i) (mean of phi over I_i)^p + 2 gamma([X,oo)) phi(X)^p         (Jensen, p > 1)
with  int_{I_i} x dgamma = rho(i d) - rho((i+1) d).
usage: python3 failure_certificate.py          verifies the stored data
       python3 failure_certificate.py make     recomputes the data (floating point) and verifies them
"""
import json, os, sys
from flint import arb, ctx

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "failure_data.json")
ctx.prec = 100


def make(num, den, X, M):
    import numpy as np
    x = np.linspace(-9, 9, 18001)
    h = x[1] - x[0]
    r = np.exp(-x * x / 2)
    p = num / den
    q = p / (p - 1)
    g = np.tanh(x)
    cum = lambda f: np.concatenate([[0], np.cumsum((f[1:] + f[:-1]) * h / 2)])
    for _ in range(400):
        F = cum(g * r)
        b = np.where(x > 0, F[-1] - F, -F) / r
        b[np.abs(x) > 8] = 0
        ph = cum(np.sign(b) * np.abs(b / np.abs(b).max()) ** (q - 1))
        ph -= ph[len(x) // 2]
        ph /= ph.max()
        g = np.sign(ph) * np.abs(ph) ** (p - 1)
    s = np.interp((np.arange(M) + .5) * X / M, x, np.abs(b / np.abs(b).max())) ** (q - 1)
    k = [int(round(float(t) * 2 ** 30)) for t in s]
    json.dump(dict(_header="Curated by Paata Ivanisvili", p=[num, den], X=X, M=M, slopes_times_2_pow_30=k), open(FILE, "w"))


def verify():
    d = json.load(open(FILE))
    (num, den), X, M, k = d["p"], d["X"], d["M"], d["slopes_times_2_pow_30"]
    assert len(k) == M and all(isinstance(t, int) and t >= 0 for t in k) and max(k) > 0 and num > den
    p, two = arb(num) / den, arb(2)
    G = lambda t: (t / two.sqrt()).erfc() / 2                    # gamma([t, oo))
    rho = lambda t: (-t * t / 2).exp() / (2 * arb.pi()).sqrt()
    dd = arb(X) / M
    N = D = arb(0)
    a = 0                                                         # phi(i d) = a d / 2^30
    for i in range(M):
        x0, x1 = dd * i, dd * (i + 1)
        c = G(x0) - G(x1)
        s = arb(k[i]) / 2 ** 30
        assert c > 0
        if k[i]:
            N += s ** p * c
        mean = arb(a) * dd / 2 ** 30 + s * ((rho(x0) - rho(x1)) / c - x0)
        assert mean > 0
        D += mean ** p * c
        a += k[i]
    D += (arb(a) * dd / 2 ** 30) ** p * G(arb(X))
    R = N / D
    assert R < 1
    print(f"p = {num}/{den}, {M} cells on [0,{X}]: int|phi'|^p / (int|phi|^p - |int phi|^p) <= {R.str(12)} < 1")


if __name__ == "__main__":
    print("Curated by Paata Ivanisvili\nOutput of failure_certificate.py")
    if sys.argv[1:] == ["make"]:
        make(1115, 1000, 6, 480)
    verify()
