"""Hostile audit of targets/trig-lower-tail/constructor_A.md, Theorem B (evidence only), m = 2, cube and ball cutoffs.

For random f_L on T^2 = R^2 / 2 pi Z^2:
- all critical points are found by Newton's method started at the local minima of |grad f|^2 on a fine grid, and
  classified by the Hessian; completeness is checked by the Euler characteristic #min - #saddle + #max = chi(T^2) = 0;
- N_t, the number of components of {f = -t}, is counted by dual-consistent marching squares on a fine periodic grid
  (curves separate 4-connected {f + t > 0} clusters from 8-connected {f + t < 0} clusters), so it is exact whenever
  the grid resolves the level set;
- Lemma Mo is tested in the form proved there, N_t <= c_0(< -t) + c_1(< -t) (minima and saddles below -t), and in the
  stated form N_t <= #{critical points below -t};
- Lemma KR: the empirical mean of #{grad f = 0, f < -t} / L^2 is compared with C_KR e^{-t^2/4}.
"""
import numpy as np
from scipy import ndimage
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

TWO_PI = 2.0 * np.pi


def half_lattice(L, body):
    n = int(np.floor(L))
    a = np.arange(-n, n + 1)
    K = np.array(np.meshgrid(a, a, indexing="ij")).reshape(2, -1).T
    if body == "ball":
        K = K[(K ** 2).sum(axis=1) <= L * L + 1e-12]
    D = len(K)
    pos = K[(K[:, 0] > 0) | ((K[:, 0] == 0) & (K[:, 1] > 0))]
    return pos, D


def sample(L, body, rng):
    pos, D = half_lattice(L, body)
    return pos, rng.standard_normal(), rng.standard_normal(len(pos)), rng.standard_normal(len(pos)), D


def evaluate(coef, X):
    """f, grad, Hessian at points X (n,2)."""
    pos, xi0, xi, et, D = coef
    s = 1.0 / np.sqrt(D)
    ph = X @ pos.T
    c, sn = np.cos(ph), np.sin(ph)
    A, B = np.sqrt(2) * xi, np.sqrt(2) * et
    f = s * (xi0 + c @ A + sn @ B)
    g = s * np.stack([(-sn * A + c * B) @ pos[:, i] for i in range(2)], axis=1)
    H = np.empty((len(X), 2, 2))
    for i in range(2):
        for j in range(2):
            H[:, i, j] = s * ((-c * A - sn * B) @ (pos[:, i] * pos[:, j]))
    return f, g, H


def grid_eval(coef, G):
    pos, xi0, xi, et, D = coef
    A = np.zeros((G, G), dtype=complex)
    vals = np.sqrt(2.0 / D) * (xi - 1j * et) / 2.0
    np.add.at(A, (pos[:, 0] % G, pos[:, 1] % G), vals)
    np.add.at(A, ((-pos[:, 0]) % G, (-pos[:, 1]) % G), np.conj(vals))
    A[0, 0] += xi0 / np.sqrt(D)
    f = np.real(np.fft.ifft2(A) * G * G)
    k = np.fft.fftfreq(G, 1.0 / G)
    k1, k2 = np.meshgrid(k, k, indexing="ij")
    g1 = np.real(np.fft.ifft2(1j * k1 * A) * G * G)
    g2 = np.real(np.fft.ifft2(1j * k2 * A) * G * G)
    return f, g1, g2


def critical_points(coef, G):
    f, g1, g2 = grid_eval(coef, G)
    q = g1 ** 2 + g2 ** 2
    mn = ndimage.minimum_filter(q, size=3, mode="wrap")
    idx = np.argwhere(q <= mn)
    X = idx * (TWO_PI / G)
    for _ in range(40):
        _, g, H = evaluate(coef, X)
        step = np.linalg.solve(H, g[:, :, None])[:, :, 0]
        step = np.clip(step, -0.5 * TWO_PI / G * 4, 0.5 * TWO_PI / G * 4)
        X = X - step
    fv, g, H = evaluate(coef, X)
    ok = np.sqrt((g ** 2).sum(axis=1)) < 1e-9
    X, fv, H = X[ok] % TWO_PI, fv[ok], H[ok]
    keep, pts = [], []
    for i, x in enumerate(X):
        dup = False
        for y in pts:
            d = np.abs(x - y)
            d = np.minimum(d, TWO_PI - d)
            if d.max() < 1e-6:
                dup = True
                break
        if not dup:
            pts.append(x)
            keep.append(i)
    keep = np.array(keep, dtype=int)
    ev = np.linalg.eigvalsh(H[keep])
    index = (ev < 0).sum(axis=1)
    return fv[keep], index, np.abs(np.linalg.det(H[keep]))


def level_components(F):
    """Number of loops of the dual-consistent marching-squares curve of {F = 0} on a periodic grid."""
    G = F.shape[0]
    P = F > 0
    h = P != np.roll(P, -1, axis=1)          # edge (i,j)-(i,j+1)
    v = P != np.roll(P, -1, axis=0)          # edge (i,j)-(i+1,j)
    hid = -np.ones((G, G), dtype=np.int64)
    vid = -np.ones((G, G), dtype=np.int64)
    nh = int(h.sum())
    hid[h] = np.arange(nh)
    vid[v] = nh + np.arange(int(v.sum()))
    n = nh + int(v.sum())
    if n == 0:
        return 0
    top = hid                                 # cell (i,j): corners a=(i,j), b=(i,j+1), c=(i+1,j+1), d=(i+1,j)
    bot = np.roll(hid, -1, axis=0)
    left = vid
    right = np.roll(vid, -1, axis=1)
    a, b = P, np.roll(P, -1, axis=1)
    c, d = np.roll(b, -1, axis=0), np.roll(P, -1, axis=0)
    E = np.stack([top, right, bot, left], axis=-1).reshape(-1, 4)
    cnt = (E >= 0).sum(axis=1)
    rows, cols = [], []
    two = cnt == 2
    e2 = E[two]
    pair = np.sort(e2, axis=1)[:, 2:]
    rows.append(pair[:, 0]); cols.append(pair[:, 1])
    four = np.where(cnt == 4)[0]
    if len(four):
        aa = a.reshape(-1)[four]
        t, r, bo, le = E[four, 0], E[four, 1], E[four, 2], E[four, 3]
        # a,c '-' (8-connected): cut off b and d -> (top,right), (bot,left); a,c '+' (4-connected): cut off a and c -> (left,top), (right,bot)
        rows += [np.where(aa, le, t), np.where(aa, r, bo)]
        cols += [np.where(aa, t, r), np.where(aa, bo, le)]
    rr, cc = np.concatenate(rows), np.concatenate(cols)
    graph = coo_matrix((np.ones(rr.size), (rr, cc)), shape=(n, n))
    return connected_components(graph, directed=False)[0]


def run(L, body, samples, ts, rng, Gfac=48):
    pos, D = half_lattice(L, body)
    sig2 = (pos[:, 0] ** 2).sum() * 2 / D / L ** 2
    CKR = TWO_PI * (1.0 / sig2) * 2 * np.sqrt(3.0)   # (2 pi)^{m/2} sigma^{-m} m! ((2m-1)!!)^{1/2}, m = 2
    G = int(Gfac * np.ceil(L))
    euler_bad, morse_min = 0, np.inf
    viol_c01 = {t: 0 for t in ts}
    viol_all = {t: 0 for t in ts}
    tight = {t: 0 for t in ts}
    crit_below = {t: [] for t in ts}
    for _ in range(samples):
        coef = sample(L, body, rng)
        fv, index, adet = critical_points(coef, 4 * G)
        morse_min = min(morse_min, adet.min())
        if (index == 0).sum() - (index == 1).sum() + (index == 2).sum() != 0:
            euler_bad += 1
        Fg = grid_eval(coef, G)[0]
        for t in ts:
            Nt = level_components(Fg + t)
            below = fv < -t
            c01 = int((below & (index <= 1)).sum())
            call = int(below.sum())
            viol_c01[t] += Nt > c01
            viol_all[t] += Nt > call
            tight[t] += Nt == c01
            crit_below[t].append(call)
    out = []
    for t in ts:
        mean = np.mean(crit_below[t]) / L ** 2
        out.append((t, viol_c01[t], viol_all[t], tight[t], mean, CKR * np.exp(-t * t / 4)))
    return D, G, euler_bad, morse_min, out


if __name__ == "__main__":
    rng = np.random.default_rng(2026)
    ts = (0.0, 0.5, 1.0, 1.5, 2.0, 2.5)
    for body in ("cube", "ball"):
        for L, S in ((3.0, 60), (5.0, 40), (7.0, 20)):
            D, G, eb, mm, out = run(L, body, S, ts, rng)
            print("%s L=%.0f D=%d grid=%d samples=%d: Euler-check failures=%d, min|det Hess| at crit=%.2e"
                  % (body, L, D, G, S, eb, mm))
            for t, v1, v2, ti, mean, bound in out:
                print("   t=%.1f  #(N_t > c0+c1)=%d  #(N_t > #crit<-t)=%d  #(N_t = c0+c1)=%d  "
                      "E#crit<-t / L^2=%.3f  C_KR e^{-t^2/4}=%.2f" % (t, v1, v2, ti, mean, bound))
