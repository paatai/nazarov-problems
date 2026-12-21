# Paper audit 2, own code. Fix 10 of AUDIT_paper_2.md (Question (4) of Section 10):
# finite model of the graph Cay(F_2 x N x C_3, S), with F_2 replaced by a finite group Q and a homomorphism
# phi: Q -> N that is injective on T.  Checks: triangle counts separate the two kinds of edges; the graph is
# 3-colourable if Cay(Q,T) is; an automorphism that fixes one fibre {g} x N x C_3 pointwise is trivial
# (colour refinement becomes discrete).
import numpy as np
from check_gadgets import generate, mulp, invp, colourable


def order(p):
    e = tuple(range(len(p)))
    q, k = p, 1
    while q != e:
        q, k = mulp(q, p), k + 1
    return k


def run(ts, phi, y1, y2, name):
    """ts: permutations generating Q; phi: function Q -> N; y1, y2 generate N"""
    T = list(dict.fromkeys(list(ts) + [invp(t) for t in ts]))
    Q, qi = generate(T)
    N, ni = generate([y1, y2])
    q, n = len(Q), len(N)
    assert Q[0] not in T and all(phi(mulp(x, t)) == mulp(phi(x), phi(t)) for x in Q for t in T)
    assert len({phi(t) for t in T}) == len(T)  # phi injective on T
    assert order(y1) != order(y2) and N[0] not in (y1, y2)
    assert all(any(mulp(z, g) != mulp(g, z) for g in N) for z in N[1:])  # trivial centre
    assert n > len(T) + 4
    mQ = np.array([[qi[mulp(x, t)] for t in T] for x in Q])
    mN = np.array([[ni[mulp(x, y)] for y in N] for x in N])
    M = [ni[u] for u in N if u not in (y1, y2)]
    inv = [ni[invp(x)] for x in N]
    V = 3 * q * n
    vid = lambda g, u, c: (g * n + u) * 3 + c
    g, u, c = (a.ravel() for a in np.meshgrid(np.arange(q), np.arange(n), np.arange(3), indexing="ij"))
    nb = [vid(mQ[g, i], mN[u, ni[phi(t)]], c) for i, t in enumerate(T)]
    kind = [1] * len(T)
    for m in M:
        nb += [vid(g, mN[u, m], (c + 1) % 3), vid(g, mN[u, inv[m]], (c + 2) % 3)]
        kind += [2, 2]
    nb = np.array(nb).T
    deg = nb.shape[1]
    assert deg == len(T) + 2 * (n - 2) and all(len(set(r)) == deg for r in nb[:50])
    N0 = set(nb[0].tolist())
    tri = {1: [], 2: []}
    for j in range(deg):
        tri[kind[j]].append(len(N0 & set(nb[nb[0][j]].tolist())))
    col = np.zeros(V, dtype=np.int64)
    col[: 3 * n] = 1 + np.arange(3 * n)
    rng = np.random.default_rng(1)
    k = len(np.unique(col))
    while True:
        r = rng.integers(1, 2 ** 62, size=k + 1, dtype=np.int64)
        s = r[col][nb].sum(axis=1)
        col = np.unique(np.stack([col, s], 1), axis=0, return_inverse=True)[1].ravel()
        if col.max() + 1 == k:
            break
        k = int(col.max()) + 1
    base3 = colourable(q, {(a, int(b)) for a in range(q) for b in mQ[a]}, 3)
    three = colourable(V, {(min(a, b), max(a, b)) for a in range(V) for b in nb[a].tolist()}, 3) if base3 else None
    print(f"{name}: |Q|={q}, |N|={n}, |T|={len(T)}, vertices {V}, degree {deg}, triangles at T-edges {min(tri[1])}..{max(tri[1])}, "
          f"at fibre edges {min(tri[2])}..{max(tri[2])}, classes after fixing one fibre {k} of {V}, "
          f"Cay(Q,T) 3-colourable: {base3}, graph 3-colourable: {three}")
    assert max(tri[1]) <= len(T) < min(tri[2]) and min(tri[2]) >= n - 4 and k == V and three in (None, True)


if __name__ == "__main__":
    c, t = (1, 2, 3, 0), (1, 0, 2, 3)
    ct, tc = mulp(c, t), mulp(t, c)
    ident = lambda x: x
    run([c, ct, tc], ident, t, c, "Q = N = S_4")
    run([c, ct], ident, t, c, "Q = N = S_4, smaller T")
    ext = lambda x, s: x + ((5, 4) if s else (4, 5))
    run([ext(c, 1), ext(ct, 0), ext(tc, 1)], lambda x: x[:4], t, c, "Q = S_4 x C_2, N = S_4, phi not injective")
    ext3 = lambda x, s: x + tuple(4 + (i + s) % 5 for i in range(5))
    run([ext3(c, 1), ext3(ct, 2)], lambda x: x[:4], t, c, "Q <= S_4 x C_5, N = S_4, phi not injective")
    a, b = (1, 2, 0, 3, 4), (0, 1, 3, 4, 2)
    run([a, b, mulp(a, b)], ident, (1, 0, 3, 2, 4), (1, 2, 3, 4, 0), "Q = N = A_5")
    print("ALL OK")
