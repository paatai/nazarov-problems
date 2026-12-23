"""Hostile audit A, evidence only.

(A) Lemma D_S on S^2: smallest eigenvalue of the covariance of (F(x_i), T^{-1} grad F(x_i))_i for D/T-separated
    points, built so that many pairs are exactly antipodal; sharp band F and smooth bulk F_b (omega = (1-alpha)/8).
(B) nodal components N and nodal domains Omega of band-limited fields on the flat torus T^2: N+1-2 <= Omega <= N+1
    is what the report uses; since pi_1(T^2) is abelian one even has N <= Omega <= N+1.

Run: nice -n 10 python3 -B check_density_and_domains.py > check_density_and_domains.out
"""
import os

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components

rng = np.random.default_rng(7)


def step(t):
    a = np.where(t > 0, np.exp(-1 / np.maximum(t, 1e-300)), 0.0)
    b = np.where(t < 1, np.exp(-1 / np.maximum(1 - t, 1e-300)), 0.0)
    return a / (a + b)


def legendre_012(L, x):
    """P_l, P_l', P_l'' for l=0..L at x (arrays)."""
    P = np.zeros((L + 1,) + x.shape)
    D1, D2 = np.zeros_like(P), np.zeros_like(P)
    P[0] = 1
    if L >= 1:
        P[1], D1[1] = x, 1
    for l in range(1, L):
        P[l + 1] = ((2 * l + 1) * x * P[l] - l * P[l - 1]) / (l + 1)
        D1[l + 1] = D1[l - 1] + (2 * l + 1) * P[l]
        D2[l + 1] = D2[l - 1] + (2 * l + 1) * D1[l]
    return P, D1, D2


def lam_min(X, w, T):
    n = len(X)
    t = np.clip(X @ X.T, -1, 1)
    P, D1, D2 = legendre_012(len(w) - 1, t)
    k, k1, k2 = (np.tensordot(w, A, 1) for A in (P, D1, D2))
    E = []
    for x in X:
        a = np.array([1.0, 0, 0]) if abs(x[0]) < 0.9 else np.array([0, 1.0, 0])
        e1 = a - x * (a @ x)
        e1 /= np.linalg.norm(e1)
        E.append(np.array([e1, np.cross(x, e1)]))
    E = np.array(E)                                 # n x 2 x 3
    EX = np.einsum("iak,jk->iaj", E, X)             # e_a(x_i) . x_j
    EE = np.einsum("iak,jbk->iajb", E, E)
    G = np.zeros((n, 3, n, 3))
    G[:, 0, :, 0] = k
    G[:, 1:, :, 0] = np.einsum("ij,iaj->iaj", k1, EX) / T
    G[:, 0, :, 1:] = np.einsum("ij,jbi->ijb", k1, EX) / T
    G[:, 1:, :, 1:] = (np.einsum("ij,iajb->iajb", k1, EE) + np.einsum("ij,iaj,jbi->iajb", k2, EX, EX)) / T ** 2
    M = G.reshape(3 * n, 3 * n)
    assert np.abs(M - M.T).max() < 1e-9
    return np.linalg.eigvalsh(M)[0]


def part_A():
    print("(A) lambda_min of the joint covariance, m=2 (single-point value: min(1, v_1))")
    for alpha in (0.0, 0.5, 0.9):
        for T in (40, 80):
            l = np.arange(T + 2)
            la = l * (l + 1.0)
            inb = (la >= alpha ** 2 * T ** 2) & (la <= T ** 2)
            d = 2 * l + 1.0
            DT = d[inb].sum()
            om = (1 - alpha) / 8
            tt = np.sqrt(la + 1) / T
            ph = step((tt - alpha - om) / om) * step((1 - om - tt) / om)
            row = []
            for D in (3, 6, 12, 24):
                pts = []
                for _ in range(40000):
                    x = rng.normal(size=3)
                    x /= np.linalg.norm(x)
                    if all(np.arccos(np.clip(abs(x @ y), 0, 1)) >= D / T for y in pts[::2]):
                        pts += [x, -x]
                    if len(pts) >= 240:
                        break
                X = np.array(pts)
                row.append(f"D={D} (n={len(X)}): {lam_min(X, inb * d / DT, T):.4f}/{lam_min(X, ph ** 2 * d / DT, T):.4f}")
            v1 = np.sum(inb * d * la) / DT / T ** 2 / 2
            v1b = np.sum(ph ** 2 * d * la) / DT / T ** 2 / 2
            print(f"  alpha={alpha} T={T}: single point {min(1, v1):.4f}/{min(np.sum(ph**2*d)/DT, v1b):.4f}; sharp/bulk " + "; ".join(row))


def counts(f):
    """N and Omega on the periodic grid, ambiguous cells resolved by the sign of the mean of the four corners."""
    n = f.shape[0]
    idx = np.arange(n * n).reshape(n, n)
    r, dn = np.roll(idx, -1, 1), np.roll(idx, -1, 0)
    s = f > 0
    sr, sd = np.roll(s, -1, 1), np.roll(s, -1, 0)
    ed = [(idx[s == sr], r[s == sr]), (idx[s == sd], dn[s == sd])]
    a, b, c, d = f, np.roll(f, -1, 1), np.roll(f, -1, 0), np.roll(np.roll(f, -1, 0), -1, 1)
    sa, sb, sc, sdg = a > 0, b > 0, c > 0, d > 0
    amb = (sa == sdg) & (sb == sc) & (sa != sb)
    pos = (a + b + c + d) > 0
    diag1 = amb & (sa == pos)                     # corners a, d joined through the centre
    diag2 = amb & (sb == pos)                     # corners b, c joined
    idd, idb, idc = np.roll(np.roll(idx, -1, 0), -1, 1), r, dn
    ed += [(idx[diag1], idd[diag1]), (idb[diag2], idc[diag2])]
    I, J = np.concatenate([e[0] for e in ed]), np.concatenate([e[1] for e in ed])
    Om = connected_components(coo_matrix((np.ones(len(I)), (I, J)), (n * n, n * n)), directed=False)[0]
    # zero set: vertices = grid edges with a sign change; cells join them
    H, V = idx, idx + n * n                       # horizontal edge (i,j)-(i,j+1); vertical (i,j)-(i+1,j)
    ch, cv = s != sr, s != sd
    top, left, bot, right = H, V, np.roll(H, -1, 0), np.roll(V, -1, 1)
    ct, cl, cb, crr = ch, cv, np.roll(ch, -1, 0), np.roll(cv, -1, 1)
    L = [(top, ct), (left, cl), (bot, cb), (right, crr)]
    I, J = [], []
    for p in range(4):
        for q in range(p):
            m = L[p][1] & L[q][1] & ~amb
            I.append(L[p][0][m]); J.append(L[q][0][m])
    # ambiguous: if a,d are joined, the arcs cut off b (top,right) and c (left,bottom); else they cut off a and d
    for m, prs in ((diag1, ((top, right), (left, bot))), (diag2, ((top, left), (bot, right)))):
        for u, v in prs:
            I.append(u[m]); J.append(v[m])
    I, J = np.concatenate(I), np.concatenate(J)
    act = np.concatenate([ch.ravel(), cv.ravel()])
    k, lab = connected_components(coo_matrix((np.ones(len(I)), (I, J)), (2 * n * n, 2 * n * n)), directed=False)
    return len(np.unique(lab[act])), Om


def part_B():
    print("(B) flat T^2, 60 samples each: min and max of Omega - N, mean N/L^2, max N/L^2")
    for alpha, L in ((0.0, 6), (0.5, 6), (0.5, 20), (0.9, 20), (0.0, 20)):
        n = 512
        k = np.fft.fftfreq(n, 1 / n)
        kk = np.hypot(*np.meshgrid(k, k))
        mask = (kk >= alpha * L) & (kk <= L)
        out, cnt = [], []
        for _ in range(60):
            f = np.fft.ifft2(np.fft.fft2(rng.normal(size=(n, n))) * mask).real
            N, Om = counts(f)
            out.append(Om - N); cnt.append(N)
        print(f"  alpha={alpha} L={L}: Omega-N in [{min(out)}, {max(out)}], mean N/L^2 = {np.mean(cnt)/L**2:.4f}, max {max(cnt)/L**2:.4f}")


if __name__ == "__main__":
    part_A()
    part_B()
