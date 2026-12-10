"""Hostile audit F: independent exact verifier for the (P_n) certificates of constructor_F.md.

Imports nothing from code_F/, code_E/, code_D/ (own residuals: hf_system.py; own polynomials: hf_poly.py).

Usage:  python3 hf_verify.py CERT.json            (explicit or orbit-compressed certificate for cert['lines'] lines)
        python3 hf_verify.py CERT.json --N 7      (orbit certificate expanded for N lines, e.g. the uniform one)

Checks
  (A) own expansion of Q = sum_r lambda_r P_r (packed-integer monomials); Q != 0 and all coefficients >= 0;
  (B) second expansion with python-flint fmpz_mpoly, residuals rebuilt there; must equal (A);
  (C) sum_r lambda_r(pt) P_r(pt) == Q(pt) at random rational points, residuals evaluated directly as numbers.
Orbit form (constructor_F.md section 4): an entry (r, mu, c) adds c*sigma(mu) to the multiplier of sigma(r) for every
DISTINCT image (sigma(r), sigma(mu)), sigma an injective map of the indices involved in (r, mu) into {1..N}.
"""
import sys
import json
import time
import random
import itertools
from fractions import Fraction
import hf_poly as hp
import hf_system as hs


def load_cert(path):
    cert = json.load(open(path))
    vars_F = cert['variables']
    keys = [hs.from_F_var(nm) for nm in vars_F]
    masses = 'var' if ('sq',) in keys else 'one'
    return cert, keys, masses


def expand_orbits(entries, N):
    """entries: list of (residual key, tuple of (var key, exp), coefficient) -> dict residual key -> {frozenset: coeff}."""
    mult = {}
    for rk, items, cf in entries:
        inv = sorted(hs.key_indices(rk).union(*[hs.key_indices(k) for k, _ in items]))
        if len(inv) > N:
            continue
        images = set()
        for tgt in itertools.permutations(range(1, N + 1), len(inv)):
            f = dict(zip(inv, tgt))
            images.add((hs.relabel_key(rk, f), frozenset((hs.relabel_key(k, f), e) for k, e in items)))
        for rimg, mimg in images:
            d = mult.setdefault(rimg, {})
            d[mimg] = d.get(mimg, 0) + int(cf)
    return {r: {m: c for m, c in d.items() if c} for r, d in mult.items()}


def multipliers(cert, keys, N):
    """dict residual key -> {frozenset of (var key, exp): int}."""
    if 'orbit_multipliers' in cert:
        entries = []
        for rname, vec, cf in cert['orbit_multipliers']:
            items = tuple((keys[i], ex) for i, ex in enumerate(vec) if ex)
            entries.append((hs.from_F_res(rname), items, cf))
        return expand_orbits(entries, N)
    mult = {}
    for rname, terms in cert['multipliers'].items():
        d = {}
        for vec, cf in terms:
            m = frozenset((keys[i], ex) for i, ex in enumerate(vec) if ex)
            d[m] = d.get(m, 0) + int(cf)
        mult[hs.from_F_res(rname)] = {m: c for m, c in d.items() if c}
    return mult


def expand_own(ring, P, mult):
    Q = {}
    nterms = 0
    for rk, lam in mult.items():
        lp = {ring.mono_from_exps(m): c for m, c in lam.items()}
        nterms += len(lp)
        hp.addto(Q, hp.mul2(lp, P[rk]))
    return Q, nterms


class FlintAlg:
    def __init__(self, keys):
        import flint
        self.names = ['_'.join(str(p) for p in k) for k in keys]
        self.ctx = flint.fmpz_mpoly_ctx.get(tuple(self.names), 'lex')
        self.g = dict(zip(keys, self.ctx.gens()))
        self.keys = keys

    def var(self, key):
        return self.g[key]

    def const(self, c):
        return self.ctx.from_dict({(0,) * len(self.keys): c}) if c else self.ctx.from_dict({})

    def add(self, *ps):
        r = self.const(0)
        for p in ps:
            r = r + p
        return r

    def mul(self, *ps):
        r = self.const(1)
        for p in ps:
            r = r * p
        return r

    def sc(self, c, p):
        return c * p


def expand_flint(keys, masses, N, mult):
    fa = FlintAlg(keys)
    PB = hs.build(fa, N, masses)
    pos = {k: i for i, k in enumerate(keys)}
    QB = fa.const(0)
    for rk, lam in mult.items():
        d = {}
        for m, c in lam.items():
            ex = [0] * len(keys)
            for k, e in m:
                ex[pos[k]] += e
            d[tuple(ex)] = c
        QB = QB + fa.ctx.from_dict(d) * PB[rk]
    return {tuple(int(t) for t in m): int(c) for m, c in QB.to_dict().items()}


def check_points(ring, keys, masses, N, mult, Q, npts=6, seed=20261210):
    rng = random.Random(seed)
    ok = True
    for _ in range(npts):
        pt = {k: Fraction(rng.randint(-50, 50), rng.randint(1, 11)) for k in keys}
        PC = hs.build(hs.NumAlg(pt), N, masses)
        lhs = Fraction(0)
        for rk, lam in mult.items():
            lv = Fraction(0)
            for m, c in lam.items():
                t = Fraction(c)
                for k, e in m:
                    t *= pt[k] ** e
                lv += t
            lhs += lv * PC[rk]
        ok &= (lhs == hp.evaluate(ring, Q, pt))
    return ok


def verify(cert, keys, masses, N, flint_check=True, npts=6, quiet=False):
    t0 = time.time()
    allk = hs.all_keys(N, masses)
    ring = hp.Ring(allk)
    _, P = hs.poly_system(N, masses, ring)
    if 'orbit_multipliers' not in cert:
        assert sorted(keys) == sorted(allk), 'variable list of the certificate differs from the expected unknowns'
    else:
        assert set(keys) <= set(hs.all_keys(max(N, int(cert['lines'])), masses))
    mult = multipliers(cert, keys, N)
    assert set(mult) <= set(P), 'multiplier for an unknown residual'
    Q, nterms = expand_own(ring, P, mult)
    ring.check(Q)
    coeffs = list(Q.values())
    negs = [c for c in coeffs if c < 0]
    bydeg = {}
    for m in Q:
        dg = ring.degree(m)
        bydeg[dg] = bydeg.get(dg, 0) + 1
    res = dict(N=N, masses=masses, nterms=nterms, nmono=len(Q), nonzero=bool(Q), nneg=len(negs),
               cmin=min(coeffs) if coeffs else None, cmax=max(coeffs) if coeffs else None,
               bydeg=dict(sorted(bydeg.items())), ring=ring, Q=Q, P=P, mult=mult)
    if flint_check:
        QB = expand_flint(allk, masses, N, mult)
        QA = {}
        for m, c in Q.items():
            ex = [0] * len(allk)
            for k, e in ring.exps(m):
                ex[ring.pos[k]] = e
            QA[tuple(ex)] = c
        res['flint_equal'] = (QA == QB)
    else:
        res['flint_equal'] = None
    res['points_ok'] = check_points(ring, allk, masses, N, mult, Q, npts=npts) if npts else None
    res['verified'] = bool(Q) and not negs and res['points_ok'] is not False and res['flint_equal'] is not False
    res['time'] = time.time() - t0
    if not quiet:
        print(f"N = {N} lines, masses {masses}; residuals {len(P)}; multiplier terms {nterms}; "
              f"Q: {len(Q)} monomials, Q != 0: {bool(Q)}, negative coefficients: {len(negs)}, "
              f"min {res['cmin']}, max {res['cmax']}, by degree {res['bydeg']}")
        print(f"(B) flint expansion equals own expansion: {res['flint_equal']}; "
              f"(C) identity at {npts} random rational points (residuals evaluated as numbers): {res['points_ok']}")
        print('VERDICT:', 'VERIFIED (independent)' if res['verified'] else 'NOT VERIFIED', f"({res['time']:.1f} s)")
    return res


def main():
    path = sys.argv[1]
    cert, keys, masses = load_cert(path)
    N = int(cert['lines'])
    if '--N' in sys.argv:
        N = int(sys.argv[sys.argv.index('--N') + 1])
    print('file:', path, '|', cert.get('description', ''))
    verify(cert, keys, masses, N)


if __name__ == '__main__':
    main()
