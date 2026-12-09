"""Symmetric Bernstein constant B_p^sym(n,k) = sup ||Delta g||_p / ||g||_p over symmetric g of degree <= k
(evidence for the missing lemma (L2) of constructor_A.md section 6; via Lemma 3.1, B controls top tails).

u-coordinates u_j = w_j^{1/p} g(j); the space {w^{1/p} P(j) : deg P <= k} gets an orthonormal basis Q by Lanczos on
diag(j) in mpmath (start vector w^{1/p}), rounded; then maximise ||M Q c||_p / ||Q c||_p over c in R^{k+1}.
Usage: python sym_bernstein.py n1,n2,... k1,k2,... p1,p2,... > out.jsonl
"""
import sys, json, time
import numpy as np
import mpmath as mp
from scipy.optimize import minimize
from hs_common import log_binom_weights
from sym_u import lp


def lowdeg_Q(n, k, p):
    mp.mp.dps = int(0.31 * n) + 40
    pm = mp.mpf(p)
    s = np.array([mp.power(mp.binomial(n, j) / mp.power(2, n), 1 / pm) for j in range(n + 1)], dtype=object)
    jv = np.array([mp.mpf(j) for j in range(n + 1)], dtype=object)
    q = s / mp.sqrt(mp.fsum(s * s))
    q_prev, beta = np.zeros(n + 1, dtype=object), mp.mpf(0)
    cols = [q]
    for _ in range(k):
        z = jv * q - beta * q_prev
        z = z - mp.fsum(z * q) * q
        beta = mp.sqrt(mp.fsum(z * z))
        q_prev, q = q, z / beta
        cols.append(q)
    return np.array([[float(x) for x in c] for c in cols]).T


def M_matrix(n, p):
    logw = log_binom_weights(n)
    j = np.arange(n + 1)
    M = np.zeros((n + 1, n + 1))
    M[j, j] = n / 2.0
    jj = j[1:]
    M[jj, jj - 1] = -(jj / 2.0) * np.exp((logw[jj] - logw[jj - 1]) / p)
    jj = j[:-1]
    M[jj, jj + 1] = -((n - jj) / 2.0) * np.exp((logw[jj] - logw[jj + 1]) / p)
    return M


def bernstein(n, k, p, rng, nrand=8):
    Q = lowdeg_Q(n, k, p)
    MQ = M_matrix(n, p) @ Q

    def fg(c):
        la, ga = lp(MQ @ c, p)
        lb, gb = lp(Q @ c, p)
        r = c @ c - 1.0
        return -(la - lb) + r * r, -(MQ.T @ ga - Q.T @ gb) + 4 * r * c

    best = -np.inf
    starts = [np.eye(k + 1)[k], np.ones(k + 1)] + [rng.standard_normal(k + 1) for _ in range(nrand)]
    for c0 in starts:
        c0 = c0 / np.linalg.norm(c0)
        res = minimize(fg, c0, jac=True, method="L-BFGS-B", options={"maxiter": 5000, "gtol": 1e-13})
        c = res.x / np.linalg.norm(res.x)
        val = lp(MQ @ c, p)[0] - lp(Q @ c, p)[0]
        if np.isfinite(val):
            best = max(best, val)
    return float(np.exp(best))


if __name__ == "__main__":
    ns = [int(x) for x in sys.argv[1].split(",")]
    ks = [int(x) for x in sys.argv[2].split(",")]
    ps = [float(x) for x in sys.argv[3].split(",")]
    rng = np.random.default_rng(5)
    for n in ns:
        for k in ks:
            if k > n:
                continue
            for p in ps:
                t0 = time.time()
                B = bernstein(n, k, p, rng)
                print(json.dumps(dict(n=n, k=k, p=p, B=B, B_over_k=B / k, secs=round(time.time() - t0, 2))), flush=True)
