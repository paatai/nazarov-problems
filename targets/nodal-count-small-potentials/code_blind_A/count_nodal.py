"""Numerical illustration (no part of the proof): number of nodal domains D(phi)/n^2 for the
eigenfunctions of Pi_n V_eps Pi_n (the limit t -> 0 of the n-th cluster of -Delta + t V_eps),
V_eps = d1 x1^2 + d2 x2^2 + d3 x3^2 + eps x1^4.

Polar axis e_1: x1 = cos(th), x2 = sin(th) cos(ph), x3 = sin(th) sin(ph).
In the basis |n,m> the matrix couples m with m and m+-2 only.
Eigenvectors are computed by a two-sided three-term recursion, so that the exponentially small
components are accurate in the relative sense (needed in the shadow region).
"""
import sys
import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.ndimage import label
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

d1, d2, d3 = 0.0, 1.0, 2.3


def a_coef(l, m):
    return np.sqrt(np.maximum(l * l - m * m, 0) / (4.0 * l * l - 1.0))


def diag_offdiag(n, eps):
    """alpha[m] = <n,m|V|n,m>, beta[m] = <n,m+2|V|n,m> for m = -n..n (index m+n)."""
    m = np.arange(-n, n + 1).astype(float)
    ap, a0 = a_coef(n + 1.0, m), a_coef(float(n), m)
    app = a_coef(n + 2.0, m)
    am = a_coef(n - 1.0, m) * (np.abs(m) <= n - 1)
    c2 = ap**2 + a0**2                                   # <cos^2>
    c4 = c2**2 + (ap * app) ** 2 + (a0 * am) ** 2        # <cos^4>
    # V = d1 c^2 + (d2+d3)/2 s^2 + (d2-d3)/2 s^2 cos(2 ph) + eps c^4
    alpha = d1 * c2 + 0.5 * (d2 + d3) * (1 - c2) + eps * c4
    # <n,m+2| s^2 e^{2 i ph} |n,m>  = - sqrt((n-m)(n-m-1)(n+m+1)(n+m+2)) * 2/((2n-1)(2n+3))
    mm = np.arange(-n, n + 1).astype(float)
    prod = np.maximum((n - mm) * (n - mm - 1) * (n + mm + 1) * (n + mm + 2), 0)
    g = -2.0 * np.sqrt(prod) / ((2 * n - 1.0) * (2 * n + 3.0))
    beta = 0.5 * (d2 - d3) * 0.5 * g
    return alpha, beta


def sector(n, eps, parity, trig):
    """tridiagonal matrix in the orthonormal basis cos(m ph) or sin(m ph), m = parity mod 2."""
    alpha, beta = diag_offdiag(n, eps)
    start = 0 if (parity == 0 and trig == "cos") else (2 if parity == 0 else 1)
    ms = np.arange(start, n + 1, 2)
    al = alpha[ms + n].copy()
    be = beta[ms[:-1] + n].copy()
    if parity == 0 and trig == "cos":
        be[0] *= np.sqrt(2)
    if parity == 1:
        # |n,-1> = -(conjugate of |n,1>) (Condon-Shortley phase), hence the sign
        al[0] += (-1 if trig == "cos" else 1) * beta[-1 + n]
    return ms, al, be


def accurate_vec(al, be, E):
    N = len(al)
    f = np.zeros(N)
    b = np.zeros(N)
    logf = np.zeros(N)
    logb = np.zeros(N)
    # ratios are avoided; rescale to prevent overflow
    f[0] = 1.0
    s = 0.0
    prev, cur = 0.0, 1.0
    for k in range(N - 1):
        nxt = -((al[k] - E) * cur + (be[k - 1] * prev if k else 0.0)) / be[k]
        prev, cur = cur, nxt
        big = max(abs(prev), abs(cur))
        if big > 1e100:
            prev /= big
            cur /= big
            s += np.log(big)
        f[k + 1], logf[k + 1] = cur, s
    prev, cur, s = 0.0, 1.0, 0.0
    b[N - 1] = 1.0
    for k in range(N - 1, 0, -1):
        nxt = -((al[k] - E) * cur + (be[k] * prev if k < N - 1 else 0.0)) / be[k - 1]
        prev, cur = cur, nxt
        big = max(abs(prev), abs(cur))
        if big > 1e100:
            prev /= big
            cur /= big
            s += np.log(big)
        b[k - 1], logb[k - 1] = cur, s
    return f, logf, b, logb


def eigvec(al, be, E, v0):
    f, lf, b, lb = accurate_vec(al, be, E)
    k = int(np.argmax(np.abs(v0)))
    v = np.zeros(len(al))
    with np.errstate(under="ignore"):
        v[: k + 1] = f[: k + 1] / f[k] * np.exp(np.maximum(lf[: k + 1] - lf[k], -700))
        v[k:] = b[k:] / b[k] * np.exp(np.maximum(lb[k:] - lb[k], -700))
    return v / np.linalg.norm(v)


def legendre_table(n, th, ms_max):
    """normalized P_n^m(cos th), m = 0..n (array [m, th]); sum over a grid is orthonormal in L^2(sin th dth)."""
    x, s = np.cos(th), np.sin(th)
    out = np.zeros((n + 1, len(th)))
    lpmm = np.full(len(th), np.log(np.sqrt(0.5)))
    for m in range(n + 1):
        if m > 0:
            lpmm = lpmm + 0.5 * np.log((2 * m + 1.0) / (2 * m)) + np.log(s)
        # upward recursion in l with scaling
        p0 = np.ones(len(th))
        scale = lpmm.copy()
        if n == m:
            out[m] = np.exp(np.maximum(scale, -740))
            continue
        p1 = np.sqrt(2 * m + 3.0) * x * p0
        for l in range(m + 2, n + 1):
            A = np.sqrt((4.0 * l * l - 1) / (l * l - m * m))
            B = np.sqrt(((l - 1.0) ** 2 - m * m) / (4.0 * (l - 1.0) ** 2 - 1))
            p0, p1 = p1, A * (x * p1 - B * p0)
            if (l & 31) == 0:
                big = np.maximum(np.maximum(np.abs(p0), np.abs(p1)), 1e-300)
                p0, p1 = p0 / big, p1 / big
                scale += np.log(big)
        out[m] = p1 * np.exp(np.clip(scale, -740, 700))
    return out


def count(phi, rel=1e-8, saddle_rule=True):
    """Number of nodal domains of the function sampled on the (theta, phi) grid, periodic in phi.
    Pixels are 4-connected; in a cell with alternating signs exactly one diagonal is connected, chosen
    by the sign of the bilinear interpolant at its saddle point (f00*f11 > f01*f10: join 00 and 11).
    Without this rule nearly crossing nodal lines are counted as crossings and D is overestimated.
    For eps = 0 the eigenfunctions are products (separation of variables), nodal lines really cross,
    and saddle_rule=False is the correct choice.
    Returns (all domains, domains on which |phi| exceeds rel*max|phi| somewhere).
    The difference consists of domains in the shadow region where the computed values are
    dominated by rounding errors, so that only the second number is meaningful."""
    nt, nph = phi.shape
    pos = phi > 0
    lab_p, kp = label(pos)
    lab_m, km = label(~pos)
    lab = np.where(pos, lab_p, lab_m + kp).astype(np.int64)
    del lab_p, lab_m
    K = kp + km + 1
    edges = []
    same = pos[:, 0] == pos[:, -1]
    edges.append(np.stack([lab[same, 0], lab[same, -1]]))
    for r in (0, -1):
        if len(np.unique(pos[r])) == 1:
            edges.append(np.stack([lab[r], np.roll(lab[r], 1)]))
    pr = np.roll(pos, -1, axis=1)
    amb = (pos[:-1] == pr[1:]) & (pos[1:] == pr[:-1]) & (pos[:-1] != pr[:-1])
    i, j = np.nonzero(amb)
    j1 = (j + 1) % nph
    f00, f11, f01, f10 = phi[i, j], phi[i + 1, j1], phi[i, j1], phi[i + 1, j]
    if saddle_rule:
        d = f00 * f11 > f01 * f10
        edges.append(np.stack([lab[i[d], j[d]], lab[i[d] + 1, j1[d]]]))
        d = ~d
        edges.append(np.stack([lab[i[d], j1[d]], lab[i[d] + 1, j[d]]]))
    e = np.concatenate(edges, axis=1)
    G = coo_matrix((np.ones(e.shape[1], dtype=np.int8), (e[0], e[1])), shape=(K, K))
    nc, comp = connected_components(G, directed=False)
    tot = nc - 1                                     # label 0 is not used
    mx = np.zeros(K)
    np.maximum.at(mx, lab.ravel(), np.abs(phi).ravel())
    mc = np.zeros(nc)
    np.maximum.at(mc, comp, mx)
    return tot, int((mc > rel * np.abs(phi).max()).sum())


def run(n, eps_list, targets, ppn=16):
    nth = ppn * n
    nph = 2 * nth
    th = (np.arange(nth) + 0.5) * np.pi / nth
    P = legendre_table(n, th, n)
    ph = np.arange(nph) * 2 * np.pi / nph
    for eps in eps_list:
        for parity, trig in ((0, "cos"), (1, "sin")):
            ms, al, be = sector(n, eps, parity, trig)
            w, U = eigh_tridiagonal(al, be)
            for E in targets:
                i = int(np.argmin(np.abs(w - E)))
                v = eigvec(al, be, w[i], U[:, i])
                coef = np.zeros((nth, nph // 2 + 1), dtype=complex)
                F = P[ms] * v[:, None]
                sel = ms
                coef[:, sel] = (F.T if trig == "cos" else -1j * F.T) * nph / 2
                if ms[0] == 0:
                    coef[:, 0] *= np.sqrt(2)
                phi = np.fft.irfft(coef, n=nph, axis=1)
                D, Ds = count(phi, saddle_rule=(eps != 0))
                small = (np.abs(phi) < 1e-8 * np.abs(phi).max()) * np.sin(th)[:, None]
                noise = small.sum() / (np.sin(th).sum() * nph)
                print(f"n={n:4d} eps={eps:5.2f} sector=({parity},{trig}) E={w[i]:.4f} "
                      f"D_all={D:6d} D_sig={Ds:6d} D_sig/n^2={Ds/n**2:.4f} D_sig/n={Ds/n:.2f} "
                      f"area(|phi|<1e-8 max)={noise:.3f}", flush=True)


if __name__ == "__main__":
    ns = [int(s) for s in sys.argv[1].split(",")]
    eps_list = [float(s) for s in sys.argv[2].split(",")]
    targets = [float(s) for s in sys.argv[3].split(",")]
    ppn = int(sys.argv[4]) if len(sys.argv) > 4 else 16
    for n in ns:
        run(n, eps_list, targets, ppn)
