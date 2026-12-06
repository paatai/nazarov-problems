"""Triple-class invariant region search, v2 (parallel, finer admissibility, optional margin eta).
Region R_G = { u : u_j <= G(u_{j-1}, u_{j+1}) for all j }, unforced two-sided chain, data in [0,1].
Semi-Lagrangian upper-envelope iteration from G = 1 with constant extension outside the realised box.
usage: python3 hj2.py B n dt iters eta nsamp out.npy
"""
import numpy as np, sys
from numba import njit, prange

B = float(sys.argv[1]); n = int(sys.argv[2]); dt = float(sys.argv[3]); iters = int(sys.argv[4])
eta = float(sys.argv[5]); nsamp = int(sys.argv[6]); out = sys.argv[7]
h = B / (n - 1)


@njit(cache=True)
def interp(G, x, y, h, n):
    if x < 0: x = 0.0
    if y < 0: y = 0.0
    fx = x / h; fy = y / h
    i = int(fx); k = int(fy)
    if i >= n - 1: i = n - 2; fx = n - 1.0
    if k >= n - 1: k = n - 2; fy = n - 1.0
    tx = fx - i; ty = fy - k
    return (G[i, k] * (1 - tx) * (1 - ty) + G[i + 1, k] * tx * (1 - ty) + G[i, k + 1] * (1 - tx) * ty
            + G[i + 1, k + 1] * tx * ty)


@njit(cache=True)
def interp_1d(A, x, h, n):
    fx = x / h; i = int(fx)
    if i >= n - 1: return A[n - 1]
    t = fx - i
    return A[i] * (1 - t) + A[i + 1] * t


@njit(cache=True, parallel=True)
def step(G, h, n, dt, nsamp, eta):
    Gn = G.copy()
    A = np.empty(n); E = np.empty(n)
    for i in range(n):
        A[i] = G[:, i].max()
        E[i] = G[i, :].max()
    incr = np.zeros(n)
    for i in prange(n):
        b = i * h
        for k in range(n):
            d = k * h
            c = G[i, k]
            Ab = interp_1d(A, b, h, n); Ed = interp_1d(E, d, h, n)
            alo = 1e9; ahi = -1.0
            for s in range(nsamp + 1):
                a = Ab * s / nsamp
                if interp(G, a, c, h, n) >= b - 1e-12:
                    if a < alo: alo = a
                    if a > ahi: ahi = a
            if ahi < 0: continue
            elo = 1e9; ehi = -1.0
            for s in range(nsamp + 1):
                e = Ed * s / nsamp
                if interp(G, c, e, h, n) >= d - 1e-12:
                    if e < elo: elo = e
                    if e > ehi: ehi = e
            if ehi < 0: continue
            cdot = b * b - c * d + eta
            best = -1e9
            for sa in range(3):
                a = alo + (ahi - alo) * sa / 2.0
                bdot = a * a - b * c
                for se in range(3):
                    e = elo + (ehi - elo) * se / 2.0
                    ddot = c * c - d * e
                    sb = b - dt * bdot; sd = d - dt * ddot
                    if sb < 0 or sd < 0 or sb > (n - 1) * h or sd > (n - 1) * h:
                        continue
                    val = interp(G, sb, sd, h, n) + dt * cdot
                    if val > best: best = val
            if best > G[i, k]:
                Gn[i, k] = best
                if best - G[i, k] > incr[i]: incr[i] = best - G[i, k]
    return Gn, incr.max()


@njit(cache=True)
def extend(G, h, n):
    m = G.max()
    im = min(int(m / h) + 1, n - 1)
    for i in range(n):
        for k in range(n):
            if i >= im or k >= im:
                G[i, k] = G[min(i, im - 1), min(k, im - 1)]
    return G


G = np.ones((n, n))
for it in range(iters):
    G, mv = step(G, h, n, dt, nsamp, eta)
    G = extend(G, h, n)
    if it % 200 == 0:
        print(it, "t=%.2f" % (it * dt), "max G=%.4f" % G.max(), "incr=%.2e" % mv, flush=True)
    if G.max() > B * 0.98:
        print("REACHED BOX: diverging at this resolution", flush=True)
        break
    if mv < 1e-10:
        print("converged", flush=True)
        break
np.save(out, G)
idx = np.unravel_index(np.argmax(G), G.shape)
print("final max G=%.5f at (b,d)=(%.4f,%.4f)" % (G.max(), idx[0] * h, idx[1] * h))
