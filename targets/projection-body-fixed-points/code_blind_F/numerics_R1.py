"""R1 numerics on explicit discretized (P_n) bodies, n = N+1 >= 5 [numerical].

K = Z + C_0 + sum_l D_l + s_q I_{e3} + sum_l s_l I_{p_l}, every summand a zonotope:
  Z: MZ random generators (generic directions); C_0: M generators in E_3; D_l: M generators in m_l = span(e3, p_l).
Pi of a zonotope sum [-g_i, g_i] is the zonotope with generators 4 g_i x g_j (i < j) (brute force, independent of R1).

Level 1 (exact up to rounding): classify generators of Pi K geometrically (atoms || e3, || Jp_l; planes E_3, p_l^perp; rest W),
  compare with the pair-type prediction of the structure lemma, and check every first-level constant / reading.
Level 2: Pi^2 K by brute force (chunked).  Atoms A0', A_l' must be exact.  Line parts on E_3, m_l and the diffuse readings are
  compared in their pre-matching form; discrete planar summands create O(1/M) artefact mass on E_3 and m_l, so these
  errors must decrease when M (and MZ) grow.
"""
import sys, json, time, os
import numpy as np

TOLREL = 1e-9


def zonogon_area(B):
    """area of the planar zonotope sum [-b_i, b_i], B: (n,2) array; O(n log n) via angle sorting."""
    if len(B) < 2:
        return 0.0
    r = np.hypot(B[:, 0], B[:, 1])
    th = np.mod(np.arctan2(B[:, 1], B[:, 0]), np.pi)
    o = np.argsort(th)
    r, th = r[o], th[o]
    c, s = r * np.cos(th), r * np.sin(th)
    pc = np.cumsum(c) - c
    ps = np.cumsum(s) - s
    return 4.0 * float(np.sum(s * pc - c * ps))


def proj2(G, u, v):
    return np.stack([G @ u, G @ v], axis=1)


def hsupp(G, u):
    return float(np.sum(np.abs(G @ u)))


def make_body(N, M, MZ, seed):
    rng = np.random.default_rng(seed)
    e3 = np.array([0., 0., 1.])
    phis = np.sort(rng.uniform(0, np.pi, N))
    # keep lines well separated
    phis = np.array([0.15 + k * np.pi / N + 0.25 * rng.uniform(-1, 1) / N for k in range(N)])
    p = np.stack([np.cos(phis), np.sin(phis), np.zeros(N)], axis=1)
    J = lambda u: np.cross(e3, u)
    sq = rng.uniform(0.6, 1.4)
    s = rng.uniform(0.6, 1.4, N)
    Zg = rng.normal(size=(MZ, 3))
    Zg *= (rng.uniform(0.3, 1.0, MZ) / np.linalg.norm(Zg, axis=1))[:, None] * 3.0 / MZ
    ang = rng.uniform(0, np.pi, M)
    C0 = np.stack([np.cos(ang), np.sin(ang), np.zeros(M)], axis=1) * (rng.uniform(0.3, 1.0, M) * 3.0 / M)[:, None]
    D = []
    for l in range(N):
        psi = rng.uniform(0.1, np.pi - 0.1, M)
        g = np.cos(psi)[:, None] * p[l][None, :] + np.sin(psi)[:, None] * e3[None, :]
        D.append(g * (rng.uniform(0.3, 1.0, M) * 3.0 / M)[:, None])
    gens = [Zg, C0] + D + [sq * e3[None, :], s[:, None] * p]
    labels = [('Z',)] * MZ + [('C0',)] * M
    for l in range(N):
        labels += [('D', l)] * M
    labels += [('sq',)] + [('s', l) for l in range(N)]
    G = np.concatenate(gens, axis=0)
    return dict(N=N, p=p, Jp=np.array([J(u) for u in p]), sq=sq, s=s, Z=Zg, C0=C0, D=D, G=G, labels=labels, e3=e3)


def predicted_class(la, lb, N):
    """class of the pair (la, lb) in Pi K according to the structure lemma (R1 pair table)."""
    A = sorted([la, lb], key=str)
    t = {la[0], lb[0]}
    if la == lb and la[0] in ('sq', 's'):
        return None
    if t == {'sq'} | {'Z'} or (la[0] == 'sq' and lb[0] == 'C0') or (lb[0] == 'sq' and la[0] == 'C0') or \
            (la[0] == 'sq' and lb[0] == 'Z') or (lb[0] == 'sq' and la[0] == 'Z'):
        return ('G0',)
    if la[0] == 'sq' or lb[0] == 'sq':
        other = lb if la[0] == 'sq' else la
        if other[0] in ('D', 's'):
            return ('A', other[1])
    if la[0] == 'C0' and lb[0] == 'C0':
        return ('A0',)
    for x, y in ((la, lb), (lb, la)):
        if x[0] == 's':
            l = x[1]
            if y[0] == 'C0':
                return ('A0',)
            if y[0] == 's':
                return ('A0',)
            if y[0] == 'D' and y[1] == l:
                return ('A', l)
            if y[0] == 'D' and y[1] != l:
                return ('G', l)
            if y[0] == 'Z':
                return ('G', l)
    if la[0] == 'D' and lb[0] == 'D' and la[1] == lb[1]:
        return ('A', la[1])
    return ('W',)


def classify_dir(V, body):
    """geometric classification of vectors V (n,3) as generators of a (P_n)-type body Pi K:
    'A0' (|| e3), ('A', l) (|| Jp_l), 'G0' (in E_3), ('G', l) (in p_l^perp), 'W'."""
    N = body['N']
    nv = np.linalg.norm(V, axis=1)
    U = V / nv[:, None]
    cls = np.full(len(V), -1, dtype=int)  # -1 W, 0 A0, 1..N A_l, N+1 G0, N+2.. G_l
    par_e3 = np.linalg.norm(np.cross(U, body['e3']), axis=1) < TOLREL
    cls[par_e3] = 0
    for l in range(N):
        m = (np.linalg.norm(np.cross(U, body['Jp'][l]), axis=1) < TOLREL) & (cls == -1)
        cls[m] = 1 + l
    inE3 = (np.abs(U[:, 2]) < TOLREL) & (cls == -1)
    cls[inE3] = N + 1
    for l in range(N):
        m = (np.abs(U @ body['p'][l]) < TOLREL) & (cls == -1)
        cls[m] = N + 2 + l
    # separation of W from the special sets
    W = cls == -1
    sep = np.inf
    if W.any():
        UW = U[W]
        sep = min(np.min(np.abs(UW[:, 2])), np.min(np.abs(UW @ body['p'].T)),
                  np.min(np.linalg.norm(np.cross(UW, body['e3']), axis=1)),
                  min(np.min(np.linalg.norm(np.cross(UW, body['Jp'][l]), axis=1)) for l in range(N)))
    return cls, sep


def level1(body):
    N, G, labels = body['N'], body['G'], body['labels']
    e3, p, Jp, sq, s = body['e3'], body['p'], body['Jp'], body['sq'], body['s']
    n = len(G)
    I, Jx = np.triu_indices(n, 1)
    PK = 4.0 * np.cross(G[I], G[Jx])
    keep = np.linalg.norm(PK, axis=1) > 0
    PK, I, Jx = PK[keep], I[keep], Jx[keep]
    cls, sep = classify_dir(PK, body)
    # predicted classes from labels
    code = {('A0',): 0, ('G0',): N + 1, ('W',): -1}
    for l in range(N):
        code[('A', l)] = 1 + l
        code[('G', l)] = N + 2 + l
    pred = np.array([code[predicted_class(labels[i], labels[j], N)] for i, j in zip(I, Jx)])
    agree = bool(np.all(pred == cls))
    th = np.array([[abs(np.linalg.det(np.stack([p[l][:2], p[m][:2]]))) for m in range(N)] for l in range(N)])
    # data of K
    Zg, C0, D = body['Z'], body['C0'], body['D']
    a0 = zonogon_area(C0[:, :2])
    x = np.array([hsupp(C0, Jp[l]) for l in range(N)])
    y = np.array([hsupp(Zg, Jp[l]) for l in range(N)])
    z3 = hsupp(Zg, e3)
    a = np.array([zonogon_area(proj2(D[l], p[l], e3)) for l in range(N)])
    w = np.array([hsupp(D[l], p[l]) for l in range(N)])
    v = np.array([hsupp(D[l], e3) for l in range(N)])
    N0 = np.concatenate([Zg, C0])
    zeta0 = zonogon_area(N0[:, :2])
    d0 = zeta0 - a0
    zeta = np.zeros(N)
    for l in range(N):
        Nl = np.concatenate([Zg] + [D[m] for m in range(N) if m != l])
        zeta[l] = zonogon_area(proj2(Nl, e3, Jp[l]))
    e = zeta - np.array([sum(th[l, m] * a[m] for m in range(N) if m != l) for l in range(N)])
    oblique = max(abs(zonogon_area(proj2(D[m], e3, Jp[l])) - th[l, m] * a[m]) / (th[l, m] * a[m])
                  for l in range(N) for m in range(N) if m != l)
    # formulas
    A0f = a0 + 4 * np.sum(s * x) + 4 * sum(th[l, m] * s[l] * s[m] for l in range(N) for m in range(l + 1, N))
    Af = a + 4 * sq * w + 4 * s * v + 4 * sq * s
    eta = np.array([z3 + sum(v[m] for m in range(N) if m != l) for l in range(N)])
    xi = np.array([y[l] + sum(th[l, m] * w[m] for m in range(N) if m != l) for l in range(N)])
    alpha = sq + v
    beta = np.array([x[l] + sum(th[l, m] * s[m] for m in range(N) if m != l) for l in range(N)])
    S = zeta + 4 * alpha * xi + 4 * beta * eta + 4 * alpha * beta
    h3 = d0 + 4 * np.sum(w * (y + x)) + 4 * sum(th[l, m] * w[l] * w[m] for l in range(N) for m in range(l + 1, N))
    hWp_f = S - 4 * sq * (y + x) - np.array([sum(th[l, m] * (Af[m] + 4 * s[m] * eta[m]) for m in range(N) if m != l) for l in range(N)])
    # measured from Pi K
    nrm = np.linalg.norm(PK, axis=1)
    A0m = float(np.sum(nrm[cls == 0]))
    Am = np.array([np.sum(nrm[cls == 1 + l]) for l in range(N)])
    G0 = PK[cls == N + 1]
    Gl = [PK[cls == N + 2 + l] for l in range(N)]
    Wg = PK[cls == -1]
    rel = lambda u, v: abs(u - v) / max(abs(v), 1e-300)
    errs = {}
    errs['A0'] = rel(A0m, A0f)
    errs['A_l'] = max(rel(Am[l], Af[l]) for l in range(N))
    errs['|G0|'] = rel(zonogon_area(G0[:, :2]), 16 * sq ** 2 * zeta0)
    errs['h_G0(p_l)'] = max(rel(hsupp(G0, p[l]), 4 * sq * (y[l] + x[l])) for l in range(N))
    errs['|G_l|'] = max(rel(zonogon_area(proj2(Gl[l], e3, Jp[l])), 16 * s[l] ** 2 * zeta[l]) for l in range(N))
    errs['h_Gl(e3)'] = max(rel(hsupp(Gl[l], e3), 4 * s[l] * xi[l]) for l in range(N))
    errs['h_Gl(Jp_l)'] = max(rel(hsupp(Gl[l], Jp[l]), 4 * s[l] * eta[l]) for l in range(N))
    errs['h_Gm(p_l)'] = max(rel(hsupp(Gl[m], p[l]), 4 * s[m] * th[l, m] * eta[m]) for l in range(N) for m in range(N) if m != l)
    errs['|D_m|p_l^perp|'] = oblique
    KE3 = zonogon_area(G[:, :2])
    errs['h_PiK(e3)=|K|E3|'] = rel(hsupp(PK, e3), KE3)
    errs['h_W(e3)'] = rel(hsupp(Wg, e3), h3)
    errs['h_PiK(p_l)=S_l'] = max(rel(hsupp(PK, p[l]), S[l]) for l in range(N))
    errs['|K|p_l^perp|=S_l'] = max(rel(zonogon_area(proj2(G, e3, Jp[l])), S[l]) for l in range(N))
    errs['h_W(p_l)'] = max(rel(hsupp(Wg, p[l]), hWp_f[l]) for l in range(N))
    K1 = dict(th=th, a0=a0, x=x, y=y, z3=z3, a=a, w=w, v=v, d0=d0, e=e, zeta0=zeta0, zeta=zeta, A0=A0f, A=Af,
              eta=eta, xi=xi, S=S, h3=h3, hWp=hWp_f, gam=4 * sq * (y + x), dlt=4 * s * xi)
    pieces = dict(PK=PK, cls=cls, G0=G0, Gl=Gl, W=Wg)
    return errs, agree, sep, K1, pieces, len(PK)


def level2(body, K1, pieces, chunk=256):
    N = body['N']
    e3, p, Jp, sq, s = body['e3'], body['p'], body['Jp'], body['sq'], body['s']
    th = K1['th']
    PK = pieces['PK']
    n = len(PK)
    A0p = 0.0
    Alp = np.zeros(N)
    hG0_Jp = np.zeros(N)
    hGl_p = np.zeros(N)
    hGl_e3 = np.zeros(N)
    hW_e3 = 0.0
    hW_Jp = np.zeros(N)
    E3vecs = []
    mlvecs = [[] for _ in range(N)]
    art_E3 = 0.0
    for i0 in range(0, n - 1, chunk):
        i1 = min(n - 1, i0 + chunk)
        for i in range(i0, i1):
            V = 4.0 * np.cross(PK[i][None, :], PK[i + 1:])
            nv = np.linalg.norm(V, axis=1)
            ok = nv > 0
            V, nv = V[ok], nv[ok]
            U = V / nv[:, None]
            pe3 = np.linalg.norm(np.cross(U, e3), axis=1) < TOLREL
            A0p += float(np.sum(nv[pe3]))
            used = pe3.copy()
            for l in range(N):
                m = (np.linalg.norm(np.cross(U, p[l]), axis=1) < TOLREL) & ~used
                Alp[l] += float(np.sum(nv[m]))
                used |= m
            inE3 = (np.abs(U[:, 2]) < TOLREL) & ~used
            if inE3.any():
                E3vecs.append(V[inE3][:, :2].copy())
            used |= inE3
            for l in range(N):
                m = (np.abs(U @ Jp[l]) < TOLREL) & ~used
                if m.any():
                    mlvecs[l].append(proj2(V[m], p[l], e3))
                used |= m
            Wv = V[~used]
            hW_e3 += float(np.sum(np.abs(Wv[:, 2])))
            hW_Jp += np.sum(np.abs(Wv @ Jp.T), axis=0)
    E3 = np.concatenate(E3vecs) if E3vecs else np.zeros((0, 2))
    ML = [np.concatenate(x) if x else np.zeros((0, 2)) for x in mlvecs]
    for l in range(N):
        hG0_Jp[l] = hsupp(E3, Jp[l][:2])
        hGl_p[l] = float(np.sum(np.abs(ML[l][:, 0])))
        hGl_e3[l] = float(np.sum(np.abs(ML[l][:, 1])))
    # data of the pieces of Pi K for the right-hand sides
    W, G0, Gl = pieces['W'], pieces['G0'], pieces['Gl']
    N0p = np.concatenate([W, G0])
    N0p_area = zonogon_area(N0p[:, :2])
    hN0p = np.array([hsupp(N0p, p[m]) for m in range(N)])
    Nlp_area = np.zeros(N)
    hNl_e3 = np.zeros(N)
    hNl_p = np.zeros(N)
    for l in range(N):
        X = np.concatenate([W] + [Gl[m] for m in range(N) if m != l])
        Nlp_area[l] = zonogon_area(proj2(X, p[l], e3))
        hNl_e3[l] = hsupp(X, e3)
        hNl_p[l] = hsupp(X, p[l])
    A0, A, zeta0, zeta, eta, xi, S = K1['A0'], K1['A'], K1['zeta0'], K1['zeta'], K1['eta'], K1['xi'], K1['S']
    x, y, gam, dlt = K1['x'], K1['y'], K1['gam'], K1['dlt']
    rel = lambda u, v: abs(u - v) / max(abs(v), 1e-300)
    R = {}
    R['At0'] = rel(A0p, 16 * sq ** 2 * zeta0 + 16 * sq * np.sum(A * (y + x)) + 4 * sum(th[l, m] * A[l] * A[m] for l in range(N) for m in range(l + 1, N)))
    R['At_l'] = max(rel(Alp[l], 16 * s[l] ** 2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l]) for l in range(N))
    R['L0 (h_G0\'\'(Jp_l))'] = max(rel(hG0_Jp[l], 4 * A0 * (S[l] - sum(th[l, m] * (A[m] + 4 * s[m] * eta[m]) for m in range(N) if m != l))) for l in range(N))
    R['Lp (h_Gl\'\'(p_l))'] = max(rel(hGl_p[l], 4 * A[l] * (K1['h3'] + 4 * sum(s[m] * xi[m] for m in range(N) if m != l))) for l in range(N))
    R['Le (h_Gl\'\'(e3))'] = max(rel(hGl_e3[l], 4 * A[l] * (S[l] - sum(th[l, m] * A[m] for m in range(N) if m != l) - 4 * sq * (y[l] + x[l]))) for l in range(N))
    R['|G0\'\'|=16A0^2|N0\'|'] = rel(zonogon_area(E3), 16 * A0 ** 2 * N0p_area)
    R['|Gl\'\'|=16Al^2|Nl\'|'] = max(rel(zonogon_area(ML[l]), 16 * A[l] ** 2 * Nlp_area[l]) for l in range(N))
    R['D0 (h_W\'\'(e3))'] = rel(hW_e3, N0p_area - 16 * sq ** 2 * zeta0 + 16 * np.sum(s * eta * hN0p)
                                + 64 * sum(th[m, k] * s[m] * s[k] * eta[m] * eta[k] for m in range(N) for k in range(m + 1, N)))
    R['Dl (h_W\'\'(Jp_l))'] = max(rel(hW_Jp[l], Nlp_area[l] + 4 * gam[l] * hNl_e3[l] + 4 * dlt[l] * hNl_p[l] + 4 * gam[l] * dlt[l]
                                       - 16 * sum(th[l, m] * s[m] ** 2 * zeta[m] for m in range(N) if m != l)) for l in range(N))
    # main-term check: pairs (atom of Pi K at e3) x (W u G0) give exactly 4 A0 J((W+G0)|E3), read at Jp_l
    R['main term L0'] = max(rel(4 * A0 * hN0p[l], 4 * A0 * (S[l] - sum(th[l, m] * (A[m] + 4 * s[m] * eta[m]) for m in range(N) if m != l))) for l in range(N))
    return R


if __name__ == '__main__':
    out = {}
    runs = [(4, 6, 6), (4, 12, 12), (4, 18, 18), (5, 6, 6), (5, 12, 12), (6, 6, 6), (6, 10, 10)]
    if len(sys.argv) > 1:
        runs = [tuple(int(t) for t in a.split(',')) for a in sys.argv[1:]]
    for (N, M, MZ) in runs:
        for seed in (1, 2):
            t0 = time.time()
            body = make_body(N, M, MZ, seed)
            errs, agree, sep, K1, pieces, npk = level1(body)
            R = level2(body, K1, pieces)
            key = 'n=%d (N=%d) M=%d MZ=%d seed=%d' % (N + 1, N, M, MZ, seed)
            out[key] = dict(level1=errs, pair_table_agrees=agree, W_separation=sep, level2=R, gens_K=len(body['G']), gens_PiK=npk)
            print(key, '| gens K %d, Pi K %d | pair table agrees: %s | W separation %.2e | level-1 max rel err %.1e | %.0f s' % (
                len(body['G']), npk, agree, sep, max(errs.values()), time.time() - t0), flush=True)
            for k, vv in R.items():
                print('    level 2 %-26s rel err %.2e' % (k, vv))
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'numerics_R1.json'), 'w'), indent=1, default=float)
