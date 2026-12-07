"""Hostile audit: cross-check Theorem C(i) against Theorem D.

Realise the Theorem D tree S(m,k) (dyadic moves b=0 and splits a=0,b=y from (0,0)) as an explicit relaxed pair (f,G)
on {-1,1}^depth by the concatenation of Theorem C(i) (new coordinate FIRST; leaves are n=0 pairs f = x, G_0 = y).
Check: E f = 0, E G_0 = 0, E[G_j | F_j] = E[d_j f | F_j] for all j (d_j f = (f - f o S_j)/2), and
E Otilde(f,|G|) = (m-1)(1-2^-k) + 1 - Lam sqrt(m) for Otilde = |x| - Lam y.  Also report E|grad f| vs E|G|, showing the
pair is not a cube gradient (the cube functional for this f is much smaller).
Coordinate convention: index bit i  <->  x_{i+1}, x = +1 for bit 0.
"""
import numpy as np


def plan(m, k):
    mv = [("d", 1.0)]
    for j in range(1, m):
        mv += [("s", None)] * k
        mv.append(("d", float(2 ** (k * j))))
    return mv


def build(mv, i, x, y):
    """Return (f, G) arrays for the subtree starting at move i from node (x,y); G has shape (1+n, 2^n)."""
    if i == len(mv):
        return np.array([x]), np.array([[y]])
    kind, a = mv[i]
    if kind == "d":
        b = 0.0
    else:
        a, b = 0.0, y
    yp, ym = np.hypot(a, y + b), np.hypot(a, y - b)
    if kind == "s":
        fp, Gp = build(mv, i + 1, x, yp)          # (x, 2y) continues
        fm, Gm = np.array([x]), np.array([[ym]])  # (x, 0) leaf
    else:
        fp, Gp = build(mv, i + 1, x + a, yp)
        fm, Gm = build(mv, i + 1, x - a, ym)
    # pad to common n with trailing dummies (f independent of them, G_j = 0 there)
    n = max(Gp.shape[0], Gm.shape[0]) - 1

    def pad(f, G):
        n0 = G.shape[0] - 1
        rep = 2 ** (n - n0)
        f2 = np.tile(f, rep)  # new trailing coordinates are high bits
        G2 = np.zeros((1 + n, 2 ** n))
        G2[: n0 + 1] = np.tile(G, (1, rep))
        return f2, G2

    fp, Gp = pad(fp, Gp)
    fm, Gm = pad(fm, Gm)
    N = 2 ** (n + 1)
    idx = np.arange(N)
    eps = np.where(idx & 1, -1.0, 1.0)  # first coordinate = bit 0
    z = idx >> 1
    f = np.where(eps > 0, fp[z], fm[z])
    G0e = np.where(eps > 0, Gp[0][z], Gm[0][z])
    ye = np.where(eps > 0, yp, ym)
    G = np.zeros((2 + n, N))
    safe = ye > 0
    G[0] = np.where(safe, G0e / np.where(safe, ye, 1) * (y + eps * b), G0e)
    G[1] = np.where(safe, G0e / np.where(safe, ye, 1) * (eps * a), 0.0)
    for t in range(1, n + 1):
        G[1 + t] = np.where(eps > 0, Gp[t][z], Gm[t][z])
    return f, G


def cond_exp(h, n, j):
    if j >= n:
        return h.copy()
    low = np.arange(2 ** n) & ((1 << j) - 1)
    s = np.bincount(low, weights=h, minlength=2 ** j)
    c = np.bincount(low, minlength=2 ** j)
    return (s / c)[low]


def check(m, k, Lam):
    f, G = build(plan(m, k), 0, 0.0, 0.0)
    n = G.shape[0] - 1
    idx = np.arange(2 ** n)
    err = 0.0
    grad2 = np.zeros(2 ** n)
    for j in range(1, n + 1):
        dj = (f - f[idx ^ (1 << (j - 1))]) / 2
        grad2 += dj ** 2
        err = max(err, np.abs(cond_exp(G[j], n, j) - cond_exp(dj, n, j)).max())
    normG = np.sqrt((G ** 2).sum(0))
    val = (np.abs(f) - Lam * normG).mean()
    closed = (m - 1) * (1 - 2.0 ** -k) + 1 - Lam * np.sqrt(m)
    cube = (np.abs(f) - Lam * np.sqrt(grad2)).mean()
    print(f"(m,k)=({m},{k}), n={n}: E f={f.mean():.2e}, E G_0={G[0].mean():.2e}, max constraint residual={err:.2e}; "
          f"E[|f| - Lam|G|] = {val:.12f}, closed form {closed:.12f}; cube value E[|f| - Lam|grad f|] = {cube:.6f}")


if __name__ == "__main__":
    Lam = np.pi / 2
    for m, k in [(4, 2), (3, 3), (2, 1), (5, 1)]:
        check(m, k, Lam)
