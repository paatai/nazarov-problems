"""Adversarial search against Theorem VW (constructor_B.md, Section 4).

Hill-climbing over polynomial slow vectors h_j(t) = c_j prod_k (t - z_jk) (degree s-1,
complex roots; the limit Lambda -> 0 of E_s) to maximize the number of irregular
periods (periods of length T = 1/(4K) containing a point with ||h'|| > K ||h||).
Theorem VW says this number is <= C (s+1), independent of m.  We report the best
count found for several (s, m); m-independence means the best count does not grow
with m.  Tie-breaker: a smooth score that rewards near-irregular periods.

Also: polynomial vectors give {psi > K} = {q > 0} with q = ||h'||^2 - K^2 ||h||^2 a real
polynomial of degree <= 2(s-1), hence at most s intervals; we record the number of
intervals of {psi > K} at the optimum as a consistency check.
"""
import sys
import numpy as np


def evaluate(Z, C, t, K, T):
    m, k = Z.shape
    nh2 = np.zeros_like(t)
    nd2 = np.zeros_like(t)
    for j in range(m):
        d = t[None, :] - Z[j][:, None]
        pre = np.ones((k + 1, t.size), dtype=complex)
        suf = np.ones((k + 1, t.size), dtype=complex)
        for i in range(k):
            pre[i + 1] = pre[i] * d[i]
            suf[k - 1 - i] = suf[k - i] * d[k - 1 - i]
        h = C[j] * pre[k]
        hd = C[j] * sum(pre[i] * suf[i + 1] for i in range(k))
        nh2 += np.abs(h) ** 2
        nd2 += np.abs(hd) ** 2
    psi = np.sqrt(nd2 / np.maximum(nh2, 1e-300))
    npar = int(np.floor(1 / T))
    per = np.minimum((t / T).astype(int), npar - 1)
    mx = np.zeros(npar)
    np.maximum.at(mx, per, psi)
    cnt = int(np.sum(mx > K))
    score = cnt + 1e-3 * np.sum(np.minimum(mx / K, 1.0))
    bad = psi > K
    nint = int(np.sum(bad[1:] & ~bad[:-1]) + bad[0])
    return cnt, score, nint


def search(s, m, K=100, iters=3000, restarts=3, seed=0):
    rng = np.random.default_rng(seed)
    T = 1.0 / (4 * K)
    t = np.arange(0, 1, T / 32)
    best = (-1, None)
    for r in range(restarts):
        Z = rng.uniform(0, 1, (m, s - 1)) + 1j * rng.normal(0, 0.02, (m, s - 1))
        C = np.exp(rng.normal(0, 0.5, m))
        cnt, sc, nint = evaluate(Z, C, t, K, T)
        step = 0.2
        for it in range(iters):
            Z2, C2 = Z.copy(), C.copy()
            j = rng.integers(m)
            if rng.random() < 0.8:
                k = rng.integers(s - 1)
                Z2[j, k] += step * (rng.normal() + 0.3j * rng.normal())
                Z2[j, k] = np.clip(Z2[j, k].real, -0.5, 1.5) + 1j * np.clip(Z2[j, k].imag, -0.5, 0.5)
            else:
                C2[j] *= np.exp(rng.normal(0, 0.5))
            c2, sc2, nint2 = evaluate(Z2, C2, t, K, T)
            if sc2 >= sc:
                Z, C, cnt, sc, nint = Z2, C2, c2, sc2, nint2
            if it % 500 == 499:
                step *= 0.6
        if cnt > best[0]:
            best = (cnt, nint)
    return best


if __name__ == "__main__":
    K = 100
    for s in [2, 3, 5]:
        for m in [1, 3, 10]:
            cnt, nint = search(s, m, K=K, iters=int(sys.argv[1]) if len(sys.argv) > 1 else 2000)
            print(f"s={s} m={m:3d} K={K}: best #irregular found = {cnt:4d} (of {4*K}); "
                  f"#intervals of {{psi>K}} = {nint} (<= s = {s}); ratio cnt/(s-1) = {cnt/max(s-1,1):.2f}", flush=True)
