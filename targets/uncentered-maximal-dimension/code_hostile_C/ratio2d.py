"""Hostile audit C (evidence only): n = 2, cubes, lambda = 1.

f is piecewise constant on the fine cells (side 1/h) of a box. M_h f = sup over squares whose vertices lie on the fine
lattice and which lie in the box. Since this is a sub-family of all squares, M_h f <= M f pointwise, and
    sum_cells (M_h f)^p / sum_cells f^p  <=  R_p(f)   (exterior of the box ignored: a further lower bound).
So R_p^lat >= kappa_2 p/(p-1) is a valid (floating-point) confirmation of Corollary C4(a) for that f, while R_p^lat below
the bound would be inconclusive. The exterior of the box is added through the rigorous bound Mf(x) >= ||f||_1/(N+r)^2 at
l_inf-distance r from the support square of side N. Level-set ratios int_{U_t} f/(t|U_t|) computed with M_h are NOT
reported: the lattice level sets are inner approximations and the ratio is not monotone under them (a first version of
this script gave spurious values up to 1.65 for |x|^-1.5 near its singularity and 1/t for the checkerboard). For
indicators the one-sided check t|{M_h 1_E > t}| >= kappa_2 |E| is valid and is reported.
Usage: nice -n 10 timeout 500 python3 ratio2d.py > ratio2d.txt
"""
import numpy as np, time
from scipy.ndimage import maximum_filter1d

KAPPA2 = 2 - 2 * np.log(2)


def lattice_max(F):
    """M_h on the fine grid: max over all lattice squares (side s cells) containing each cell."""
    L1, L2 = F.shape
    S = np.zeros((L1 + 1, L2 + 1))
    S[1:, 1:] = F.cumsum(0).cumsum(1)
    M = F.copy()
    for s in range(2, min(L1, L2) + 1):
        A = (S[s:, s:] - S[:-s, s:] - S[s:, :-s] + S[:-s, :-s]) / (s * s)   # A[i,j]: square [i,i+s) x [j,j+s)
        B = np.full((L1, L2), -np.inf)
        B[:A.shape[0], :A.shape[1]] = A
        o = (s - 1) - s // 2                      # window [a-s+1, a] in each axis
        B = maximum_filter1d(B, size=s, axis=0, origin=o, mode='constant', cval=-np.inf)
        B = maximum_filter1d(B, size=s, axis=1, origin=o, mode='constant', cval=-np.inf)
        np.maximum(M, B, out=M)
    return M


def brute(F):
    L1, L2 = F.shape
    M = F.copy()
    for s in range(1, min(L1, L2) + 1):
        for i in range(L1 - s + 1):
            for j in range(L2 - s + 1):
                a = F[i:i + s, j:j + s].mean()
                M[i:i + s, j:j + s] = np.maximum(M[i:i + s, j:j + s], a)
    return M


rng = np.random.default_rng(7)
T = rng.random((9, 11)) * (rng.random((9, 11)) < 0.6)
assert np.allclose(lattice_max(T), brute(T)), "lattice_max mismatch"
print("lattice_max agrees with brute force on a random 9x11 array")


def embed(f_unit, h, pad):
    """f given on unit cells (N1 x N2); return fine-grid array with a pad of `pad` unit cells of zeros."""
    F = np.kron(f_unit, np.ones((h, h)))
    return np.pad(F, pad * h)


def tail(L1, p, Nside, padu):
    """rigorous lower bound for int (Mf)^p over {x : l_inf-distance r >= padu from the support square of side Nside}:
    there Mf(x) >= ||f||_1/(Nside+r)^2, and the l_inf-sphere at distance r has length 4(Nside+2r)."""
    from scipy.integrate import quad
    return quad(lambda r: (L1 / (Nside + r) ** 2) ** p * 4 * (Nside + 2 * r), padu, np.inf)[0]


def report(name, F, ps=(1.2, 1.5, 1.8, 2.0, 3.0)):
    t0 = time.time()
    M = lattice_max(F)
    out = [name]
    cell = 1.0 / h ** 2
    L1 = F.sum() * cell
    for p in ps:
        num = (M ** p).sum() * cell + tail(L1, p, NS, pad)
        R = num / ((F ** p).sum() * cell)
        out.append("p=%.1f R>=%.4f bound=%.4f ok=%s" % (p, R, KAPPA2 * p / (p - 1), R >= KAPPA2 * p / (p - 1)))
    if set(np.unique(F)) <= {0.0, 1.0}:
        # restricted inequality of C4(b): t|{M 1_E > t}| >= kappa_2 |E|. Since {M_h > t} is inside {M > t}, a lattice
        # value >= kappa_2 confirms it (for t whose lattice level set stays inside the box).
        ring = np.ones_like(M, bool); ring[2:-2, 2:-2] = False
        tmin = M[ring].max() * 1.01
        ts = np.linspace(max(tmin, 0.05), 0.999, 300)
        vals = [t * (M > t).sum() / F.sum() for t in ts]
        i = int(np.argmin(vals))
        out.append("min over t in [%.3f,0.999] of t|U_t^lat|/|E| = %.4f at t=%.3f (kappa_2 = %.4f)" % (ts[0], vals[i], ts[i], KAPPA2))
    out.append("%.1fs" % (time.time() - t0))
    print(" | ".join(out), flush=True)


NS = 32


h, pad = 3, 16
N = 32
# 1. square with two unit holes, gap 8 (scaled-down V_* geometry)
E = np.ones((N, N)); E[15, 11] = 0; E[15, 20] = 0
report("two-hole square 32^2", embed(E, h, pad))
# 2. random indicators
for dens in (0.5, 0.8, 0.95):
    report("random indicator dens %.2f" % dens, embed((rng.random((N, N)) < dens).astype(float), h, pad))
# 3. checkerboard indicator
cb = (np.add.outer(np.arange(N), np.arange(N)) % 2 == 0).astype(float)
report("checkerboard", embed(cb, h, pad))
# 4. l_inf-radial power functions (K-radial non-increasing: R_p >= p/(p-1) by Theorem E(a))
x = (np.arange(N * h) + 0.5) / h - N / 2
X, Y = np.meshgrid(x, x, indexing='ij')
r = np.maximum(np.abs(X), np.abs(Y))
for a in (0.5, 1.0, 1.5):
    F = np.pad(np.minimum(r, N / 2) ** (-a) * (r < N / 2), pad * h)
    report("|x|_inf^-%.1f on [-16,16]^2" % a, F)
# 5. random multi-level functions
for k in range(2):
    G = rng.lognormal(0, 1.0, (N, N)) * (rng.random((N, N)) < 0.7)
    report("random lognormal #%d" % k, embed(G, h, pad))
# 6. Swiss cheese: holes on a lattice of period 4
SC = np.ones((N, N)); SC[1::4, 1::4] = 0
report("swiss cheese period 4", embed(SC, h, pad))
