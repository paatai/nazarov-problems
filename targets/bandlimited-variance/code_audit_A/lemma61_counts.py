"""Lemma 6.1 check on the torus and the Klein bottle (audit of constructor_A.md).

Counts N (components of the zero set) and Omega (nodal domains) of grid functions by marching squares, with
saddle cells resolved by the cell average, the same rule for both counts, so that N and Omega are the exact counts
of a piecewise-linear closed curve system and its complement. Lemma 6.1 gives 0 <= N - Omega + 1 <= b_1(M; F)
for every field F, i.e. <= b_1(M; Q): torus b_1(Q) = 2 (sharper: [TV] Corollary B gives <= 1), Klein bottle
b_1(Q) = 1, b_1(F_2) = 2. A value 2 on the Klein bottle would refute the Q-version.

Klein bottle: torus (R/2piZ)^2 modulo a(x,y) = (x+pi, -y); fundamental domain [0,pi) x [0,2pi) with
(pi, y) ~ (0, -y). a-invariant eigenfunctions of the flat torus: k1 even: cos(k1 x)cos(k2 y), sin(k1 x)cos(k2 y);
k1 odd: cos(k1 x)sin(k2 y), sin(k1 x)sin(k2 y).

Negative control (regular-value hypothesis): f = sin x sin y on the torus, grid containing the zero lines;
N = 1 (four circles through four common points), Omega = 4, so N - Omega + 1 = -2 < 0.
"""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components


def counts(F, klein):
    n1, n2 = F.shape
    I, J = np.meshgrid(np.arange(n1), np.arange(n2), indexing="ij")

    def vmap(Ic, Jc):
        if klein:
            seam = Ic == n1
            i2 = np.where(seam, 0, Ic)
            j2 = np.where(seam, (-Jc) % n2, Jc % n2)
        else:
            i2, j2 = Ic % n1, Jc % n2
        return i2 * n2 + j2

    c0, c1, c2, c3 = vmap(I, J), vmap(I + 1, J), vmap(I + 1, J + 1), vmap(I, J + 1)
    v = F.ravel()
    s = np.sign(v)
    if np.any(s == 0):
        raise ValueError("zero at a vertex")
    nE = n1 * n2

    def H(i, j):
        return i * n2 + (j % n2)

    def V(i, j):
        if klein:
            seam = i == n1
            ii = np.where(seam, 0, i)
            jj = np.where(seam, (-j - 1) % n2, j % n2)
        else:
            ii, jj = i % n1, j % n2
        return nE + ii * n2 + jj

    e01, e12, e23, e30 = H(I, J), V(I + 1, J), H(I, J + 1), V(I, J)
    S0, S1, S2, S3 = s[c0], s[c1], s[c2], s[c3]
    x01, x12, x23, x30 = S0 != S1, S1 != S2, S2 != S3, S3 != S0
    ncross = x01.astype(int) + x12 + x23 + x30
    m = (v[c0] + v[c1] + v[c2] + v[c3]) / 4.0
    pa, pb = [], []
    # two crossings: pair them
    two = ncross == 2
    E = np.stack([e01, e12, e23, e30], -1)[two]
    X = np.stack([x01, x12, x23, x30], -1)[two]
    sel = E[X].reshape(-1, 2)
    pa.append(sel[:, 0]); pb.append(sel[:, 1])
    # saddles
    sad = ncross == 4
    keep02 = np.sign(m) == S0  # corners 0,2 joined through the centre
    k = sad & keep02
    pa += [e01[k], e23[k]]; pb += [e12[k], e30[k]]
    k = sad & ~keep02
    pa += [e30[k], e12[k]]; pb += [e01[k], e23[k]]
    pa, pb = np.concatenate(pa), np.concatenate(pb)
    G = coo_matrix((np.ones(len(pa)), (pa, pb)), shape=(2 * nE, 2 * nE))
    _, lab = connected_components(G, directed=False)
    crossing = np.zeros(2 * nE, bool)
    crossing[e01[x01]] = True; crossing[e12[x12]] = True; crossing[e23[x23]] = True; crossing[e30[x30]] = True
    N = len(np.unique(lab[crossing]))
    # Omega: same-sign neighbours plus the saddle diagonal kept by the centre value
    qa = [c0[~x01], c1[~x12], c3[~x23], c0[~x30]]
    qb = [c1[~x01], c2[~x12], c2[~x23], c3[~x30]]
    k = sad & keep02
    qa.append(c0[k]); qb.append(c2[k])
    k = sad & ~keep02
    qa.append(c1[k]); qb.append(c3[k])
    qa, qb = np.concatenate(qa), np.concatenate(qb)
    G2 = coo_matrix((np.ones(len(qa)), (qa, qb)), shape=(nE, nE))
    Om, _ = connected_components(G2, directed=False)
    return N, Om


def grid(klein, n):
    # Klein: the y-grid must be symmetric under y -> -y (vertex j <-> -j), so no y-offset there.
    if klein:
        x = (np.arange(n) + 0.37) * np.pi / n
        y = np.arange(2 * n) * 2 * np.pi / (2 * n)
    else:
        x = (np.arange(2 * n) + 0.37) * 2 * np.pi / (2 * n)
        y = (np.arange(2 * n) + 0.61) * 2 * np.pi / (2 * n)
    return np.meshgrid(x, y, indexing="ij")


def random_klein(T, alpha, n, rng):
    """Gaussian combination of the a-invariant eigenfunctions with alpha^2 T^2 <= k1^2 + k2^2 <= T^2."""
    x = (np.arange(n) + 0.37) * np.pi / n
    y = np.arange(2 * n) * 2 * np.pi / (2 * n)
    K = int(T)
    k = np.arange(K + 1)
    K1, K2 = np.meshgrid(k, k, indexing="ij")
    inband = (K1 ** 2 + K2 ** 2 >= (alpha * T) ** 2) & (K1 ** 2 + K2 ** 2 <= T * T)
    ev = (K1 % 2 == 0) & inband
    od = (K1 % 2 == 1) & (K2 > 0) & inband
    Mcc = rng.standard_normal(K1.shape) * ev
    Msc = rng.standard_normal(K1.shape) * ev * (K1 > 0)
    Mcs = rng.standard_normal(K1.shape) * od
    Mss = rng.standard_normal(K1.shape) * od
    Cx, Sx = np.cos(np.outer(x, k)), np.sin(np.outer(x, k))
    Cy, Sy = np.cos(np.outer(y, k)), np.sin(np.outer(y, k))
    dim = int(ev.sum() + (ev & (K1 > 0)).sum() + 2 * od.sum())
    return Cx @ Mcc @ Cy.T + Sx @ Msc @ Cy.T + Cx @ Mcs @ Sy.T + Sx @ Mss @ Sy.T, dim


def random_torus(T, alpha, b, n, rng):
    """Gaussian band-limited field on R^2/(2pi Z x 2pi b Z), modes (k1, k2/b)."""
    xs = (np.arange(2 * n) + 0.37) * 2 * np.pi / (2 * n)
    ny = int(2 * n * b)
    ys = (np.arange(ny) + 0.61) * 2 * np.pi * b / ny
    k1 = np.arange(int(T) + 1)
    k2 = np.arange(-int(T * b) - 1, int(T * b) + 2)
    K1, K2 = np.meshgrid(k1, k2, indexing="ij")
    r2 = K1 ** 2 + (K2 / b) ** 2
    inband = (r2 >= (alpha * T) ** 2) & (r2 <= T * T) & ~((K1 == 0) & (K2 < 0))
    C = (rng.standard_normal(K1.shape) - 1j * rng.standard_normal(K1.shape)) * inband
    C[(K1 == 0) & (K2 == 0)] = C[(K1 == 0) & (K2 == 0)].real
    E1 = np.exp(1j * np.outer(xs, k1))
    E2 = np.exp(1j * np.outer(ys, K2[0] / b))
    return (E1 @ C @ E2.T).real, int(2 * inband.sum() - inband[(K1 == 0) & (K2 == 0)].sum())


def main():
    rng = np.random.default_rng(20261221)
    print("positive controls (known counts):")
    X, Y = grid(False, 200)
    for name, F, exp in (("torus cos x", np.cos(X), (2, 2)),
                         ("torus cos x + cos y + 0.5", np.cos(X) + np.cos(Y) + 0.5, (1, 2)),
                         ("torus sin x sin y + 0.1", np.sin(X) * np.sin(Y) + 0.1, None)):
        N, Om = counts(F, False)
        print(f"  {name}: N={N}, Omega={Om}" + (f" (expected {exp})" if exp else "") + f", N-Omega+1={N-Om+1}")
    Xk, Yk = grid(True, 200)
    for name, F, exp in (("Klein cos 2x", np.cos(2 * Xk), (2, 2)),
                         ("Klein cos 2x + 0.5", np.cos(2 * Xk) + 0.5, (2, 2)),
                         ("Klein cos(x) sin(y) + 0.3", np.cos(Xk) * np.sin(Yk) + 0.3, None),
                         ("Klein cos(2y) + 0.2", np.cos(2 * Yk) + 0.2, None)):
        N, Om = counts(F, True)
        print(f"  {name}: N={N}, Omega={Om}" + (f" (expected {exp})" if exp else "") + f", N-Omega+1={N-Om+1}")
    print("\nnegative control: f = sin x sin y on the torus, zero lines on the grid (0 not a regular value)")
    n = 64
    x = np.arange(2 * n) * 2 * np.pi / (2 * n)
    Xg, Yg = np.meshgrid(x, x, indexing="ij")
    F = np.sin(Xg) * np.sin(Yg)
    Z = np.isclose(F, 0.0, atol=1e-12)
    Fz = np.where(Z, 0.0, F)
    # components of the zero set (4-adjacent zero vertices) and of the complement (4-adjacent same sign)
    idx = np.arange(Fz.size).reshape(Fz.shape)
    pa, pb, qa, qb = [], [], [], []
    for sh in ((1, 0), (0, 1)):
        nb = np.roll(idx, (-sh[0], -sh[1]), axis=(0, 1))
        Fn = np.roll(Fz, (-sh[0], -sh[1]), axis=(0, 1))
        both0 = Z & np.isclose(Fn, 0.0, atol=1e-12)
        pa.append(idx[both0]); pb.append(nb[both0])
        same = (~Z) & (np.sign(Fz) == np.sign(Fn)) & (Fn != 0)
        qa.append(idx[same]); qb.append(nb[same])
    pa, pb, qa, qb = map(np.concatenate, (pa, pb, qa, qb))
    _, lz = connected_components(coo_matrix((np.ones(len(pa)), (pa, pb)), shape=(Fz.size,) * 2), directed=False)
    _, lp = connected_components(coo_matrix((np.ones(len(qa)), (qa, qb)), shape=(Fz.size,) * 2), directed=False)
    Nz = len(np.unique(lz[Z.ravel()]))
    Omz = len(np.unique(lp[~Z.ravel()]))
    print(f"  N={Nz}, Omega={Omz}, N-Omega+1={Nz-Omz+1}  (violates Omega-1 <= N: the hypothesis is needed)")
    print("\nrandom band-limited fields, alpha=0.5 (and 0), histogram of N-Omega+1:")
    for klein in (True, False):
        for T in (3, 6, 12):
            for alpha in (0.5, 0.0):
                n = max(60, 12 * T)
                hist = {}
                Ns = []
                for _ in range(200):
                    if klein:
                        F, dim = random_klein(T, alpha, n, rng)
                    else:
                        F, dim = random_torus(T, alpha, np.sqrt(2.0), n, rng)
                    N, Om = counts(F, klein)
                    d = N - Om + 1
                    hist[d] = hist.get(d, 0) + 1
                    Ns.append(N)
                name = "Klein bottle" if klein else "torus (b=sqrt2)"
                print(f"  {name} T={T:2d} alpha={alpha}: dim={dim:4d}, mean N={np.mean(Ns):6.1f}, "
                      f"N-Omega+1 histogram {dict(sorted(hist.items()))}")


if __name__ == "__main__":
    main()
