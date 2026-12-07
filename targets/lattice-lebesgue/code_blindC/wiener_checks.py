"""Evidence-only numerics for blind_reconstruction_C.md (single-threaded numpy FFT).

wiener(f): approximates int_{T^2} |sum_k f(k) e(k.t)| dt by the mean of |F| on a P x P grid (P = oversampling * size).
Checks:
  (1) C1 with Fejer-tent weights psi(k) = (1-|k1-v1|/M)_+ (1-|k2-v2|/M)_+ on random f;
  (2) ||psi||_W = 1 for the tent;
  (3) a clean right-angle corner: ||R|| and ||1_R psi|| versus the proved lower-bound shape;
  (4) ||Z^2 cap (N W_O + b)|| for a few N (W_O = square + four thin spikes), versus ln^2 N.
"""
import math
import numpy as np

rng = np.random.default_rng(12345)


def wiener(f, over=8):
    n1, n2 = f.shape
    P1, P2 = over * n1, over * n2
    F = np.fft.fft2(f, s=(P1, P2))
    return float(np.mean(np.abs(F)))


def tent(shape, v, M):
    k1 = np.arange(shape[0])[:, None]
    k2 = np.arange(shape[1])[None, :]
    return np.clip(1 - np.abs(k1 - v[0]) / M, 0, None) * np.clip(1 - np.abs(k2 - v[1]) / M, 0, None)


def check_C1(trials=20, n=40):
    worst = -np.inf
    for _ in range(trials):
        f = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))
        f *= rng.random((n, n)) < 0.5
        M = int(rng.integers(2, n // 2))
        v = rng.integers(0, n, size=2)
        psi = tent((n, n), v, M)
        worst = max(worst, wiener(f * psi) / wiener(f))
    return worst


def corner_set(n, p, r):
    """R = Z^2 cap (p + [0,inf)^2) cap B(p, r), inside an n x n box (convex type clean corner, radius r)."""
    k1 = np.arange(n)[:, None]
    k2 = np.arange(n)[None, :]
    return ((k1 >= p[0]) & (k2 >= p[1]) & ((k1 - p[0]) ** 2 + (k2 - p[1]) ** 2 < r * r)).astype(float)


def W_O_lattice(N, b):
    """Z^2 cap (N W_O + b); g = piecewise-linear interpolation of exp(-1/s) at s=1/j (j>=1), g(0)=0."""
    js = np.arange(1, 2000)
    s_nodes = np.concatenate([[0.0], 1.0 / js[::-1]])
    g_nodes = np.concatenate([[0.0], np.exp(-js[::-1].astype(float))])

    def g(s):
        return np.interp(s, s_nodes, g_nodes)

    lo = int(math.floor(-N + b[0])) - 2
    hi = int(math.ceil(2 * N + max(b))) + 2
    xs = np.arange(lo, hi + 1)
    X, Y = np.meshgrid(xs, xs, indexing="ij")
    x = (X - b[0]) / N
    y = (Y - b[1]) / N
    inside = (x >= 0) & (x <= 1) & (y >= 0) & (y <= 1)
    # T1: x = 2 - s, 0 < s <= 1, |y - 1/2| <= g(s); others by rotation about (1/2,1/2)
    for (u, w) in [(x, y), (1 - y, x), (1 - x, 1 - y), (y, 1 - x)]:
        s = 2 - u
        inside |= (s > 0) & (s <= 1) & (np.abs(w - 0.5) <= g(np.clip(s, 0, 1)))
    return inside.astype(float)


if __name__ == "__main__":
    print("(1) C1: max ||f psi||/||f|| over random trials =", check_C1())
    psi = tent((64, 64), (30, 33), 17)
    print("(2) ||tent||_W =", wiener(psi))
    for r in [24, 48, 96]:
        n = int(1.2 * r) + 4
        p = (1.5, 2.0)
        R = corner_set(n, p, r)
        rho = (r - 4) / 3
        M = math.ceil(2 * rho + 1)
        v = (round(p[0]), round(p[1]))
        psiR = tent(R.shape, v, M)
        lb = (1 / 16) * (max(math.log(math.floor(rho)), 0) ** 2 - math.log(math.e + 1) ** 2)
        print(f"(3) r={r}: ||R||={wiener(R, 4):.3f}, ||1_R psi||={wiener(R * psiR, 4):.3f},"
              f" proved bound / C0^2 = {lb:.3f}")
    for N in [1, 2, 8, 64]:
        Q = np.ones((N, N))
        nQ = wiener(Q, 16)
        # C6 literal statement with R = Q_N, any r: needs nQ >= (C0^2/16)[ln^2(0.0318 r) - 2.41];
        # with C0 <= 4/pi^2 this already fails once ln(0.0318 r) > sqrt(2.41 + 16 nQ / C0^2).
        C0 = 4 / math.pi ** 2
        rfail = math.exp(math.sqrt(2.41 + 16 * nQ / C0 ** 2)) / 0.0318
        print(f"(5) ||Q_{N}|| = {nQ:.4f}; literal C6 fails for r > {rfail:.3e} even with C0 = 4/pi^2")
    for N in [20, 40, 80, 120]:
        A = W_O_lattice(N, (0.3, 0.7))
        print(f"(4) N={N}: |A|={int(A.sum())}, ||A||={wiener(A, 4):.3f}, ln^2 N={math.log(N)**2:.3f}")
