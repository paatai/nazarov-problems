"""General (non-symmetric) tail functions on {-1,1}^n, n <= 12: local optimisation of
   W = ||Delta f||_p/||f||_p,  P = E[Delta f |f|^{p-2} f]/||f||_p^p,  H = ||e^{-t Delta} f||_p/||f||_p (t = 1/d)
over f in T_d, using a fast Walsh-Hadamard transform.  Usage: python scan_general.py n_max out.json
Evidence only: L-BFGS from several starts (random, symmetric bumps, products w_[d] h)."""
import sys, json, time
import numpy as np
from scipy.optimize import minimize


def fwht(v):
    """Unnormalised Walsh-Hadamard transform along axis 0: (H v)[x] = sum_S (-1)^{|S cap x|} v[S]."""
    v = v.copy()
    N = v.shape[0]
    h = 1
    while h < N:
        v = v.reshape(N // (2 * h), 2, h)
        a = v[:, 0, :] + v[:, 1, :]
        b = v[:, 0, :] - v[:, 1, :]
        v = np.stack([a, b], axis=1).reshape(N)
        h *= 2
    return v


class Cube:
    def __init__(self, n, d):
        self.n, self.d, self.N = n, d, 2 ** n
        self.size = np.array([bin(s).count("1") for s in range(self.N)])
        self.mask = self.size >= d
        self.lev = self.size[self.mask].astype(float)

    def f(self, c, mult=None):
        a = np.zeros(self.N)
        a[self.mask] = c if mult is None else c * mult
        return fwht(a)

    def adj(self, v):
        return fwht(v)[self.mask]


def lognorm(A, p, N):
    with np.errstate(divide="ignore"):
        L = p * np.log(np.abs(A))
    M = L.max()
    e = np.exp(L - M)
    S = e.sum()
    return (M + np.log(S / N)) / p, e / S


def sdiv(pi, A):
    out = np.zeros_like(A)
    nz = A != 0
    out[nz] = pi[nz] / A[nz]
    return out


def ratio_fg(C, c, p, mA, mB):
    A = C.f(c, mA)
    B = C.f(c, mB)
    la, pa = lognorm(A, p, C.N)
    lb, pb = lognorm(B, p, C.N)
    g = (mA if mA is not None else 1.0) * C.adj(sdiv(pa, A)) - (mB if mB is not None else 1.0) * C.adj(sdiv(pb, B))
    return la - lb, g


def pq_fg(C, c, p):
    F = C.f(c)
    DF = C.f(c, C.lev)
    _, pi = lognorm(F, p, C.N)
    r1 = sdiv(pi, F)
    r2 = sdiv(pi * DF, F * F)
    Q = float(r1 @ DF)
    g = C.lev * C.adj(r1) + (p - 1) * C.adj(r2) - Q * p * C.adj(r1)
    return Q, g


def starts_for(C, rng, nrand):
    k = C.mask.sum()
    out = [np.ones(k)]
    # symmetric bump at the all-ones point: f = tail projection of delta -> all coefficients 1 (same as ones)
    # bumps at Hamming-ball indicators, projected: coefficients = w_S summed over the ball
    for r in [1, 2]:
        ball = np.array([bin(x).count("1") <= r for x in range(C.N)], dtype=float)
        coef = fwht(ball)[C.mask] / C.N
        out.append(coef / np.abs(coef).max())
    for _ in range(nrand):
        out.append(rng.standard_normal(k) * np.exp(-rng.uniform(0, 1.0) * (C.lev - C.d)))
    return out


def run(C, p, rng, nrand, t):
    res = {}
    st = starts_for(C, rng, nrand)
    # W: minimise ||Delta f|| / ||f||
    best = np.inf
    for c0 in st:
        r = minimize(lambda c: ratio_fg(C, c, p, C.lev, None), c0, jac=True, method="L-BFGS-B",
                     options={"maxiter": 3000, "gtol": 1e-12})
        best = min(best, np.exp(r.fun))
    res["W"] = best
    # P: minimise Poincare quotient
    best = np.inf
    for c0 in st:
        r = minimize(lambda c: pq_fg(C, c, p), c0, jac=True, method="L-BFGS-B",
                     options={"maxiter": 3000, "gtol": 1e-12})
        best = min(best, r.fun)
    res["P"] = best
    # H at time t: maximise ||e^{-t Delta} f|| / ||f||
    mult = np.exp(-t * C.lev)
    best = 0.0
    for c0 in st:
        r = minimize(lambda c: tuple(-v for v in ratio_fg(C, c, p, mult, None)), c0, jac=True,
                     method="L-BFGS-B", options={"maxiter": 3000, "gtol": 1e-12})
        best = max(best, np.exp(-r.fun))
    res["H"] = best
    return res


if __name__ == "__main__":
    nmax = int(sys.argv[1])
    out = sys.argv[2]
    nmin = int(sys.argv[3]) if len(sys.argv) > 3 else 3
    rng = np.random.default_rng(1)
    ps = [1.25, 1.5, 3.0, 4.0, 6.0]
    data = []
    for n in range(nmin, nmax + 1):
        nrand = 6 if n <= 8 else 3
        for d in range(1, n + 1):
            C = Cube(n, d)
            for p in ps:
                t0 = time.time()
                r = run(C, p, rng, nrand, 1.0 / d)
                rec = dict(n=n, d=d, p=p, W_over_d=r["W"] / d, P_over_d=r["P"] / d, H_at_1_over_d=r["H"],
                           secs=round(time.time() - t0, 2))
                data.append(rec)
                print(json.dumps(rec), flush=True)
            with open(out, "w") as fh:
                json.dump(data, fh, indent=0)
