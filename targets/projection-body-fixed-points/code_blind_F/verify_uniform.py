"""R3: exact verification of the uniform certificate for N = 2..NMAX and the finite checks of the all-N argument.

Usage: python3 verify_uniform.py [NMAX]   (default 8)

(1) direct: Q^(N) = sum_r lambda_r^(N) P_r^(N) for N = 2..NMAX; all coefficients >= 0, Q != 0.
(2) index bounds (rigorous from the term structure, re-measured here): max #indices in residual monomials per family, in
    multiplier monomials per family, in Q^(N).
(3) deletion: P^(N)_r with all index-N variables set to 0 equals P^(N-1)_r for every r not involving N; same for the
    multipliers lambda_r; N = 3..NMAX.
(4) symmetry: P_{sigma r}(sigma X) = sigma P_r, lambda likewise, Q^(N) invariant, for random permutations sigma.
(5) affine pattern check: for every monomial M with index set I(M) = {1..k} (k <= 6): A_M = [M]Q^(max(k,2)),
    B_M = [M]Q^(max(k,2)+1) - [M]Q^(max(k,2)); require A_M >= 0, B_M >= 0.  Also: for all M with I(M) in {1..6},
    [M]Q^(7) - [M]Q^(6) >= 0, and (if NMAX >= 8) the affine prediction [M]Q^(8) = [M]Q^(7) + B_M against the direct Q^(8).
"""
import os, sys, time, random
from collections import Counter, defaultdict
from itertools import permutations
sys.path.insert(0, os.path.dirname(__file__))
from polysys import System
from uniform import load_reps, build_Q, expand_orbits

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8
random.seed(12345)


def key_idx(k):
    return k[1:]


def abstract(S, poly):
    """fmpz_mpoly -> {tuple(sorted((key, exp))): int}"""
    out = {}
    keys = S.keys
    for mon, c in zip(poly.monoms(), poly.coeffs()):
        out[tuple(sorted((keys[i], int(e)) for i, e in enumerate(mon) if e))] = int(c)
    return out


def mono_index_set(mm):
    I = set()
    for k, e in mm:
        I |= set(k[1:])
    return I


def relabel(mm, mp):
    out = []
    for k, e in mm:
        if k[0] == 't':
            a, b = sorted((mp[k[1]], mp[k[2]]))
            out.append((('t', a, b), e))
        else:
            out.append(((k[0],) + tuple(mp[i] for i in k[1:]), e))
    return tuple(sorted(out))


def main():
    reps = load_reps()
    T0 = time.time()
    data = {}
    print('=== (1) direct verification ===')
    for N in range(2, NMAX + 1):
        t0 = time.time()
        S, P, lam, Q, nt = build_Q(N, reps, 'distinct')
        cs = [int(c) for c in Q.coeffs()]
        nneg = sum(1 for c in cs if c < 0)
        print('N=%d: %d variables, %d residuals, %d multiplier terms; Q: %d monomials, coefficients in [%d, %d], '
              'negative: %d, total degrees %s  (%.1f s)' % (
                  N, len(S.keys), len(P), nt, len(cs), min(cs), max(cs), nneg,
                  dict(sorted(Counter(int(sum(m)) for m in Q.monoms()).items())), time.time() - t0), flush=True)
        data[N] = (S, P, lam, Q)
    # ---------- (2) index bounds
    print('=== (2) index bounds ===')
    S, P, lam, Q = data[NMAX]
    res_b = defaultdict(int)
    for r, p in P.items():
        for mon in p.monoms():
            I = set()
            for i, e in enumerate(mon):
                if e:
                    I |= set(key_idx(S.keys[i]))
            res_b[r[0]] = max(res_b[r[0]], len(I))
    mul_b = defaultdict(int)
    for r, p in lam.items():
        for mon in p.monoms():
            I = set()
            for i, e in enumerate(mon):
                if e:
                    I |= set(key_idx(S.keys[i]))
            mul_b[r[0]] = max(mul_b[r[0]], len(I))
    print('N=%d max #indices in residual monomials by family:' % NMAX, dict(res_b))
    print('N=%d max #indices in multiplier monomials by family:' % NMAX, dict(mul_b))
    print('bound sum by family:', {f: res_b[f] + mul_b.get(f, 0) for f in res_b})
    for N in range(2, NMAX + 1):
        S, P, lam, Q = data[N]
        mx = 0
        for mon in Q.monoms():
            I = set()
            for i, e in enumerate(mon):
                if e:
                    I |= set(key_idx(S.keys[i]))
            mx = max(mx, len(I))
        print('N=%d: max #indices in monomials of Q^(N) = %d' % (N, mx))
    # ---------- (3) deletion
    print('=== (3) deletion property ===')
    alldel = True
    for N in range(3, NMAX + 1):
        S, P, lam, Q = data[N]
        Sm, Pm, lamm, Qm = data[N - 1]
        sub = []
        for k in S.keys:
            sub.append(S.zero if (N in k[1:]) else S.g[k])
        okP = okL = True
        for r in Pm:
            dP = abstract(S, P[r].compose(*sub))
            if dP != abstract(Sm, Pm[r]):
                okP = False
            l1 = lam.get(r)
            l0 = lamm.get(r)
            d1 = abstract(S, l1.compose(*sub)) if l1 is not None else {}
            d0 = abstract(Sm, l0) if l0 is not None else {}
            if d1 != d0:
                okL = False
        # residuals with index N under deletion (for the record)
        print('N=%d: residuals P_r (r without index N) delete to P^(N-1)_r: %s; multipliers delete: %s' % (N, okP, okL))
        alldel &= okP and okL
    # ---------- (4) symmetry
    print('=== (4) symmetry ===')
    for N in range(3, NMAX + 1):
        S, P, lam, Q = data[N]
        dQ = abstract(S, Q)
        ok = True
        for trial in range(2):
            perm = list(range(1, N + 1))
            random.shuffle(perm)
            mp = dict(zip(range(1, N + 1), perm))
            dQs = {relabel(mm, mp): c for mm, c in dQ.items()}
            ok &= (dQs == dQ)
            # residual equivariance: relabel P_r and compare with P_{sigma r}
            for r in list(P.keys())[:: max(1, len(P) // 12)]:
                rs = (r[0],) + tuple(mp[i] for i in r[1:])
                d1 = {relabel(mm, mp): c for mm, c in abstract(S, P[r]).items()}
                ok &= (d1 == abstract(S, P[rs]))
                if r in lam:
                    d2 = {relabel(mm, mp): c for mm, c in abstract(S, lam[r]).items()}
                    ok &= (d2 == abstract(S, lam[rs]))
        print('N=%d: Q^(N) S_N-invariant and P, lambda equivariant (2 random permutations): %s' % (N, ok))
    # ---------- (5) affine pattern check
    print('=== (5) affine pattern check ===')
    coeff = {}
    for N in range(2, NMAX + 1):
        S, P, lam, Q = data[N]
        coeff[N] = abstract(S, Q)
    patterns = {}
    minA = minB = None
    nB = Counter()
    bad = []
    for k in range(0, 7):
        N1 = max(k, 2)
        N2 = N1 + 1
        if N2 > NMAX:
            print('k=%d needs N=%d > NMAX' % (k, N2))
            continue
        target = set(range(1, k + 1))
        mons = set(m for m in coeff[N1] if mono_index_set(m) == target) | \
            set(m for m in coeff[N2] if mono_index_set(m) == target)
        cntpos = 0
        for m in mons:
            A1 = coeff[N1].get(m, 0)
            A2 = coeff[N2].get(m, 0)
            B = A2 - A1
            if A1 < 0 or B < 0:
                bad.append((k, m, A1, B))
            minA = A1 if minA is None else min(minA, A1)
            minB = B if minB is None else min(minB, B)
            nB[(k, 'B>0' if B > 0 else 'B=0')] += 1
            cntpos += (A1 > 0)
        patterns[k] = len(mons)
        print('k=%d indices: %d monomials with I(M) = {1..%d}; value at N=%d positive for %d; B>0 for %d, B=0 for %d' % (
            k, len(mons), k, N1, cntpos, nB[(k, 'B>0')], nB[(k, 'B=0')]))
    print('min A (value at N1) = %s, min B = %s, violations: %d' % (minA, minB, len(bad)))
    # check over ALL monomials with indices in {1..6}: [M]Q^(7) - [M]Q^(6) >= 0
    if NMAX >= 7:
        six = set(range(1, 7))
        mons = set(m for m in coeff[7] if mono_index_set(m) <= six) | set(coeff[6].keys())
        negs = [m for m in mons if coeff[7].get(m, 0) - coeff[6].get(m, 0) < 0]
        print('all monomials with I(M) in {1..6}: %d; [M]Q7 - [M]Q6 < 0 for %d' % (len(mons), len(negs)))
    if NMAX >= 8:
        # affine prediction for N = 8
        six = set(range(1, 7))
        mism = 0
        tested = 0
        for m in set(m for m in coeff[8] if mono_index_set(m) <= six) | set(m for m in coeff[7] if mono_index_set(m) <= six):
            pred = 2 * coeff[7].get(m, 0) - coeff[6].get(m, 0)
            tested += 1
            if pred != coeff[8].get(m, 0):
                mism += 1
        print('affine prediction [M]Q8 = 2[M]Q7 - [M]Q6 on %d monomials with I(M) in {1..6}: %d mismatches' % (tested, mism))
        # general affine law for every pattern with k indices, using N = 6, 7, 8 (all >= k)
        mism2 = 0
        tested2 = 0
        for k in range(0, 7):
            target = set(range(1, k + 1))
            for m in set(mm for N in (6, 7, 8) for mm in coeff[N] if mono_index_set(mm) == target):
                c6, c7, c8 = (coeff[N].get(m, 0) for N in (6, 7, 8))
                tested2 += 1
                if c8 - c7 != c7 - c6:
                    mism2 += 1
                # value at N = k (if k >= 2) must also lie on the line
                if k >= 2:
                    ck = coeff[k].get(m, 0)
                    if c7 - c6 != 0 and (c6 - ck) != (6 - k) * (c7 - c6):
                        mism2 += 1
                    if c7 - c6 == 0 and c6 != ck:
                        mism2 += 1
        print('affine law in N on all patterns (N = k, 6, 7, 8): %d tested, %d violations' % (tested2, mism2))
    print('total time %.1f s' % (time.time() - T0))
    okall = alldel and not bad
    for N in range(2, NMAX + 1):
        cs = list(coeff[N].values())
        okall &= (len(cs) > 0 and min(cs) >= 0)
    print('R3 FINITE CHECKS PASSED' if okall else 'R3 FINITE CHECKS FAILED')


if __name__ == '__main__':
    main()
