"""Exact certificate for (D_4) on the cubes of dimension n <= NMAX (Lemma 6 of blind_reconstruction_A.md), in rational arithmetic.

FINITE STATEMENT PROVED BY THIS SCRIPT.  There are rational matrices C_K[t], C_R[t] (one for each feature type t below), positive semidefinite, such that the kernels
    K_V(S,S') = sum_t sum_free < C_K[t] f_t(S,S+V;free), f_t(S',S'+V;free) >,     R_U(S,T) = sum_t sum_free < C_R[t] g_t(S,S+U;free), g_t(T,T+U;free) >
satisfy (alpha) and (beta) of Lemma 6 for all configurations (S,S',T,T') with S+S' = T+T' that use at most NMAX coordinates.  Feature vectors f_t (antisymmetric in the two sets) and g_t (symmetric) are
explicit rational functions of the sets.  WHY IT SUFFICES for n <= NMAX: a configuration of four subsets of [n] uses at most n coordinates; the kernels are invariant under permutations of the coordinates
(this is checked exactly by check_equivariance), so are (alpha) and (beta), and the finite list of 7-tuples of coordinate counts below covers all of them.  K_V, R_U are positive semidefinite because the C's are.
The file certificate_n<NMAX>.json contains short decimal approximations of the matrices (in coordinates adapted to the forced kernel directions); this script corrects them by an exact linear solve and then
verifies everything exactly: (alpha), (beta), positive definiteness (all leading principal minors > 0).   usage: python3 certificate_small_n.py NMAX [--all]"""
import sys, json, itertools, functools, os, time
from fractions import Fraction as Fr
import numpy as np
from flint import fmpq, fmpq_mat
H = Fr(1, 2); Z0 = Fr(0)
def arr(shape): a = np.empty(shape, dtype=object); a[...] = Z0; return a
class J:
    """jets of g at a set S: coefficients of u_k, u_jk, u_jkl, u (u = Delta^{-1}(g-Eg)), g, m = Eg"""
    def __init__(s, mem, n):
        mem = sorted(mem); a = len(mem); s.a = max(a, 1); s.n = n; i = Fr(1, s.a)
        s.m = Fr(1) if a == 0 else Z0; s.nz = 1 - s.m; s.u = s.nz * i
        s.v1 = arr(n); s.v2 = arr((n, n)); s.v3 = arr((n, n, n))
        for j in mem:
            s.v1[j] = i
            for k in mem:
                if k != j:
                    s.v2[j, k] = i
                    for l in mem:
                        if l != j and l != k: s.v3[j, k, l] = i
@functools.lru_cache(None)
def idx(n):
    up = list(itertools.combinations(range(n), 2)); tr = list(itertools.combinations(range(n), 3))
    o3 = [t for (j, k, l) in tr for t in ((j, k, l), (k, j, l), (l, j, k))]
    P = [t for (a, b, c, d) in itertools.combinations(range(n), 4) for t in ((a, b, c, d), (a, c, b, d), (a, d, b, c))]
    f = lambda L, m: np.array(L, dtype=int).reshape(-1, m)
    return f(up, 2), f(tr, 3), f(o3, 3), f(P, 4)
def one(z): a = arr(1); a[0] = z; return a
def con(f, n): return f
def funcsK(x, y, ext):
    n = x.n; up, tr, o3, P = idx(n); j, k = up.T; a, b, c = tr.T; p, q, r = o3.T; o = {}
    sl = np.tensordot(x.v1, y.v3, 1)
    o['3'] = [x.v1[a]*y.v2[b, c] + x.v1[b]*y.v2[a, c] + x.v1[c]*y.v2[a, b], (x.v1[a] + x.v1[b] + x.v1[c])*y.v3[a, b, c]]
    o['3x'] = [x.v1[p]*y.v3[p, q, r]]; o['3y'] = [x.v2[p, q]*y.v2[p, r]]
    o['2s'] = [x.nz*y.v2[j, k], x.m*y.v2[j, k], (x.v1[j] + x.v1[k])*y.v2[j, k], x.u*y.v2[j, k], sl[j, k]]
    o['2a'] = [(x.v1[j] - x.v1[k])*y.v2[j, k], x.v2.dot(y.v2)[j, k]]
    vv3 = np.array([(x.v2*y.v3[:, :, t]).sum() for t in range(n)], dtype=object)
    o['1'] = [x.v1.dot(y.v2), x.v1*(y.nz - y.u), vv3]
    o['0'] = [one(x.nz*y.u), one(x.m*(y.nz - y.u)), one(x.v1.dot(y.v1)*Fr(1, y.a))]
    if ext:
        o['4'] = [x.v2[P[:, 0], P[:, 1]]*y.v2[P[:, 2], P[:, 3]]]
        E = np.array([[(x.v2[s]*y.v3[s, t]).sum() + (x.v2[t]*y.v3[t, s]).sum() for t in range(n)] for s in range(n)], dtype=object); o['2s'].append(E[j, k])
        o['1'].append(x.v1*x.v1.dot(y.v1)*x.a*y.nz*Fr(1, y.a))
    return o
def funcsR(x, y, ext):
    n = x.n; up, tr, o3, P = idx(n); j, k = up.T; a, b, c = tr.T; p, q, r = o3.T; o = {}; vv = x.v2*y.v2; sl = np.tensordot(x.v1, y.v3, 1)
    vv3 = np.array([(x.v2*y.v3[:, :, t]).sum() for t in range(n)], dtype=object)
    o['0'] = [one(H), one(x.m), one(x.nz*y.u), one(x.m*y.u), one(x.u*y.u/2), one(x.v1.dot(y.v1)/2), one(vv.sum()/2)]
    o['1'] = [x.v1*1, x.v1*y.m, x.v1*y.u, x.v1*y.v1/2, x.v1.dot(y.v2), vv.sum(0)/2, vv3]
    o['2s'] = [x.v2[j, k]*1, x.v2[j, k]*y.m, x.v2[j, k]*y.u, x.v1[j]*y.v1[k], (x.v1[j] + x.v1[k])*y.v2[j, k], vv[j, k]/2, x.v2.dot(y.v2)[j, k], sl[j, k]]
    o['2a'] = [(x.v1[j] - x.v1[k])*y.v2[j, k], (x.v1[j]*y.v1[j] - x.v1[k]*y.v1[k])/2]
    o['3'] = [x.v1[a]*y.v2[b, c] + x.v1[b]*y.v2[a, c] + x.v1[c]*y.v2[a, b], (x.v1[a] + x.v1[b] + x.v1[c])*y.v3[a, b, c], x.v2[a, b]*y.v2[a, c] + x.v2[a, b]*y.v2[b, c] + x.v2[a, c]*y.v2[b, c]]
    def st(f):
        z = f.reshape(-1, 3); m = z.sum(1)*Fr(1, 3); return (z - m[:, None]).ravel()
    o['3o'] = [st(x.v1[p]*y.v2[q, r]), st(x.v1[p]*y.v3[p, q, r]), st(x.v2[p, q]*y.v2[p, r])]
    o['3a'] = [x.v2[p, q]*y.v1[r] - x.v2[p, r]*y.v1[q], (x.v1[q] - x.v1[r])*y.v3[p, q, r]]
    if ext:
        f = x.v2[P[:, 0], P[:, 1]]*y.v2[P[:, 2], P[:, 3]]; o['4'] = [f.reshape(-1, 3).sum(1)]; o['4o'] = [st(f)]
        E = np.array([[(x.v2[s]*y.v3[s, t]).sum() for t in range(n)] for s in range(n)], dtype=object); E2 = E.T
        o['2s'].append(E[j, k] + E2[j, k]); o['2a'].append(E[j, k] - E2[j, k])
        o['3'] += [x.v3[a, b, c]*y.v3[a, b, c]/2, (x.v2[a, b] + x.v2[a, c] + x.v2[b, c])*y.v3[a, b, c]]
    return o
def feat(x, y, kind, mult, ext):
    F = funcsK if kind == 'K' else funcsR; sg = -1 if kind == 'K' else 1; A = F(x, y, ext); B = F(y, x, ext); ia, ib = Fr(1, x.a), Fr(1, y.a); out = {}
    for t in A:
        L = []
        for f, g in zip(A[t], B[t]):
            h = f + sg*g
            for mm in mult:
                L.append((f - sg*g)*(ia - ib) if mm == 'd' else h*{'1': Fr(1), 's': ia + ib, 'p': ia*ib}[mm])
        out[t] = np.array(L, dtype=object).reshape(len(L), -1)
    return out
def tuples(nmax):
    seen = set(); res = []
    for tot in range(nmax + 1):
        for cut in itertools.combinations(range(tot + 6), 6):
            c = (-1,) + cut + (tot + 6,); n4, a, b, st_, s2t2, st2, s2t = (c[i+1] - c[i] - 1 for i in range(7))
            orb = [(n4, a, b, st_, s2t2, st2, s2t), (n4, a, b, s2t, st2, s2t2, st_), (n4, a, b, st2, s2t, st_, s2t2), (n4, a, b, s2t2, st_, s2t, st2)]
            orb += [(o[0], o[2], o[1], o[3], o[4], o[6], o[5]) for o in orb]; k = min(orb)
            if k not in seen: seen.add(k); res.append(k)
    return res
def sets(t):
    n4, a, b, st_, s2t2, st2, s2t = t; i = 0; S, S2, T, T2 = [], [], [], []
    for cnt, grp in ((n4, (S, S2, T, T2)), (a, (S, S2)), (b, (T, T2)), (st_, (S, T)), (s2t2, (S2, T2)), (st2, (S, T2)), (s2t, (S2, T))):
        for _ in range(cnt):
            for g in grp: g.append(i)
            i += 1
    return S, S2, T, T2, i
def kap(S, T):
    if not S and not T: return Fr(1)
    if not S or not T: return Z0
    return Fr(len(set(S) & set(T)), len(S)*len(T))
def gram(f, g): M = f.dot(g.T); return (M + M.T)/2
def data(nmax, multK, multR, ext):
    N = max(nmax, 4); eqs = []; ineq = []
    for t in tuples(nmax):
        S, S2, T, T2, n = sets(t)
        if not set(S) ^ set(S2): continue
        js, js2, jt, jt2 = (J(x, N) for x in (S, S2, T, T2)); K = lambda x, y: feat(x, y, 'K', multK, ext)
        k1, k2, k3, k4 = K(js, jt), K(js2, jt2), K(js, jt2), K(js2, jt); r1, r2 = feat(js, js2, 'R', multR, ext), feat(jt, jt2, 'R', multR, ext)
        d = {('K', q): (gram(k1[q], k2[q]) + gram(k3[q], k4[q]))/2 for q in k1}; d.update({('R', q): gram(r1[q], r2[q]) for q in r1})
        eqs.append((d, 1 - kap(S, S2)*kap(T, T2), t))
    for a in range(nmax + 1):
        for c in range(a, nmax + 1):
            for be in range(a + 1):
                if a == c == be or a + c - be > nmax: continue
                k = feat(J(range(a), N), J(range(a - be, a - be + c), N), 'K', multK, ext)
                ineq.append(({('K', q): gram(k[q], k[q]) for q in k}, 1 - Fr(1, max(a, 1)*max(c, 1)), (a, c, be)))
    return eqs, ineq
def faces(multK, multR, ext):
    """directions that every feasible matrix must annihilate (K_123(1,1)=K_123(1,2), R_1(0,0)=R_1(0,2)=R_1(2,2)=R_1(2,3))"""
    N = 5; A = feat(J([0], N), J([1, 2], N), 'K', multK, ext); B = feat(J([1], N), J([0, 2], N), 'K', multK, ext)
    g = [feat(J(x, N), J(y, N), 'R', multR, ext) for x, y in (([], [0]), ([1], [0, 1]), ([2], [0, 2]))]; out = {}
    for q in A: out[('K', q)] = [v for v in (A[q] - B[q]).T if any(v)]
    for q in g[0]: out[('R', q)] = [v for D in (g[0][q] - g[1][q], g[1][q] - g[2][q]) for v in D.T if any(v)]
    return out
def action(t, kind, n, tau):
    """signed permutation of the free indices of type t induced by the coordinate permutation tau (the same for all features of the type)"""
    up, tr, o3, P = (list(map(tuple, z)) for z in idx(n)); T = lambda i: tau[i]
    if t == '0': return [0], [1]
    if t == '1': return [T(i) for i in range(n)], [1]*n
    if t in ('2s', '2a'): L = up; im = [((min(T(a), T(b)), max(T(a), T(b))), 1 if T(a) < T(b) or t == '2s' else -1) for a, b in L]
    elif t == '3': L = tr; im = [(tuple(sorted(map(T, z))), 1) for z in L]
    elif t in ('3x', '3o', '3y', '3a'): L = o3; im = [((T(p), min(T(q), T(r)), max(T(q), T(r))), 1 if T(q) < T(r) or t in ('3x', '3o') else -1) for p, q, r in L]
    elif t == '4' and kind == 'R': L = list(itertools.combinations(range(n), 4)); im = [(tuple(sorted(map(T, z))), 1) for z in L]
    else:
        L = P; im = []
        for a, b, c, d in L:
            x, y = tuple(sorted((T(a), T(b)))), tuple(sorted((T(c), T(d)))); im.append((x + y, 1) if x[0] < y[0] else (y + x, -1 if kind == 'K' else 1))
    pos = {z: i for i, z in enumerate(L)}; return [pos[z] for z, _ in im], [s_ for _, s_ in im]
def check_equivariance(n, multK, multR, ext):
    """exact check for all pairs of subsets of [n] and all adjacent transpositions (they generate S_n): the features of each type transform by one common signed permutation of the
    free indices, f is antisymmetric and g is symmetric in the two sets.  Hence K_{tau V}(tau S,tau S') = K_V(S,S') and R_{tau U}(tau S,tau T) = R_U(S,T), so one labelling per configuration suffices."""
    N = max(n, 4); subs = [frozenset(c) for r in range(n + 1) for c in itertools.combinations(range(n), r)]; js = {S: J(S, N) for S in subs}
    for kind, mult, sg in (('K', multK, -1), ('R', multR, 1)):
        F = {(S, T): feat(js[S], js[T], kind, mult, ext) for S in subs for T in subs}
        for (S, T), f in F.items():
            for t in f: assert not (f[t] - sg*F[(T, S)][t]).any(), ('symmetry', kind, t)
        for i in range(n - 1):
            tau = list(range(N)); tau[i], tau[i + 1] = i + 1, i; acts = {t: action(t, kind, N, tau) for t in F[(subs[0], subs[0])]}
            for (S, T), f in F.items():
                h = F[(frozenset(tau[a] for a in S), frozenset(tau[a] for a in T))]
                for t in f:
                    p, s_ = acts[t]
                    if f[t].shape[1]: assert not (h[t][:, p]*np.array(s_, dtype=object) - f[t]).any(), ('equivariance', kind, t)
def fm(M): return fmpq_mat(M.shape[0], M.shape[1], [fmpq(int(x.numerator), int(x.denominator)) for x in M.ravel()])
def fr(q): return Fr(int(q.p), int(q.q))
if __name__ == '__main__':
    nmax = int(sys.argv[1]); t0 = time.time(); here = os.path.dirname(os.path.abspath(__file__)); W = json.load(open(os.path.join(here, 'certificate_n%d.json' % nmax)))
    multK, multR, ext = W['multK'], W['multR'], W['ext']; keys = [tuple(k.split(':')) for k in W['keys']]
    check_equivariance(nmax, multK, multR, ext); print('PASS: features are equivariant under S_%d and have the required (anti)symmetry' % nmax, round(time.time() - t0), 's', flush=True)
    eqs, ineq = data(nmax, multK, multR, ext); fc = faces(multK, multR, ext); print('exact data built', len(eqs), 'equations', round(time.time() - t0), 's', flush=True)
    Zs = {k: np.array([[Fr(int(a), int(b)) for a, b in row] for row in W['Z'][':'.join(k)]], dtype=object) for k in keys}     # C = Z N Z^T
    for k in keys:
        for v in fc[k]: assert not any(Zs[k].T.dot(v))
    N0 = {k: np.array([[Fr(int(x), 10**W['digits']) for x in row] for row in W['N'][':'.join(k)]], dtype=object) for k in keys}
    red = [{k: Zs[k].T.dot(d[k]).dot(Zs[k]) for k in keys} for d, _, _ in eqs]
    A = np.array([np.concatenate([r[k].ravel() for k in keys]) for r in red], dtype=object); b = [p for _, p, _ in eqs]
    x0 = np.concatenate([N0[k].ravel() for k in keys]); rows = W['rows']; Af = fm(A[rows]); G = Af*Af.transpose()
    res = np.array([[b[i] - A[i].dot(x0)] for i in rows], dtype=object); lam = G.solve(fm(res)); dx = Af.transpose()*lam
    x = [fmpq(int(v.numerator), int(v.denominator)) + dx[i, 0] for i, v in enumerate(x0)]; print('exact correction solved', round(time.time() - t0), 's, max correction %.1e' % max(abs(float(fr(dx[i, 0]))) for i in range(len(x))), flush=True)
    full = fm(A)*fmpq_mat(len(x), 1, x); assert all(full[i, 0] == fmpq(int(b[i].numerator), int(b[i].denominator)) for i in range(len(b))); print('PASS (alpha): all', len(b), 'equations hold exactly', flush=True)
    off = 0; Nx = {}
    for k in keys: d = Zs[k].shape[1]; Nx[k] = fmpq_mat(d, d, x[off:off + d*d]); off += d*d
    for d, ph, lab in ineq:
        s = fmpq(0)
        for k in keys:
            if k[0] == 'K':
                M = fm(Zs[k].T.dot(d[k]).dot(Zs[k])); n_ = M.nrows(); X = Nx[k]
                for i in range(n_):
                    for j in range(n_):
                        if M[i, j] != 0: s += M[i, j]*X[i, j]
        assert s <= fmpq(int(ph.numerator), int(ph.denominator)), lab
    print('PASS (beta): all', len(ineq), 'inequalities hold', round(time.time() - t0), 's', flush=True)
    for k in keys:
        X = Nx[k]; n_ = X.nrows(); assert all(X[i, j] == X[j, i] for i in range(n_) for j in range(i))
        for r in range(1, n_ + 1): assert fmpq_mat(r, r, [X[i, j] for i in range(r) for j in range(r)]).det() > 0, (k, r)
    if '--all' in sys.argv:      # redundant check of (alpha) on every 7-tuple of counts, without using the symmetries S<->S', T<->T', (S,S')<->(T,T')
        cnt = 0
        for tot in range(nmax + 1):
            for t in itertools.product(range(tot + 1), repeat=7):
                if sum(t) != tot: continue
                S, S2, T, T2, n = sets(t); M_ = max(nmax, 4)
                if not set(S) ^ set(S2): continue
                js, js2, jt, jt2 = (J(z, M_) for z in (S, S2, T, T2)); K = lambda u, v: feat(u, v, 'K', multK, ext)
                k1, k2, k3, k4 = K(js, jt), K(js2, jt2), K(js, jt2), K(js2, jt); r1, r2 = feat(js, js2, 'R', multR, ext), feat(jt, jt2, 'R', multR, ext); v_ = fmpq(0)
                for k in keys:
                    D = (gram(k1[k[1]], k2[k[1]]) + gram(k3[k[1]], k4[k[1]]))/2 if k[0] == 'K' else gram(r1[k[1]], r2[k[1]])
                    if not any(D.ravel()): continue
                    Q = fm(Zs[k].T.dot(D).dot(Zs[k])); X = Nx[k]; n_ = Q.nrows()
                    v_ += sum((Q[i, j]*X[i, j] for i in range(n_) for j in range(n_) if Q[i, j] != 0), fmpq(0))
                p_ = 1 - kap(S, S2)*kap(T, T2); assert v_ == fmpq(int(p_.numerator), int(p_.denominator)), t; cnt += 1
        print('PASS (alpha) re-checked on all', cnt, 'unreduced 7-tuples', round(time.time() - t0), 's', flush=True)
    print('PASS: all', len(keys), 'matrices are positive definite on their reduced spaces;  (D_4) holds for every n <=', nmax, ' time', round(time.time() - t0), 's')
