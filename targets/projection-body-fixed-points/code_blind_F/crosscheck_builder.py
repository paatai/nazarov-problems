"""Cross-check my flint builder (polysys.py) against the fifth-pass blind builder (code_blind_E/system_E.py, sympy).

N = 2, 3, 4: full symbolic comparison (theta and masses symbolic): identical monomial dictionaries required.
N = 5..8: comparison at random integer points (all variables, thetas and masses random integers in [-50, 50]).
"""
import sys, random, os
import sympy as sp
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'code_blind_E'))
import system_E as SE
from polysys import System, key_name

random.seed(20261210)


def my_eqname(k):
    if k[0] in ('At0', 'D0'):
        return k[0]
    if k[0] == 'L0':
        return 'L0_%d' % k[1]
    return '%s%d' % (k[0], k[1])


def symbolic_compare(N):
    sysF = System(N, masses=True)
    P = sysF.residuals()
    names, V = SE.make_vars(N, with_masses=True)
    theta = {(l, m): sp.Symbol('t%d_%d' % (l, m)) for l in range(1, N + 1) for m in range(l + 1, N + 1)}
    masses = {'sq': V['sq'], **{l: V['s%d' % l] for l in range(1, N + 1)}}
    PE = SE.kappa_system(N, V, theta, masses)
    # generators in my order
    gens = []
    for k in sysF.keys:
        nm = key_name(k)
        gens.append(theta[(k[1], k[2])] if k[0] == 't' else V[nm])
    ok = True
    for k, p in P.items():
        dE = SE.to_dict(PE[my_eqname(k)], gens)
        dF = {tuple(int(e) for e in mon): int(c) for mon, c in zip(p.monoms(), p.coeffs())}
        if dE != dF:
            ok = False
            print('  MISMATCH', N, k, len(dE), len(dF))
    print('N=%d symbolic: %s (%d residuals, %d variables)' % (N, 'IDENTICAL' if ok else 'DIFFERENT', len(P), len(sysF.keys)))
    return ok


def point_compare(N, npts=3):
    sysF = System(N, masses=True)
    P = sysF.residuals()
    ok = True
    for _ in range(npts):
        val = {k: random.randint(-50, 50) for k in sysF.keys}
        args = [val[k] for k in sysF.keys]
        names, _V = SE.make_vars(N, with_masses=True)
        V = {key_name(k): val[k] for k in sysF.keys if k[0] != 't'}
        theta = {(k[1], k[2]): val[k] for k in sysF.keys if k[0] == 't'}
        masses = {'sq': val[('sq',)], **{l: val[('s', l)] for l in range(1, N + 1)}}
        PE = SE.kappa_system(N, V, theta, masses)
        for k, p in P.items():
            if int(p(*args)) != int(PE[my_eqname(k)]):
                ok = False
                print('  MISMATCH at point', N, k)
    print('N=%d at %d random integer points: %s' % (N, npts, 'IDENTICAL' if ok else 'DIFFERENT'))
    return ok


if __name__ == '__main__':
    allok = True
    for N in (2, 3, 4):
        allok &= symbolic_compare(N)
    for N in (5, 6, 7, 8):
        allok &= point_compare(N)
    print('ALL IDENTICAL' if allok else 'SOME DIFFERENCE')
