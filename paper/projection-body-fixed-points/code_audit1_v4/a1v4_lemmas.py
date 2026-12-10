"""Paper audit 1 (version 4): Lemma 4.35 (weights), the kappa-forms (4.19), S_N-equivariance,
the per-summand index counts behind the proof of Lemma 4.36(iii), and the free (P_5) certificate
of Remark 4.43(b).  Usage: python3 a1v4_lemmas.py cert_P5_free_homog.json
Uses only a1v4_poly.py (built from the typeset formulas); the json file is read as data."""
import json
import sys
import random
import time
from collections import defaultdict

from a1v4_poly import Ring, system, add, sub, sc, mul, mulmany, ssum, own, ONE

t0 = time.time()
FAIL = []


def check(cond, msg):
    print(('OK   ' if cond else 'FAIL ') + msg, flush=True)
    if not cond:
        FAIL.append(msg)


# ------------------------------------------------ Lemma 4.35: weights in Z^2 x Z^N
def var_weight(R, i):
    N = R.N
    vt, idx = R.vtype[i], R.vidx[i]
    z = [0] * N
    if vt in ('sq', 'k0', 'z3') or vt == 'v':
        return (0, 1, tuple(z))
    if vt in ('s', 'w'):
        z[idx[0] - 1] = 1
        return (1, 0, tuple(z))
    if vt in ('k', 'x', 'y'):
        z[idx[0] - 1] = -1
        return (1, 0, tuple(z))
    if vt in ('a0', 'd0'):
        return (2, 0, tuple(z))
    if vt == 'a':
        z[idx[0] - 1] = 1
        return (1, 1, tuple(z))
    if vt == 'e':
        z[idx[0] - 1] = -1
        return (1, 1, tuple(z))
    if vt == 't':
        z[idx[0] - 1] = -1
        z[idx[1] - 1] = -1
        return (0, 0, tuple(z))
    raise ValueError(vt)


def mono_weight(R, mono):
    w0 = w1 = 0
    om = [0] * R.N
    for i, e in R.decode(mono):
        a, b, o = var_weight(R, i)
        w0 += a * e
        w1 += b * e
        for j in range(R.N):
            om[j] += o[j] * e
    return (w0, w1, tuple(om))


def stated_weight(lab, N):
    z = [0] * N
    typ, l = lab
    if typ == 'C':
        return (2, 1, tuple(z))
    if typ in ('At', 'D') and l == 0:
        return (2, 2, tuple(z))
    if typ == 'At':
        z[l - 1] = 1
        return (3, 1, tuple(z))
    if typ in ('L0', 'Le'):
        z[l - 1] = -1
        return (1, 1, tuple(z))
    if typ == 'Lp':
        return (2, 0, tuple(z))
    if typ == 'D':
        z[l - 1] = -1
        return (3, 1, tuple(z))


for N in range(2, 7):
    R = Ring(N, masses=True)
    P, X = system(R)
    ok = True
    for lab, p in P.items():
        ws = set(mono_weight(R, m) for m in p)
        if ws != {stated_weight(lab, N)}:
            ok = False
            print('   weight mismatch', lab, ws)
    check(ok, 'N=%d: Lemma 4.35, every residual (masses variables) homogeneous of the stated weight' % N)

    # kappa-forms (4.19), masses variables
    L = range(1, N + 1)
    V = R.var
    s0, s = X['s0'], X['s']
    t = R.t
    okk = True
    for l in L:
        xi, eta = X['xi'], X['eta']
        rhs0 = add(V('e%d' % l), sc(4, mul(s0, V('y%d' % l))), sc(4, mul(V('v%d' % l), xi[l])))
        okk &= P[('L0', l)] == sub(mul(V('k0'), V('x%d' % l)), rhs0)
        rhse = add(V('e%d' % l), sc(4, mul(V('x%d' % l), eta[l])),
                   sc(4, ssum([mulmany(t(l, m), s[m], sub(eta[l], V('v%d' % m))) for m in L if m != l])))
        okk &= P[('Le', l)] == sub(mul(V('k%d' % l), V('v%d' % l)), rhse)
        rhsp = add(V('d0'),
                   sc(4, ssum([mul(V('w%d' % m), add(V('x%d' % m), V('y%d' % m))) for m in L if m != l])),
                   sc(4, ssum([mulmany(t(m, mm), V('w%d' % m), V('w%d' % mm)) for m in L for mm in L
                               if m < mm and l not in (m, mm)])),
                   sc(4, ssum([mul(s[m], sub(xi[m], mul(t(l, m), V('w%d' % l)))) for m in L if m != l])))
        okk &= P[('Lp', l)] == sub(mul(V('k%d' % l), V('w%d' % l)), rhsp)
    check(okk, 'N=%d: the line residuals equal kappa*u minus the right sides of (4.19) (masses variables)' % N)

# ------------------------------------------------ S_N-equivariance
random.seed(4)
for N in (5, 6):
    R = Ring(N)
    P, _ = system(R)
    ok = True
    for trial in range(3):
        perm = list(range(1, N + 1))
        random.shuffle(perm)
        pi = dict(zip(range(1, N + 1), perm))

        def act(mono):
            items = [(R.vtype[i], tuple(pi[j] for j in R.vidx[i]), e) for i, e in R.decode(mono)]
            return R.mono_from(items)
        for lab, p in P.items():
            img = {act(m): c for m, c in p.items()}
            lab2 = (lab[0], pi[lab[1]]) if lab[1] != 0 else lab
            ok &= img == P[lab2]
    check(ok, 'N=%d: pi P_r = P_(pi r) for 3 random permutations' % N)

# ------------------------------------------------ per-summand index counts (Lemma 4.36(iii)), masses 1
N = 6
R = Ring(N)
P, X = system(R)
V = R.var
t = R.t
L = range(1, N + 1)
l = 1
A0, A, sig0, sig, xi, eta, S, h3, zeta, alp = (X[k] for k in ('A0', 'A', 'sig0', 'sig', 'xi', 'eta', 'S', 'h3',
                                                               'zeta', 'alp'))
gam = {m: sc(4, add(V('x%d' % m), V('y%d' % m))) for m in L}
dlt = {m: sc(4, xi[m]) for m in L}
pairs = [(m, mm) for m in L for mm in L if m < mm]
src = {
    'C_l': {'A0 sig0': mul(A0, sig0), 'A_l sig_l': mul(A[l], sig[l])},
    'At0': {'A0 sig0 s0': mul(A0, sig0), 's0^2 zeta0': add(V('a0'), V('d0')),
            's0 A_m(x_m+y_m)': ssum([mul(A[m], add(V('x%d' % m), V('y%d' % m))) for m in L]),
            't A_m A_m\'': ssum([mulmany(t(m, mm), A[m], A[mm]) for (m, mm) in pairs])},
    'At_l': {'A_l sig_l s_l': mul(A[l], sig[l]), 's_l^2 zeta_l': zeta[l], 's_l A0 eta_l': mul(A0, eta[l]),
             's_l A_l xi_l': mul(A[l], xi[l]), 'A0 A_l': mul(A0, A[l])},
    'L0_l': {'sig0 x_l': mul(sig0, V('x1')), 'S_l': S[l], 't_lm A_m': ssum([mul(t(l, m), A[m]) for m in L if m != l]),
             't_lm s_m eta_m': ssum([mul(t(l, m), eta[m]) for m in L if m != l])},
    'Lp_l': {'sig_l w_l': mul(sig[l], V('w1')), 'h3': h3, 's_m xi_m': ssum([xi[m] for m in L if m != l])},
    'Le_l': {'sig_l v_l': mul(sig[l], V('v1')), 'S_l': S[l], 't_lm A_m': ssum([mul(t(l, m), A[m]) for m in L if m != l]),
             's0(x_l+y_l)': add(V('x1'), V('y1'))},
    'D0': {'A0 sig0 z3': mulmany(A0, sig0, V('z3')), 'sig0^2 a0': mulmany(sig0, sig0, V('a0')),
           'sig0 s_m eta_m x_m': mul(sig0, ssum([mul(eta[m], V('x%d' % m)) for m in L])),
           't s s eta eta': ssum([mulmany(t(m, mm), eta[m], eta[mm]) for (m, mm) in pairs]),
           's0^2 zeta0': add(V('a0'), V('d0'))},
    'D_l': {'A_l sig_l y_l': mulmany(A[l], sig[l], V('y1')), 'sig_l^2 a_l': mulmany(sig[l], sig[l], V('a1')),
            'sig_l gam_l w_l': mulmany(sig[l], gam[l], V('w1')), 'sig_l dlt_l v_l': mulmany(sig[l], dlt[l], V('v1')),
            'gam_l dlt_l': mul(gam[l], dlt[l]), 't_lm s_m^2 zeta_m': ssum([mul(t(l, m), zeta[m]) for m in L if m != l])},
}
ownset = {'C_l': {1}, 'At0': set(), 'At_l': {1}, 'L0_l': {1}, 'Lp_l': {1}, 'Le_l': {1}, 'D0': set(), 'D_l': {1}}
labmap = {'C_l': ('C', 1), 'At0': ('At', 0), 'At_l': ('At', 1), 'L0_l': ('L0', 1), 'Lp_l': ('Lp', 1),
          'Le_l': ('Le', 1), 'D0': ('D', 0), 'D_l': ('D', 1)}
print('\nper-summand max |I(M) u I(r)| at N=6 (before cancellation) and in the expanded residual:')
for rt, d in src.items():
    o = ownset[rt]
    vals = {name: max(len(R.indices(m) | o) for m in p) for name, p in d.items()}
    after = max(len(R.indices(m) | o) for m in P[labmap[rt]])
    top = max(vals.values())
    print('  %-5s expanded residual: %d; summands: %s; maximal summands: %s'
          % (rt, after, vals, [k for k, v in vals.items() if v == top]))

# ------------------------------------------------ the free (P_5) certificate of Remark 4.43(b)
if len(sys.argv) > 1:
    d = json.load(open(sys.argv[1]))
    R = Ring(4, masses=True)
    P, X = system(R)
    vn = d['variables']

    def tr_name(n):
        if n.startswith('t'):
            return 't%s_%s' % (n[1], n[2])
        return n

    def lab_of(sname):
        if sname.startswith('L0_'):
            return ('L0', int(sname[3:]))
        for p in ('At', 'Lp', 'Le', 'C', 'D'):
            if sname.startswith(p):
                return (p, int(sname[len(p):]))
    Q = {}
    nterms = 0
    lamD0 = d['multipliers'].get('D0', [])
    for sname, terms in d['multipliers'].items():
        lab = lab_of(sname)
        lam = {}
        for expo, c in terms:
            mono = 0
            for i, e in enumerate(expo):
                if e:
                    mono += e << (4 * R.pos[tr_name(vn[i])])
            lam[mono] = lam.get(mono, 0) + c
            nterms += 1
        for m1, c1 in lam.items():
            for m2, c2 in P[lab].items():
                Q[m1 + m2] = Q.get(m1 + m2, 0) + c1 * c2
    Q = {k: v for k, v in Q.items() if v}
    vals = list(Q.values())
    degs = [R.degree(m) for m in Q]
    wts = set(mono_weight(R, m) for m in Q)
    print('\nfree (P_5) certificate: %d multiplier terms; Q: %d monomials, coefficients [%d, %d], negative %d, '
          'degrees %d..%d, weights %s, D0 multiplier terms %d'
          % (nterms, len(Q), min(vals), max(vals), sum(v < 0 for v in vals), min(degs), max(degs), wts, len(lamD0)))
    check(nterms == 2701 and len(Q) == 2208 and min(vals) == 20 and max(vals) == 30720 and min(degs) == 8
          and max(degs) == 12 and wts == {(8, 2, (1, 1, 1, 1))} and not lamD0,
          'Remark 4.43(b): 2701 terms, Q with 2208 monomials in [20,30720], degrees 8..12, weight (8,2;1,1,1,1), '
          'D0 multiplier 0')

print('FAILURES:', FAIL)
print('ALL LEMMA CHECKS PASSED' if not FAIL else 'SOME CHECKS FAILED', '(%.1f s)' % (time.time() - t0))
