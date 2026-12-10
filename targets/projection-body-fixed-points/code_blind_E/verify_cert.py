"""Exact verification of a positivity certificate  sum_r lambda_r P_r = Q  with Q having nonnegative integer coefficients.

The polynomials P_r are rebuilt here from my own system (system_E.py); only the multipliers lambda_r are read from the JSON file.
Usage:  python3 verify_cert.py P4      (code_E/cert_P4.json; theta == 1, masses sq, s1, s2, s3 variables)
        python3 verify_cert.py P5u1    (code_E/cert_P5_slice_u1.json; theta from the file's 'theta', all masses 1)
"""
import json, sys, time
from fractions import Fraction
import sympy as sp
from system_E import make_vars, kappa_system, to_dict

HERE = '/workspace/targets/projection-body-fixed-points/'


def parse_coeff(c):
    if isinstance(c, int):
        return Fraction(c)
    if isinstance(c, str):
        return Fraction(c)
    if isinstance(c, list) and len(c) == 2:
        return Fraction(int(c[0]), int(c[1]))
    if isinstance(c, float):
        raise ValueError('floating coefficient in certificate: %r' % c)
    raise ValueError('unknown coefficient format %r' % (c,))


def build(which):
    if which == 'P4':
        cert = json.load(open(HERE + 'code_E/cert_P4.json'))
        N = 3
        names, V = make_vars(N, with_masses=True)
        theta = {(l, m): 1 for l in range(1, N + 1) for m in range(l + 1, N + 1)}
        masses = {'sq': V['sq'], **{l: V[f's{l}'] for l in range(1, N + 1)}}
    elif which == 'P5u1':
        cert = json.load(open(HERE + 'code_E/cert_P5_slice_u1.json'))
        N = cert['lines']
        names, V = make_vars(N, with_masses=False)
        T = cert['theta']
        theta = {(l, m): sp.Integer(T[l - 1][m - 1]) for l in range(1, N + 1) for m in range(l + 1, N + 1)}
        for l in range(N):
            for m in range(N):
                assert T[l][m] == T[m][l] and (T[l][m] > 0) == (l != m)
        masses = {'sq': 1, **{l: 1 for l in range(1, N + 1)}}
    else:
        raise SystemExit('unknown ' + which)
    return cert, N, names, V, theta, masses


def main(which):
    t0 = time.time()
    cert, N, names, V, theta, masses = build(which)
    print('description:', cert['description'])
    assert cert['variables'] == names, ('variable order differs', cert['variables'], names)
    gens = [V[n] for n in names]
    P = kappa_system(N, V, theta, masses)
    assert sorted(P) == sorted(cert['equations']), (sorted(P), sorted(cert['equations']))
    Pd = {r: to_dict(P[r], gens) for r in P}
    print('rebuilt %d polynomials P_r; terms per P_r:' % len(Pd), {r: len(Pd[r]) for r in cert['equations']})
    nv = len(names)
    Q = {}
    nmult = 0
    for r in cert['equations']:
        lam = cert['multipliers'][r]
        for mon, co in lam:
            assert len(mon) == nv
            assert all(isinstance(e, int) and not isinstance(e, bool) and e >= 0 for e in mon), ('bad exponent', r, mon)
            co = parse_coeff(co)
            nmult += 1
            mon = tuple(mon)
            for pm, pc in Pd[r].items():
                key = tuple(i + j for i, j in zip(mon, pm))
                Q[key] = Q.get(key, 0) + co * pc
    Q = {k: c for k, c in Q.items() if c != 0}
    assert all(e >= 0 for k in Q for e in k)
    print('all multipliers are polynomials (nonnegative integer exponents); multiplier degrees:',
          {r: max(sum(m) for m, _ in cert['multipliers'][r]) for r in cert['equations'] if cert['multipliers'][r]})
    coeffs = list(Q.values())
    neg = [c for c in coeffs if c < 0]
    nonint = [c for c in coeffs if Fraction(c).denominator != 1]
    print('multiplier terms: %d' % nmult)
    print('Q: %d terms; negative coefficients: %d; non-integer coefficients: %d' % (len(Q), len(neg), len(nonint)))
    if coeffs:
        print('min coefficient %s, max coefficient %s' % (min(coeffs), max(coeffs)))
    # degree structure
    degs = {}
    for k in Q:
        d = sum(k)
        degs[d] = degs.get(d, 0) + 1
    print('total degrees of Q (degree: #terms):', dict(sorted(degs.items())))
    if which == 'P4':
        im = [names.index(n) for n in ['sq', 's1', 's2', 's3']]
        bi = {}
        for k in Q:
            dm = sum(k[i] for i in im)
            db = sum(k) - dm
            bi[(db, dm)] = bi.get((db, dm), 0) + 1
        print('(body degree, mass degree) of Q terms:', dict(sorted(bi.items())))
    ok = len(Q) > 0 and not neg and not nonint
    # weighted gradings: E3-dilation weight and e3-dilation weight
    wE = {'k0': 0, 'a0': 2, 'd0': 2, 'z3': 0, 'sq': 0}
    wt = {'k0': 1, 'a0': 0, 'd0': 0, 'z3': 1, 'sq': 1}
    for l in range(1, N + 1):
        wE.update({f'k{l}': 1, f'x{l}': 1, f'y{l}': 1, f'a{l}': 1, f'w{l}': 1, f'v{l}': 0, f'e{l}': 1, f's{l}': 1})
        wt.update({f'k{l}': 0, f'x{l}': 0, f'y{l}': 0, f'a{l}': 1, f'w{l}': 0, f'v{l}': 1, f'e{l}': 1, f's{l}': 0})
    gr = {}
    for k in Q:
        g = (sum(e * wE[n] for e, n in zip(k, names)), sum(e * wt[n] for e, n in zip(k, names)))
        gr[g] = gr.get(g, 0) + 1
    print('(E3-weight, e3-weight) of Q terms:', dict(sorted(gr.items())))
    # Q at the all-ones point
    print('Q(1,...,1) =', sum(Q.values()))
    print('time %.1f s' % (time.time() - t0))
    print('CERTIFICATE VERIFIED' if ok else 'CERTIFICATE NOT VERIFIED')
    return ok, Q, Pd, cert


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else 'P4')
