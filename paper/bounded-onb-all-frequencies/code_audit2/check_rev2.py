"""Numerical check of the steps of the proof of Theorem 1 (revision 2, Section 2).

For several multisets Z on J = (0, 1) or on a long interval:
  (i)   D* = D + i (Q_b - Q_a) in H(Z) with the inner product of L^2(J);
  (ii)  Lemma 2.4: int (x-a)|k_a|^2 + (b-x)|k_b|^2 = N;
  (iii) lambda_j' = m_j, and at most two eigenvalues pass a point (Lemma 2.5);
  (iv)  Lemma 2.7: sup d |v|^2 <= 9 + 27 m F(lambda);
  (v)   the averages (1/N) sum_j sup d |v_j|^2 over s in [0, 1].
Also Proposition 2.9 (weight e^{-2 kappa |x|}) and Proposition 2.10 in the form of
fixes_rev2.diff (inner product (5/4)<(Id+P)c,c'>, constant 1/5).
"""
import numpy as np

np.set_printoptions(precision=4, suppress=True)
rng = np.random.default_rng(7)


def nodes(a, b, panels, order=16):
    t, w = np.polynomial.legendre.leggauss(order)
    h = (b - a) / panels
    left = a + h * np.arange(panels)
    x = (left[:, None] + h * (t[None, :] + 1) / 2).ravel()
    return x, np.tile(w * h / 2, panels)


def raw(Z, x, c, ell):
    """x^q e^{izx}, normalized at the centre, and the matrix of d/dx in this basis."""
    cols, idx = [], []
    y = (x - c) / ell
    for z, mult in Z:
        for q in range(mult):
            cols.append((2 * y) ** q * np.exp(1j * z * (x - c)))
            idx.append((z, q))
    n = len(idx)
    M = np.zeros((n, n), complex)
    for k, (z, q) in enumerate(idx):
        M[k, k] = 1j * z
        if q > 0:
            M[k - 1, k] = q * 2 / ell
    return np.array(cols).T, M


def cumulative(f, x_edges, w, order=16):
    """integrals of f over the panels [a, edge_i]."""
    p = (f * w).reshape(-1, order).sum(axis=1)
    return np.concatenate([[0], np.cumsum(p)])


def test(name, Z, a, b, panels):
    ell, c = b - a, (a + b) / 2
    x, w = nodes(a, b, panels)
    B, M = raw(Z, x, c, ell)
    n = B.shape[1]
    q, r = np.linalg.qr(np.sqrt(w)[:, None] * B)
    ri = np.linalg.inv(r)
    E = B @ ri
    Ep = {p: (raw(Z, np.array([p]), c, ell)[0] @ ri)[0] for p in (a, b)}
    D = -1j * (r @ M @ ri)
    Q = {p: np.outer(Ep[p].conj(), Ep[p]) for p in (a, b)}
    e1 = np.abs(D.conj().T - D - 1j * (Q[b] - Q[a])).max() / max(1, np.abs(D).max())
    ka, kb = E @ Ep[a].conj(), E @ Ep[b].conj()
    ident = np.sum(w * ((x - a) * np.abs(ka) ** 2 + (b - x) * np.abs(kb) ** 2))
    edges = np.linspace(a, b, panels + 1)
    d = np.minimum(x - a, b - x)
    A0 = (D + D.conj().T) / 2
    S = np.linspace(0, 1, 41)
    lam = np.array([np.linalg.eigvalsh(A0 + s * (Q[a] + Q[b])) for s in S])
    lo, hi = lam[0], lam[-1]
    grid = np.linspace(lo.min() - 1, hi.max() + 1, 20001)
    cross = max(np.sum((lo <= g) & (g < hi)) for g in grid)
    worst, avs, maxima, dererr = 0.0, [], [], 0.0
    for s in S:
        A = A0 + s * (Q[a] + Q[b])
        l, V = np.linalg.eigh(A)
        F = E @ V
        va, vb = Ep[a] @ V, Ep[b] @ V
        m = np.abs(va) ** 2 + np.abs(vb) ** 2
        sup = (d[:, None] * np.abs(F) ** 2).max(axis=0)
        avs.append(sup.mean())
        maxima.append(sup.max())
        for j in range(n):
            ph = np.exp(-1j * l[j] * x)
            al = cumulative(ph * ka, edges, w)
            be = cumulative(ph * kb, edges, w)
            Fl = ((edges - a) * np.abs(al[-1] - al) ** 2).max() + ((b - edges) * np.abs(be) ** 2).max()
            worst = max(worst, sup[j] / (9 + 27 * m[j] * Fl))
    h = 1e-6
    l1 = np.linalg.eigvalsh(A0 + (0.5 + h) * (Q[a] + Q[b]))
    l0 = np.linalg.eigvalsh(A0 + (0.5 - h) * (Q[a] + Q[b]))
    l, V = np.linalg.eigh(A0 + 0.5 * (Q[a] + Q[b]))
    m = np.abs(Ep[a] @ V) ** 2 + np.abs(Ep[b] @ V) ** 2
    dererr = np.abs((l1 - l0) / (2 * h) - m).max() / max(1, m.max())
    print(f"{name:34s} N={n:3d} cond={np.linalg.cond(r):8.1e} |D*-D-i(Qb-Qa)|={e1:7.1e} "
          f"identity/N={ident / n:.8f} max crossings={cross} |lambda'-m|={dererr:7.1e} "
          f"max sup/(9+27mF)={worst:.4f} mean sup d|v|^2: s=0 {avs[0]:.3f}, max over s {max(avs):.3f}; "
          f"largest sup d|v|^2 {max(maxima):.3f}")


def expweight(name, Z, kappa):
    X = 60 / kappa
    x, w = nodes(-X, X, 4000)
    B = np.array([np.exp(1j * z * x) for z in Z]).T
    ww = w * np.exp(-2 * kappa * np.abs(x))
    q, r = np.linalg.qr(np.sqrt(ww)[:, None] * B)
    ri = np.linalg.inv(r)
    E = B @ ri
    D = -1j * (r @ np.diag(1j * np.array(Z)) @ ri)
    T = E.conj().T @ (ww[:, None] * np.sign(x)[:, None] * E)
    e1 = np.abs(D.conj().T - D - 2j * kappa * T).max() / np.abs(D).max()
    l, V = np.linalg.eigh((D + D.conj().T) / 2)
    F = np.abs(E @ V) * np.exp(-kappa * np.abs(x))[:, None]
    print(f"{name:34s} N={len(Z):3d} |D*-D-2i kappa T|={e1:7.1e} "
          f"max |v| e^(-kappa|x|) / (2e kappa^(1/2)) = {F.max() / (2 * np.e * np.sqrt(kappa)):.4f}")


test("real, random, length 1", [(z, 1) for z in np.sort(rng.uniform(-60, 60, 12))], 0, 1, 60)
test("real, lacunary", [(3.0 ** k, 1) for k in range(7)], 0, 1, 400)
test("real, one point mult. 10", [(0.0, 10)], 0, 1, 40)
test("two points mult. 6", [(0.0, 6), (40.0, 6)], 0, 1, 60)
test("clusters 1,2,3,4 at 0,30,70,120", [(0.0, 1), (30.0, 2), (70.0, 3), (120.0, 4)], 0, 1, 80)
test("complex, random", [(z + 1j * y, 1) for z, y in zip(rng.uniform(-40, 40, 10), rng.uniform(-5, 5, 10))], 0, 1, 60)
test("complex with multiplicities", [(2 + 3j, 3), (-10 - 4j, 2), (25 + 1j, 4)], 0, 1, 60)
test("one complex point -20i", [(-20j, 1)], 0, 1, 60)
test("integers on (-1, 2)", [(2 * np.pi * k, 1) for k in range(16)], -1, 2, 80)
test("lattice on a long interval", [(1.0 * k, 1) for k in range(20)], 0, 8, 80)
expweight("weight, integers, kappa = 1", [1.0 * k for k in range(14)], 1.0)
expweight("weight, random, kappa = 0.5", list(np.sort(rng.uniform(0, 30, 14))), 0.5)


def bad(mu, M):
    n = 2 ** mu
    xi = np.array([float(M) ** k for k in range(1, n + 1)])
    df = xi[:, None] - xi[None, :]
    def gram(a, b):
        with np.errstate(divide="ignore", invalid="ignore"):
            g = (np.exp(1j * df * b) - np.exp(1j * df * a)) / (1j * df)
        g[df == 0] = b - a
        return g
    h = np.array([[1.0]])
    for _ in range(mu):
        h = np.block([[h, h], [h, -h]])
    P = (np.eye(n) + h / np.sqrt(n)) / 2
    G = 1.25 * (np.eye(n) + P)
    lo = np.linalg.eigvalsh(G - gram(0, 1)).min()
    hi = np.linalg.eigvalsh(gram(-1, 2) - G).min()
    best = np.inf
    ev, V = np.linalg.eigh(G)
    root = V @ np.diag(ev ** -0.5) @ V.T
    for _ in range(300):
        q, _r = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
        best = min(best, (np.abs(root @ q).sum(axis=0) / np.sqrt(2)).max())
    best = min(best, (np.abs(root).sum(axis=0) / np.sqrt(2)).max(), (np.abs(root @ h).sum(axis=0) / np.sqrt(2 * n)).max())
    print(f"Prop. 2.10, N={n:3d}, M={M}: min eig of (*-L2(I)) = {lo:.4f}, of (L2(3I)-*) = {hi:.4f}; "
          f"smallest max_j sum_k|U_kj|/sqrt2 found = {best:.4f} >= N^(1/4)/5 = {n ** 0.25 / 5:.4f}")


bad(1, 60)
bad(2, 60)
bad(3, 60)
