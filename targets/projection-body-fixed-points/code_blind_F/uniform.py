"""R3: my own expansion of the S_N-orbit multipliers of code_F/cert_uniform.json (DATA only) and the polynomials
Q^(N) = sum_r lambda_r^(N) P_r^(N) (masses = 1, t_lm free), with P_r^(N) from my builder polysys.py.

Orbit convention (tested): a representative (r, m, c) involving the index set J (equation index of r together with the
indices of the variables of m) stands for the S_N-orbit {(phi r, phi m) : phi : J -> {1..N} injective}; every DISTINCT
element of the orbit receives the coefficient c ('distinct').  The alternative 'all' (sum over all injective phi, i.e. c times
the size of the stabilizer) is also implemented for the convention test.
"""
import json, os, sys, time
from itertools import permutations
sys.path.insert(0, os.path.dirname(__file__))
from polysys import System, parse_var, parse_eq

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, '..', 'code_F', 'cert_uniform.json')


def load_reps():
    d = json.load(open(CERT))
    vars5 = [parse_var(v) for v in d['variables']]
    reps = []
    for eq, ev, c in d['orbit_multipliers']:
        assert isinstance(c, int)
        assert len(ev) == len(vars5) and all(isinstance(x, int) and x >= 0 for x in ev)
        r = parse_eq(eq)
        mono = tuple(sorted((vars5[i], x) for i, x in enumerate(ev) if x))
        reps.append((r, mono, c))
    return reps


def rep_indices(r, mono):
    J = set(r[1:])
    for k, x in mono:
        J |= set(k[1:])
    return sorted(J)


def apply_map(r, mono, mp):
    rr = (r[0],) + tuple(mp[i] for i in r[1:])
    mm = []
    for k, x in mono:
        if k[0] == 't':
            a, b = sorted((mp[k[1]], mp[k[2]]))
            mm.append((('t', a, b), x))
        else:
            mm.append(((k[0],) + tuple(mp[i] for i in k[1:]), x))
    return rr, tuple(sorted(mm))


def expand_orbits(reps, N, convention='distinct'):
    """returns dict r -> {mono(tuple of (key, exp)): coeff}"""
    out = {}
    seen_global = {}
    for idx, (r, mono, c) in enumerate(reps):
        J = rep_indices(r, mono)
        if len(J) > N:
            continue
        images = {}
        for img in permutations(range(1, N + 1), len(J)):
            mp = dict(zip(J, img))
            key = apply_map(r, mono, mp)
            images[key] = images.get(key, 0) + 1
        for (rr, mm), mult in images.items():
            assert (rr, mm) not in seen_global, 'two representatives share an orbit element'
            seen_global[(rr, mm)] = idx
            coef = c if convention == 'distinct' else c * mult
            out.setdefault(rr, {})
            out[rr][mm] = out[rr].get(mm, 0) + coef
    return out


def build_Q(N, reps, convention='distinct', S=None, P=None):
    if S is None:
        S = System(N, masses=False)
        P = S.residuals()
    mult = expand_orbits(reps, N, convention)
    lam = {}
    nterms = 0
    for r, dd in mult.items():
        assert r in P, r
        poly_d = {}
        for mm, c in dd.items():
            ev = [0] * len(S.keys)
            for k, x in mm:
                ev[S.index[k]] += x
            poly_d[tuple(ev)] = poly_d.get(tuple(ev), 0) + c
            nterms += 1
        lam[r] = S.ctx.from_dict(poly_d)
    Q = S.zero
    for r, l in lam.items():
        Q += l * P[r]
    return S, P, lam, Q, nterms


if __name__ == '__main__':
    reps = load_reps()
    for N in (2, 3, 4, 5):
        for conv in ('distinct', 'all'):
            t0 = time.time()
            S, P, lam, Q, nt = build_Q(N, reps, conv)
            cs = [int(c) for c in Q.coeffs()]
            print('N=%d convention=%-8s multiplier terms %6d  Q monomials %7d  min %s  negatives %d  (%.1f s)' % (
                N, conv, nt, len(cs), min(cs) if cs else None, sum(1 for c in cs if c < 0), time.time() - t0))
