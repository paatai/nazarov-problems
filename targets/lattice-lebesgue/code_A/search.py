"""Local search for finite R with Q=[0,N)^2 subset R subset B=[-h N,(1+h) N)^2 minimising ||R|| = ||F_R||_{L^1(T^2)}.

Moves: flip one point of B \\ Q (add or remove). Greedy best-improvement sweeps (all flips evaluated exactly on the grid),
then simulated annealing with random flips, then greedy again. Objective on an M x M grid with M = g * side; the best set is
re-evaluated on a finer grid (two resolutions) at the end.

Usage: python3 search.py N h g seed n_anneal
"""
import sys
import time
import numpy as np
from wiener import wiener_norm_checked


def setup(N, h, g):
    a = int(round(h * N))
    side = N + 2 * a
    M = g * side
    x = np.arange(M) / M
    ks = np.arange(side) - a
    E = np.exp(2j * np.pi * np.outer(ks, x)).astype(np.complex64)
    inQ = np.zeros((side, side), dtype=bool)
    inQ[a:a + N, a:a + N] = True
    return a, side, M, E, inQ


def field(mask, E):
    return (E.T @ mask.astype(np.complex64) @ E).T  # F[x1,x2] = sum_k mask[k1,k2] e(k1 x1) e(k2 x2)


def greedy(mask, F, E, inQ, M, max_sweeps=200, chunk=128):
    cand = np.argwhere(~inQ)
    cur = float(np.abs(F).mean())
    for sweep in range(max_sweeps):
        best_val, best_k = cur, None
        for s in range(0, len(cand), chunk):
            c = cand[s:s + chunk]
            sign = np.where(mask[c[:, 0], c[:, 1]], -1.0, 1.0).astype(np.float32)
            D = sign[:, None, None] * E[c[:, 0]][:, :, None] * E[c[:, 1]][:, None, :]
            vals = np.abs(F[None] + D).mean(axis=(1, 2))
            i = int(np.argmin(vals))
            if vals[i] < best_val - 1e-9:
                best_val, best_k = float(vals[i]), tuple(c[i])
        if best_k is None:
            break
        k1, k2 = best_k
        sgn = -1.0 if mask[k1, k2] else 1.0
        mask[k1, k2] = not mask[k1, k2]
        F += sgn * np.outer(E[k1], E[k2])
        cur = best_val
    return mask, F, cur


def anneal(mask, F, E, inQ, M, n_steps, T0, T1, rng):
    cand = np.argwhere(~inQ)
    cur = float(np.abs(F).mean())
    best = cur
    best_mask = mask.copy()
    for t in range(n_steps):
        T = T0 * (T1 / T0) ** (t / max(1, n_steps - 1))
        k1, k2 = cand[rng.integers(len(cand))]
        sgn = -1.0 if mask[k1, k2] else 1.0
        D = sgn * np.outer(E[k1], E[k2])
        val = float(np.abs(F + D).mean())
        if val < cur or rng.random() < np.exp(-(val - cur) / T):
            mask[k1, k2] = not mask[k1, k2]
            F += D
            cur = val
            if cur < best:
                best = cur
                best_mask = mask.copy()
    return best_mask, best


def run(N, h, g, seed, n_anneal):
    rng = np.random.default_rng(seed)
    a, side, M, E, inQ = setup(N, h, g)
    out = {}
    starts = {"square": inQ.copy(), "full_box": np.ones_like(inQ)}
    r = rng.random(inQ.shape) < 0.5
    starts["random_half"] = r | inQ
    for name, m0 in starts.items():
        t0 = time.time()
        mask = m0.copy()
        F = field(mask, E)
        mask, F, v = greedy(mask, F, E, inQ, M)
        if n_anneal > 0:
            mask2, _ = anneal(mask.copy(), F.copy(), E, inQ, M, n_anneal, 0.05, 0.002, rng)
            F2 = field(mask2, E)
            mask2, F2, v2 = greedy(mask2, F2, E, inQ, M)
            if v2 < v:
                mask, v = mask2, v2
        fine, err = wiener_norm_checked(mask.astype(float), factor=8)
        out[name] = (v, fine, err, int(mask.sum()), mask)
        print(f"N={N} h={h} start={name}: grid(g={g}) {v:.4f}; fine {fine:.4f} (+-{err:.3f}); |R|={int(mask.sum())}; "
              f"{time.time()-t0:.1f}s", flush=True)
    sq, sq_err = wiener_norm_checked(inQ.astype(float), factor=8)
    print(f"N={N}: ||Q_N|| = {sq:.4f}; (ln N)^2 = {np.log(N)**2:.3f}; ln N = {np.log(N):.3f}", flush=True)
    return out, sq


if __name__ == "__main__":
    N = int(sys.argv[1]); h = float(sys.argv[2]); g = int(sys.argv[3]); seed = int(sys.argv[4]); na = int(sys.argv[5])
    out, sq = run(N, h, g, seed, na)
    best = min(out.items(), key=lambda kv: kv[1][1])
    name, (v, fine, err, size, mask) = best
    np.save(f"/tmp/ll/best_N{N}_h{h}.npy", mask)
    a = int(round(h * N))
    with open(f"best_N{N}_h{h}.txt", "w") as f:
        f.write(f"# N={N} h={h} grid factor {g} seed {seed} anneal {na}; best start {name}; ||R||={fine:.4f}+-{err:.3f}; "
                f"||Q_N||={sq:.4f}; rows k1=-{a}..{N+a-1}, columns k2; '#'=Q, 'o'=R minus Q\n")
        inQ = np.zeros_like(mask); inQ[a:a + N, a:a + N] = True
        for i in range(mask.shape[0]):
            f.write("".join("#" if inQ[i, j] else ("o" if mask[i, j] else ".") for j in range(mask.shape[1])) + "\n")
