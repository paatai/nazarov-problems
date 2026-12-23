# Curated by Paata Ivanisvili
# Evidence only.  (A) the dual inequality  ||R|| >= pi^{-2} | sum_{k in R, k_i != v_i} 1/((k_1-v_1)(k_2-v_2)) |
# for random finite sets R and all v (by FFT convolution);  (B) quadrant plus junk: the same bound for squares
# [0,n)^2 with junk of density eps attached outside, compared with the true norm;  (C) the disc with a dense
# family of cusps and an adapted lattice (dyadic N, z=0): the norm grows like a power of N.
import numpy as np, time
rng = np.random.default_rng(7)

def norm1(A, over=4):
    n = max(A.shape); m = 1
    while m < over * n: m *= 2
    F = np.fft.rfft2(A.astype(np.float64), s=(m, m))
    a = np.abs(F)
    return (2 * a.sum() - a[:, 0].sum() - a[:, -1].sum()) / m / m   # mean of |f| over the m x m grid

def dual(A):
    n1, n2 = A.shape
    k1 = np.arange(-n1 + 1, n1); k2 = np.arange(-n2 + 1, n2)
    h1 = np.where(k1 == 0, 0, 1 / np.where(k1 == 0, 1, k1)); h2 = np.where(k2 == 0, 0, 1 / np.where(k2 == 0, 1, k2))
    s1, s2 = 3 * n1, 3 * n2
    FA = np.fft.rfft2(A.astype(float), s=(s1, s2)); FH = np.fft.rfft2(np.outer(h1, h2), s=(s1, s2))
    C = np.fft.irfft2(FA * np.conj(FH), s=(s1, s2))   # correlation: sum_k A(k) h(k - v) up to index shift
    return np.abs(C).max() / np.pi ** 2

print("(A) random sets: max over v of the dual bound / true norm (must be <= 1)")
worst = 0
for trial in range(60):
    n = int(rng.integers(3, 40)); p = rng.uniform(.05, 1)
    A = rng.random((n, n)) < p
    if trial % 3 == 0: A = np.tril(np.ones((n, n), bool))
    if trial % 3 == 1: A = np.add.outer(np.arange(n), np.arange(n)) % 3 == 0
    if A.sum() == 0: continue
    worst = max(worst, dual(A) / norm1(A, 8))
print("    worst ratio over 60 sets: %.4f" % worst)
for n in [16, 64, 256]:
    A = np.ones((n, n), bool)
    print("    square n=%d: norm=%.4f dual=%.4f  H_{n-1}^2/pi^2=%.4f" % (n, norm1(A, 8), dual(A), (1 / np.arange(1, n)).sum() ** 2 / np.pi ** 2))
print("(B) square [0,n)^2 in the box [-n,n)^2 with random junk of density eps in the other three quadrants")
for n in [128, 512]:
    for eps in [0, .05, .2]:
        A = rng.random((2 * n, 2 * n)) < eps
        A[n:, n:] = True
        print("    n=%d eps=%.2f: norm=%.3f  dual=%.3f  (ln n)^2/pi^2=%.3f" % (n, eps, norm1(A, 4), dual(A), np.log(n) ** 2 / np.pi ** 2), flush=True)
print("(C) disc of radius N=2^m, z=0, with outward cusps at x=r 2^{-n} (|x|<1/4, r odd, n>=3) of height 2^{-n}/16 on the upper arc")
for m in [6, 7, 8, 9, 10]:
    N = 2 ** m
    k = np.arange(-N, N + 1)
    top = np.sqrt(np.maximum(N * N - k.astype(float) ** 2, 0))
    ext = np.zeros(len(k))
    nz = (k != 0) & (np.abs(k) < N / 4)
    low = np.where(nz, np.abs(k) & -np.abs(k), 0)
    ext[nz] = low[nz] / 16.0                           # N h for the cusp based at k/N
    H = N + N // 8
    y = np.arange(-H, H + 1)
    D0 = (k[:, None] ** 2 + y[None, :] ** 2) < N * N
    J = (y[None, :] >= top[:, None]) & (y[None, :] <= (top + ext)[:, None]) & nz[:, None]
    a, b = norm1(D0, 2), norm1(D0 | J, 2)
    print("    N=%4d: disc %.3f (/sqrt N = %.3f), with cusps %.3f (/sqrt N = %.3f), junk points %d" % (N, a, a / N ** .5, b, b / N ** .5, (J & ~D0).sum()), flush=True)
