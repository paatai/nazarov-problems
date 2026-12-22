# Curated by Paata Ivanisvili
"""Numerical sanity check (evidence only, not a proof) of Lemma 3 of constructor_A2.md in d = 2.

For f in L^p(3R), g in L^q(R) with normalized norms <= 1, compare two cut-offs eta on R = [0,1)^2:
  naive  : eta = min(1, dist(x, R^c)/theta)
  adapted: eta = min(1, u/theta), u = distance to R^c with free travel inside the bad cubes 9P_i (Step 1-2 of Lemma 3)
and evaluate  J(eta) = int_{3R} int_R f(x) g(y) |eta(x)-eta(y)| |x-y|^{-2} dx dy
by the coarea formula (levels s) and FFT convolutions with a truncated kernel |x|^{-2}.
"""
import heapq
import sys
import numpy as np
from scipy.signal import fftconvolve

D = 2


def kernel(n, h):
    # |x|^{-2} at grid offsets, on the box |x|_inf < 3; diagonal cell: average of |x|^{-2} outside radius h/2
    m = 3 * n
    r = np.arange(-m, m + 1) * h
    X, Y = np.meshgrid(r, r, indexing="ij")
    R2 = X ** 2 + Y ** 2
    K = np.where(R2 > 0, 1.0 / np.maximum(R2, 1e-300), 0.0)
    return K


def J(f, g, eta, K, h, levels=24):
    # f on the 3R grid (3n x 3n), g on the 3R grid but supported in R; eta on the 3R grid
    s = (np.arange(levels) + 0.5) / levels
    tot = 0.0
    for t in s:
        A = (eta > t)
        fA = f * A; fB = f * (~A)
        gA = g * A; gB = g * (~A)
        tot += np.sum(fA * fftconvolve(gB, K, mode="same"))
        tot += np.sum(fB * fftconvolve(gA, K, mode="same"))
    return tot / levels * h ** 4


def bad_boxes(F, n, h, L):
    # F on the 3R grid; grid index i in [0,3n) corresponds to x = (i - n + 0.5) h; R = [0,1)^2 -> i in [n, 2n)
    S = np.zeros((3 * n + 1, 3 * n + 1))
    S[1:, 1:] = np.cumsum(np.cumsum(F, 0), 1) * h * h

    def box(i0, i1, j0, j1):
        i0, j0 = max(i0, 0), max(j0, 0); i1, j1 = min(i1, 3 * n), min(j1, 3 * n)
        return S[i1, j1] - S[i0, j1] - S[i1, j0] + S[i0, j0]

    chosen = []
    k = 0
    while n >> k >= 1:
        side = n >> k            # cells per dyadic cube of side 2^-k
        cand = []
        for a in range(-n // side - 1, 2 * n // side + 2):
            for b in range(-n // side - 1, 2 * n // side + 2):
                i0 = n + a * side; j0 = n + b * side      # cube P = [i0,i0+side) x [j0,j0+side)
                m = box(i0 - side, i0 + 2 * side, j0 - side, j0 + 2 * side)
                if m >= L * side * h:
                    cand.append((i0, j0, side))
        for (i0, j0, side) in cand:
            B = (i0 - side, i0 + 2 * side, j0 - side, j0 + 2 * side)
            if all(B[1] <= C[0] or C[1] <= B[0] or B[3] <= C[2] or C[3] <= B[2] for C, _ in chosen):
                chosen.append((B, side))
        k += 1
    E = np.zeros((3 * n, 3 * n), bool)
    diam = 0.0
    for (B, side) in chosen:
        i0, j0 = B[0] + side, B[2] + side    # corner of P
        a0, a1 = max(i0 - 4 * side, 0), min(i0 + 5 * side, 3 * n)
        b0, b1 = max(j0 - 4 * side, 0), min(j0 + 5 * side, 3 * n)
        E[a0:a1, b0:b1] = True
        diam += 9 * np.sqrt(2) * side * h
    return E, diam


def path_metric(E, n, h):
    # Dijkstra on the 3R grid (8 neighbours), edge cost = length * (fraction outside E), sources = cells outside R
    N = 3 * n
    u = np.full((N, N), np.inf)
    inside = np.zeros((N, N), bool); inside[n:2 * n, n:2 * n] = True
    pq = []
    for i in range(N):
        for j in range(N):
            if not inside[i, j]:
                u[i, j] = 0.0
    # boundary sources only
    for i in range(N):
        for j in range(N):
            if u[i, j] == 0.0 and (n - 1 <= i <= 2 * n and n - 1 <= j <= 2 * n):
                heapq.heappush(pq, (0.0, i, j))
    nb = [(1, 0, 1.0), (-1, 0, 1.0), (0, 1, 1.0), (0, -1, 1.0), (1, 1, 2 ** .5), (1, -1, 2 ** .5), (-1, 1, 2 ** .5), (-1, -1, 2 ** .5)]
    while pq:
        du, i, j = heapq.heappop(pq)
        if du > u[i, j]:
            continue
        for di, dj, w in nb:
            a, b = i + di, j + dj
            if 0 <= a < N and 0 <= b < N:
                c = 0.5 * ((not E[i, j]) + (not E[a, b])) * w * h
                if du + c < u[a, b] - 1e-15:
                    u[a, b] = du + c
                    heapq.heappush(pq, (u[a, b], a, b))
    return u


def normalize(f, g, p, q, n, h):
    fp = (np.sum(f ** p) * h * h / 9.0) ** (1 / p)
    R = slice(n, 2 * n)
    gq = (np.sum(g[R, R] ** q) * h * h) ** (1 / q)
    f = f / fp
    gg = np.zeros_like(g); gg[R, R] = g[R, R] / gq
    return f, gg


def example(kind, n, h, p, q, rng):
    N = 3 * n
    x = (np.arange(N) - n + 0.5) * h
    X, Y = np.meshgrid(x, x, indexing="ij")
    if kind == "point":          # both concentrate at a boundary point (1D-type obstruction)
        r = np.hypot(X - 0.0, Y - 0.37) + h
        f = r ** (-2 / p * 0.98); g = r ** (-2 / q * 0.98)
    elif kind == "wire":         # both concentrate on a segment crossing the boundary into the middle
        t = np.where((X > -0.3) & (X < 0.6), np.abs(Y - 0.37), np.hypot(np.maximum(-0.3 - X, 0) + np.maximum(X - 0.6, 0), Y - 0.37)) + h
        f = t ** (-1 / p * 0.98); g = t ** (-1 / q * 0.98)
    elif kind == "grid":         # wire grid with funnels, exponent a slightly below d-1 = 1
        s = 1.0 / 8
        t = np.abs((Y / s) % 1.0 - 0.5) * s + h
        a = 0.95
        f = (s / t) ** (a / p); g = (s / t) ** (a / q)
    elif kind == "balls":        # f, g concentrated on small balls (radius 4h) on both sides of the same boundary point
        f = np.full((N, N), 1e-6); g = np.full((N, N), 1e-6)
        f[np.hypot(X + 4 * h, Y - 0.37) < 4 * h] = 1.0
        g[np.hypot(X - 4 * h, Y - 0.37) < 4 * h] = 1.0
    elif kind == "wirew":        # wire of width 4h crossing the boundary into the middle of R
        f = np.full((N, N), 1e-6); g = np.full((N, N), 1e-6)
        W = (np.abs(Y - 0.37) < 4 * h) & (X > -0.3) & (X < 0.6)
        f[W] = 1.0; g[W] = 1.0
    elif kind == "random":       # random point masses at many scales
        f = np.full((N, N), 1e-3); g = np.full((N, N), 1e-3)
        for _ in range(60):
            i, j = rng.integers(0, N, 2); r0 = 2 ** rng.integers(0, 5)
            f[max(i - r0, 0):i + r0, max(j - r0, 0):j + r0] += (r0 * h) ** (-2 / p) * rng.random()
            i, j = rng.integers(n, 2 * n, 2)
            g[max(i - r0, 0):i + r0, max(j - r0, 0):j + r0] += (r0 * h) ** (-2 / q) * rng.random()
    else:
        raise ValueError(kind)
    return normalize(f, g, p, q, n, h)


def main():
    p = q = float(sys.argv[1]) if len(sys.argv) > 1 else 1.15
    L = float(sys.argv[2]) if len(sys.argv) > 2 else 40.0
    sizes = [int(v) for v in sys.argv[3].split(",")] if len(sys.argv) > 3 else [32, 64, 128]
    theta = 0.1
    rng = np.random.default_rng(1)
    print(f"d=2, p=q={p}, 1/p+1/q={2/p:.3f}; theta={theta}, L={L}")
    print("kind     n    J_naive     J_adapted   |{eta!=1}|_adapted   sum diam(9P_i)")
    for kind in (sys.argv[4].split(",") if len(sys.argv) > 4 else ("point", "wire", "grid", "random")):
        for n in sizes:
            h = 1.0 / n
            f, g = example(kind, n, h, p, q, rng)
            F = f ** p + g ** q
            K = kernel(n, h)
            x = (np.arange(3 * n) - n + 0.5) * h
            X, Y = np.meshgrid(x, x, indexing="ij")
            dist = np.minimum(np.minimum(X, 1 - X), np.minimum(Y, 1 - Y))
            eta0 = np.clip(dist / theta, 0, 1) * (dist > 0)
            E, diam = bad_boxes(F, n, h, L)
            u = path_metric(E, n, h)
            eta1 = np.clip(u / theta, 0, 1) * (dist > 0)
            R = slice(n, 2 * n)
            meas = np.mean(eta1[R, R] < 1)
            J0 = J(f, g, eta0, K, h); J1 = J(f, g, eta1, K, h)
            print(f"{kind:7s} {n:4d}  {J0:10.3f}  {J1:10.3f}      {meas:6.3f}            {diam:6.3f}", flush=True)


if __name__ == "__main__":
    main()
