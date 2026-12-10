"""Stand-alone exact verifier for the (P_n) certificates of constructor_F.md (imports nothing from the project).

Usage: python3 verify_F.py CERT_JSON
       python3 verify_F.py --dump N           (print the residuals as JSON, masses and thetas variables; for cross-checks)

The residuals of the (P_n) matching system (constructor_E.md, section 1.2; N = n - 1 atoms p_l on E_3) are rebuilt from the
formulas below with the parameters theta_lm = |p_l x p_m| as INDEPENDENT variables t_lm (l < m) and the masses sq, s_l as
variables (a mass absent from the certificate's variable list is the constant 1).  Polynomials are dicts
{frozenset of (variable, exponent) pairs: int}.  The verifier reads the multipliers lambda_r (lists of [exponent vector over
"variables", integer]), expands Q = sum_r lambda_r P_r exactly, and checks that Q != 0 and every coefficient of Q is >= 0.
Then at every point with all variables > 0, Q > 0, so the residuals cannot vanish simultaneously.
Prints VERIFIED on success.
"""
import sys
import json
import random

DUMP = sys.argv[1] == '--dump'
if DUMP:
    N = int(sys.argv[2])
    cert = None
    PRESENT = None
else:
    cert = json.load(open(sys.argv[1]))
    N = int(cert['lines'])
    PRESENT = set(cert['variables'])


def mono(*pairs):
    d = {}
    for v, e in pairs:
        if e:
            d[v] = d.get(v, 0) + e
    return frozenset(d.items())


ONE = frozenset()


def mmul(m1, m2):
    d = dict(m1)
    for v, e in m2:
        d[v] = d.get(v, 0) + e
    return frozenset(d.items())


def add(*ps):
    r = {}
    for p in ps:
        for m, c in p.items():
            r[m] = r.get(m, 0) + c
    return {m: c for m, c in r.items() if c}


def mul(*ps):
    r = {ONE: 1}
    for p in ps:
        out = {}
        for m1, c1 in r.items():
            for m2, c2 in p.items():
                m = mmul(m1, m2)
                out[m] = out.get(m, 0) + c1 * c2
        r = {m: c for m, c in out.items() if c}
    return r


def sc(c, p):
    return {m: c * v for m, v in p.items()} if c else {}


def neg(p):
    return sc(-1, p)


def V(name):
    if PRESENT is not None and name not in PRESENT:
        assert name == 'sq' or (name[0] == 's' and name[1:].isdigit()), f'missing variable {name}'
        return {ONE: 1}
    return {mono((name, 1)): 1}


def SUM(ps):
    return add(*ps) if ps else {}


L = list(range(1, N + 1))
oth = {l: [m for m in L if m != l] for l in L}
pairs = [(l, m) for l in L for m in L if l < m]
t = {}
for l, m in pairs:
    t[(l, m)] = t[(m, l)] = V(f't{l}{m}')
k0, a0, d0, z3, sq = V('k0'), V('a0'), V('d0'), V('z3'), V('sq')
k = {l: V(f'k{l}') for l in L}
x = {l: V(f'x{l}') for l in L}
y = {l: V(f'y{l}') for l in L}
a = {l: V(f'a{l}') for l in L}
w = {l: V(f'w{l}') for l in L}
v = {l: V(f'v{l}') for l in L}
e = {l: V(f'e{l}') for l in L}
s = {l: V(f's{l}') for l in L}

# Geometry of K (constructor_E.md 1.2): face areas, support values, projections.
zeta0 = add(a0, d0)                                                       # |(Z + C_0)|E_3|
zeta = {l: add(SUM([mul(t[(l, m)], a[m]) for m in oth[l]]), e[l]) for l in L}   # |N_l|
eta = {l: add(z3, SUM([v[m] for m in oth[l]])) for l in L}               # h_{N_l}(e_3)
xi = {l: add(y[l], SUM([mul(t[(l, m)], w[m]) for m in oth[l]])) for l in L}     # h_{N_l}(J p_l)
A0 = add(a0, sc(4, SUM([mul(s[l], x[l]) for l in L])), sc(4, SUM([mul(t[(l, m)], s[l], s[m]) for l, m in pairs])))
A = {l: add(a[l], sc(4, mul(sq, w[l])), sc(4, mul(s[l], v[l])), sc(4, mul(sq, s[l]))) for l in L}
H0 = add(z3, SUM([v[l] for l in L]), sq)
H = {l: add(y[l], x[l], SUM([mul(t[(l, m)], add(w[m], s[m])) for m in oth[l]])) for l in L}
sig0 = add(k0, sc(4, H0))
sig = {l: add(k[l], sc(4, H[l])) for l in L}
c0 = sc(4, mul(A0, sig0))
c = {l: sc(4, mul(A[l], sig[l])) for l in L}
alpha = {l: add(sq, v[l]) for l in L}
beta = {l: add(x[l], SUM([mul(t[(l, m)], s[m]) for m in oth[l]])) for l in L}
Shad = {l: add(zeta[l], sc(4, mul(alpha[l], xi[l])), sc(4, mul(beta[l], eta[l])), sc(4, mul(alpha[l], beta[l]))) for l in L}
hW3 = add(d0, sc(4, SUM([mul(w[m], add(y[m], x[m])) for m in L])), sc(4, SUM([mul(t[(l, m)], w[l], w[m]) for l, m in pairs])))

P = {}
for l in L:                                       # (C_l)  A_0 sigma_0 = A_l sigma_l
    P[f'C{l}'] = add(mul(A0, sig0), neg(mul(A[l], sig[l])))
P['At0'] = add(mul(c0, sq), neg(add(sc(16, mul(sq, sq, zeta0)),            # (At_0)
                                    sc(16, mul(sq, SUM([mul(A[l], add(y[l], x[l])) for l in L]))),
                                    sc(4, SUM([mul(t[(l, m)], A[l], A[m]) for l, m in pairs])))))
for l in L:                                       # (At_l)
    P[f'At{l}'] = add(mul(c[l], s[l]), neg(add(sc(16, mul(s[l], s[l], zeta[l])),
                                               sc(16, mul(s[l], add(mul(A0, eta[l]), mul(A[l], xi[l])))),
                                               sc(4, mul(A0, A[l])))))
for l in L:                                       # (L^0_l)
    P[f'L0_{l}'] = add(mul(sig0, x[l]), neg(Shad[l]),
                       SUM([mul(t[(l, m)], add(A[m], sc(4, mul(s[m], eta[m])))) for m in oth[l]]))
for l in L:                                       # (L^p_l)
    P[f'Lp{l}'] = add(mul(sig[l], w[l]), neg(hW3), neg(sc(4, SUM([mul(s[m], xi[m]) for m in oth[l]]))))
for l in L:                                       # (L^e_l)
    P[f'Le{l}'] = add(mul(sig[l], v[l]), neg(Shad[l]), SUM([mul(t[(l, m)], A[m]) for m in oth[l]]),
                      sc(4, mul(sq, add(y[l], x[l]))))
P['D0'] = add(mul(c0, z3), neg(mul(sig0, sig0, a0)), neg(sc(16, mul(sig0, SUM([mul(s[m], eta[m], x[m]) for m in L])))),
              neg(sc(64, SUM([mul(t[(l, m)], s[l], s[m], eta[l], eta[m]) for l, m in pairs]))),
              sc(16, mul(sq, sq, zeta0)))                                  # (D_0)
for l in L:                                       # (D_l)
    gam = sc(4, mul(sq, add(y[l], x[l])))
    dlt = sc(4, mul(s[l], xi[l]))
    P[f'D{l}'] = add(mul(c[l], y[l]), neg(mul(sig[l], sig[l], a[l])),
                     neg(sc(4, mul(sig[l], add(mul(gam, w[l]), mul(dlt, v[l]))))), neg(sc(4, mul(gam, dlt))),
                     sc(16, SUM([mul(t[(m, l)], s[m], s[m], zeta[m]) for m in oth[l]])))

if DUMP:
    print(json.dumps({n: [[sorted(m), cf] for m, cf in p.items()] for n, p in P.items()}))
    sys.exit(0)

VARS = cert['variables']
assert sorted(P) == sorted(cert['equations']), 'equation names differ'


def from_vec(vec):
    return mono(*[(VARS[i], ex) for i, ex in enumerate(vec) if ex])


def relabel_name(nm, f):
    """Image of a variable or residual name under the index map f (dict old index -> new index, 1-based)."""
    if nm in ('k0', 'a0', 'd0', 'z3', 'sq', 'At0', 'D0'):
        return nm
    if nm[0] == 't' and len(nm) == 3:
        l, m = sorted((f[int(nm[1])], f[int(nm[2])]))
        return f't{l}{m}'
    return nm[:-1] + str(f[int(nm[-1])])


if 'orbit_multipliers' in cert:
    # compressed form: [residual, exponent vector, c]; every image of (residual, monomial) under the permutations of the
    # indices 1..N carries the coefficient c (images counted once).
    import itertools
    expanded = {n: {} for n in P}
    for rname, vec, cf in cert['orbit_multipliers']:
        items = [(VARS[i], ex) for i, ex in enumerate(vec) if ex]
        names_inv = [rname] + [nm for nm, _ in items]
        inv = sorted({int(nm[-1]) for nm in names_inv if nm not in ('k0', 'a0', 'd0', 'z3', 'sq', 'At0', 'D0')
                      and not (nm[0] == 't' and len(nm) == 3)} |
                     {int(ch) for nm in names_inv if nm[0] == 't' and len(nm) == 3 for ch in nm[1:]})
        images = set()
        for tgt in itertools.permutations(L, len(inv)):
            f = dict(zip(inv, tgt))
            images.add((relabel_name(rname, f), mono(*[(relabel_name(nm, f), ex) for nm, ex in items])))
        for rn, mm in images:
            d = expanded[rn]
            d[mm] = d.get(mm, 0) + int(cf)
    MULT = {n: {m: c for m, c in d.items() if c} for n, d in expanded.items()}
else:
    MULT = {}
    for name, terms in cert['multipliers'].items():
        lam = {}
        for vec, cf in terms:
            mm = from_vec(vec)
            lam[mm] = lam.get(mm, 0) + int(cf)
        MULT[name] = lam


Q = {}
nterms = 0
for name, lam in MULT.items():
    nterms += len(lam)
    Q = add(Q, mul(lam, P[name]))
coeffs = list(Q.values())
negs = [cf for cf in coeffs if cf < 0]
bydeg = {}
for m in Q:
    dg = sum(ex for _, ex in m)
    bydeg[dg] = bydeg.get(dg, 0) + 1
print(cert.get('description', ''))
print(f'lines on E_3: {N}; variables: {len(VARS)}; equations: {len(P)}; multiplier terms: {nterms}')
print(f'Q: {len(coeffs)} monomials, Q != 0: {bool(coeffs)}, all coefficients integers >= 0: {not negs}; '
      f'min {min(coeffs) if coeffs else None}, max {max(coeffs) if coeffs else None}; by degree {dict(sorted(bydeg.items()))}')
# independent sanity check of the expansion: evaluate the identity at random integer points
rng = random.Random(11)
ok_eval = True
for _ in range(5):
    pt = {nm: rng.randint(-7, 7) for nm in VARS}

    def ev(p):
        tot = 0
        for m, cf in p.items():
            term = cf
            for vv, ex in m:
                term *= pt[vv] ** ex
            tot += term
        return tot
    lhs = 0
    for name, lam in MULT.items():
        lhs += ev(lam) * ev(P[name])
    ok_eval &= (lhs == ev(Q))
print('identity re-checked at 5 random integer points:', ok_eval)
print('VERIFIED' if (coeffs and not negs and ok_eval) else 'NOT VERIFIED')
import os  # noqa: E402
if os.environ.get('DUMPQ'):
    json.dump([[sorted(m), cf] for m, cf in Q.items()], open(os.environ['DUMPQ'], 'w'), separators=(',', ':'))
