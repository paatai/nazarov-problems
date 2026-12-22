"""Curated by Paata Ivanisvili

Numerical sanity checks (no proof depends on them), n = 2:
 1. ||R|| for R = Z^2 cap N W_u, W_u = {F > u}, F Lipschitz (a=1) or Hoelder
    (a=1/2), compared with ln^2 N and with the fibre sum
    S = sum_j ||row_j|| / j  (Hanson: ||R|| >= C_0 S).
 2. Bad rows standing first: J_b rows with one point, then full rows.
 3. Coset restriction ||R cap (x + q Z^2)|| <= ||R||, all x mod q.
 4. Coset trick: W = disc, R = lattice points of N W with N^{2-eps} points
    removed / added at random; a coset that misses all changes exists and its
    norm is the norm of a disc of radius N/q.
Norms are means of |sum| over a grid (FFT), at least 6 times finer than the
degree in every coordinate.
"""
import sys
import numpy as np

sys.stdout.reconfigure(line_buffering=True)
rng = np.random.default_rng(5)


def norm2(A, over=6):
    """A: 0/1 array; mean of |DFT| on a zero-padded grid, column by column"""
    n1, n2 = A.shape
    M1 = 1 << int(np.ceil(np.log2(over * n1)))
    M2 = 1 << int(np.ceil(np.log2(over * n2)))
    B = np.fft.fft(A.astype(np.complex64), n=M2, axis=1).astype(np.complex64)
    tot = 0.0
    for s in range(0, M2, 256):
        tot += np.abs(np.fft.fft(B[:, s : s + 256], n=M1, axis=0)).sum()
    return tot / (M1 * M2)


def norm1_rows(A, over=16):
    M = 1 << int(np.ceil(np.log2(over * A.shape[1])))
    return np.abs(np.fft.fft(A, n=M, axis=1)).mean(axis=1)


def field(a, K=9):
    ph = rng.uniform(0, 2 * np.pi, (K, 2))
    ang = rng.uniform(0, 2 * np.pi, (K, 2))

    def F(x, y):
        s = 0.0
        for k in range(K):
            lam = 2.0 ** k
            for j in range(2):
                s = s + lam ** (-a) * np.cos(
                    2 * np.pi * lam * (np.cos(ang[k, j]) * x + np.sin(ang[k, j]) * y) / 3 + ph[k, j])
        cut = np.clip(2.0 - np.maximum(np.abs(x), np.abs(y)), 0, 1)
        return np.maximum((3.0 + s) * cut, 0.0)

    return F


def part1():
    print("1. a, u/max, N, |R|, ||R||, ||R||/ln^2 N, ||R||/S")
    for a in (1.0, 0.5):
        F = field(a)
        g = np.linspace(-2, 2, 401)
        mx = F(g[None, :], g[:, None]).max()
        for fr in (0.5, 0.8):
            for N in (16, 32, 64, 128):
                k = np.arange(-2 * N, 2 * N + 1) / N
                A = (F(k[None, :], k[:, None]) > fr * mx).astype(float)
                keep = A.any(axis=1)
                rn = norm1_rows(A[keep])
                S = (rn / np.arange(1, len(rn) + 1)).sum()
                v = norm2(A)
                print(f"   {a:3.1f} {fr:4.2f} {N:4d} {int(A.sum()):7d} {v:8.3f} {v / np.log(N) ** 2:7.3f} {v / S:7.3f}")


def part2():
    print("2. N, J_b, ||R||, ln((P+1)/(J_b+1)) ln N, ratio")
    for N in (64, 128):
        for Jb in (0, 8, N // 4, N):
            A = np.zeros((Jb + N, 2 * N))
            for j in range(Jb):
                A[j, (3 * j * j) % (2 * N)] = 1  # one point per bad row
            A[Jb:, :N] = 1
            v = norm2(A)
            h = np.log((Jb + N + 1) / (Jb + 1)) * np.log(N)
            print(f"   {N:4d} {Jb:4d} {v:8.3f} {h:8.3f} {v / h:7.3f}")


def part3():
    print("3. max over x of ||R cap (x+qZ^2)|| / ||R||")
    for trial in range(3):
        n = 24
        A = (rng.uniform(size=(n, n)) < (0.3, 0.6, 0.9)[trial]).astype(float)
        full = norm2(A, over=8)
        for q in (2, 3, 5):
            best = 0.0
            for x in range(q):
                for y in range(q):
                    B = np.zeros_like(A)
                    B[x::q, y::q] = A[x::q, y::q]
                    best = max(best, norm2(B, over=8))
            print(f"   density {(0.3, 0.6, 0.9)[trial]:.1f} q={q}: {best / full:6.3f}")


def part4():
    print("4. disc radius N, N^(3/2) random flips, q = ceil(N^(7/8)) resp. smaller q with a free class")
    for N in (64, 256, 1024):
        k = np.arange(-N, N + 1)
        inside = (k[:, None] ** 2 + k[None, :] ** 2) < N * N
        m = int(N ** 1.5)
        fl = rng.integers(0, 2 * N + 1, (m, 2))
        for q in range(2, 2 * N):
            cls = np.zeros((q, q), dtype=bool)
            cls[fl[:, 0] % q, fl[:, 1] % q] = True
            if not cls.all():
                break
        x, y = np.argwhere(~cls)[0]
        sub = inside[x::q, y::q].astype(float)
        print(f"   N={N}: flips {m}, first q with a free class: {q} (N^(3/4)={N ** 0.75:.0f}), norm of the free coset {norm2(sub):.3f}")


if __name__ == "__main__":
    for c in (sys.argv[1] if len(sys.argv) > 1 else "1234"):
        globals()["part" + c]()
