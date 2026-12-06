"""Count point-to-point maximal directed paths in d = 2 (evidence only).

For x = (n/2, n/2) and a batch of B i.i.d. environments, dynamic programming over the box [0, x]:
  W(z) = w_z + max(W(z - e1), W(z - e2)),  C(z) = sum of C over predecessors attaining the max.
Weights are exact integers, so ties are exact. Reports E[log2 C]/n, P(C = 1), P(log2 C <= 0.05 n).
"""
import sys
import numpy as np

K_SCALE = 50


def sample(law, rng, size):
    if law == "bern":  # finite Theta = {0, 1}, the DKNPS setting
        return rng.integers(0, 2, size=size).astype(np.int64)
    if law == "geom":  # Theta = N, P(w = k) = 2^{-k-1}: Case T1, unbounded
        return (rng.geometric(0.5, size=size) - 1).astype(np.int64)
    if law == "nonatomic_sup":  # Theta = {1 - 2^{-k}}, P = 2^{-k}: bounded, sup not an atom (Case T1)
        k = np.minimum(rng.geometric(0.5, size=size), K_SCALE)
        return (np.int64(2) ** K_SCALE - np.int64(2) ** (K_SCALE - k)).astype(np.int64)
    if law == "poly3":  # P(w >= k) = (k+1)^{-3}: no exponential moment (Prop B regime)
        u = rng.random(size)
        return (np.floor(u ** (-1.0 / 3.0)) - 1).astype(np.int64)
    raise ValueError(law)


def run(law, n, B, seed):
    rng = np.random.default_rng(seed)
    a = n // 2
    b = n - a
    W_prev = None
    C_prev = None
    for i in range(a + 1):
        W_row = np.empty((B, b + 1), dtype=np.int64)
        C_row = np.empty((B, b + 1), dtype=np.float64)
        for j in range(b + 1):
            w = sample(law, rng, B)
            if i == 0 and j == 0:
                W_row[:, 0] = w
                C_row[:, 0] = 1.0
                continue
            if i == 0:
                W_row[:, j] = W_row[:, j - 1] + w
                C_row[:, j] = C_row[:, j - 1]
                continue
            if j == 0:
                W_row[:, 0] = W_prev[:, 0] + w
                C_row[:, 0] = C_prev[:, 0]
                continue
            up, left = W_prev[:, j], W_row[:, j - 1]
            m = np.maximum(up, left)
            W_row[:, j] = m + w
            C_row[:, j] = np.where(up == m, C_prev[:, j], 0.0) + np.where(left == m, C_row[:, j - 1], 0.0)
        W_prev, C_prev = W_row, C_row
    C = C_prev[:, b]
    lg = np.log2(C)
    return lg.mean() / n, (C == 1).mean(), (lg <= 0.05 * n).mean()


if __name__ == "__main__":
    laws = sys.argv[1].split(",")
    ns = [int(t) for t in sys.argv[2].split(",")]
    B = int(sys.argv[3])
    for law in laws:
        for n in ns:
            r, p1, psmall = run(law, n, B, seed=12345 + n)
            print(f"{law:14s} n={n:4d} B={B}  E[log2 C]/n={r:.4f}  P(C=1)={p1:.5f}  P(log2 C<=0.05n)={psmall:.5f}",
                  flush=True)
