"""Writer's checks for version 4 of the paper (section 4.10): the statements printed there about the weights of the
normalization lemma and about the uniform certificate cert_uniform.json.

Uses the hostile audit's modules hf_poly.py, hf_system.py and hf_verify.py (same directory); standard library otherwise.
Run from this directory:  python3 writer_checks_v4.py   (about one minute, one thread)

 (1) the weight table as printed: every residual, masses variables, is homogeneous of the printed weight (N = 2..6);
 (2) the certificate file: 143 entries, counts per residual type, degrees, |c| <= 1920, indices 1..3 only;
 (3) index bounds: residual monomials with the own index <= 4 (N = 11); entries with the own index <= 3, and <= 2 for
     At_0, D_0; products (multiplier monomial) x (residual monomial) <= 6 (N = 10);
 (4) the orbit convention: each distinct S_N-image once gives Q^(2) >= 0; once per injective relabelling gives negative
     coefficients at N = 2;
 (5) Q^(N), N = 2..9: coefficients >= 0, the coefficient of a monomial depends only on its compressed pattern and not on N
     (B_M = 0), nonzero values in [8, 12288], pattern counts n_k and #monomials = sum_k binom(N, k) n_k;
 (6) the closed diffuse multipliers lambda_D0 = -12 A_0, lambda_Dl = -12 A_l - 24 alpha_l, and the nonpositive multipliers
     of D_0, D_l and Lp_l (N = 2..8).
"""
import itertools
import time
from math import comb

import hf_poly as hp
import hf_system as hs
import hf_verify as hv

t00 = time.time()
ok_all = True


def report(name, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f'[{"PASS" if ok else "FAIL"}] {name}', flush=True)


def idx(keys):
    s = set()
    for k in keys:
        s |= hs.key_indices(k)
    return s


def pattern(pairs):
    """order-preserving compression of a monomial (list of (key, exp)) to the indices 1..k."""
    inv = sorted(idx(k for k, _ in pairs))
    f = {o: i + 1 for i, o in enumerate(inv)}
    return tuple(sorted((hs.relabel_key(k, f), e) for k, e in pairs)), len(inv)


# ------------------------------------------------------------------ (1) weights as printed in the paper
def wvar(key, N):
    z = [0] * N
    if key in (('sq',), ('k', 0), ('z', 3)):
        return (0, 1, tuple(z))
    if key in (('a', 0), ('d', 0)):
        return (2, 0, tuple(z))
    if key[0] == 't':
        z[key[1] - 1] -= 1
        z[key[2] - 1] -= 1
        return (0, 0, tuple(z))
    tab = {'v': (0, 1, 0), 's': (1, 0, 1), 'w': (1, 0, 1), 'k': (1, 0, -1), 'x': (1, 0, -1), 'y': (1, 0, -1),
           'a': (1, 1, 1), 'e': (1, 1, -1)}
    a1, a2, sg = tab[key[0]]
    z[key[1] - 1] += sg
    return (a1, a2, tuple(z))


RESW = {'C': (2, 1, 0), 'At0': (2, 2, 0), 'At': (3, 1, 1), 'L0': (1, 1, -1), 'Lp': (2, 0, 0), 'Le': (1, 1, -1),
        'D0': (2, 2, 0), 'D': (3, 1, -1)}


def wres(rk, N):
    a1, a2, sg = RESW[rk[0]]
    z = [0] * N
    if len(rk) == 2:
        z[rk[1] - 1] += sg
    return (a1, a2, tuple(z))


ok1 = True
for N in range(2, 7):
    ring, P = hs.poly_system(N, 'var')
    for rk, p in P.items():
        for m in p:
            tot = [0, 0, [0] * N]
            for k, e in ring.exps(m):
                w1, w2, wz = wvar(k, N)
                tot[0] += e * w1
                tot[1] += e * w2
                for i in range(N):
                    tot[2][i] += e * wz[i]
            if (tot[0], tot[1], tuple(tot[2])) != wres(rk, N):
                ok1 = False
report('(1) every residual (masses variables) is homogeneous of the weight printed in the paper, N = 2..6', ok1)

# ------------------------------------------------------------------ (2) the certificate file
cert, keys5, _ = hv.load_cert('cert_uniform.json')
entries = [(hs.from_F_res(r), tuple((keys5[i], ex) for i, ex in enumerate(vec) if ex), cf)
           for r, vec, cf in cert['orbit_multipliers']]
types, maxdeg, used = {}, {}, set()
for rk, items, cf in entries:
    types[rk[0]] = types.get(rk[0], 0) + 1
    maxdeg[rk[0]] = max(maxdeg.get(rk[0], 0), sum(e for _, e in items))
    used |= hs.key_indices(rk) | idx(k for k, _ in items)
cmax = max(abs(c) for _, _, c in entries)
print(f'    entries {len(entries)}; per type {types}; max multiplier degree per type {maxdeg}; |c| <= {cmax}; '
      f'indices used {sorted(used)}')
report('(2) 143 entries (C 23, At0 8, At 17, L0 36, Lp 25, Le 27, D0 3, D 4); degree <= 3, <= 1 for D0 and D; '
       '|c| <= 1920; only the indices 1, 2, 3',
       len(entries) == 143 and types == {'C': 23, 'At0': 8, 'At': 17, 'L0': 36, 'Lp': 25, 'Le': 27, 'D0': 3, 'D': 4}
       and max(maxdeg.values()) <= 3 and maxdeg['D0'] <= 1 and maxdeg['D'] <= 1 and cmax == 1920
       and used <= {1, 2, 3})

# ------------------------------------------------------------------ (3) index bounds
ring11, P11 = hs.poly_system(11, 'one')
mx_own = max(len(idx(k for k, _ in ring11.exps(m)) | hs.key_indices(rk)) for rk, p in P11.items() for m in p)
mx_res = max(len(idx(k for k, _ in ring11.exps(m))) for rk, p in P11.items() for m in p)
four = sorted({rk[0] for rk, p in P11.items() for m in p if len(idx(k for k, _ in ring11.exps(m))) == 4})
four_own = sorted({rk[0] for rk, p in P11.items() for m in p
                   if len(idx(k for k, _ in ring11.exps(m)) | hs.key_indices(rk)) == 4})
print(f'    N = 11: max indices of a residual monomial {mx_res} (types reaching 4: {four}); '
      f'with the own index {mx_own} (types reaching 4: {four_own})')
ent_k = {}
for rk, items, cf in entries:
    k = len(hs.key_indices(rk) | idx(k for k, _ in items))
    ent_k[rk[0]] = max(ent_k.get(rk[0], 0), k)
print(f'    max indices of an entry (own index and monomial) per type: {ent_k}')
ring10, P10 = hs.poly_system(10, 'one')
mxprod = 0
for rk, items, cf in entries:
    inv = sorted(hs.key_indices(rk) | idx(k for k, _ in items))
    f = {o: i + 1 for i, o in enumerate(inv)}
    rk2 = hs.relabel_key(rk, f)
    imu = idx(hs.relabel_key(k, f) for k, _ in items)
    for m in P10[rk2]:
        mxprod = max(mxprod, len(imu | idx(k for k, _ in ring10.exps(m))))
report(f'(3) residual monomials with the own index <= 4 (N = 11): {mx_own}; entries with the own index <= 3, '
       f'and <= 2 for At0, D0: {max(ent_k.values())}, {ent_k["At0"]}, {ent_k["D0"]}; '
       f'(multiplier monomial) x (residual monomial) <= 6 (N = 10): {mxprod}',
       mx_own <= 4 and max(ent_k.values()) <= 3 and ent_k['At0'] <= 2 and ent_k['D0'] <= 2 and mxprod <= 6)


# ------------------------------------------------------------------ (4) the orbit convention
def expand_all_maps(entries, N):
    mult = {}
    for rk, items, cf in entries:
        inv = sorted(hs.key_indices(rk) | idx(k for k, _ in items))
        if len(inv) > N:
            continue
        for tgt in itertools.permutations(range(1, N + 1), len(inv)):
            f = dict(zip(inv, tgt))
            r = hs.relabel_key(rk, f)
            mm = frozenset((hs.relabel_key(k, f), e) for k, e in items)
            d = mult.setdefault(r, {})
            d[mm] = d.get(mm, 0) + int(cf)
    return {r: {m: c for m, c in d.items() if c} for r, d in mult.items()}


ring2, P2 = hs.poly_system(2, 'one')
Qd, _ = hv.expand_own(ring2, P2, hv.expand_orbits(entries, 2))
Qa, _ = hv.expand_own(ring2, P2, expand_all_maps(entries, 2))
nega = sum(1 for c in Qa.values() if c < 0)
print(f'    N = 2: distinct images: {len(Qd)} monomials, min {min(Qd.values())}; '
      f'every injective relabelling: {nega} negative coefficients, min {min(Qa.values())}')
report('(4) orbit convention: distinct images give Q^(2) >= 0; counting every injective relabelling gives negative '
       'coefficients at N = 2', min(Qd.values()) > 0 and nega > 0)

# ------------------------------------------------------------------ (5) Q^(N), N = 2..9
NMAX = 9
pat = {}
nmono = {}
ok5 = True
for N in range(2, NMAX + 1):
    t0 = time.time()
    ring, P = hs.poly_system(N, 'one')
    mult = hv.expand_orbits(entries, N)
    Q, nterms = hv.expand_own(ring, P, mult)
    coeffs = list(Q.values())
    degs = sorted({ring.degree(m) for m in Q})
    local = {}
    for m, c in Q.items():
        pt, k = pattern(ring.exps(m))
        if pt in local and local[pt] != c:
            ok5 = False
        local[pt] = c
        pat.setdefault(pt, (k, {}))[1][N] = c
    nmono[N] = len(Q)
    mxi = max(pattern(ring.exps(m))[1] for m in Q)
    ok5 &= bool(Q) and min(coeffs) >= 0
    print(f'    N = {N}: multiplier terms {nterms}; Q: {len(Q)} monomials, coefficients in [{min(coeffs)}, {max(coeffs)}], '
          f'total degrees {degs[0]}..{degs[-1]}, max indices {mxi} ({time.time() - t0:.1f} s)', flush=True)
report(f'(5a) Q^(N) != 0 with nonnegative coefficients, and the coefficient of a monomial depends only on its '
       f'compressed pattern, N = 2..{NMAX}', ok5)
bad, low, nk = 0, None, {}
for pt, (k, vals) in pat.items():
    N1 = max(k, 2)
    seq = [vals.get(N, 0) for N in range(N1, NMAX + 1)]
    if len(set(seq)) != 1:
        bad += 1
    if seq[0]:
        low = seq[0] if low is None else min(low, seq[0])
        nk[k] = nk.get(k, 0) + 1
    if max(vals) and min(vals) < N1:
        bad += 1
hi = max(max(vals.values()) for _, vals in pat.values())
nks = tuple(nk.get(k, 0) for k in range(0, 7))
print(f'    patterns {len(pat)}; n_k = {nks}; patterns whose coefficient changes with N: {bad}; nonzero values in [{low}, {hi}]')
cnt = all(nmono[N] == sum(comb(N, k) * nks[k] for k in range(7)) for N in nmono)
report(f'(5b) B_M = 0 for all {len(pat)} patterns (coefficient independent of N from N = max(k, 2) to {NMAX}); '
       f'values in [8, 12288]; n_k = (3, 73, 332, 822, 1059, 630, 135); #monomials = sum_k binom(N, k) n_k, N = 2..{NMAX}',
       bad == 0 and low == 8 and hi == 12288 and len(pat) == 3054 and nks == (3, 73, 332, 822, 1059, 630, 135) and cnt)

# ------------------------------------------------------------------ (6) closed diffuse multipliers and signs
ok6 = True
for N in range(2, 9):
    mult = hv.expand_orbits(entries, N)
    expD0 = {frozenset({(('a', 0), 1)}): -12}
    for l in range(1, N + 1):
        expD0[frozenset({(('x', l), 1)})] = -48
        for m in range(l + 1, N + 1):
            expD0[frozenset({(('t', l, m), 1)})] = -48
    ok6 &= (mult.get(('D0',), {}) == expD0)
    for l in range(1, N + 1):
        expDl = {frozenset(): -72, frozenset({(('v', l), 1)}): -72, frozenset({(('w', l), 1)}): -48,
                 frozenset({(('a', l), 1)}): -12}
        ok6 &= (mult.get(('D', l), {}) == expDl)
    for rk, lam in mult.items():
        if rk[0] in ('D0', 'D', 'Lp'):
            ok6 &= all(c < 0 for c in lam.values())
report('(6) lambda_D0 = -12 A_0, lambda_Dl = -12 A_l - 24 alpha_l (masses 1); the multipliers of D_0, D_l, Lp_l have '
       'only negative coefficients, N = 2..8', ok6)

print('ALL WRITER CHECKS (VERSION 4) PASSED' if ok_all else 'SOME WRITER CHECK FAILED', f'({time.time() - t00:.0f} s)')
