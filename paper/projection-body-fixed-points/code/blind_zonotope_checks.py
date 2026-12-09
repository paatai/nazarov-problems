"""Exact zonotope checks for R2 and R3 (blind reconstruction A).

Pi of a zonotope sum_i [-v_i, v_i] is sum_H [-|Z_H| n_H, |Z_H| n_H] over hyperplanes H spanned by generators.
Checks:
 (1) product formula / (P2) constant for products of polygons and segments;
 (2) R3 exhaustively on subsets of the 13 directions {-1,0,1}^3 / +-, sizes 3..7 spanning R^3:
     (P2) holds  <=>  #hyperplanes == #points  <=>  direct sum of rank<=2 pieces;
 (3) random checks in R^4.
"""
import itertools
import numpy as np

TOL = 1e-9


def normalize_dirs(V):
    """Merge parallel generators; return array of generators with canonical sign."""
    out = []
    for v in V:
        n = np.linalg.norm(v)
        if n < TOL:
            continue
        u = v / n
        k = np.argmax(np.abs(u) > 1e-12)
        if u[k] < 0:
            u = -u
        for j, (w, l) in enumerate(out):
            if np.linalg.norm(u - w) < 1e-8:
                out[j] = (w, l + n)
                break
        else:
            out.append((u, n))
    return out


def gens(V):
    return np.array([w * l for (w, l) in normalize_dirs(V)])


def zvol(V):
    """Volume of sum [-v_i, v_i] in R^d."""
    V = np.asarray(V)
    d = V.shape[1]
    s = 0.0
    for S in itertools.combinations(range(len(V)), d):
        s += abs(np.linalg.det(V[list(S)]))
    return 2 ** d * s


def hyperplanes(V):
    """Hyperplanes spanned by generators: list of (unit normal, indices in H)."""
    V = np.asarray(V)
    N, d = V.shape
    hs = []
    for S in itertools.combinations(range(N), d - 1):
        M = V[list(S)]
        if np.linalg.matrix_rank(M, tol=1e-9) < d - 1:
            continue
        # normal = null vector of M
        _, _, vt = np.linalg.svd(M)
        nrm = vt[-1]
        k = np.argmax(np.abs(nrm) > 1e-12)
        if nrm[k] < 0:
            nrm = -nrm
        if any(np.linalg.norm(nrm - h[0]) < 1e-8 for h in hs):
            continue
        idx = [i for i in range(N) if abs(V[i] @ nrm) < 1e-9 * max(1, np.linalg.norm(V[i]))]
        hs.append((nrm, idx))
    return hs


def facet_area(V, nrm, idx):
    """(d-1)-volume of sum_{i in idx} [-v_i, v_i] inside nrm^perp."""
    V = np.asarray(V)
    d = V.shape[1]
    s = 0.0
    for S in itertools.combinations(idx, d - 1):
        M = np.vstack([V[list(S)], nrm])
        s += abs(np.linalg.det(M))
    return 2 ** (d - 1) * s


def Pi(V):
    V = gens(V)
    return gens(np.array([facet_area(V, n, idx) * n for (n, idx) in hyperplanes(V)]))


def same_zonotope_up_to_scale(V, W):
    """Is W = c V (as zonotopes)? return (bool, c)."""
    a, b = normalize_dirs(V), normalize_dirs(W)
    if len(a) != len(b):
        return False, None
    c = None
    for (u, l) in a:
        for (w, m) in b:
            if np.linalg.norm(u - w) < 1e-7:
                r = m / l
                if c is None:
                    c = r
                elif abs(r - c) > 1e-7 * max(1, abs(c)):
                    return False, None
                break
        else:
            return False, None
    return True, c


def components(V):
    """Connected components of the vector matroid (via circuits = minimal dependent sets)."""
    V = gens(V)
    N = len(V)
    parent = list(range(N))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    rank = lambda S: np.linalg.matrix_rank(V[list(S)], tol=1e-9) if S else 0
    # e ~ f iff r(E) < r(E-e)+r(... ) ; use: e,f in same component iff exists circuit containing both.
    # Practical: components = blocks of the finest partition E=E1+..+Ek with sum r(Ei) = r(E).
    # Greedy: merge e,f if r({e,f} U X) test via fundamental circuits w.r.t. a basis.
    B = []
    for i in range(N):
        if rank(B + [i]) > len(B):
            B.append(i)
    for i in range(N):
        if i in B:
            continue
        # fundamental circuit of i wrt B
        coeff = np.linalg.lstsq(V[B].T, V[i], rcond=None)[0]
        circ = [B[j] for j in range(len(B)) if abs(coeff[j]) > 1e-9] + [i]
        for j in circ:
            parent[find(j)] = find(i)
    comps = {}
    for i in range(N):
        comps.setdefault(find(i), []).append(i)
    return list(comps.values()), V


def is_direct_sum_rank_le2(V):
    comps, W = components(V)
    return all(np.linalg.matrix_rank(W[c], tol=1e-9) <= 2 for c in comps)


def main():
    out = []
    # (1) products
    hexagon = np.array([[1, 0, 0], [0.5, np.sqrt(3) / 2, 0], [-0.5, np.sqrt(3) / 2, 0]]) * 0.7
    seg = np.array([[0, 0, 1.3]])
    K = np.vstack([hexagon, seg])
    PK = Pi(K)
    P2K = Pi(PK)
    ok, c = same_zonotope_up_to_scale(K, P2K)
    C_area = zvol(hexagon[:, :2])
    h = 1.3
    out.append(f"hexagon x segment: Pi^2K = cK ? {ok}, c={c:.10f}, |PiK|/|K|={zvol(PK)/zvol(K):.10f}, 16 h |C| = {16*h*C_area:.10f}")
    # explicit R2 formula: Pi(C x [-h,h]) = (4h R90 C) x [-|C|,|C|]
    R90 = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])
    pred = np.vstack([4 * h * (R90 @ hexagon.T).T, [[0, 0, C_area]]])
    ok2, c2 = same_zonotope_up_to_scale(pred, PK)
    out.append(f"  Pi(CxI) == (4h R90 C) x [-|C|,|C|] ? {ok2} (scale {c2})")
    # random linear image of product square x segment x hexagon in R^5
    A = np.random.default_rng(1).normal(size=(5, 5))
    sq = np.array([[1, 0], [0, 1]])
    hx = hexagon[:, :2]
    G = []
    for v in sq:
        G.append(np.r_[v, 0, 0, 0])
    G.append(np.r_[0, 0, 1.0, 0, 0])
    for v in hx:
        G.append(np.r_[0, 0, 0, v])
    G = np.array(G) @ A.T
    P1 = Pi(G)
    P2 = Pi(P1)
    ok3, c3 = same_zonotope_up_to_scale(G, P2)
    out.append(f"linear image of square x seg x hexagon in R^5: (P2)? {ok3}, c={c3}, |PiK|/|K|={zvol(P1)/zvol(G)}")
    # (FP): is Pi K a linear image of K?  For products this is R2; check #directions and matroid equality
    # (2) exhaustive R3 check in R^3
    dirs = []
    for v in itertools.product([-1, 0, 1], repeat=3):
        v = np.array(v, float)
        if np.allclose(v, 0):
            continue
        k = np.argmax(np.abs(v) > 0)
        if v[k] < 0:
            continue
        dirs.append(v)
    dirs = np.array(dirs)
    rng = np.random.default_rng(0)
    stats = {"total": 0, "P2": 0, "eq": 0, "ds": 0, "mismatch": 0}
    for k in range(3, 8):
        for S in itertools.combinations(range(len(dirs)), k):
            V = dirs[list(S)]
            if np.linalg.matrix_rank(V) < 3:
                continue
            # random lengths, to test that (P2) does not depend on lengths
            V = V * rng.uniform(0.5, 2.0, size=(k, 1))
            stats["total"] += 1
            P1 = Pi(V)
            P2 = Pi(P1)
            p2, _ = same_zonotope_up_to_scale(V, P2)
            nh = len(hyperplanes(gens(V)))
            eq = (nh == len(gens(V)))
            ds = is_direct_sum_rank_le2(V)
            stats["P2"] += p2
            stats["eq"] += eq
            stats["ds"] += ds
            if not (p2 == eq == ds):
                stats["mismatch"] += 1
                if stats["mismatch"] < 5:
                    out.append(f"MISMATCH {S}: P2={p2} eq={eq} ds={ds}")
    out.append(f"R3 exhaustive R^3 (13 directions, subsets 3..7, random lengths): {stats}")
    # (3) random in R^4: small integer configurations
    stats4 = {"total": 0, "P2": 0, "eq": 0, "ds": 0, "mismatch": 0}
    dirs4 = []
    for v in itertools.product([-1, 0, 1], repeat=4):
        v = np.array(v, float)
        if np.allclose(v, 0):
            continue
        k = np.argmax(np.abs(v) > 0)
        if v[k] < 0:
            continue
        dirs4.append(v)
    dirs4 = np.array(dirs4)
    for trial in range(600):
        k = rng.integers(4, 7)
        S = rng.choice(len(dirs4), size=k, replace=False)
        V = dirs4[S]
        if np.linalg.matrix_rank(V) < 4:
            continue
        V = V * rng.uniform(0.5, 2.0, size=(k, 1))
        stats4["total"] += 1
        P1 = Pi(V)
        P2 = Pi(P1)
        p2, _ = same_zonotope_up_to_scale(V, P2)
        eq = (len(hyperplanes(gens(V))) == len(gens(V)))
        ds = is_direct_sum_rank_le2(V)
        stats4["P2"] += p2
        stats4["eq"] += eq
        stats4["ds"] += ds
        if not (p2 == eq == ds):
            stats4["mismatch"] += 1
    # add some forced direct sums in R^4: two planar polygons
    for trial in range(30):
        a = rng.normal(size=(rng.integers(2, 5), 2))
        b = rng.normal(size=(rng.integers(1, 4), 2))
        G = [np.r_[v, 0, 0] for v in a] + [np.r_[0, 0, v] for v in b]
        A = rng.normal(size=(4, 4))
        V = np.array(G) @ A.T
        if np.linalg.matrix_rank(V) < 4:
            continue
        stats4["total"] += 1
        P1 = Pi(V)
        P2 = Pi(P1)
        p2, _ = same_zonotope_up_to_scale(V, P2)
        eq = (len(hyperplanes(gens(V))) == len(gens(V)))
        ds = is_direct_sum_rank_le2(V)
        stats4["P2"] += p2
        stats4["eq"] += eq
        stats4["ds"] += ds
        if not (p2 == eq == ds):
            stats4["mismatch"] += 1
    out.append(f"R3 random R^4 (+30 forced direct sums): {stats4}")
    txt = "\n".join(out)
    print(txt)
    with open(__file__.replace(".py", ".txt"), "w") as f:
        f.write(txt + "\n")


if __name__ == "__main__":
    main()
