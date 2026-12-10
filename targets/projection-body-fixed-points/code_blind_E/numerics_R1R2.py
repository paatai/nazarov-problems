"""Numerical check of R1 (structure of Pi K) and of the R2 identities on discretized (P_4) bodies [numerical].

Model: K = Z + C_0 + D_1 + D_2 + D_3 + s_q I_{e3} + sum_l s_l I_{p_l}, every summand a zonotope:
  Z   : N_Z random generators (generic directions),       C_0 : N_C generators in E_3 at generic angles,
  D_l : N_D generators in m_l = span(e3, p_l), generic.
Pi of a zonotope sum_i [-g_i, g_i] is the zonotope with generators 4 g_i x g_j (i<j) (Cauchy + planar zonogon area); this is
computed by brute force, independently of R1.  Generators of Pi K and Pi^2 K are then classified by exact geometry:
atoms (parallel to e3 / J p_l, resp. e3 / p_l), line parts (lying on E_3 / p_l^perp, resp. E_3 / m_l), rest (diffuse).

First level (Pi K): in the discrete model no discretization artefact lies on E_3 or p_l^perp, so R1 is tested EXACTLY.
Second level (Pi^2 K): the atoms of the discrete planar parts create small rich circles of Pi K through e3 (circles u^perp, u a
generator of C_0) and through J p_l (circles d^perp, d a generator of D_l); pairs on them put O(1/N) artefact mass on E_3 and m_l.
The identities of R2 (written before imposing Pi^2 K = cK) are therefore tested with errors that must tend to 0 as N grows.
"""
import numpy as np, sys, json

e3 = np.array([0., 0., 1.])


def unit(v):
    return v / np.linalg.norm(v)


def area2d(V):
    """area of the planar zonogon sum_i [-v_i, v_i], V of shape (n,2)."""
    V = np.asarray(V, float)
    if len(V) < 2:
        return 0.0
    V = V.copy()
    flip = (V[:, 1] < 0) | ((V[:, 1] == 0) & (V[:, 0] < 0))
    V[flip] *= -1
    ang = np.arctan2(V[:, 1], V[:, 0])
    V = V[np.argsort(ang)]
    pre = np.cumsum(V, axis=0) - V
    return 4.0 * float(np.sum(pre[:, 0] * V[:, 1] - pre[:, 1] * V[:, 0]))


def supp(G, u):
    G = np.asarray(G).reshape(-1, 3)
    return float(np.sum(np.abs(G @ u))) if len(G) else 0.0


def coords(G, b1, b2):
    G = np.asarray(G).reshape(-1, 3)
    return np.stack([G @ b1, G @ b2], axis=1)


def pi_gens(G):
    """generators 4 g_i x g_j, i<j, of Pi(sum [-g_i, g_i])."""
    G = np.asarray(G)
    i, j = np.triu_indices(len(G), 1)
    return 4.0 * np.cross(G[i], G[j])


def make_body(seed, NZ, NC, ND, phis=(0.3, 1.45, 2.4), s=(1.0, 0.7, 1.3, 0.9)):
    rng = np.random.default_rng(seed)
    p = [np.array([np.cos(f), np.sin(f), 0.]) for f in phis]
    Jp = [np.cross(e3, q) for q in p]
    Zd = rng.normal(size=(NZ, 3)); Zd /= np.linalg.norm(Zd, axis=1)[:, None]
    Zg = Zd * (rng.uniform(0.5, 1.5, NZ) * 2.0 / NZ)[:, None]
    ang = rng.uniform(0, np.pi, NC)
    Cg = np.stack([np.cos(ang), np.sin(ang), 0 * ang], 1) * (rng.uniform(0.5, 1.5, NC) * 1.2 / NC)[:, None]
    Dg = []
    for l in range(3):
        psi = rng.uniform(0, np.pi, ND)
        d = np.cos(psi)[:, None] * e3 + np.sin(psi)[:, None] * p[l]
        Dg.append(d * (rng.uniform(0.5, 1.5, ND) * (0.8 + 0.3 * l) / ND)[:, None])
    sq, sl = s[0], s[1:]
    return dict(p=p, Jp=Jp, Z=Zg, C0=Cg, D=Dg, sq=sq, s=list(sl))


def finite_data(B):
    p, Jp = B['p'], B['Jp']
    th = {(l, m): abs(p[l][0] * p[m][1] - p[l][1] * p[m][0]) for l in range(3) for m in range(3)}
    e1, e2 = np.eye(3)[0], np.eye(3)[1]
    a0 = area2d(coords(B['C0'], e1, e2))
    zeta0 = area2d(coords(np.vstack([B['Z'], B['C0']]), e1, e2))
    x = [supp(B['C0'], Jp[l]) for l in range(3)]
    y = [supp(B['Z'], Jp[l]) for l in range(3)]
    z3 = supp(B['Z'], e3)
    a = [area2d(coords(B['D'][l], e3, p[l])) for l in range(3)]
    w = [supp(B['D'][l], p[l]) for l in range(3)]
    v = [supp(B['D'][l], e3) for l in range(3)]
    zeta, e, projD = [], [], {}
    for l in range(3):
        Nl = np.vstack([B['Z']] + [B['D'][m] for m in range(3) if m != l])
        zeta.append(area2d(coords(Nl, e3, Jp[l])))
        for m in range(3):
            if m != l:
                projD[(l, m)] = area2d(coords(B['D'][m], e3, Jp[l]))
        e.append(zeta[l] - sum(th[(l, m)] * a[m] for m in range(3) if m != l))
    return dict(th=th, a0=a0, d0=zeta0 - a0, zeta0=zeta0, x=x, y=y, z3=z3, a=a, w=w, v=v, zeta=zeta, e=e, projD=projD)


def formulas(B, F):
    """Right-hand sides of R1/R2 computed from the finite data of K only (the statement's formulas)."""
    th, sq, s = F['th'], B['sq'], B['s']
    L = range(3)
    x, y, a, w, v, z3 = F['x'], F['y'], F['a'], F['w'], F['v'], F['z3']
    A0 = F['a0'] + 4 * sum(s[l] * x[l] for l in L) + 4 * sum(th[(l, m)] * s[l] * s[m] for l in L for m in L if l < m)
    A = [a[l] + 4 * sq * w[l] + 4 * s[l] * v[l] + 4 * sq * s[l] for l in L]
    eta = [z3 + sum(v[m] for m in L if m != l) for l in L]
    xi = [y[l] + sum(th[(l, m)] * w[m] for m in L if m != l) for l in L]
    alpha = [sq + v[l] for l in L]
    beta = [x[l] + sum(th[(l, m)] * s[m] for m in L if m != l) for l in L]
    zeta = [sum(th[(l, m)] * a[m] for m in L if m != l) + F['e'][l] for l in L]
    S = [zeta[l] + 4 * alpha[l] * xi[l] + 4 * beta[l] * eta[l] + 4 * alpha[l] * beta[l] for l in L]
    gam = [4 * sq * (y[l] + x[l]) for l in L]
    dlt = [4 * s[l] * xi[l] for l in L]
    R = dict(A0=A0, A=A, eta=eta, xi=xi, S=S, gam=gam, dlt=dlt, zeta=zeta)
    R['At0'] = 16 * sq**2 * F['zeta0'] + 16 * sq * sum(A[l] * (y[l] + x[l]) for l in L) \
        + 4 * sum(th[(l, m)] * A[l] * A[m] for l in L for m in L if l < m)
    R['At'] = [16 * s[l]**2 * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l] for l in L]
    R['L0'] = [S[l] - sum(th[(l, m)] * (A[m] + 4 * s[m] * eta[m]) for m in L if m != l) for l in L]
    hWe3 = F['d0'] + 4 * sum(w[m] * (y[m] + x[m]) for m in L) + 4 * sum(th[(m, k)] * w[m] * w[k] for m in L for k in L if m < k)
    R['hW_e3'] = hWe3
    R['Lp'] = [hWe3 + 4 * sum(s[m] * xi[m] for m in L if m != l) for l in L]
    R['Le'] = [S[l] - sum(th[(l, m)] * A[m] for m in L if m != l) - 4 * sq * (y[l] + x[l]) for l in L]
    R['hW_p'] = [R['L0'][l] - 4 * sq * (y[l] + x[l]) for l in L]
    return R


def classify(G, atoms, circles, tol=1e-9):
    """labels: ('atom', i) if parallel to atoms[i]; ('line', j) if orthogonal to circles[j] (pole); else ('W',)."""
    n = np.linalg.norm(G, axis=1)
    U = G / n[:, None]
    lab = np.full(len(G), -1, dtype=int)          # -1: W
    kind = np.zeros(len(G), dtype=int)            # 0 W, 1 atom, 2 line
    mind = {'atom': [], 'line': []}
    for i, at in enumerate(atoms):
        dist = np.linalg.norm(np.cross(U, at), axis=1)
        sel = dist < tol
        kind[sel] = 1; lab[sel] = i
    for j, pole in enumerate(circles):
        dist = np.abs(U @ pole)
        sel = (dist < tol) & (kind != 1)
        kind[sel] = 2; lab[sel] = j
    # separation diagnostics: smallest distance of unclassified generators to the special sets
    W = kind == 0
    sep_atom = min(float(np.min(np.linalg.norm(np.cross(U[W], at), axis=1))) for at in atoms) if W.any() else np.inf
    sep_line = min(float(np.min(np.abs(U[W] @ pole))) for pole in circles) if W.any() else np.inf
    return kind, lab, sep_atom, sep_line


def rel(a, b):
    return abs(a - b) / max(abs(a), abs(b), 1e-300)


def first_level(B, F, R, verbose=True):
    p, Jp, sq, s = B['p'], B['Jp'], B['sq'], B['s']
    KG = np.vstack([B['Z'], B['C0']] + B['D'] + [sq * e3] + [s[l] * p[l] for l in range(3)])
    PG = pi_gens(KG)
    PG = PG[np.linalg.norm(PG, axis=1) > 1e-14]
    atoms = [e3] + Jp
    circles = [e3] + p                 # E_3 = e3^perp, p_l^perp
    kind, lab, sa, sl = classify(PG, atoms, circles)
    out = {}
    # (a) sanity of the constant 4: h_{Pi K}(u) = |K|u^perp|
    rng = np.random.default_rng(1)
    errs = []
    for _ in range(5):
        u = unit(rng.normal(size=3)); b1 = unit(np.cross(u, rng.normal(size=3))); b2 = np.cross(u, b1)
        errs.append(rel(supp(PG, u), area2d(coords(KG, b1, b2))))
    out['cauchy_constant_relerr'] = max(errs)
    # (b) atoms
    massA0 = float(np.sum(np.linalg.norm(PG[(kind == 1) & (lab == 0)], axis=1)))
    massA = [float(np.sum(np.linalg.norm(PG[(kind == 1) & (lab == l + 1)], axis=1))) for l in range(3)]
    out['atom_e3_relerr'] = rel(massA0, R['A0'])
    out['atom_Jp_relerr'] = max(rel(massA[l], R['A'][l]) for l in range(3))
    # (c) line part on E_3 = 4 s_q J N_0, N_0 = (Z + C_0)|E_3
    G0 = PG[(kind == 2) & (lab == 0)]
    N0 = np.vstack([B['Z'], B['C0']])
    errs = []
    for t in np.linspace(0, np.pi, 23, endpoint=False):
        xdir = np.array([np.cos(t), np.sin(t), 0.])
        Jinv = -np.cross(e3, xdir)                          # J^{-1} x
        errs.append(rel(supp(G0, xdir), 4 * sq * supp(N0, Jinv)))
    out['G0_support_relerr'] = max(errs)
    out['G0_area_relerr'] = rel(area2d(coords(G0, np.eye(3)[0], np.eye(3)[1])), 16 * sq**2 * F['zeta0'])
    # (d) line part on p_l^perp = 4 s_l R_{p_l} N_l, N_l = (Z + sum_{m != l} D_m)|p_l^perp
    errs, errA, Gl = [], [], []
    for l in range(3):
        G = PG[(kind == 2) & (lab == l + 1)]
        Gl.append(G)
        Nl = np.vstack([B['Z']] + [B['D'][m] for m in range(3) if m != l])
        for t in np.linspace(0, np.pi, 23, endpoint=False):
            xdir = np.cos(t) * e3 + np.sin(t) * Jp[l]
            Rinv = -np.cross(p[l], xdir)                    # R_{p_l}^{-1} x
            errs.append(rel(supp(G, xdir), 4 * s[l] * supp(Nl, Rinv)))
        errA.append(rel(area2d(coords(G, e3, Jp[l])), 16 * s[l]**2 * F['zeta'][l]))
    out['Gl_support_relerr'] = max(errs)
    out['Gl_area_relerr'] = max(errA)
    # (e) |D_m | p_l^perp| = theta_lm a_m
    out['projD_relerr'] = max(rel(F['projD'][(l, m)], F['th'][(l, m)] * F['a'][m]) for (l, m) in F['projD'])
    # (f) separation of W from atoms and circles
    out['W_sep_atoms'] = sa; out['W_sep_circles'] = sl
    W = PG[kind == 0]
    # largest W-mass on one great circle: W-generators 4 g_i x g_j lie on g_i^perp and g_j^perp; a circle not of this form
    # contains at most two W-generators generically.  Report max_i (W-mass on g_i^perp) / (W total mass).
    Wn = np.linalg.norm(W, axis=1); UW = W / Wn[:, None]
    fr = []
    for g in KG:
        sel = np.abs(UW @ unit(g)) < 1e-9
        fr.append(float(np.sum(Wn[sel])))
    out['W_max_circle_mass_fraction'] = max(fr) / float(np.sum(Wn))
    # finite readings of Pi K used in R2 (first level, exact)
    hW_p = [supp(W, p[l]) for l in range(3)]
    hW_e3 = supp(W, e3)
    out['hW_e3_relerr'] = rel(hW_e3, R['hW_e3'])
    out['hW_p_relerr'] = max(rel(hW_p[l], R['hW_p'][l]) for l in range(3))
    # (At_0), (At_l): face areas of Pi K = atoms of Pi^2 K
    face0 = PG[((kind == 2) & (lab == 0)) | ((kind == 1) & (lab >= 1))]
    out['At0_relerr'] = rel(area2d(coords(face0, np.eye(3)[0], np.eye(3)[1])), R['At0'])
    eA = []
    for l in range(3):
        facel = PG[((kind == 2) & (lab == l + 1)) | ((kind == 1) & ((lab == 0) | (lab == l + 1)))]
        eA.append(rel(area2d(coords(facel, e3, Jp[l])), R['At'][l]))
    out['At_l_relerr'] = max(eA)
    # (L^0_l): h_W(p_l) + h_{G_0}(p_l);  (L^p_l): h_W(e3) + sum_{m!=l} h_{G_m}(e3);  (L^e_l): h_W(p_l) + sum_{m!=l} h_{G_m}(p_l)
    out['L0_relerr'] = max(rel(hW_p[l] + supp(G0, p[l]), R['L0'][l]) for l in range(3))
    out['Lp_relerr'] = max(rel(hW_e3 + sum(supp(Gl[m], e3) for m in range(3) if m != l), R['Lp'][l]) for l in range(3))
    out['Le_relerr'] = max(rel(hW_p[l] + sum(supp(Gl[m], p[l]) for m in range(3) if m != l), R['Le'][l]) for l in range(3))
    if verbose:
        for k, val in out.items():
            print(f'   {k:22s} {val:.3e}')
    return out, PG, kind, lab


def line_part_second(PG, n, atom_dirs, tol=1e-10):
    """Generators of Pi^2 K lying on the great circle n^perp, excluding those parallel to atom_dirs.
    Pairs (g, g') give a generator on n^perp iff the projections of g, g' to n^perp are parallel (or one is zero)."""
    b1 = unit(np.cross(n, [0.3, 0.7, 0.2])); b2 = np.cross(n, b1)
    P2 = np.stack([PG @ b1, PG @ b2], 1)
    nrm = np.linalg.norm(P2, axis=1)
    zero = nrm < tol * np.max(nrm)
    out = []
    # pairs with a generator parallel to n (projection 0) -- the atom of Pi K at n (all such generators merge into one vector)
    Zs = PG[zero]
    if len(Zs):
        tot = np.sum(np.abs(Zs @ n)) * n
        others = PG[~zero]
        out.append(4.0 * np.cross(tot, others))
    n_main = len(out[0]) if out else 0
    # clusters of parallel projections among the others
    Q = P2[~zero]; G = PG[~zero]
    ang = np.mod(np.arctan2(Q[:, 1], Q[:, 0]), np.pi)
    order = np.argsort(ang)
    a_s = ang[order]
    gaps = np.diff(a_s)
    cut = np.where(gaps > 1e-11)[0]
    starts = np.r_[0, cut + 1]; ends = np.r_[cut + 1, len(a_s)]
    # wrap-around cluster (angles near 0 and near pi)
    clusters = [order[st:en] for st, en in zip(starts, ends)]
    if len(clusters) > 1 and (a_s[0] + np.pi - a_s[-1]) < 1e-11:
        clusters[0] = np.r_[clusters[0], clusters[-1]]; clusters.pop()
    big = [c for c in clusters if len(c) >= 2]
    for c in big:
        Gc = G[c]
        i, j = np.triu_indices(len(Gc), 1)
        cr = 4.0 * np.cross(Gc[i], Gc[j])
        scale = 4.0 * np.linalg.norm(Gc[i], axis=1) * np.linalg.norm(Gc[j], axis=1)
        out.append(cr[np.linalg.norm(cr, axis=1) > 1e-12 * scale])
    allg = np.vstack(out) if out else np.zeros((0, 3))
    is_main = np.zeros(len(allg), bool); is_main[:n_main] = True
    nz = np.linalg.norm(allg, axis=1) > 1e-300
    allg, is_main = allg[nz], is_main[nz]
    U = allg / np.linalg.norm(allg, axis=1)[:, None]
    keep = np.ones(len(allg), bool)
    atoms_mass = []
    for ad in atom_dirs:
        sel = np.linalg.norm(np.cross(U, ad), axis=1) < 1e-8
        atoms_mass.append(float(np.sum(np.linalg.norm(allg[sel], axis=1))))
        keep &= ~sel
    # check: everything returned lies on n^perp
    assert np.max(np.abs(U @ n)) < 1e-7, np.max(np.abs(U @ n))
    line = allg[keep]
    main = allg[keep & is_main]
    return line, atoms_mass, len(big), main


def second_level(B, F, R, PG, kind, lab, verbose=True):
    p, Jp, sq, s = B['p'], B['Jp'], B['sq'], B['s']
    A0, A = R['A0'], R['A']
    out = {}
    e1, e2 = np.eye(3)[0], np.eye(3)[1]
    # line part of Pi^2 K on E_3 (atoms p_l excluded) and its atoms at p_l
    G0p, at_p_from_E3, nb0, G0main = line_part_second(PG, e3, p)
    Glp, Glmain = [], []
    for l in range(3):
        G, at, nb, Gm = line_part_second(PG, Jp[l], [e3, p[l]])
        Glp.append(G); Glmain.append(Gm)
    # main terms only (pairs with the atom of Pi K at the pole): must reproduce the formulas exactly
    out['L0_main'] = max(rel(supp(G0main, Jp[l]), 4 * A0 * R['L0'][l]) for l in range(3))
    out['Lp_main'] = max(rel(supp(Glmain[l], p[l]), 4 * A[l] * R['Lp'][l]) for l in range(3))
    out['Le_main'] = max(rel(supp(Glmain[l], e3), 4 * A[l] * R['Le'][l]) for l in range(3))
    # artefact mass (non-main part of the line parts) relative to the line part
    out['artefact_frac_E3'] = 1 - np.sum(np.linalg.norm(G0main, axis=1)) / np.sum(np.linalg.norm(G0p, axis=1))
    out['artefact_frac_ml'] = max(1 - np.sum(np.linalg.norm(Glmain[l], axis=1)) / np.sum(np.linalg.norm(Glp[l], axis=1))
                                  for l in range(3))
    # atoms of Pi^2 K: at e3 = area of the face of Pi K at e3 etc. (exact; Lemma nu(1)); recomputed by brute force
    face0 = PG[np.abs((PG / np.linalg.norm(PG, axis=1)[:, None]) @ e3) < 1e-9]
    out['At0'] = rel(area2d(coords(face0, e1, e2)), R['At0'])
    # (L^0_l): h_{G_0'}(J p_l) = 4 A_0 RHS(L0_l)
    out['L0'] = max(rel(supp(G0p, Jp[l]), 4 * A0 * R['L0'][l]) for l in range(3))
    # (L^p_l): h_{G_l'}(p_l) = 4 A_l RHS(Lp_l);  (L^e_l): h_{G_l'}(e3) = 4 A_l RHS(Le_l)
    out['Lp'] = max(rel(supp(Glp[l], p[l]), 4 * A[l] * R['Lp'][l]) for l in range(3))
    out['Le'] = max(rel(supp(Glp[l], e3), 4 * A[l] * R['Le'][l]) for l in range(3))
    # diffuse part of Pi^2 K at e3 and at J p_l
    hP2_e3 = area2d(coords(PG, e1, e2))                    # h_{Pi^2 K}(e3) = |Pi K | E_3|
    atom_e3_P2 = area2d(coords(face0, e1, e2))
    hWp_e3 = hP2_e3 - atom_e3_P2 - sum(supp(Glp[l], e3) for l in range(3))
    # pre-fixed-point form of (D_0): |N_0'| + 16 sum s_m eta_m h_{N_0'}(p_m) + 64 sum th s s eta eta - 16 sq^2 zeta0,
    # with N_0' = (W + G_0)|E_3 (first level, exact)
    W = PG[kind == 0]; G0 = PG[(kind == 2) & (lab == 0)]
    N0p = np.vstack([W, G0])
    th, eta = F['th'], R['eta']
    rhsD0 = area2d(coords(N0p, e1, e2)) + 16 * sum(s[m] * eta[m] * supp(N0p, p[m]) for m in range(3)) \
        + 64 * sum(th[(m, k)] * s[m] * s[k] * eta[m] * eta[k] for m in range(3) for k in range(3) if m < k) \
        - 16 * sq**2 * F['zeta0']
    out['D0'] = rel(hWp_e3, rhsD0)
    eD = []
    for l in range(3):
        hP2 = area2d(coords(PG, e3, p[l]))                  # h_{Pi^2 K}(J p_l) = |Pi K | m_l|
        facel = PG[np.abs((PG / np.linalg.norm(PG, axis=1)[:, None]) @ p[l]) < 1e-9]
        atoms_p = [area2d(coords(PG[np.abs((PG / np.linalg.norm(PG, axis=1)[:, None]) @ p[m]) < 1e-9], e3, Jp[m]))
                   for m in range(3)]
        hWp = hP2 - sum(th[(l, m)] * atoms_p[m] for m in range(3) if m != l) - supp(G0p, Jp[l]) \
            - sum(supp(Glp[m], Jp[l]) for m in range(3) if m != l)
        Nlp = np.vstack([W] + [PG[(kind == 2) & (lab == m + 1)] for m in range(3) if m != l])
        rhs = area2d(coords(Nlp, e3, p[l])) + 4 * R['gam'][l] * supp(Nlp, e3) + 4 * R['dlt'][l] * supp(Nlp, p[l]) \
            + 4 * R['gam'][l] * R['dlt'][l] - 16 * sum(th[(l, m)] * s[m]**2 * R['zeta'][m] for m in range(3) if m != l)
        eD.append(rel(hWp, rhs))
    out['D_l'] = max(eD)
    if verbose:
        print('   second level (relative errors; *_main = main term only; artefact_frac = artefact share of line mass):')
        print('   ' + '  '.join(f'{k}={val:.2e}' for k, val in out.items()))
    return out


if __name__ == '__main__':
    res = {}
    scaleZ = '--scaleZ' in sys.argv
    Ns = [int(a) for a in sys.argv[1:] if not a.startswith('--')] or [6, 12, 24, 48]
    for seed in (11, 12):
        for N in Ns:
            NZ = N if scaleZ else 16
            B = make_body(seed, NZ, N, N)
            F = finite_data(B)
            R = formulas(B, F)
            print(f'seed {seed}, N_Z={NZ}, N_C=N_D={N}: first level (exact up to rounding)')
            o1, PG, kind, lab = first_level(B, F, R, verbose=(N == Ns[0] or N == Ns[-1]))
            print(f'   max first-level relative error: {max(v for k, v in o1.items() if k.endswith("relerr")):.2e};'
                  f' W separation from atoms {o1["W_sep_atoms"]:.2e}, from circles {o1["W_sep_circles"]:.2e};'
                  f' max W-mass fraction on one great circle {o1["W_max_circle_mass_fraction"]:.3e}')
            o2 = second_level(B, F, R, PG, kind, lab, verbose=True)
            res[f'{seed}_{NZ}_{N}'] = dict(first=o1, second=o2)
    json.dump(res, open('numerics_R1R2_scaleZ.json' if scaleZ else 'numerics_R1R2.json', 'w'), indent=1)
