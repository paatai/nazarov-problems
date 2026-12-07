"""Simulated annealing for min ||R|| over Q=[0,N)^2 subset R subset [-hN,(1+h)N)^2 with structured moves:
single-point flips, flips of lattice segments (horizontal/vertical/diagonal) and of small rectangles outside Q.
Usage: python3 anneal2.py N h g seed steps T0 T1
"""
import sys
import time
import numpy as np
from wiener import wiener_norm_checked
from search import setup, field, greedy


def run(N, h, g, seed, steps, T0, T1):
    rng = np.random.default_rng(seed)
    a, side, M, E, inQ = setup(N, h, g)
    mask = inQ.copy()
    F = field(mask, E)
    cur = float(np.abs(F).mean())
    best, best_mask = cur, mask.copy()
    dirs = [(1, 0), (0, 1), (1, 1), (1, -1), (1, 2), (2, 1)]
    t0 = time.time()
    for t in range(steps):
        T = T0 * (T1 / T0) ** (t / max(1, steps - 1))
        u = rng.random()
        if u < 0.4:
            pts = [tuple(rng.integers(side, size=2))]
        elif u < 0.8:
            d = dirs[rng.integers(len(dirs))]
            L = int(rng.integers(1, N + 1))
            p = rng.integers(side, size=2)
            pts = [(p[0] + j * d[0], p[1] + j * d[1]) for j in range(L)]
        else:
            w1, w2 = rng.integers(1, max(2, N // 2), size=2)
            p = rng.integers(side, size=2)
            pts = [(p[0] + i, p[1] + j) for i in range(w1) for j in range(w2)]
        pts = [q for q in pts if 0 <= q[0] < side and 0 <= q[1] < side and not inQ[q]]
        if not pts:
            continue
        idx = np.array(pts)
        s = np.where(mask[idx[:, 0], idx[:, 1]], -1.0, 1.0).astype(np.complex64)
        D = (E[idx[:, 0]] * s[:, None]).T @ E[idx[:, 1]]
        val = float(np.abs(F + D).mean())
        if val < cur or rng.random() < np.exp(-(val - cur) / T):
            mask[idx[:, 0], idx[:, 1]] = ~mask[idx[:, 0], idx[:, 1]]
            F += D
            cur = val
            if cur < best - 1e-9:
                best, best_mask = cur, mask.copy()
        if t % 20000 == 0:
            F = field(mask, E)
            cur = float(np.abs(F).mean())
    m2 = best_mask.copy()
    F2 = field(m2, E)
    m2, F2, v2 = greedy(m2, F2, E, inQ, M)
    fine, err = wiener_norm_checked(m2.astype(float), factor=8)
    sq, _ = wiener_norm_checked(inQ.astype(float), factor=8)
    print(f"N={N} h={h} seed={seed} steps={steps} T0={T0}: best grid {v2:.4f}, fine {fine:.4f}+-{err:.3f}, |R|={int(m2.sum())}; "
          f"||Q_N||={sq:.4f}; {time.time()-t0:.0f}s", flush=True)
    return m2, fine, sq


if __name__ == "__main__":
    N, h, g, seed, steps = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    T0, T1 = float(sys.argv[6]), float(sys.argv[7])
    m, fine, sq = run(N, h, g, seed, steps, T0, T1)
    a = int(round(h * N))
    inQ = np.zeros_like(m); inQ[a:a + N, a:a + N] = True
    with open(f"anneal_N{N}_h{h}_s{seed}.txt", "w") as f:
        f.write(f"# N={N} h={h} seed={seed} steps={steps} T0={T0} T1={T1}: ||R||={fine:.4f}; ||Q_N||={sq:.4f}\n")
        for i in range(m.shape[0]):
            f.write("".join("#" if inQ[i, j] else ("o" if m[i, j] else ".") for j in range(m.shape[1])) + "\n")
