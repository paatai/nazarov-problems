# Curated by Paata Ivanisvili
# Evidence only (nothing in the proofs depends on this file).
# Part 1: the disc.  For R = Z^2 cap (N D + z) and pairs (a,d) computes
#   I_F = int_{D_{a,d}} |sum_{k in R} w(k-v) e(k.t)| dt   and   delta = delta_{a,d}(R symdiff S, v)
# where S is the closed half-plane below the tangent line at the point xi of the arc whose slope
# has modulus slope_ratio*L_2/L_1 (so slope_ratio in [5/6,6/5] is a matched edge).
# Part 2: junk of a dense family of cusps with a lattice adapted to it (dyadic N, z=0).
import numpy as np, time

def bhat(y):
    return np.sinc(y / 8.0) ** 2          # numpy sinc(x) = sin(pi x)/(pi x)

def nodes(n):                               # 1/2 <= |u| < 1, midpoint rule
    u = .5 + (np.arange(n) + .5) * .5 / n
    return np.concatenate([-u[::-1], u]), np.full(2 * n, .5 / n)

def disc_pair(N, z, a, d, slope_ratio=1.0, nu=24, M1=60, M2=3000):
    L1, L2 = 2 ** a, 2 ** d
    rho = slope_ratio * L2 / L1
    xi = rho / np.sqrt(1 + rho * rho)       # slope of the upper arc at xi is -rho
    q1, q2 = z[0] + N * xi, z[1] + N * np.sqrt(1 - xi * xi)
    v1 = int(np.floor(q1)); al = -rho
    v2 = int(np.floor(q2 - al * (q1 - v1)))
    y0 = q2 - v2 - al * (q1 - v1)
    m1 = np.arange(-M1 * L1, M1 * L1 + 1)
    k1 = v1 + m1
    top = z[1] + np.sqrt(N * N - (k1 - z[0]) ** 2.0)
    nR = np.ceil(top).astype(np.int64) - 1 - v2           # largest m2 in the open disc
    nS = np.ceil(y0 + al * m1).astype(np.int64) - 1       # largest m2 strictly below the line
    B = M2 * L2
    m2 = np.arange(-B, B + 1)
    bw2 = bhat(m2 / L2)
    u, wu = nodes(nu)
    b1 = bhat(m1 / L1)
    E1 = np.exp(2j * np.pi * np.outer(u / L1, m1)) * b1   # t1-grid times m1
    iR = np.clip(nR + B, -1, 2 * B) + 1
    iS = np.clip(nS + B, -1, 2 * B) + 1
    IF = IG = 0.0
    for uu, ww in zip(u, wu):
        cs = np.concatenate([[0], np.cumsum(bw2 * np.exp(2j * np.pi * m2 * uu / L2))])
        IF += ww * (wu * np.abs(E1 @ cs[iR])).sum()
        IG += ww * (wu * np.abs(E1 @ cs[iS])).sum()
    c2 = np.concatenate([[0], np.cumsum(bw2 ** 2)])
    delta = (b1 ** 2 * np.abs(c2[iR] - c2[iS])).sum() / (L1 * L2)
    return IF / (L1 * L2), IG / (L1 * L2), delta, L1 * L1 / (N * L2)

rng = np.random.default_rng(1)
print("Part 1: disc, N = 2^30; columns: int_D |F| (true set), int_D |G| (model), delta, L1^2/(N L2)")
N = 2.0 ** 30
for (a, d) in [(7, 6), (8, 6), (9, 6), (10, 6), (11, 6), (12, 6), (9, 8), (11, 8), (12, 7)]:
    t0 = time.time()
    z = rng.uniform(0, 1, 2)
    r = disc_pair(N, z, a, d)
    print("a=%2d d=%2d  F=%.4f G=%.4f delta=%.2e  L1^2/(N L2)=%.2e  |F-G|<=sqrt(delta): %s (%.0fs)"
          % (a, d, *r, abs(r[0] - r[1]) <= np.sqrt(r[2]) + 1e-3, time.time() - t0), flush=True)
print("unmatched slopes (a,d)=(9,7):")
for sr in [.25, .5, 5 / 6, 1, 6 / 5, 2, 3, 4]:
    r = disc_pair(N, rng.uniform(0, 1, 2), 9, 7, slope_ratio=sr)
    print("  slope*L1/L2=%.3f  F=%.4f G=%.4f" % (sr, r[0], r[1]), flush=True)

# Part 2: bases x = r 2^{-n} (r odd, n>=3) in (0,1/4), heights 2^{-n}/16, all outward; h_i <= x_i.
# (C1): bases of level <= n in I' are at most |I'| 2^n + 1, and h_i >= s means 2^n <= 1/(16 s).
# Lattice N = 2^m, z = 0: every column k1 passes through the base k1/N, of level n = m - v_2(k1).
# In the column the junk of its own cusp are the k2 with 0 <= k2 - N Y <= N h_i, at most N h_i + 1 points;
# the half-widths phi(h_i) <= e^{-64}/64 of other cusps are far below 1/N.
def junk_count(m, x, h):
    N = 2 ** m
    k1 = np.arange(int(np.ceil(N * x / 8)), int(np.floor(8 * N * x)) + 1, dtype=np.int64)
    low = k1 & (-k1)                        # 2^{v_2(k1)} = 2^{m-n}
    Nh = low / 16.0                         # N h_i
    Y = np.sqrt(float(N) ** 2 - k1.astype(float) ** 2)
    up = np.minimum(Nh, N * h)
    cnt = np.floor(Y + up) - np.ceil(Y) + 1
    return int(np.maximum(cnt, 0).sum())
print("Part 2: dense family of cusps, adapted lattice; ratio = count/(N^2 x h)")
for m in [20, 24, 26]:
    N = 2 ** m
    for (x, Nh) in [(2.0 ** -8, 2 ** 6), (2.0 ** -8, 2 ** 10), (N ** -.5, 2.0 ** (0)), (N ** -.5 * 4, 2 ** 4), (2.0 ** -8, N * 2.0 ** -16)]:
        if Nh > N * x * x + 1e-9: continue
        c = junk_count(m, x, Nh / N)
        print("m=%d x=2^%.1f Nh=2^%.1f: count=%d, count/(N x)=%.2f, ratio=%.4f"
              % (m, np.log2(x), np.log2(Nh), c, c / (N * x), c / (N * x * Nh)), flush=True)
