# Curated by Paata Ivanisvili
"""Independent numerical checks for paper audit 1 (evidence only; the proofs in the paper use no computation).
1  Section 2: for 40 random oblique prisms over random symmetric polygons the constants 8|K| and D, the system (2.4) and the laws of Lemma 2.2.
2  Lemma 3.2: all combinations of types for three points and all incidence patterns with three charged lines.
3  Theorem 3 on random configurations of integer vectors: H(XY)-H(X) >= 0, = 0 exactly for all points but one on a line, identity (5.3); Remark 5.2.
4  Proposition 4: the normal form, step by step, for 300 random matrices T for which W = T^{-t}T is conjugate to an orthogonal matrix."""
import itertools as it, math, random
from collections import defaultdict as dd
from fractions import Fraction as F
import numpy as np
rng = np.random.default_rng(20261222); random.seed(20261222)
cr = np.cross; nn = np.linalg.norm

def merge(vs, ms, tol=1e-9):
    out = []
    for v, m in zip(vs, ms):
        v = v / nn(v)
        for e in out:
            if nn(cr(e[0], v)) < tol: e[1] += m; break
        else: out.append([v, m])
    return [e[0] for e in out], np.array([e[1] for e in out])

def phi(vs, ms):
    L, W = [], []
    for i, j in it.permutations(range(len(vs)), 2):
        c = cr(vs[i], vs[j]); L.append(c); W.append(nn(c) * ms[i] * ms[j])
    return merge(L, W)

def zon_vol(vs, ms):          # Z = sum of the segments [-m v/2, m v/2]
    return sum(abs(np.linalg.det(np.array([vs[i], vs[j], vs[k]]))) * ms[i] * ms[j] * ms[k] for i, j, k in it.combinations(range(len(vs)), 3))

err = dd(float)
for trial in range(40):
    k = rng.integers(2, 6)                                  # symmetric 2k-gon as a zonogon in the plane, height t
    ang = np.sort(rng.uniform(0, math.pi, k)); len_ = rng.uniform(.3, 2, k); t = rng.uniform(.3, 2)
    A = rng.normal(size=(3, 3))
    gen = [np.array([math.cos(a), math.sin(a), 0.]) * l for a, l in zip(ang, len_)] + [np.array([0, 0, 2 * t])]
    gen = [A @ g for g in gen]                              # K = sum of the segments [-g/2, g/2]
    gv = [g / nn(g) for g in gen]; gm = np.array([nn(g) for g in gen])
    M_v, M_m = phi(gv, gm)                                  # S_K on the projective plane (Lemma 2.1 for K itself)
    volK = zon_vol(gv, gm)
    hK = lambda u: .5 * sum(m * abs(v @ u) for v, m in zip(gv, gm))
    err['3|K| = int h_K dM'] = max(err['3|K| = int h_K dM'], abs(sum(m * hK(v) for v, m in zip(M_v, M_m)) / (3 * volK) - 1))
    hP = lambda u: .5 * sum(m * abs(v @ u) for v, m in zip(M_v, M_m))
    N_v, N_m = phi(M_v, M_m); volP = zon_vol(M_v, M_m)
    c = 8 * volK
    for _ in range(5):
        u = rng.normal(size=3); u /= nn(u)
        err['c h_K = 1/2 int|u.n|dN, c = 8|K|'] = max(err['c h_K = 1/2 int|u.n|dN, c = 8|K|'], abs(.5 * sum(m * abs(v @ u) for v, m in zip(N_v, N_m)) / (c * hK(u)) - 1))
    Q_v, Q_m = phi(N_v, N_m)
    for v, m in zip(M_v, M_m):
        q = [mm for vv, mm in zip(Q_v, Q_m) if nn(cr(v, vv)) < 1e-7]
        err['c^2 M = Phi(N)'] = max(err['c^2 M = Phi(N)'], abs(sum(q) / (c * c * m) - 1))
    D = sum(abs(np.linalg.det(np.array([M_v[i], M_v[j], M_v[l]]))) * M_m[i] * M_m[j] * M_m[l] for i, j, l in it.product(range(len(M_v)), repeat=3))
    err['D = 6|Pi K| = 6c|K|'] = max(err['D = 6|Pi K| = 6c|K|'], abs(D / (6 * volP) - 1), abs(D / (6 * c * volK) - 1))
    for (vs, ms, h, vol), nm in (((M_v, M_m, hK, volK), 'law of X = m'), ((N_v, N_m, hP, volP), 'law of A = m\'')):
        tot = np.zeros(len(vs)); 
        for i, j, l in it.product(range(len(vs)), repeat=3): tot[i] += abs(np.linalg.det(np.array([vs[i], vs[j], vs[l]]))) * ms[i] * ms[j] * ms[l]
        law = tot / tot.sum(); cone = np.array([m * h(v) for v, m in zip(vs, ms)]) / (3 * vol)
        err[nm] = max(err[nm], abs(law - cone).max())
print('1  oblique prisms (40 random):'); [print('   %-36s max error %.1e' % kv) for kv in err.items()]

# 2: types; lines l(x) are labels 1,2,3; a point of type 0 may lie on any set of charged lines; a point of type 1 lies on exactly one; type 2 on none
def d_side(tx, Lx, ty, Ly):
    if tx > ty: tx, Lx, ty, Ly = ty, Ly, tx, Lx
    if (tx, ty) == (0, 0): return 0
    if (tx, ty) == (0, 1): return 0 if Ly <= Lx else 1
    if (tx, ty) == (0, 2): return 1
    if (tx, ty) == (1, 1): return 0 if Lx == Ly else 2
    return 2
pts = [(0, frozenset(s)) for r in range(4) for s in it.combinations((1, 2, 3), r)] + [(1, frozenset([i])) for i in (1, 2, 3)] + [(2, frozenset())]
cnt = 0; mn = 9; mn2 = 9
for a, b, c_ in it.product(pts, repeat=3):
    if a[1] & b[1] & c_[1]: continue                        # collinear on a charged line
    if any(len(p[1] & q[1]) > 1 for p, q in ((a, b), (b, c_), (a, c_))): continue   # two points on two common lines
    T = d_side(*a, *b) + d_side(*b, *c_) + d_side(*c_, *a) - a[0] - b[0] - c_[0]; cnt += 1; mn = min(mn, T)
    if a[0] == 1 and not (a[1] & b[1]) and not (a[1] & c_[1]): mn2 = min(mn2, T)
print('2  Lemma 3.2: %d cases, min T = %d, min T with d(x)=1 and y,z not on l(x): %d' % (cnt, mn, mn2)); assert mn == 0 and mn2 == 1

# 3
def prim(v):
    g = math.gcd(*v); s = next(q for q in v if q); return tuple(q // g * (1 if s > 0 else -1) for q in v)
icr = lambda a, b: (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0])
idot = lambda a, b: sum(x * y for x, y in zip(a, b))
H = lambda d: -sum(p * math.log(p) for p in d.values() if p > 0)
worst = 0; eq = 0; gap = 9; cone = 0; ncfg = 0
while ncfg < 600:
    R = random.choice([1, 1, 2, 3]); P = sorted({prim(v) for v in (tuple(random.randint(-R, R) for _ in range(3)) for _ in range(random.randint(3, 11))) if any(v)})
    if len(P) < 3: continue
    lines = {prim(icr(x, y)) for x, y in it.combinations(P, 2)}
    off = min(sum(idot(l, p) != 0 for p in P) for l in lines)
    if off == 0: continue
    b = {p: math.exp(random.uniform(-6, 0)) for p in P}; nr = {p: math.sqrt(idot(p, p)) for p in P}
    W = {(x, y, z): b[x]*b[y]*b[z]*abs(idot(x, icr(y, z)))/(nr[x]*nr[y]*nr[z]) for x, y, z in it.permutations(P, 3)}
    S = sum(W.values()); X = dd(float); L = dd(float); XL = dd(float); XM = dd(float); XLM = dd(float)
    for (x, y, z), w in W.items():
        if w: l, m = prim(icr(x, y)), prim(icr(y, z)); w /= S; X[x] += w; L[l] += w; XL[x, l] += w; XM[x, m] += w; XLM[x, l, m] += w
    g = H(L) - H(X); I = H(XL) + H(XM) - H(X) - H(XLM); worst = max(worst, abs(g - I)); ncfg += 1
    if off == 1: eq = max(eq, abs(g))
    else: gap = min(gap, g)
    # Remark 5.2: P(X=j) proportional to b_j |Z|w_j^perp|, |Z|u^perp| = sum over pairs of |det(b_i w_i, b_k w_k, u)|
    U = {p: np.array(p) / nr[p] for p in P}
    pr = {p: b[p] * sum(b[q]*b[r]*abs(U[p] @ np.cross(U[q], U[r])) for q, r in it.combinations(P, 2)) for p in P}; s = sum(pr.values())
    cone = max(cone, max(abs(pr[p] / s - X[p]) for p in P))
print('3  Theorem 3, %d configurations: |gap - I| <= %.1e; near-pencils |gap| <= %.1e; others gap >= %.1e; Remark 5.2 error %.1e' % (ncfg, worst, eq, gap, cone))

# 4: Proposition 4 for a random T with a compact group containing W: start from T1 = Q V (commuting), conjugate back
bad = 0
for _ in range(300):
    n = rng.integers(1, 7); a, b_ = rng.uniform(.3, 3, 2); th = math.pi * rng.integers(0, 2 * n) / n; sgn = rng.choice([-1, 1])
    V = np.array([[math.cos(th), -math.sin(th), 0], [math.sin(th), math.cos(th), 0], [0, 0, sgn]]); T1 = np.diag([a, a, b_]) @ V
    S = rng.normal(size=(3, 3)); Si = np.linalg.inv(S)
    T = S.T @ T1 @ S / abs(np.linalg.det(S))                 # so that S transforms T into T1
    W = np.linalg.inv(T).T @ T; W1 = S @ W @ Si
    bad = max(bad, nn(W1.T @ W1 - np.eye(3)), nn(T1 @ T1.T - T1.T @ T1), nn(W1 - V @ V))
    u, s_, vt = np.linalg.svd(T1); Q = u @ np.diag(s_) @ u.T; Vp = u @ vt
    w, E = np.linalg.eigh(Q); R = E @ np.diag(w ** .5) @ E.T
    T2 = abs(np.linalg.det(R)) * np.linalg.inv(R).T @ T1 @ np.linalg.inv(R)
    bad = max(bad, nn(T2 - abs(np.linalg.det(R)) * Vp), nn(Vp @ Vp - W1))
print('4  Proposition 4, 300 matrices: max error %.1e' % bad)
