"""Falsification test (evidence only): sampled intervals Q, n = 3 or 4, K = 6.

Computes (from below, by dense sampling of directions theta for the vertices of <<g>>_Q)
  a_Q = <<f>>_Q . <<g>>_Q   and the exact pointwise average A_Q = avg_{QxQ}|g(x).f(y)|.
Proof bounds (K >= 6): a_Q <= 2*(1/4) + (1 + 2^{-K/2})/4 ~ 0.766,   A_Q <= 1/2 + (sqrt(n)/4)(1+2^{-K/2})^{3/2}.
"""
import os
import sys

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np

DESIGNS = {
    "haar":        ([1, -1, 0, 0, 0, 0, 0, 0], [0, 0, 1, -1, 0, 0, 0, 0]),
    "interleaved": ([1, 0, -1, 0, 0, 0, 0, 0], [0, 1, 0, -1, 0, 0, 0, 0]),
}
rng = np.random.default_rng(1)


def run(design, n, a, K, nsamp=4000, ndir=6000):
    u, v = (np.array(t) for t in DESIGNS[design])
    L = a + K * (n - 1) + 3            # finest grid exponent
    N = 2 ** L
    x = np.arange(N, dtype=np.int64)
    F = np.zeros((N, n), dtype=np.int8)
    G = np.zeros((N, n), dtype=np.int8)
    for j in range(n):
        Pexp = a + K * j
        idx = (x >> (L - Pexp - 3)) % 8
        F[:, j] = u[idx]
        G[:, j] = v[idx]
    base = 3 ** np.arange(n)
    cf = ((F + 1) * base).sum(1)
    cg = ((G + 1) * base).sum(1)
    nv = 3 ** n
    gens = np.array(np.unravel_index(np.arange(nv), [3] * n, order='F')).T - 1   # value of code c
    Sf = np.zeros((N + 1, nv), dtype=np.int32)
    Sg = np.zeros((N + 1, nv), dtype=np.int32)
    np.add.at(Sf, (np.arange(1, N + 1), cf), 1)
    np.add.at(Sg, (np.arange(1, N + 1), cg), 1)
    Sf = np.cumsum(Sf, 0)
    Sg = np.cumsum(Sg, 0)
    th = rng.normal(size=(ndir, n))
    sgn = np.sign(gens @ th.T)          # (nv, ndir)
    absdot = np.abs(gens @ gens.T).astype(float)
    # sampled intervals: random log-uniform lengths + intervals centred at grid points of each coordinate
    Ls = np.exp(rng.uniform(np.log(1), np.log(N), nsamp)).astype(np.int64)
    starts = (rng.uniform(0, 1, nsamp) * (N - Ls)).astype(np.int64)
    extra_s, extra_l = [], []
    for j in range(n):
        step = 2 ** (L - (a + K * j) - 3)          # grid spacing of coordinate j
        for _ in range(nsamp // n):
            p = rng.integers(1, N // step) * step
            ln = int(np.exp(rng.uniform(0, np.log(max(2, 8 * step)))))
            lam = rng.uniform(0.2, 0.8)
            s0 = p - int(lam * ln)
            if 0 <= s0 and s0 + ln <= N and ln >= 1:
                extra_s.append(s0); extra_l.append(ln)
    starts = np.concatenate([starts, extra_s]).astype(np.int64)
    Ls = np.concatenate([Ls, extra_l]).astype(np.int64)
    best_a, best_A = 0.0, 0.0
    for s0, ln in zip(starts, Ls):
        wf = (Sf[s0 + ln] - Sf[s0]) / ln
        wg = (Sg[s0 + ln] - Sg[s0]) / ln
        B = (wg[:, None] * sgn).T @ gens          # (ndir, n) vertices of Z_g
        hf = np.abs(B @ gens.T) @ wf               # support function of Z_f at each vertex
        best_a = max(best_a, hf.max())
        best_A = max(best_A, wg @ absdot @ wf)
    return dict(design=design, n=n, K=K, N=N, nQ=len(starts), max_aQ=best_a,
                bound_a=0.5 + (1 + 2 ** (-K / 2)) / 4, max_AQ=best_A,
                bound_A=0.5 + np.sqrt(n) / 4 * (1 + 2 ** (-K / 2)) ** 1.5)


if __name__ == "__main__":
    for design in ("haar", "interleaved"):
        for n, a, K in ((3, 2, 6), (4, 1, 4)):
            print(run(design, n, a, K))
