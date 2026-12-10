"""Paper audit 1 (version 4): independent check of Section 4.10 of main.tex.

Usage: python3 a1v4_check.py CERT NMAX
CERT is cert_uniform.json (read as data only).  The residuals are built by a1v4_poly.py from
the typeset formulas; the orbit expansion follows Definition 4.37 ('each distinct S_N-image once').
"""
import json
import sys
import time
import itertools
import random
from collections import Counter, defaultdict
from math import comb

from a1v4_poly import Ring, system, add, sub, sc, mul, own, ONE

t_start = time.time()
CERT = sys.argv[1]
NMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8
FAIL = []


def check(cond, msg):
    print(('OK   ' if cond else 'FAIL ') + msg, flush=True)
    if not cond:
        FAIL.append(msg)


# ---------------------------------------------------------------- the list of entries
data = json.load(open(CERT))
vnames = data['variables']


def parse_label(s):
    if s.startswith('L0_'):
        return ('L0', int(s[3:]))
    for p in ('At', 'Lp', 'Le', 'C', 'D'):
        if s.startswith(p):
            return (p, int(s[len(p):]))
    raise ValueError(s)


def parse_var(n):
    if n in ('k0', 'a0', 'd0', 'z3'):
        return (n, ())
    if n.startswith('t'):
        return ('t', (int(n[1]), int(n[2])))
    return (n[0], (int(n[1:]),))


entries = []
for lab, expo, coef in data['orbit_multipliers']:
    r = parse_label(lab)
    items = [parse_var(vnames[i]) + (e,) for i, e in enumerate(expo) if e]
    entries.append((r, tuple(items), coef))

print('entries:', len(entries))
typ = lambda r: r[0] + ('0' if (r[1] == 0) else '_l')
cnt = Counter(typ(e[0]) for e in entries)
print('per type:', dict(cnt))
expected = {'C_l': 23, 'At0': 8, 'At_l': 17, 'L0_l': 36, 'Lp_l': 25, 'Le_l': 27, 'D0': 3, 'D_l': 4}
check(dict(cnt) == expected, 'Theorem 4.40: 143 entries with counts 23,8,17,36,25,27,3,4')


def J_of(entry):
    r, items, c = entry
    J = set(own(r))
    for vt, idx, e in items:
        J.update(idx)
    return J


allidx = set()
for e in entries:
    allidx |= J_of(e)
check(allidx <= {1, 2, 3}, 'indices of the entries in {1,2,3} (found %s)' % sorted(allidx))
degs = [(typ(e[0]), sum(it[2] for it in e[1])) for e in entries]
check(max(d for t_, d in degs) <= 3, 'entry monomials of degree <= 3 (max %d)' % max(d for t_, d in degs))
dD = max(d for t_, d in degs if t_ in ('D0', 'D_l'))
check(dD <= 1, 'entry monomials of degree <= 1 for D0, D_l (max %d)' % dD)
cmax = max(abs(e[2]) for e in entries)
check(cmax <= 1920, '|c_eps| <= 1920 (max %d)' % cmax)
Jmax = max(len(J_of(e)) for e in entries)
check(Jmax <= 3, '|J_eps| <= 3 (max %d)' % Jmax)
J0 = max(len(J_of(e)) for e in entries if typ(e[0]) in ('At0', 'D0'))
check(J0 <= 2, '|J_eps| <= 2 for At0 and D0 (max %d)' % J0)
print('max |J_eps| per type:', {tt: max(len(J_of(e)) for e in entries if typ(e[0]) == tt) for tt in expected})
print('D entries:', [(e[0], e[1], e[2]) for e in entries if e[0][0] == 'D'])


# ---------------------------------------------------------------- orbit expansion
def orbit(entry, R, reading='set'):
    """Counter {(label, mono): multiplicity}; reading='set' gives multiplicity 1 (Definition 4.37),
    reading='maps' counts every injective map."""
    r, items, c = entry
    J = sorted(J_of(entry))
    N = R.N
    out = Counter()
    if len(J) > N:
        return out
    for img in itertools.permutations(range(1, N + 1), len(J)):
        phi = dict(zip(J, img))
        lab = (r[0], phi[r[1]]) if r[1] != 0 else r
        mono = R.mono_from([(vt, tuple(phi[i] for i in idx), e) for vt, idx, e in items])
        out[(lab, mono)] += 1
    if reading == 'set':
        out = Counter({key: 1 for key in out})
    return out


def multipliers(R, reading='set'):
    lam = defaultdict(dict)
    for entry in entries:
        c = entry[2]
        for (lab, mono), mult in orbit(entry, R, reading).items():
            d = lam[lab]
            d[mono] = d.get(mono, 0) + c * mult
    return {lab: {k: v for k, v in p.items() if v} for lab, p in lam.items()}


def expand(R, P, lam):
    Q = {}
    for lab, lp in lam.items():
        pr = P[lab]
        for m1, c1 in lp.items():
            for m2, c2 in pr.items():
                k = m1 + m2
                Q[k] = Q.get(k, 0) + c1 * c2
    return {k: v for k, v in Q.items() if v}


def mask_of(R, mono):
    m = 0
    for i in R.indices(mono):
        m |= 1 << i
    return m


# ---------------------------------------------------------------- per-N computations
patterns = {}          # N -> {pattern: coefficient}
summary = {}
for N in range(2, NMAX + 1):
    t0 = time.time()
    R = Ring(N)
    P, X = system(R)
    labels = sorted(P)
    check(len(P) == 6 * N + 2, 'N=%d: %d residuals = 6N+2' % (N, len(P)))
    # Lemma 4.36(iii)
    worst = {}
    for lab, p in P.items():
        o = own(lab)
        worst[lab] = max(len(R.indices(m) | o) for m in p)
    check(max(worst.values()) <= 4, 'N=%d: Lemma 4.36(iii) |I(M) u I(r)| <= 4 (max %d)' % (N, max(worst.values())))
    if N == NMAX:
        per = defaultdict(int)
        for lab, wv in worst.items():
            per[typ(lab)] = max(per[typ(lab)], wv)
        print('  N=%d: max |I(M) u I(r)| per residual type: %s' % (N, dict(per)))
    # Lemma 4.36(i)
    if N >= 3:
        Rm = Ring(N - 1)
        Pm, _ = system(Rm)
        ok = True
        killed = set(i for i in range(len(R.names)) if N in R.vidx[i])
        # map monomials of R without index-N variables to monomials of Rm
        def tr(mono):
            items = []
            for i, e in R.decode(mono):
                if i in killed:
                    return None
                items.append((R.vtype[i], R.vidx[i], e))
            return Rm.mono_from(items)
        for lab in Pm:
            red = {}
            for mono, cf in P[lab].items():
                mm = tr(mono)
                if mm is not None:
                    red[mm] = red.get(mm, 0) + cf
            red = {k: v for k, v in red.items() if v}
            if red != Pm[lab]:
                ok = False
                print('   locality (i) fails for', lab)
        check(ok, 'N=%d: Lemma 4.36(i) (index-N variables set to 0 give the N-1 system)' % N)
    lam = multipliers(R, 'set')
    # closed diffuse multipliers and the signs of Remark 4.43(a)
    okD0 = lam.get(('D', 0), {}) == sc(-12, X['A0'])
    okDl = all(lam.get(('D', l), {}) == add(sc(-12, X['A'][l]), sc(-24, X['alp'][l])) for l in range(1, N + 1))
    check(okD0 and okDl, 'N=%d: lambda_D0 = -12 A0 and lambda_Dl = -12 A_l - 24 alpha_l' % N)
    okLp = all(all(v < 0 for v in lam.get(('Lp', l), {}).values()) and lam.get(('Lp', l)) for l in range(1, N + 1))
    check(okLp, 'N=%d: multipliers of (Lp_l) have only negative coefficients' % N)
    # product bound 6 (every product mu * M', before cancellation)
    pb = 0
    for lab, lp in lam.items():
        pm = set(mask_of(R, m) for m in P[lab])
        lm = set(mask_of(R, m) for m in lp)
        pb = max([pb] + [bin(a | b).count('1') for a in pm for b in lm])
    check(pb <= 6, 'N=%d: product bound |I(mu) u I(M\')| <= 6 (max %d)' % (N, pb))
    mdeg = max(max(R.degree(m) for m in lp) for lab, lp in lam.items())
    Q = expand(R, P, lam)
    neg = [v for v in Q.values() if v < 0]
    check(len(Q) > 0 and not neg, 'N=%d: Q^(N) nonzero, %d monomials, no negative coefficient (%d negative)' % (N, len(Q), len(neg)))
    pat = {}
    consistent = True
    maxidx = 0
    dmin, dmax = 99, 0
    for mono, cf in Q.items():
        k, key = R.pattern(mono)
        maxidx = max(maxidx, k)
        dg = R.degree(mono)
        dmin, dmax = min(dmin, dg), max(dmax, dg)
        if (k, key) in pat and pat[(k, key)] != cf:
            consistent = False
        pat[(k, key)] = cf
    check(consistent, 'N=%d: coefficient depends only on the pattern within Q^(N)' % N)
    # number of monomials with each pattern = C(N,k)
    nk = Counter(k for (k, key) in pat)
    count_pred = sum(comb(N, k) * nk[k] for k in nk)
    check(count_pred == len(Q), 'N=%d: #monomials = sum_k C(N,k) * #patterns_k (%d)' % (N, count_pred))
    vals = list(Q.values())
    print('  N=%d: patterns per k %s; coefficients in [%d, %d]; total degree %d..%d; max indices %d; '
          'multiplier degree <= %d; %.1fs' % (N, dict(sorted(nk.items())), min(vals), max(vals), dmin, dmax,
                                              maxidx, mdeg, time.time() - t0), flush=True)
    patterns[N] = pat
    summary[N] = dict(monomials=len(Q), cmin=min(vals), cmax=max(vals), dmin=dmin, dmax=dmax, maxidx=maxidx,
                      nk=dict(nk))
    if N == 2:
        lam2 = multipliers(R, 'maps')
        Q2 = expand(R, P, lam2)
        negs = [v for v in Q2.values() if v < 0]
        print('  other reading (every injective map counted), N=2: %d monomials, %d negative, min %d'
              % (len(Q2), len(negs), min(Q2.values())))
        check(len(negs) == 53 and min(Q2.values()) == -6144,
              'Definition 4.37 remark: other reading at N=2 gives 53 negative coefficients, smallest -6144')
    if N == 3:
        lam3 = multipliers(R, 'maps')
        Q3 = expand(R, P, lam3)
        negs = [v for v in Q3.values() if v < 0]
        print('  other reading, N=3: %d monomials, %d negative, min %d' % (len(Q3), len(negs), min(Q3.values())))
    del P, lam, Q

# ---------------------------------------------------------------- the reduction of Theorem 4.40
print('\n--- finite reduction (proof of Theorem 4.40) ---')
upto = min(NMAX, 7)
allpat = {}
for N in range(2, upto + 1):
    for (k, key), cf in patterns[N].items():
        allpat.setdefault((k, key), {})[N] = cf
okB = True
for (k, key), byN in allpat.items():
    N1 = max(k, 2)
    c1 = patterns.get(N1, {}).get((k, key), 0)
    c2 = patterns.get(N1 + 1, {}).get((k, key), 0)
    if N1 + 1 > upto or c1 != c2 or not (8 <= c1 <= 12288):
        okB = False
        print('   pattern', k, key, 'N1', N1, c1, c2)
check(okB, 'B_M = 0 and A_M in [8,12288] for every pattern occurring in Q^(2..%d) (%d patterns)' % (upto, len(allpat)))
nk_all = Counter(k for (k, key) in allpat)
print('n_k from Q^(2..%d):' % upto, [nk_all[k] for k in range(0, 7)], 'total', sum(nk_all.values()))
check([nk_all[k] for k in range(7)] == [3, 73, 332, 822, 1059, 630, 135] and sum(nk_all.values()) == 3054,
      '(n_0..n_6) = (3,73,332,822,1059,630,135), 3054 patterns')
degs_p = [sum(e for (_, _, e) in key) for (k, key) in allpat]
check(min(degs_p) == 2 and max(degs_p) == 6, 'total degrees of the patterns 2..6')
cfs = [list(b.values())[0] for b in allpat.values()]
check(min(cfs) == 8 and max(cfs) == 12288, 'pattern coefficients range [8, 12288] (found [%d, %d])' % (min(cfs), max(cfs)))
for N in range(2, NMAX + 1):
    pred = sum(comb(N, k) * nk_all[k] for k in range(7))
    check(summary[N]['monomials'] == pred, 'N=%d: #monomials %d = sum C(N,k) n_k = %d' % (N, summary[N]['monomials'], pred))
for N in range(upto + 1, NMAX + 1):
    same = all(patterns[N].get(pk, None) == list(b.values())[0] for pk, b in allpat.items() if pk[0] <= N) and \
        all(pk in allpat for pk in patterns[N])
    check(same, 'N=%d: Q^(N) equals the prediction from Q^(2..7) (affine law with B_M = 0)' % N)
check(summary[2]['monomials'] == 481 and summary[3]['monomials'] == 2040, 'Remark 4.43(d): 481 and 2040 monomials')
print('\nsummary:', json.dumps({N: {k: v for k, v in s.items() if k != 'nk'} for N, s in summary.items()}))
print('FAILURES:', FAIL)
print('ALL CHECKS PASSED' if not FAIL else 'SOME CHECKS FAILED', '(%.1f s)' % (time.time() - t_start))
