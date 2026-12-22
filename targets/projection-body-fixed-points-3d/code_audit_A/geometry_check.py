# Curated by Paata Ivanisvili
# Hostile audit of N108 (n = 3), own check of the geometric part (evidence only, floating point, relative errors printed).
# Part 1: Lemma 2, (3.4)-(3.6) and the formula S_{Z(rho/2)} = Phi_#(|v x w| rho x rho) for zonotopes that are NOT solutions: K0 random, L = Pi K0, K2 = Pi L
#         (then L = Z(S_{K0}/2), K2 = Z(S_L/2); the relations that do not use K2 = K0 must hold with K2 in place of K).
# Part 2: (4.1)-(4.4) and Lemma 3 on solutions WITH diffuse part: prisms over bodies C bounded by segments and circular or other arcs.
import numpy as np, itertools, math
rng = np.random.default_rng(3); unit = lambda v: v / np.linalg.norm(v)
def zonotope(V, m):                                                   # facets of sum m_j[-v_j, v_j]: normals (one of each pair), areas, incident generators
    out = []; done = set(); n = len(V)
    for i, j in itertools.combinations(range(n), 2):
        if (i, j) in done: continue
        e = unit(np.cross(V[i], V[j])); on = [k for k in range(n) if abs(V[k] @ e) < 1e-9]
        done.update(itertools.combinations(on, 2)); A = sum(4 * m[a] * m[b] * np.linalg.norm(np.cross(V[a], V[b])) for a, b in itertools.combinations(on, 2)); out.append((e, A, on))
    return out
h = lambda V, m, x: float((m * np.abs(V @ x)).sum())
worst = {}
def rec(k, a, b): worst[k] = max(worst.get(k, 0), abs(a - b) / max(1e-300, abs(a), abs(b)))
def shadow_edges(V, m, e):                                            # shadow of the zonotope along e: edges (normal in e^perp, length), one of each pair
    W = [(unit(v - (v @ e) * e), 2 * mm * np.linalg.norm(v - (v @ e) * e)) for v, mm in zip(V, m) if np.linalg.norm(v - (v @ e) * e) > 1e-9]; E = []
    for w, l in W:
        for r in E:
            if abs(abs(r[0] @ w) - 1) < 1e-12: r[1] += l; break
        else: E.append([w, l])
    return [(np.cross(e, w), l) for w, l in E]
for trial in range(12):
    n = int(rng.integers(3, 6)); V = np.array([unit(v) for v in rng.integers(-3, 4, (n, 3)) + 1e-3 * 0 if np.any(v)]);
    keep = []
    for v in V:
        if all(np.linalg.norm(np.cross(v, u)) > 1e-9 for u in keep): keep.append(v)
    V = np.array(keep)
    if np.linalg.matrix_rank(V) < 3: continue
    m = rng.uniform(.2, 2, len(V)); FK = zonotope(V, m)               # K0
    E, al = np.array([f[0] for f in FK]), np.array([f[1] for f in FK]) # L = sum al_i[-e_i, e_i]  (al_i = S_K0({e_i}))
    FL = zonotope(E, al); Wv, be = np.array([f[0] for f in FL]), np.array([f[1] for f in FL]); FK2 = zonotope(Wv, be)                      # K2 = sum be_j[-w_j, w_j]
    vol = lambda V, m: 8 * sum(m[a] * m[b] * m[c] * abs(np.linalg.det(V[[a, b, c]])) for a, b, c in itertools.combinations(range(len(V)), 3))
    for u in rng.normal(size=(3, 3)):                                 # support function of Pi: area of the shadow
        u = unit(u); sh = shadow_edges(V, m, u); area = sum(.5 * l * h(V, m, nn) for nn, l in sh) * 2; rec('h_{Pi K}(u) = area of the shadow', area, h(E, al, u))
    for i, (e, a) in enumerate(zip(E, al)):                           # facet direction e of K0 (atom of S_K0)
        S = {j: be[j] for j in range(len(Wv)) if abs(Wv[j] @ e) < 1e-9}; s = shadow_edges(E, al, e)
        for nn, l in s:                                               # every edge normal of the shadow of L is an atom of S_L and 2 al l <= be
            j = [j for j in S if abs(abs(Wv[j] @ nn) - 1) < 1e-9]; assert len(j) == 1 and 2 * a * l <= be[j[0]] * (1 + 1e-9)
            j = j[0]; c = 2 * a * l / be[j]; Qh = sum(al[k] * abs(E[k] @ np.cross(e, Wv[j])) for k in range(len(E)) if abs(E[k] @ Wv[j]) < 1e-9)
            rec('(3.7) c_ij = 4 al h_Q(v)/be', c, 4 * a * Qh / be[j])
            for_rest = be[j] - 2 * a * l; other = [k for k in range(len(E)) if abs(E[k] @ Wv[j]) < 1e-9 and k != i]                    # be' = area of the facet of L' (generators without e)
            rec('Lemma 2: S_L({w}) = 2 al s({w}) + S_{L\'}({w})', be[j], 2 * a * l + sum(4 * al[p] * al[q] * np.linalg.norm(np.cross(E[p], E[q])) for p, q in itertools.combinations(other, 2)))
        G = lambda x: a * sum(2 * l * abs(x @ nn) for nn, l in s)
        for _ in range(2):
            x = np.cross(e, rng.normal(size=3)); rec('(3.5) h_G(x) = 4 al h_L(R x)', G(x), 4 * a * h(E, al, np.cross(e, x)))
        areaG = 2 * sum(2 * a * l * G(np.cross(e, nn)) for nn, l in s); rec('|G| = 16 al^2 h_{Pi L}(e)', areaG, 16 * a * a * h(Wv, be, e))
print('Part 1 (zonotopes that are not solutions), largest relative error:'); [print('  %-50s %.1e' % kv) for kv in worst.items()]
# Part 2. C given by its boundary: polygon edges and smooth arcs. A fine polygon carries the arcs; its small edges stand for the diffuse part, the long edges for the atoms.
def body(kind, n=4000):
    t = np.linspace(0, math.pi, n + 1)
    if kind == 'stadium': P = np.concatenate([np.c_[1.3 + np.cos(t - math.pi / 2), np.sin(t - math.pi / 2)]]); atoms = [np.array([0., 1.])]
    if kind == 'disc and two points': al0 = math.acos(1 / 1.8); s = np.linspace(al0, math.pi - al0, n + 1); P = np.r_[[[1.8, 0]], np.c_[np.cos(s), np.sin(s)]]; atoms = [np.array([math.cos(al0), math.sin(al0)]), np.array([-math.cos(al0), math.sin(al0)])]
    if kind == 'square with round corners': s = np.linspace(0, math.pi / 2, n // 2 + 1); P = np.r_[np.c_[1 + .3 * np.cos(s), .5 + .3 * np.sin(s)], np.c_[-1 - .3 * np.sin(s), .5 + .3 * np.cos(s)]]; atoms = [np.array([1., 0]), np.array([0, 1.])]
    return np.r_[P, -P], atoms
def crossarea(P): x, y = P.T; return .5 * abs((x * np.roll(y, -1) - y * np.roll(x, -1)).sum())
print('Part 2 (prisms over bodies with arcs): largest error of (4.1)-(4.4), smallest c - A, c\' - B, numbers eta and eta\'')
for kind in ('stadium', 'disc and two points', 'square with round corners'):
    C, at = body(kind); D = np.roll(C, -1, 0) - C; ln = np.linalg.norm(D, axis=1); ok = ln > 1e-12; D, ln = D[ok], ln[ok]; nr = np.c_[D[:, 1], -D[:, 0]] / ln[:, None]
    ac = crossarea(C); t = 1 / (16 * ac); hC = lambda x: (C @ x).max(); J2 = lambda x: np.array([-x[1], x[0]]); err = 0
    isat = np.zeros(len(ln), int)
    for k, a in enumerate(at): isat[(np.abs(nr @ a) > 1 - 1e-12) & (ln > .01)] = k + 1
    L0 = [ln[isat == k + 1].sum() / 2 for k in range(len(at))]; dif = isat == 0                                 # lengths of the atoms' edges; dif: diffuse part
    hD = lambda x: float((ln[dif] * np.abs(nr[dif] @ x)).sum())                                                 # int |x.u| over the diffuse part of the length measure of C
    def areaZ(g, w):                                                                                            # area of the planar zonoid with support sum w|x.g| (angles sorted)
        a = np.mod(np.arctan2(g[:, 1], g[:, 0]), math.pi); o = np.argsort(a); v = (g * np.sign(g[:, 1] + 1e-300 * (g[:, 0] > 0) + (np.abs(g[:, 1]) < 1e-15) * 1.)[:, None])[o] * w[o][:, None] * 2
        q = np.r_[np.cumsum(v, 0), v.sum(0) - np.cumsum(v, 0)]; return crossarea(q)
    # K = C x [-t,t]; L = (4t R C) x [-|C|,|C|]. lines: 0 = top facet, k = side facet k; points: 0 = vertical direction, k = R(side normal k)
    al = [ac] + [2 * t * l for l in L0]; hK = [t] + [hC(a) for a in at]; be = [16 * t * t * ac] + [2 * ac * 4 * t * l for l in L0]; hL = [ac] + [4 * t * hC(a) for a in at]
    A = [16 * a * b for a, b in zip(al, hK)]; B = [16 * a * b for a, b in zip(be, hL)]; n = len(at)
    # top facet of K: F_0 = Z(half of S_L on the horizontal circle), S_L there = 2|C| 4t (length measure of C turned by 90 degrees)
    F0D = lambda x: .5 * 2 * ac * 4 * t * hD(J2(x)); eta0 = areaZ(np.c_[-nr[dif][:, 1], nr[dif][:, 0]], .5 * 8 * ac * t * ln[dif]) / al[0]
    R = [J2(a) for a in at]; pi0 = {(p, q): 4 * be[p + 1] * be[q + 1] * abs(R[p][0] * R[q][1] - R[p][1] * R[q][0]) / al[0] for p, q in itertools.combinations(range(n), 2)}; d0 = [4 * be[k + 1] * F0D(J2(R[k])) / al[0] for k in range(n)]
    c0 = [2 * al[0] * 4 * t * L0[k] / be[k + 1] for k in range(n)]                                             # = 1: the shadow of L along the axis is 4tRC
    side = lambda k: 4 * be[0] * be[k + 1] / al[k + 1]                                                         # side facet k of K: generators e_z and R(a_k), a rectangle
    lamz = [2 * hL[0 + 0] * 0 + 2 * (4 * t * hC(R[k] * 0 + at[k])) for k in range(n)]                          # shadow of L along a_k: edge with vertical normal = width of 4tRC orthogonal to a_k
    cz = [2 * al[k + 1] * lamz[k] / be[0] for k in range(n)]; ck = [2 * al[k + 1] * 2 * ac / be[k + 1] for k in range(n)]
    # the dual coefficients
    cp0 = [2 * be[k + 1] * 2 * hC(at[k]) / al[0] for k in range(n)]                                            # shadow of K along R(a_k): edge with vertical normal has the length 2 h_C(a_k)
    cpz = [2 * be[0] * L0[k] / al[k + 1] for k in range(n)]; cpk = [2 * be[k + 1] * 2 * t / al[k + 1] for k in range(n)]
    # Q_0 = facet of L with vertical normal: Z(half S_K on the horizontal circle), S_K there = 2t (length measure of C)
    etap0 = areaZ(nr[dif], .5 * 2 * t * ln[dif]) / be[0]; dp0 = [4 * al[k + 1] * .5 * 2 * t * hD(J2(at[k])) / be[0] for k in range(n)]; E = []
    E += [1 - sum(pi0.values()) - sum(d0) - eta0, A[0] - sum(c0[p] * c0[q] * v for (p, q), v in pi0.items()) - sum(c * d for c, d in zip(c0, d0)) - eta0]                       # (4.1), i = top
    for k in range(n):
        E += [1 - side(k), A[k + 1] - cz[k] * ck[k] * side(k), cpz[k] + cpk[k] - 2, cz[k] * B[0] + ck[k] * B[k + 1] - 2 * A[k + 1]]                                             # (4.1),(4.3), i = side facet k
        E += [cp0[k] - sum(v for pq, v in pi0.items() if k in pq) - d0[k], B[k + 1] - sum(c0[pq[0] if pq[1] == k else pq[1]] * v for pq, v in pi0.items() if k in pq) - d0[k]]  # (4.2), i = top
        E += [c0[k] + ck[k] - 2, cp0[k] * A[0] + cpk[k] * A[k + 1] - 2 * B[k + 1]]                                                                                              # (4.3') for the point R(a_k): lines top and side k
    E += [sum(cp0) - (2 - 2 * eta0 - sum(d0)), sum(c * B[k + 1] for k, c in enumerate(c0)) - (2 * A[0] - 2 * eta0 - sum(c * d for c, d in zip(c0, d0)))]                        # (4.3), i = top
    E += [sum(cz) - (2 - 2 * etap0 - sum(dp0)), sum(cpz[k] * A[k + 1] for k in range(n)) - (2 * B[0] - 2 * etap0 - sum(cpz[k] * dp0[k] for k in range(n)))]                     # (4.3'), vertical point
    quad = 2 * (1 - A[0]) * eta0 + sum((c0[k] - A[0]) * d0[k] for k in range(n)) + 2 * (1 - B[0]) * etap0 + sum((cpz[k] - B[0]) * dp0[k] for k in range(n)); E.append(quad)      # (4.4)
    gap = min([c0[k] - A[0] for k in range(n)] + [cz[k] - A[k + 1] for k in range(n)] + [ck[k] - A[k + 1] for k in range(n)]); gapp = min([cp0[k] - B[k + 1] for k in range(n)] + [cpk[k] - B[k + 1] for k in range(n)] + [cpz[k] - B[0] for k in range(n)])
    print('  %-26s errors <= %.1e, min(c-A) = %.1e, min(c\'-B) = %.1e, eta = %.4f, eta\' = %.4f, delta = %s; A = %s, B = %s' % (kind, max(map(abs, E)), gap, gapp, eta0, etap0, np.round(d0, 4), np.round(A, 4), np.round(B, 4)))
