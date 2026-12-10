"""Hostile audit F: checks of constructor_F.md section 5 (uniform certificate, Lemmas 5.1, 5.2, Theorem 5.3) with my own
residuals (hf_system.py) and my own orbit expansion (hf_verify.py).  Imports nothing from code_F/, code_E/, code_D/.

Usage: python3 hf_uniform.py [NMAX]     (default NMAX = 10)
"""
import sys
import time
import itertools
import hf_poly as hp
import hf_system as hs
import hf_verify as hv

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
CERT = '../code_F/cert_uniform.json'
ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f'  [{"PASS" if ok else "FAIL"}] {name}', flush=True)


def mono_idx(m):
    return set().union(*[hs.key_indices(k) for k, _ in m]) if m else set()


def own_idx(rk):
    return hs.key_indices(rk)


def tupled(ring, P):
    return {tuple(sorted(ring.exps(m))): c for m, c in P.items()}


def relabel_mono(m, f):
    return tuple(sorted((hs.relabel_key(k, f), e) for k, e in m))


def compress(m):
    I = sorted(mono_idx(m))
    f = {o: i + 1 for i, o in enumerate(I)}
    return relabel_mono(m, f)


t00 = time.time()
# ------------------------------------------------------------------ Lemma 5.1 on my residuals
print('Lemma 5.1 (my residuals, masses 1, t_lm free)')
systems = {}
for N in range(2, max(NMAX, 11) + 1):
    ring, P = hs.poly_system(N, 'one')
    systems[N] = {rk: tupled(ring, p) for rk, p in P.items()}
loc_ok = True
for N in range(3, max(NMAX, 11) + 1):
    for rk, p0 in systems[N - 1].items():
        p1 = {m: c for m, c in systems[N][rk].items() if N not in mono_idx(m)}
        if p1 != p0:
            loc_ok = False
            print('   locality failure', N, rk)
report(f'(i) locality: residuals of N lines with all index-N variables set to 0 = residuals of N-1 lines, N = 3..{max(NMAX, 11)}',
       loc_ok)
for N in (10, 11):
    mx = max(len(mono_idx(m)) for p in systems[N].values() for m in p)
    mxo = max(len(mono_idx(m) | own_idx(rk)) for rk, p in systems[N].items() for m in p)
    four = sorted({rk[0] for rk, p in systems[N].items() for m in p if len(mono_idx(m)) == 4})
    report(f'(ii) N = {N}: max indices in a residual monomial = {mx} (<= 4); with the own index: {mxo}; '
           f'residual types with 4-index monomials: {four}', mx <= 4)
for N in (7, 9):
    eqv = True
    gens = [{1: 2, 2: 1}, {i: i % N + 1 for i in range(1, N + 1)}]
    for g in gens:
        f = {i: g.get(i, i) for i in range(1, N + 1)}
        for rk, p in systems[N].items():
            img = {relabel_mono(m, f): c for m, c in p.items()}
            if img != systems[N][hs.relabel_key(rk, f)]:
                eqv = False
    report(f'(iii) S_{N}-equivariance (generators (12) and the {N}-cycle): sigma(P_r) = P_sigma(r)', eqv)

# ------------------------------------------------------------------ grading: masses as variables
print('Z^(2+N) grading (masses variables, t_lm weight (0,0;-e_l-e_m))')


def weight(key, N):
    """weights of constructor_F.md 1.2 (bidegree of diag(alpha, alpha, t), then rho_1..rho_N)."""
    z = [0] * N
    if key == ('sq',):
        return (0, 1, tuple(z))
    if key in (('k', 0), ('z', 3)):
        return (0, 1, tuple(z))
    if key in (('a', 0), ('d', 0)):
        return (2, 0, tuple(z))
    if key[0] == 't':
        z[key[1] - 1] -= 1
        z[key[2] - 1] -= 1
        return (0, 0, tuple(z))
    l = key[1]
    tab = {'v': (0, 1, 0), 's': (1, 0, 1), 'w': (1, 0, 1), 'k': (1, 0, -1), 'x': (1, 0, -1), 'y': (1, 0, -1),
           'a': (1, 1, 1), 'e': (1, 1, -1)}
    a1, a2, sg = tab[key[0]]
    z[l - 1] += sg
    return (a1, a2, tuple(z))


homog_ok = True
for N in range(2, 9):
    ring, P = hs.poly_system(N, 'var')
    for rk, p in P.items():
        ws = set()
        for m in p:
            tot = [0, 0, [0] * N]
            for k, e in ring.exps(m):
                w1, w2, wz = weight(k, N)
                tot[0] += e * w1
                tot[1] += e * w2
                for i in range(N):
                    tot[2][i] += e * wz[i]
            ws.add((tot[0], tot[1], tuple(tot[2])))
        if len(ws) != 1:
            homog_ok = False
            print('   not homogeneous:', N, rk, ws)
        if N == 4 and rk in (('C', 1), ('At0',), ('At', 1), ('L0', 1), ('Le', 1), ('Lp', 1), ('D0',), ('D', 1)):
            print(f'     N = 4: weight of {rk}: {ws.pop()}')
report('every residual is homogeneous for the Z^(2+N) grading, N = 2..8', homog_ok)

# ------------------------------------------------------------------ kappa-forms (Lemma 1.1(c) / Paper 94 eq:kappaforms)
print('kappa-forms: line residual = kappa*u - R with R >= 0 coefficientwise, containing d_0 or e_l')
kf_ok = True
for N in range(2, 9):
    ring, P = hs.poly_system(N, 'var')
    for l in range(1, N + 1):
        for rk, kap, u, must in ((('L0', l), ('k', 0), ('x', l), ('e', l)), (('Lp', l), ('k', l), ('w', l), ('d', 0)),
                                 (('Le', l), ('k', l), ('v', l), ('e', l))):
            ku = hp.mul(ring.var(kap), ring.var(u))
            R = hp.neg(hp.sub(P[rk], ku))
            okk = all(c > 0 for c in R.values()) and any(ring.exps(m) == [(must, 1)] for m in R) \
                and all(kap not in dict(ring.exps(m)) for m in R)
            if not okk:
                kf_ok = False
                print('   kappa-form failure', N, rk)
            if N == 3 and l == 1:
                print(f'     N = 3, {rk}: R has {len(R)} terms')
report('kappa-forms with positive right sides, masses variables, N = 2..8', kf_ok)
# closed forms of Paper 94 eq:kappaforms, masses variables
cf_ok = True
for N in range(2, 9):
    ring, P = hs.poly_system(N, 'var')
    V = ring.var
    L = range(1, N + 1)
    th = lambda l, m: V(('t', min(l, m), max(l, m)))  # noqa: E731
    s = {l: V(('s', l)) for l in L}
    sq = V(('sq',))
    xi = {l: hp.add(V(('y', l)), hp.psum(hp.mul(th(l, m), V(('w', m))) for m in L if m != l)) for l in L}
    eta = {l: hp.add(V(('z', 3)), hp.psum(V(('v', m)) for m in L if m != l)) for l in L}
    for l in L:
        R0 = hp.add(V(('e', l)), hp.scal(4, hp.mul(sq, V(('y', l)))), hp.scal(4, hp.mul(V(('v', l)), xi[l])))
        Re = hp.add(V(('e', l)), hp.scal(4, hp.mul(V(('x', l)), eta[l])),
                    hp.scal(4, hp.psum(hp.mul(th(l, m), s[m], hp.sub(eta[l], V(('v', m)))) for m in L if m != l)))
        Rp = hp.add(V(('d', 0)), hp.scal(4, hp.psum(hp.mul(V(('w', m)), hp.add(V(('x', m)), V(('y', m)))) for m in L if m != l)),
                    hp.scal(4, hp.psum(hp.mul(th(m, mm), V(('w', m)), V(('w', mm))) for m in L for mm in L
                                       if m < mm and l not in (m, mm))),
                    hp.scal(4, hp.psum(hp.mul(s[m], hp.sub(xi[m], hp.mul(th(l, m), V(('w', l))))) for m in L if m != l)))
        for rk, kap, u, R in ((('L0', l), ('k', 0), ('x', l), R0), (('Le', l), ('k', l), ('v', l), Re),
                              (('Lp', l), ('k', l), ('w', l), Rp)):
            if hp.sub(hp.mul(V(kap), V(u)), R) != P[rk]:
                cf_ok = False
                print('   closed kappa-form differs', N, rk)
report('residuals = kappa*u - (closed forms of Paper 94 eq:kappaforms), masses variables, N = 2..8', cf_ok)

# ------------------------------------------------------------------ the uniform certificate
print('uniform certificate cert_uniform.json')
cert, keys5, masses = hv.load_cert(CERT)
entries = [(hs.from_F_res(r), tuple((keys5[i], ex) for i, ex in enumerate(vec) if ex), cf)
           for r, vec, cf in cert['orbit_multipliers']]
types = {}
maxk = 0
maxdeg = {}
for rk, items, cf in entries:
    types[rk[0]] = types.get(rk[0], 0) + 1
    k = len(own_idx(rk).union(*[hs.key_indices(kk) for kk, _ in items]))
    maxk = max(maxk, k)
    dg = sum(e for _, e in items)
    maxdeg[rk[0]] = max(maxdeg.get(rk[0], 0), dg)
print(f'  {len(entries)} entries; per residual type {types}; max multiplier degree per type {maxdeg}; '
      f'max indices involved in an entry (residual + monomial): {maxk}; |c| <= {max(abs(c) for _, _, c in entries)}')
signs = {}
for rk, items, cf in entries:
    signs.setdefault(rk[0], set()).add(1 if cf > 0 else -1)
print(f'  coefficient signs per residual type: { {k: sorted(v) for k, v in signs.items()} }')

Qs = {}
for N in range(2, NMAX + 1):
    t0 = time.time()
    mult = hv.expand_orbits(entries, N)
    allk = hs.all_keys(N, 'one')
    ring = hp.Ring(allk)
    _, P = hs.poly_system(N, 'one', ring)
    if N <= 9:
        Q, nterms = hv.expand_own(ring, P, mult)
        Qt = tupled(ring, Q)
        fl = None
        if N <= 8:
            QB = hv.expand_flint(allk, 'one', N, mult)
            QA = {}
            for m, c in Q.items():
                ex = [0] * len(allk)
                for k, e in ring.exps(m):
                    ex[ring.pos[k]] = e
                QA[tuple(ex)] = c
            fl = (QA == QB)
    else:
        QB = hv.expand_flint(allk, 'one', N, mult)
        nterms = sum(len(v) for v in mult.values())
        Qt = {tuple(sorted((allk[i], e) for i, e in enumerate(ex) if e)): c for ex, c in QB.items()}
        fl = 'flint only'
    pts = hv.check_points(ring, allk, 'one', N, mult, {ring.mono_from_exps(m): c for m, c in Qt.items()}, npts=3) \
        if N <= 9 else None
    coeffs = list(Qt.values())
    nneg = sum(1 for c in coeffs if c < 0)
    mxi = max(len(mono_idx(m)) for m in Qt) if Qt else 0
    print(f'  N = {N} (n = {N + 1}): multiplier terms {nterms}; Q: {len(Qt)} monomials, min {min(coeffs)}, max {max(coeffs)}, '
          f'negative {nneg}; max indices in a monomial of Q: {mxi}; flint == own: {fl}; random points: {pts} '
          f'({time.time() - t0:.1f} s)', flush=True)
    report(f'N = {N}: Q^(N) != 0 and all coefficients >= 0', bool(Qt) and nneg == 0)
    Qs[N] = Qt

# index bound over the certificate before cancellation: representative (relabelled into 1..k, k <= 5) times every monomial
# of its residual for N = 10 lines (at least 5 fresh indices; residual monomials have <= 4 indices)
mxprod = 0
for rk, items, cf in entries:
    inv = sorted(own_idx(rk).union(*[hs.key_indices(kk) for kk, _ in items]))
    f = {o: i + 1 for i, o in enumerate(inv)}
    rk2 = hs.relabel_key(rk, f)
    mu = relabel_mono(items, f)
    imu = mono_idx(mu)
    for m in systems[10][rk2]:
        mxprod = max(mxprod, len(imu | mono_idx(m)))
report(f'(b) max indices in (multiplier monomial) x (residual monomial) over the certificate, N = 10: {mxprod} (<= 6 claimed)',
       mxprod <= 6)

# ------------------------------------------------------------------ the two-point argument and the affine prediction
print('Theorem 5.3, two-point argument (all N >= 7) and the affine prediction')
Q7, Q8 = Qs[7], Qs[8]
keys7 = set(Q7) | {m for m in Q8 if max(mono_idx(m) or {0}) <= 7}
slope = all(Q8.get(m, 0) >= Q7.get(m, 0) for m in keys7)
npos7 = sum(1 for c in Q7.values() if c > 0)
report(f'Q^(7) >= 0 ({npos7} positive coefficients), and Q^(8)[M] >= Q^(7)[M] on all {len(keys7)} monomials supported on 1..7',
       slope and all(c >= 0 for c in Q7.values()))
for N in range(9, NMAX + 1):
    QN = Qs[N]
    pred = lambda m: Q7.get(m, 0) + (N - 7) * (Q8.get(m, 0) - Q7.get(m, 0))  # noqa: E731
    a_ok = all(QN[m] == pred(compress(m)) for m in QN)
    b_ok = all(QN.get(m, 0) == pred(m) for m in keys7)
    inv_ok = True
    for g in ({1: 2, 2: 1}, {i: i % N + 1 for i in range(1, N + 1)}):
        f = {i: g.get(i, i) for i in range(1, N + 1)}
        img = {relabel_mono(m, f): c for m, c in QN.items()}
        inv_ok &= (img == QN)
    report(f'N = {N}: Q^(N) is S_N-invariant, and Q^(N) = Q^(7) + (N-7)(Q^(8) - Q^(7)) on every monomial '
           f'(compressed to its index set); {len(QN)} monomials', a_ok and b_ok and inv_ok)
print('ALL HOSTILE-F UNIFORM CHECKS PASS' if ok_all else 'SOME HOSTILE-F UNIFORM CHECK FAILED', f'({time.time() - t00:.0f} s)')
