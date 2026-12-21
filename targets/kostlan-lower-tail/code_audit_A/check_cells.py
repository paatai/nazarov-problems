"""Hostile audit A: Lemma 8.1 (transition maps), Lemma 8.3 (cells, neighbour counts, colouring, row sums) and the containment
T_j(Q_j) in Bbar(0, sqrt(m) s) used in Proposition B of constructor_A.md.  [numerical] evidence only.

Curated by Paata Ivanisvili.

(T1) Lemma 8.1(a): y_i(u/sqrt n) = psi_{c,O}(T(u)) at random u in H; (d): T^{-1}(T(u)) = u; (b): singular values of
     L = DT(u0) in [rho0^-2, rho0^-1] and |det L| = rho0^-(m+1) (finite differences); (c): |D^j T(u0)| <= j! (j = 2, 3) by
     finite differences of the explicit formula along random unit directions, and the sharper j! n^{-(j-1)/2}.
(T2) Proposition B: max over h in Lambda(0, s') of |T(u0 + h)| / (sqrt(m) s) for s = 16, n >= 256 m, random u0 in [-sqrt n, sqrt n]^m.
(C1) Lemma 8.3(a),(b): sum of vol_n(C_j) = vol(S^m) n^{m/2} / 2 and (1+m)^{-(m+1)/2} (s/2)^m <= vol_n(C_j) <= s^m (m = 2, 3).
(C2) Lemma 8.3(c),(d),(e) for m = 2: neighbour counts against A_m (2t/s + 2 sqrt m)^m using LOWER bounds for delta(C_j, C_k)
     (grid distances minus mesh), greedy colouring and its validity, and row sums against S_m.

Run:  OMP_NUM_THREADS=1 nice -n 10 python3 check_cells.py
"""
import math
import numpy as np

rng = np.random.default_rng(8128)


def embed(i, v):
    """v in R^m -> vector in e_i^perp subset R^{m+1} (insert 0 at position i)."""
    return np.insert(v, i, 0.0, axis=-1)


def y(i, v):
    x = embed(i, v)
    x[..., i] += 1.0
    return x / np.linalg.norm(x, axis=-1, keepdims=True)


def random_isometry(c):
    """columns: orthonormal basis of c^perp (a linear isometry O: R^m -> c^perp)."""
    d = c.shape[0]
    M = np.column_stack([c, rng.normal(size=(d, d - 1))])
    Q, _ = np.linalg.qr(M)
    if Q[:, 0] @ c < 0:
        Q[:, 0] *= -1
    return Q[:, 1:]


def psi(c, O, up, n):
    x = c + (O @ up) / math.sqrt(n)
    return x / np.linalg.norm(x)


def T(i, u0, c, O, rho0, n, u):
    h = embed(i, u - u0)
    num = O.T @ (h - (c @ h) * c)
    return num / (rho0 + (c @ h) / math.sqrt(n))


def Tinv(i, u0, c, O, rho0, n, up):
    d = c.shape[0]
    ei = np.zeros(d); ei[i] = 1.0
    Ou = O @ up
    vec = (Ou - rho0 * (ei @ Ou) * c) / (1.0 / rho0 + (ei @ Ou) / math.sqrt(n))
    return u0 + np.delete(vec, i)


def T1_T2():
    print("(T1) Lemma 8.1 identities and derivative bounds")
    worst = dict(a=0.0, d=0.0, sv_lo=np.inf, sv_hi=0.0, det=0.0, D2=0.0, D3=0.0, D2s=0.0, D3s=0.0)
    for m in (1, 2, 3, 4):
        d = m + 1
        for n in (12, 100, 10000):
            for _ in range(40):
                i = rng.integers(0, d)
                v0 = rng.uniform(-1, 1, size=m)
                u0 = math.sqrt(n) * v0
                rho0 = math.sqrt(1 + v0 @ v0)
                c = y(i, v0)
                O = random_isometry(c)
                # (a) and (d) at random points of B(u0, sqrt(n) rho0 / 2)
                for _ in range(5):
                    dirn = rng.normal(size=m); dirn /= np.linalg.norm(dirn)
                    u = u0 + rng.uniform(0, 0.5) * math.sqrt(n) * rho0 * dirn
                    lhs = y(i, u / math.sqrt(n))
                    up = T(i, u0, c, O, rho0, n, u)
                    worst["a"] = max(worst["a"], float(np.linalg.norm(lhs - psi(c, O, up, n))))
                    worst["d"] = max(worst["d"], float(np.linalg.norm(Tinv(i, u0, c, O, rho0, n, up) - u)) / max(1.0, np.linalg.norm(u)))
                # (b) L = DT(u0) by central differences (T is smooth; step relative to sqrt n)
                hstep = 1e-5 * math.sqrt(n)
                L = np.column_stack([(T(i, u0, c, O, rho0, n, u0 + hstep * e) - T(i, u0, c, O, rho0, n, u0 - hstep * e)) / (2 * hstep)
                                     for e in np.eye(m)])
                sv = np.linalg.svd(L, compute_uv=False)
                worst["sv_lo"] = min(worst["sv_lo"], float(sv.min() * rho0 ** 2))
                worst["sv_hi"] = max(worst["sv_hi"], float(sv.max() * rho0))
                worst["det"] = max(worst["det"], abs(abs(np.linalg.det(L)) * rho0 ** (m + 1) - 1.0))
                # (c) along random unit directions: D^j T(u0)[h,...,h] = j! A h (-b.h)^{j-1} exactly; check via the formula
                for _ in range(5):
                    hdir = rng.normal(size=m); hdir /= np.linalg.norm(hdir)
                    # Taylor coefficients of t -> T(u0 + t h) from the closed form: (O^T P h) t / (rho0 + (c.h) t / sqrt n)
                    hv = embed(i, hdir)
                    Ah = O.T @ (hv - (c @ hv) * c) / rho0
                    bh = (c @ hv) / (rho0 * math.sqrt(n))
                    for j, key in ((2, "D2"), (3, "D3")):
                        coef = Ah * (-bh) ** (j - 1)          # t^j coefficient
                        val = math.factorial(j) * np.linalg.norm(coef)
                        worst[key] = max(worst[key], val / math.factorial(j))
                        worst[key + "s"] = max(worst[key + "s"], val / (math.factorial(j) * n ** (-(j - 1) / 2)))
                    # cross-check the closed-form coefficient against finite differences for j = 2
                    tt = 1e-3 * math.sqrt(n)
                    f = lambda t: T(i, u0, c, O, rho0, n, u0 + t * hdir)
                    fd2 = (f(tt) - 2 * f(0.0) + f(-tt)) / tt ** 2
                    assert np.allclose(fd2, 2 * Ah * (-bh), rtol=1e-3, atol=1e-6 / math.sqrt(n)), (fd2, 2 * Ah * (-bh))
    print(f"    (a) max |y_i(u/sqrt n) - psi(T u)| = {worst['a']:.2e};  (d) max rel |T^-1 T u - u| = {worst['d']:.2e}")
    print(f"    (b) min sv(L) rho0^2 = {worst['sv_lo']:.6f} (>=1),  max sv(L) rho0 = {worst['sv_hi']:.6f} (<=1),"
          f"  max ||det L| rho0^(m+1) - 1| = {worst['det']:.2e}")
    print(f"    (c) max |D^jT(u0)[h^j]|/j!: j=2 {worst['D2']:.4f}, j=3 {worst['D3']:.4f} (claim <= 1);"
          f"  divided by n^-(j-1)/2: j=2 {worst['D2s']:.4f}, j=3 {worst['D3s']:.4f} (<= 1 means the sharper bound holds)")
    print("(T2) Proposition B containment T_j(Q_j) in Bbar(0, sqrt(m) s), s = 16, n >= 256 m")
    s = 16.0
    for m in (1, 2, 3):
        d = m + 1
        worst_ratio = 0.0
        for n in (256 * m, 256 * m + 17, 4 * 256 * m, 100000):
            K = math.ceil(2 * math.sqrt(n) / s); sp = 2 * math.sqrt(n) / K
            for _ in range(60):
                i = rng.integers(0, d)
                k = rng.integers(0, K, size=m)
                u0 = -math.sqrt(n) + sp * (k + 0.5)   # centre of Q_{i,k}
                v0 = u0 / math.sqrt(n); rho0 = math.sqrt(1 + v0 @ v0)
                c = y(i, v0); O = random_isometry(c)
                # corners of Q_j maximise |h|; sample corners and random points
                corners = np.array(np.meshgrid(*[[-sp / 2, sp / 2]] * m)).reshape(m, -1).T
                pts = np.vstack([corners, rng.uniform(-sp / 2, sp / 2, size=(200, m))])
                for h in pts:
                    worst_ratio = max(worst_ratio, np.linalg.norm(T(i, u0, c, O, rho0, n, u0 + h)) / (math.sqrt(m) * s))
        print(f"    m={m}: max |T(u0+h)| / (sqrt(m) s) = {worst_ratio:.4f}  (claim <= 1)")


def cells(m, n, s):
    K = math.ceil(2 * math.sqrt(n) / s)
    sp = 2 * math.sqrt(n) / K
    return K, sp


def cell_volume(m, n, sp, k, G=24):
    """vol_n(C_{i,k}) = int_{Q_{i,k}} (1+|u|^2/n)^{-(m+1)/2} du  (midpoint rule, G^m points)."""
    lo = -math.sqrt(n) + sp * k
    g = (np.arange(G) + 0.5) / G
    grids = np.meshgrid(*[lo[l] + sp * g for l in range(m)], indexing="ij")
    U = np.stack([x.ravel() for x in grids], axis=-1)
    dens = (1 + (U ** 2).sum(-1) / n) ** (-(m + 1) / 2)
    return dens.mean() * sp ** m


def C1():
    print("(C1) Lemma 8.3(a),(b): volumes of the cells")
    for m, s in ((2, 16.0), (3, 16.0)):
        volS = 2 * math.pi ** ((m + 1) / 2) / math.gamma((m + 1) / 2)
        for n in (256, 1000, 4096):
            K, sp = cells(m, n, s)
            ks = np.array(np.meshgrid(*[np.arange(K)] * m, indexing="ij")).reshape(m, -1).T
            vols = np.array([cell_volume(m, n, sp, k) for k in ks])
            total = (m + 1) * vols.sum()
            lo = (1 + m) ** (-(m + 1) / 2) * (s / 2) ** m
            print(f"    m={m} n={n:5d} K={K} s'={sp:.3f}: sum vol_n / (vol(S^m) n^(m/2)/2) = {total / (0.5 * volS * n ** (m / 2)):.5f};"
                  f"  min vol/lower bound = {vols.min() / lo:.3f} (>=1),  max vol / s^m = {vols.max() / s ** m:.3f} (<=1)")


def C2(n=4096, s=16.0, G=13):
    m = 2
    print(f"(C2) Lemma 8.3(c),(d),(e) for m=2, n={n}, s={s}")
    K, sp = cells(m, n, s)
    J = [(i, k1, k2) for i in range(m + 1) for k1 in range(K) for k2 in range(K)]
    g = np.linspace(0, 1, G)
    P = []
    for (i, k1, k2) in J:
        lo = -math.sqrt(n) + sp * np.array([k1, k2])
        uu = np.stack(np.meshgrid(lo[0] + sp * g, lo[1] + sp * g, indexing="ij"), -1).reshape(-1, 2)
        P.append(y(i, uu / math.sqrt(n)))
    P = np.array(P)                       # (|J|, G^2, 3)
    mesh = math.sqrt(2) * (sp / (G - 1)) / math.sqrt(n)   # geodesic mesh bound (y_i is 1-Lipschitz)
    nJ = len(J)
    dlow = np.zeros((nJ, nJ))
    for a in range(nJ):
        dots = np.einsum("pd,kqd->kpq", P[a], P)          # (|J|, G^2, G^2)
        absmax = np.abs(dots).max(axis=(1, 2)).clip(-1, 1)  # |x.y| max  <->  delta = arccos|x.y| min
        dlow[a] = np.maximum(np.arccos(absmax) - mesh, 0.0)
    np.fill_diagonal(dlow, 0.0)
    omega = math.pi                          # area of geodesic disc of radius rho on S^2 is <= pi rho^2
    A_m = omega * (1 + m) ** ((m + 1) / 2)
    worst = 0.0
    for t in (0.0, 1.0, 4.0, 10.0, 30.0):
        cnt = (dlow <= t / math.sqrt(n)).sum(axis=1).max()
        bound = A_m * (2 * t / s + 2 * math.sqrt(m)) ** m
        worst = max(worst, cnt / bound)
        print(f"    t={t:5.1f}: max #neighbours (conservative) = {cnt:4d}, bound A_m(2t/s+2 sqrt m)^m = {bound:8.1f}")
    for r in (1.0, 2.0, 4.0):
        theta0 = math.asin(2 * r / math.sqrt(n))
        conflict = dlow <= 2 * theta0
        np.fill_diagonal(conflict, False)
        colour = -np.ones(nJ, dtype=int)
        for a in range(nJ):
            used = set(colour[conflict[a]]) - {-1}
            cc = 0
            while cc in used:
                cc += 1
            colour[a] = cc
        valid = all(colour[a] != colour[b] for a in range(nJ) for b in range(nJ) if conflict[a, b])
        Pbound = 1 + A_m * (4 * math.pi * r / s + 2 * math.sqrt(m)) ** m
        print(f"    r={r}: greedy colours = {colour.max() + 1}, bound P = {Pbound:.1f}, valid = {valid}, max degree = {conflict.sum(1).max()}")
    S_m = A_m * sum((2 * t + 2 + 2 * math.sqrt(m)) ** m * math.exp(-t * t / (2 * math.pi ** 2)) for t in range(0, 400))
    rows = np.exp(-n * dlow ** 2 / (2 * math.pi ** 2)).sum(axis=1)
    print(f"    row sums sum_k exp(-n delta^2/(2 pi^2)) (with lower bounds for delta): max = {rows.max():.1f}, S_m = {S_m:.1f}")


if __name__ == "__main__":
    T1_T2()
    C1()
    C2()
