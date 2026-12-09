"""Auditor 1: exact zonotope checks of Lemma 4.7 (face lemma) and of the bookkeeping in Cases A and B (Sec. 4.4).

Zonotope arithmetic: Z = sum_i [-a_i, a_i] has generating measure sum_i |a_i| delta_{+-a_i/|a_i|}, and
Pi Z = sum_{i<j} [-4 a_i x a_j, 4 a_i x a_j]   (Prop. 2.5 for discrete measures).
The face of a zonotope with outer normal n is a translate of the sum of the generators orthogonal to n.

Model of Case B: K = Z + C + I with
  Z = sum of M random generators (stand-in for a measure charging no great circle; generic position),
  C = zonogon with N generators in n^perp (stand-in for a strictly convex planar body),
  I = [-a w, a w], w in n^perp at a generic angle.
Checks (exact for the discrete model unless stated):
  (1) atom of nu = generating measure of L = Pi K at +-n has mass |C'| = |C| + 4 a h_C(e)   [text after (4.9)]
  (2) nu_1 = 2(a delta_w) ^ mu generates C'' = 4a R_w(Z|w^perp), and h_{C''}(e) = t a with t = 4 h_Z(n)
  (3) Lemma 4.6:  L|n^perp = Pi Z|n^perp + t R_n C + [-t a e, t a e]
  (4) Lemma 4.7:  face of Pi L at n  =  [atom at +-w]  +  4|C'| R_n (L_2|n^perp)  +  (discretisation artefacts)
      where L_2 = Z(nu_2), nu_2 = mu^mu + 2 mu^mu_C.  The artefacts are the nu_2^nu_2 pairs on the circles g_k^perp
      (g_k a generator of C); in the continuum they vanish because mu_C has no atoms.  Their size must decay like 1/N.
  (5) the area formula |sigma R_n C + [-t a e, t a e]| = sigma^2 |C| + 4 t a sigma h_C(e) (random sigma).
Same for Case A (w transversal), with the face of Pi L at n compared with 4|C| R_n(L|n^perp).
"""
import numpy as np

rng = np.random.default_rng(20261209)


def unit(v):
    return v / np.linalg.norm(v)


def pi_gens(G):
    i, j = np.triu_indices(len(G), 1)
    P = 4 * np.cross(G[i], G[j])
    return P[np.linalg.norm(P, axis=1) > 1e-13]


def merge(G, tol=1e-9):
    """merge parallel generators (same line through 0) by adding lengths along a common orientation"""
    G = G[np.linalg.norm(G, axis=1) > 1e-14]
    out = []
    used = np.zeros(len(G), bool)
    D = G / np.linalg.norm(G, axis=1)[:, None]
    for k in range(len(G)):
        if used[k]:
            continue
        par = np.linalg.norm(np.cross(D, D[k]), axis=1) < tol
        par &= ~used
        s = np.sign(D[par] @ D[k])
        out.append((s[:, None] * G[par]).sum(axis=0))
        used |= par
    return np.array(out)


def h(G, X):
    """support function of sum [-g, g] at the rows of X"""
    return np.abs(X @ G.T).sum(axis=1)


def face_gens(G, n, tol=1e-9):
    """generators of the face of Pi(sum[-g,g]) with normal n: pairs with n in span(g_i, g_j)"""
    i, j = np.triu_indices(len(G), 1)
    Cr = np.cross(G[i], G[j])
    nr = np.linalg.norm(Cr, axis=1)
    sel = (np.abs(Cr @ n) <= tol * np.linalg.norm(G[i], axis=1) * np.linalg.norm(G[j], axis=1)) & (nr > 1e-14)
    return 4 * Cr[sel]


def zonogon_area(G2):
    i, j = np.triu_indices(len(G2), 1)
    return 4 * np.abs(G2[i, 0] * G2[j, 1] - G2[i, 1] * G2[j, 0]).sum()


def artefact(Lg, Cg, n):
    """face generators of Pi L coming from pairs of generators of L (other than the n-atom) that are both
    orthogonal to one generator g_k of C: these pairs lie on the circle g_k^perp, which passes through n.
    In the continuum this set is null (mu_C has no atoms)."""
    D = Lg / np.linalg.norm(Lg, axis=1)[:, None]
    not_n = np.linalg.norm(np.cross(D, n), axis=1) > 1e-9
    out = []
    for g in Cg:
        S = Lg[not_n & (np.abs(D @ unit(g)) < 1e-9)]
        if len(S) >= 2:
            out.append(pi_gens(S))
    return np.vstack(out) if out else np.zeros((0, 3))


n = unit(rng.normal(size=3))
u1 = unit(np.cross(n, rng.normal(size=3)))
u2 = np.cross(n, u1)                       # (u1, u2, n) positive orthonormal basis
Rn = lambda x: np.cross(n, x)               # rotation by pi/2 in n^perp (one orientation)
ang = np.linspace(0, 2 * np.pi, 721)[:-1]
Xn = np.cos(ang)[:, None] * u1 + np.sin(ang)[:, None] * u2   # unit directions in n^perp

M = 36
Zg = rng.normal(size=(M, 3)) * rng.uniform(0.3, 1.0, size=(M, 1))
hZn = np.abs(Zg @ n).sum()
t = 4 * hZn


def C_gens(N):
    phi = (np.arange(N) + 0.5) * np.pi / N + 0.1234
    rho = 1.0 + 0.45 * np.cos(2 * phi) + 0.2 * np.sin(4 * phi)   # positive density, not rotation invariant
    return (np.pi / N) * rho[:, None] * (np.cos(phi)[:, None] * u1 + np.sin(phi)[:, None] * u2)


def run_caseB(N, a=0.7, alpha=0.6180):
    w = np.cos(alpha) * u1 + np.sin(alpha) * u2
    e = unit(np.cross(n, w))                  # e in n^perp, e orthogonal to w
    Cg = C_gens(N)
    hC = lambda X: h(Cg, X)
    areaC = zonogon_area(np.stack([Cg @ u1, Cg @ u2], 1))
    Kg = np.vstack([Zg, Cg, a * w[None, :]])
    Lg = merge(pi_gens(Kg))
    # (1) atom at +-n
    par_n = np.linalg.norm(np.cross(Lg / np.linalg.norm(Lg, axis=1)[:, None], n), axis=1) < 1e-9
    s0 = np.linalg.norm(Lg[par_n], axis=1).sum()
    Cp = areaC + 4 * a * hC(e[None, :])[0]
    r1 = abs(s0 - Cp) / Cp
    # (2) nu_1 and C''
    nu1 = 4 * a * np.cross(w, Zg)              # pairs (a w, z_m)
    r2 = abs(h(nu1, e[None, :])[0] - t * a) / (t * a)
    Zw = Zg - np.outer(Zg @ w, w)
    C2_pred = 4 * a * np.cross(w, Zw)          # 4a R_w(Z|w^perp)
    Xw = np.array([unit(np.cross(w, x)) for x in rng.normal(size=(200, 3))])
    r2b = np.max(np.abs(h(nu1, Xw) - h(C2_pred, Xw))) / np.max(h(C2_pred, Xw))
    # (3) Lemma 4.6
    hL = h(Lg, Xn)
    hPiZ = h(pi_gens(Zg), Xn)
    pred3 = hPiZ + t * h(Cg, np.array([np.cross(x, n) for x in Xn])) + t * a * np.abs(Xn @ e)
    r3 = np.max(np.abs(hL - pred3)) / np.max(hL)
    # (4) Lemma 4.7: face of Pi L at n
    F = face_gens(Lg, n)
    Fd = F / np.linalg.norm(F, axis=1)[:, None]
    par_w = np.linalg.norm(np.cross(Fd, w), axis=1) < 1e-8
    s_atom = np.linalg.norm(F[par_w], axis=1).sum()
    nu2 = np.vstack([pi_gens(Zg), 4 * np.cross(Zg[:, None, :], Cg[None, :, :]).reshape(-1, 3)])
    L2n = nu2 - np.outer(nu2 @ n, n)           # generators of L_2|n^perp
    pred_rho = 4 * Cp * h(L2n, np.array([np.cross(x, n) for x in Xn]))   # support of 4|C'| R_n(L_2|n^perp)
    hF_rest = h(F[~par_w], Xn)
    r4 = np.max(np.abs(hF_rest - pred_rho)) / np.max(pred_rho)
    r4x = np.max(np.abs(hF_rest - pred_rho - h(artefact(Lg, Cg, n), Xn))) / np.max(pred_rho)
    # atom at +-w predicted: s = 4|C'| h_{C''}(e) + |C''|
    C2area = zonogon_area(np.stack([nu1 @ n, nu1 @ e], 1))
    s_pred = 4 * Cp * h(nu1, e[None, :])[0] + C2area
    r4s = abs(s_atom - s_pred) / s_pred
    # identity implied by (3): L_2|n^perp = Pi Z|n^perp + t R_n C  (exact)
    r4b = np.max(np.abs(h(L2n, Xn) - (hPiZ + t * h(Cg, np.array([np.cross(x, n) for x in Xn]))))) / np.max(hPiZ)
    # (5) area formula
    sig = rng.uniform(0.5, 3.0)
    G5 = np.vstack([sig * np.cross(n, Cg), t * a * e[None, :]])
    A5 = zonogon_area(np.stack([G5 @ u1, G5 @ u2], 1))
    r5 = abs(A5 - (sig ** 2 * areaC + 4 * t * a * sig * hC(e[None, :])[0])) / A5
    return dict(N=N, gensL=len(Lg), r1=r1, r2=r2, r2b=r2b, r3=r3, r4=r4, r4x=r4x, r4s=r4s, r4b=r4b, r5=r5)


def run_caseA(N, a=0.7):
    w = unit(0.3 * u1 - 0.5 * u2 + 0.8 * n)    # transversal: <w, n> != 0
    Cg = C_gens(N)
    areaC = zonogon_area(np.stack([Cg @ u1, Cg @ u2], 1))
    Kg = np.vstack([Zg, Cg, a * w[None, :]])
    Lg = merge(pi_gens(Kg))
    par_n = np.linalg.norm(np.cross(Lg / np.linalg.norm(Lg, axis=1)[:, None], n), axis=1) < 1e-9
    s0 = np.linalg.norm(Lg[par_n], axis=1).sum()
    r1 = abs(s0 - areaC) / areaC
    F = face_gens(Lg, n)
    Ln = Lg - np.outer(Lg @ n, n)
    pred = 4 * areaC * h(Ln, np.array([np.cross(x, n) for x in Xn]))
    rA = np.max(np.abs(h(F, Xn) - pred)) / np.max(pred)
    rAx = np.max(np.abs(h(F, Xn) - pred - h(artefact(Lg, Cg, n), Xn))) / np.max(pred)
    hZI_n = hZn + a * abs(w @ n)
    hL = h(Lg, Xn)
    pred3 = h(pi_gens(np.vstack([Zg, a * w[None, :]])), Xn) + 4 * hZI_n * h(Cg, np.array([np.cross(x, n) for x in Xn]))
    r3 = np.max(np.abs(hL - pred3)) / np.max(hL)
    return dict(N=N, gensL=len(Lg), r1=r1, r3=r3, rA=rA, rAx=rAx)


print("Case B (I in the plane of C): relative errors")
print("  N  #gen(L)  (1)atom|C'|  (2)h_C''(e)=ta  (2)C''  (3)Lemma4.6  (4)face-rest  (4)minus-artefact  (4)atom-w  "
      "L2|n^perp  (5)area")
for N in (6, 12, 24, 48):
    d = run_caseB(N)
    print(f"  {d['N']:2d}  {d['gensL']:6d}   {d['r1']:.1e}      {d['r2']:.1e}       {d['r2b']:.1e}   {d['r3']:.1e}     "
          f"{d['r4']:.2e}     {d['r4x']:.1e}           {d['r4s']:.1e}    {d['r4b']:.1e}    {d['r5']:.1e}")
print("  (4) face-rest: face of Pi L at n minus the atom at +-w, compared with 4|C'| R_n(L_2|n^perp); the difference is")
print("      the discretisation artefact (pairs on the circles g_k^perp), which decays like 1/N; after subtracting it")
print("      explicitly the identity is exact.")
print("Case A (I transversal): relative errors")
print("  N  #gen(L)  atom|C|  Lemma4.6(K1=Z+I)  face vs 4|C|R_n(L|n^perp)  minus-artefact")
for N in (6, 12, 24, 48):
    d = run_caseA(N)
    print(f"  {d['N']:2d}  {d['gensL']:6d}   {d['r1']:.1e}   {d['r3']:.1e}           {d['rA']:.2e}                  {d['rAx']:.1e}")
