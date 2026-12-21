"""Evidence only. Monte Carlo test of Theorem V_X(a) and (d) of constructor_A.md on X = CP^1 x CP^1.

L = O(1,1) or O(1,2). Real sections of L^d are bihomogeneous polynomials of bidegree (D1, D2) = (d, d) or (d, 2d);
with the product Kostlan basis the covariance on S^1 x S^1 is cos^D1(theta - theta') cos^D2(phi - phi').
The metric g = (i/2)R^h(., J.) on RX = RP^1 x RP^1 is g_1 + b g_2 for O(1,b), each RP^1 of length pi, so
vol_g(RX) = pi^2 sqrt(b).

The field is sampled on the 4-fold cover S^1 x S^1 (grid offset by half a step, so that a shift by pi is a
shift by G/2 grid steps).  Nodal curves are counted by marching squares (saddle cells resolved by the centre
value) and union-find on sign-change edges.  Components are then grouped into orbits of deck shifts:
  N      : orbits under <(pi,0),(0,pi)>           (components in RX = RP^1 x RP^1)
  Ntilde : orbits under <(pi,pi)> for O(1,1), <(0,pi)> for O(1,2)  (components on the double cover of RX by
           the unit vectors of RL, Theorem V_X(d))
  N4     : components on S^1 x S^1 (negative control: naive area scaling fails)
Predictions (constructor): Var N / d -> pi^2 sqrt(b) sigma^2,  Var Ntilde / d -> 4 pi^2 sqrt(b) sigma^2,
Var(2N - Ntilde) = o(d).  sigma^2 = sigma^2_BF(2) ~ 0.0145-0.016 (N094 sheet, Monte Carlo).

Usage: nice -n 10 python3 torus_mc.py b d nsamples seed [ppl]
"""
import sys
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
from scipy.special import gammaln


def basis(D, theta):
    j = np.arange(D + 1)
    lc = 0.5 * (gammaln(D + 1) - gammaln(j + 1) - gammaln(D - j + 1))
    c, s = np.cos(theta)[:, None], np.sin(theta)[:, None]
    logabs = lc[None, :] + j[None, :] * np.log(np.abs(c)) + (D - j)[None, :] * np.log(np.abs(s))
    sign = np.sign(c) ** j[None, :] * np.sign(s) ** (D - j)[None, :]
    return sign * np.exp(logabs)


def curve_labels(F):
    """Marching squares on a doubly periodic grid. Returns (labels of all edge nodes, active mask)."""
    G1, G2 = F.shape
    S = F > 0
    Sx = np.roll(S, -1, axis=0)           # (i+1, j)
    Sy = np.roll(S, -1, axis=1)           # (i, j+1)
    hact = S != Sx                        # h(i,j): (i,j)-(i+1,j)
    vact = S != Sy                        # v(i,j): (i,j)-(i,j+1)
    nH = G1 * G2
    idx = np.arange(nH).reshape(G1, G2)
    hid = idx
    vid = nH + idx
    bottom, top = hid, np.roll(hid, -1, axis=1)
    left, right = vid, np.roll(vid, -1, axis=0)
    fb, ft = hact, np.roll(hact, -1, axis=1)
    fl, fr = vact, np.roll(vact, -1, axis=0)
    E4 = np.stack([bottom, right, top, left], axis=-1).reshape(-1, 4)
    F4 = np.stack([fb, fr, ft, fl], axis=-1).reshape(-1, 4)
    cnt = F4.sum(axis=1)
    rows2 = np.nonzero(cnt == 2)[0]
    order = np.argsort(~F4[rows2], axis=1, kind="stable")[:, :2]
    p1 = E4[rows2, order[:, 0]]
    p2 = E4[rows2, order[:, 1]]
    rows4 = np.nonzero(cnt == 4)[0]
    if rows4.size:
        a = F.reshape(-1)[rows4]
        Fx = np.roll(F, -1, axis=0)
        Fy = np.roll(F, -1, axis=1)
        Fxy = np.roll(Fx, -1, axis=1)
        m = (F + Fx + Fy + Fxy).reshape(-1)[rows4]
        same = np.sign(m) == np.sign(a)
        e4 = E4[rows4]
        # centre has the sign of corners a,c: curves cut off b (bottom,right) and e (top,left)
        # otherwise: curves cut off a (bottom,left) and c (right,top)
        q1 = np.where(same, e4[:, 0], e4[:, 0])
        q2 = np.where(same, e4[:, 1], e4[:, 3])
        q3 = np.where(same, e4[:, 2], e4[:, 1])
        q4 = np.where(same, e4[:, 3], e4[:, 2])
        p1 = np.concatenate([p1, q1, q3])
        p2 = np.concatenate([p2, q2, q4])
    n = 2 * nH
    A = coo_matrix((np.ones(p1.size, dtype=np.int8), (p1, p2)), shape=(n, n)).tocsr()
    _, lab = connected_components(A, directed=False)
    active = np.concatenate([hact.reshape(-1), vact.reshape(-1)])
    return lab, active, G1, G2


def shift_ids(ids, G1, G2, si, sj):
    nH = G1 * G2
    isv = ids >= nH
    r = np.where(isv, ids - nH, ids)
    i, j = r // G2, r % G2
    out = ((i + si) % G1) * G2 + (j + sj) % G2
    return np.where(isv, out + nH, out)


def orbit_count(lab, active, G1, G2, shifts):
    ids = np.nonzero(active)[0]
    L = lab[ids]
    uniq, inv = np.unique(L, return_inverse=True)
    k = uniq.size
    if not shifts:
        return k
    pos = np.full(lab.max() + 1, -1)
    pos[uniq] = np.arange(k)
    src, dst = [], []
    for (si, sj) in shifts:
        img = lab[shift_ids(ids, G1, G2, si, sj)]
        src.append(inv)
        dst.append(pos[img])
    src = np.concatenate(src)
    dst = np.concatenate(dst)
    assert (dst >= 0).all(), "shift does not preserve the nodal set"
    A = coo_matrix((np.ones(src.size, dtype=np.int8), (src, dst)), shape=(k, k)).tocsr()
    nc, _ = connected_components(A, directed=False)
    return nc


def grid_size(D, ppl):
    g = int(np.ceil(2 * np.pi * np.sqrt(D) * ppl))
    return g + (g % 2)


def counts(xi, Bt, Bp, b):
    F = Bt @ xi @ Bp.T
    lab, act, G1, G2 = curve_labels(F)
    h1, h2 = G1 // 2, G2 // 2
    N4 = orbit_count(lab, act, G1, G2, [])
    N = orbit_count(lab, act, G1, G2, [(h1, 0), (0, h2)])
    Nt = orbit_count(lab, act, G1, G2, [(h1, h2)] if b == 1 else [(0, h2)])
    return N, Nt, N4


def main():
    b, d, ns, seed = (int(x) for x in sys.argv[1:5])
    ppl = float(sys.argv[5]) if len(sys.argv) > 5 else 6.0
    D1, D2 = d, b * d
    G1, G2 = grid_size(D1, ppl), grid_size(D2, ppl)
    th = 2 * np.pi * (np.arange(G1) + 0.5) / G1
    ph = 2 * np.pi * (np.arange(G2) + 0.5) / G2
    Bt, Bp = basis(D1, th), basis(D2, ph)
    # sanity: covariance cos^D(theta - theta')
    C = Bt @ Bt.T
    assert np.allclose(C[0, :40], np.cos(th[0] - th[:40]) ** D1, atol=1e-9)
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(ns):
        xi = rng.standard_normal((D1 + 1, D2 + 1))
        out.append(counts(xi, Bt, Bp, b))
    out = np.array(out)
    np.savetxt(sys.stdout, out, fmt="%d", header=f"b={b} d={d} ns={ns} seed={seed} ppl={ppl} G=({G1},{G2}) cols: N Ntilde N4")


if __name__ == "__main__":
    main()
