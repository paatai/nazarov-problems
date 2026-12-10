"""R2: verify code_F/cert_P5_free_homog.json (DATA only) against MY polynomials (polysys.py), N = 4 lines, theta_lm and masses variables.

Checks: variable / equation names map onto my keys; all exponents nonnegative integers; all coefficients integers;
Q = sum_r lambda_r P_r expanded exactly (flint fmpz_mpoly); every coefficient of Q >= 0 and Q != 0.
Independent re-check: Q(X) == sum_r lambda_r(X) P_r(X) at random integer points, with P_r(X) evaluated by the
fifth-pass blind builder (code_blind_E/system_E.py, plain integer arithmetic) instead of my flint polynomials.
Also reports the multidegrees of Q under the Z^(2+N) grading (Lambda, T, rho_1..rho_N).
"""
import json, sys, os, random, time
from collections import Counter
sys.path.insert(0, os.path.dirname(__file__))
from polysys import System, parse_var, parse_eq, key_name
from grading import weight_of_key, check_homogeneous

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, '..', 'code_F', 'cert_P5_free_homog.json')


def main():
    t0 = time.time()
    d = json.load(open(CERT))
    N = d['lines']
    assert N == 4
    S = System(N, masses=True)
    P = S.residuals()
    cvars = [parse_var(v) for v in d['variables']]
    assert sorted(cvars) == sorted(S.keys), 'variable sets differ'
    perm = [S.index[k] for k in cvars]
    eqs = [parse_eq(e) for e in d['equations']]
    assert sorted(eqs) == sorted(P.keys()), 'equation sets differ'
    nterms = 0
    lam = {}
    for ename, terms in d['multipliers'].items():
        r = parse_eq(ename)
        dd = {}
        for ev, c in terms:
            assert isinstance(c, int), 'non-integer coefficient'
            assert all(isinstance(x, int) and x >= 0 for x in ev) and len(ev) == len(cvars)
            my = [0] * len(S.keys)
            for i, x in enumerate(ev):
                my[perm[i]] += x
            dd[tuple(my)] = dd.get(tuple(my), 0) + c
            nterms += 1
        lam[r] = S.ctx.from_dict(dd) if dd else S.zero
    for r in P:
        lam.setdefault(r, S.zero)
    Q = S.zero
    for r in P:
        if not lam[r].is_zero():
            Q += lam[r] * P[r]
    coeffs = [int(c) for c in Q.coeffs()]
    mons = Q.monoms()
    print('certificate:', d['description'])
    print('multiplier terms: %d; equations with nonzero multiplier: %d of %d' % (
        nterms, sum(1 for r in P if not lam[r].is_zero()), len(P)))
    print('unused equations:', sorted(key_name(r) if len(r) > 1 else r[0] for r in P if lam[r].is_zero()))
    print('Q: %d monomials; min coefficient %d; max coefficient %d; negative coefficients: %d' % (
        len(coeffs), min(coeffs), max(coeffs), sum(1 for c in coeffs if c < 0)))
    print('Q total degrees:', dict(sorted(Counter(sum(m) for m in mons).items())))
    # multidegree of Q under the grading
    wts = Counter()
    for m in mons:
        w = [0] * (2 + N)
        for i, ex in enumerate(m):
            if ex:
                wk = weight_of_key(S.keys[i], N)
                for j in range(2 + N):
                    w[j] += ex * wk[j]
        wts[tuple(w)] += 1
    print('Q multidegrees (Lambda, T, rho_1..rho_4):', dict(wts))
    # sign pattern of multipliers per family
    fam = {}
    for r in P:
        if lam[r].is_zero():
            continue
        cs = [int(c) for c in lam[r].coeffs()]
        f = r[0]
        fam.setdefault(f, [0, 0])
        fam[f][0] += sum(1 for c in cs if c > 0)
        fam[f][1] += sum(1 for c in cs if c < 0)
    print('multiplier sign counts per family (pos, neg):', fam)
    # residual homogeneity
    print('residuals multi-homogeneous:', check_homogeneous(S, P))
    # independent point check with the fifth-pass builder
    sys.path.insert(0, os.path.join(HERE, '..', 'code_blind_E'))
    import system_E as SE
    random.seed(7)
    okp = True
    for _ in range(4):
        val = {k: random.randint(-30, 30) for k in S.keys}
        args = [val[k] for k in S.keys]
        V = {key_name(k): val[k] for k in S.keys if k[0] != 't'}
        theta = {(k[1], k[2]): val[k] for k in S.keys if k[0] == 't'}
        masses = {'sq': val[('sq',)], **{l: val[('s', l)] for l in range(1, N + 1)}}
        PE = SE.kappa_system(N, V, theta, masses)
        lhs = 0
        for r in P:
            nm = r[0] if len(r) == 1 else ('L0_%d' % r[1] if r[0] == 'L0' else '%s%d' % r)
            lhs += int(lam[r](*args)) * int(PE[nm])
        okp &= (lhs == int(Q(*args)))
    print('identity re-checked at 4 random integer points with the independent builder:', okp)
    ok = (min(coeffs) >= 0) and len(coeffs) > 0 and okp
    print('time %.1f s' % (time.time() - t0))
    print('R2 CERTIFICATE VERIFIED' if ok else 'R2 CERTIFICATE NOT VERIFIED')


if __name__ == '__main__':
    main()
