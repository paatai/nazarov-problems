# Curated by Paata Ivanisvili
"""Hostile numerical tests for constructor_A.md (quasiperiodic-halos). Evidence only.

(1) Proposition 4: mean over t in [T,2T] of ||1-w_t||_A, w_t(j)=e(tG(delta j)), for several profiles G, among them profiles chosen
    to make the norm small (steep sides, symmetric sides, slopes commensurable with the grid).
(2) ||R_N|| for planar halos, 2D FFT; the ratio to (log N)^2.
(3) One dimension: Beatty sets {1<=k<=N: {k gamma}<rho}: ratio to (log N)^2 (upper bound C(log N)^2: Wooley 2026 for finite type).
Run: nice -n 10 python3 growth.py > growth.out"""
import numpy as np
from scipy import fft as sfft

rng = np.random.default_rng(2230)


def A1(seq, over=8):
    """norm in A(Z) of a finite sequence: L^1 norm of the transform, Riemann sum on a grid 'over' times finer"""
    n = int(2 ** np.ceil(np.log2(len(seq) * over)))
    return np.abs(sfft.fft(seq, n)).mean()


print("(1) Proposition 4; means over 24 random t in [T,2T]")
PROF = {
    "trapezoid: 1 on |x|<=1/2, 0 at |x|=1": lambda x: np.clip(2 - 2 * np.abs(x), 0, 1),
    "steep: 1 on |x|<=1, 0 at |x|=1.02": lambda x: np.clip((1.02 - np.abs(x)) / 0.02, 0, 1),
    "staircase (4 steps, slope 20)": lambda x: np.clip(sum(np.clip((1.5 - 0.2 * i - np.abs(x)) * 20, 0, 1) for i in range(4)) / 4, 0, 1),
    "smooth bump, flat top": lambda x: np.where(np.abs(x) <= .5, 1, np.where(np.abs(x) >= 1.5, 0, 0.5 + 0.5 * np.cos(np.pi * np.clip(np.abs(x) - .5, 0, 1)))),
}
for name, G in PROF.items():
    for J in (250, 1000, 4000):
        d = 1 / J
        x = np.arange(-2 * J, 2 * J + 1) * d
        g = G(x)
        row = []
        for T in (4, 16, 64, 256, 1024, 4096, 16384, 65536):
            row.append(np.mean([A1(1 - np.exp(2j * np.pi * t * g)) for t in rng.uniform(T, 2 * T, 24)]))
        print("  %-40s delta=1/%-5d T=4^1..4^8: %s" % (name, J, " ".join("%6.2f" % v for v in row)))

print("(2) planar halos: ||R_N||, ||R_N||/(log N)^2; F=1 on the unit square or disc of half-width 1/2, 0 outside of twice this size")


def planar(F, th, N, over=4):
    m = int(1.02 * N) + 1
    k = np.arange(-m, m + 1)
    a, b = np.meshgrid(k, k, indexing="ij")
    t = np.mod(a * th[0] + b * th[1], 1.0)
    R = (t < F(a / N, b / N)).astype(np.float32)
    n = int(2 ** np.ceil(np.log2(len(k) * over)))
    X = sfft.rfft2(R, s=(n, n), workers=2)
    A = np.abs(X)
    # full-plane mean from the half spectrum
    tot = 2 * A[:, 1:n // 2].sum(dtype=np.float64) + A[:, 0].sum(dtype=np.float64) + A[:, n // 2].sum(dtype=np.float64)
    return tot / n ** 2, int(R.sum())


FS = {"pyramid |x|_inf": lambda x, y: np.clip(2 - 2 * np.maximum(np.abs(x), np.abs(y)), 0, 1),
      "product-type min": lambda x, y: np.clip(2 - 2 * np.abs(x), 0, 1) * (np.abs(y) <= 0.5) + 0.0,
      "cone": lambda x, y: np.clip(2 - 2 * np.hypot(x, y), 0, 1)}
for th, tn in (((2 ** .5 - 1, 3 ** .5 - 1), "(sqrt2-1,sqrt3-1)"), (((5 ** .5 - 1) / 2, 0.0), "(golden,0)")):
    for fn, F in FS.items():
        row = []
        for N in (32, 64, 128, 256, 512):
            v, c = planar(F, th, N)
            row.append("N=%d: %.2f (%.3f)" % (N, v, v / np.log(N) ** 2))
        print("  theta=%-18s F=%-17s %s%s" % (tn, fn, "; ".join(row), "   [not Lipschitz: jump at |y|=1/2]" if fn.startswith("product") else ""))

print("(3) one dimension: ||{1<=k<=N: {k gamma} < rho}||/(log N)^2")
for gn, ga in (("golden", (5 ** .5 - 1) / 2), ("sqrt2-1", 2 ** .5 - 1), ("e-2", np.e - 2)):
    for rn, rho in (("gamma", ga), ("1/2", .5), ("0.1", .1)):
        row = []
        for p in range(6, 21, 2):
            N = 2 ** p
            k = np.arange(1, N + 1)
            row.append(A1((np.mod(k * ga, 1.0) < rho).astype(float), 8) / np.log(N) ** 2)
        print("  gamma=%-8s rho=%-6s N=2^6,2^8,...,2^20: %s" % (gn, rn, " ".join("%.4f" % v for v in row)))
print("(3') one dimension with a Lipschitz profile: ||{k: {k gamma} < F(k/N)}||/(log N)^2, F = trapezoid")
for gn, ga in (("golden", (5 ** .5 - 1) / 2), ("sqrt2-1", 2 ** .5 - 1)):
    row = []
    for p in range(6, 21, 2):
        N = 2 ** p
        k = np.arange(-N, N + 1)
        row.append(A1((np.mod(k * ga, 1.0) < np.clip(2 - 2 * np.abs(k / N), 0, 1)).astype(float), 8) / np.log(N) ** 2)
    print("  gamma=%-8s N=2^6,...,2^20: %s" % (gn, " ".join("%.4f" % v for v in row)))
