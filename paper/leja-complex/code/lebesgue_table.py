"""Discrete Leja / tau-Leja sequences on boundary grids and their Lebesgue constants (evidence only; Table 1 of the paper).

Leja points are chosen on a fine grid G of the outer boundary (20000 points; 40000 for the evaluation grid Z).
Lambda_n is the maximum of the Lebesgue function over the finer grid Z.  In the modes 'rand' and 'near' the
condition |omega_k(x_k)| >= tau max|omega_k| is imposed relative to the grid maximum; 'rand' picks a random
admissible grid point and 'near' the admissible grid point nearest to the previous point.  For the disc rows the
candidates lie on the unit circle, which contains all points x_k, k >= 1 (Theorem C(1)).
Single-threaded numpy; runs in about 7 s:  python3 lebesgue_table.py > lebesgue_table.txt
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
import sys
import numpy as np

np.seterr(divide="ignore", invalid="ignore")


def arc_grid(alpha, M):
    t = np.cos(np.pi * (np.arange(M) + 0.5) / M)  # arcsine-distributed parameter, resolves endpoints
    return np.exp(1j * alpha * t)


def circle_grid(M, c=0.0, r=1.0):
    return c + r * np.exp(2j * np.pi * (np.arange(M) + 0.37) / M)


def ellipse_grid(a, b, M):
    t = 2 * np.pi * (np.arange(M) + 0.37) / M
    return a * np.cos(t) + 1j * b * np.sin(t)


def leja(G, n, x0, tau=1.0, mode="max", rng=None):
    """mode='max': exact discrete Leja; 'rand': uniform among grid points with |w| >= tau max;
    'near': admissible point nearest to the previous point (clustering adversary)."""
    pts = [x0]
    lp = np.log(np.abs(G - x0))
    for k in range(1, n):
        m = lp.max()
        if mode == "max" or tau >= 1:
            i = int(np.argmax(lp))
        else:
            adm = np.nonzero(lp >= m + np.log(tau))[0]
            if mode == "rand":
                i = int(rng.choice(adm))
            else:
                i = int(adm[np.argmin(np.abs(G[adm] - pts[-1]))])
        pts.append(G[i])
        lp = lp + np.log(np.abs(G - G[i]))
    return np.array(pts)


def lebesgue(x, Z):
    n = len(x)
    if n == 1:
        return 1.0
    L = np.log(np.abs(Z[None, :] - x[:, None]))  # n x M
    S = L.sum(axis=0)
    D = np.log(np.abs(x[:, None] - x[None, :]))
    np.fill_diagonal(D, 0.0)
    W = D.sum(axis=1)
    E = S[None, :] - L - W[:, None]
    fin = np.isfinite(S)
    val = np.exp(E[:, fin]).sum(axis=0)
    return float(val.max())


def run(name, G, Z, x0, ns, **kw):
    x = leja(G, max(ns), x0, **kw)
    out = []
    for n in ns:
        out.append(lebesgue(x[:n], Z))
    ln = np.log(ns[len(ns) // 2:])
    la = np.log(out[len(ns) // 2:])
    slope = np.polyfit(ln, la, 1)[0]
    print("%-38s " % name + " ".join("%d:%.2f" % (n, v) for n, v in zip(ns, out)) + "   slope(2nd half)=%.2f" % slope)
    sys.stdout.flush()
    return out


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    ns = [8, 16, 32, 64, 128, 256]
    M, Me = 20000, 40000
    for alpha in (0.5, 1.2, 2.0, 3.0):
        G, Z = arc_grid(alpha, M), arc_grid(alpha, Me)
        run("arc alpha=%.1f x0=end" % alpha, G, Z, G[0], ns)
        run("arc alpha=%.1f x0=mid" % alpha, G, Z, G[M // 2], ns)
    G, Z = circle_grid(M), circle_grid(Me)
    run("circle Leja x0=1", G, Z, 1.0 + 0j, ns)
    for tau in (0.9, 0.5):
        run("circle tau=%.1f random" % tau, G, Z, 1.0 + 0j, ns, tau=tau, mode="rand", rng=rng)
        run("circle tau=%.1f nearest" % tau, G, Z, 1.0 + 0j, ns, tau=tau, mode="near")
    for a in (0.3, 0.7, 0.95):
        run("disc x0=%.2f (interior start)" % a, G, Z, a + 0j, ns)
    G, Z = ellipse_grid(1.0, 0.5, M), ellipse_grid(1.0, 0.5, Me)
    run("ellipse 1 x 0.5", G, Z, G[0], ns)
    G = np.concatenate([circle_grid(M // 2, -1.5, 1.0), circle_grid(M // 2, 1.5, 1.0)])
    Z = np.concatenate([circle_grid(Me // 2, -1.5, 1.0), circle_grid(Me // 2, 1.5, 1.0)])
    run("two discs radius 1 centres +-1.5", G, Z, G[0], ns)
