"""Stand-alone exact verifier for the (P_n) certificates of constructor_E.md.

Usage: python3 verify_cert.py CERT_JSON
       python3 verify_cert.py --dump [N] [THETA_JSON]     (prints the residuals as JSON, for cross-checks)

It rebuilds the residuals of the (P_n) matching system (constructor_E.md, sections 1 and 5; N = n - 1 atoms p_l on
E_3, rescaled parameters Theta_lm) from the formulas below, with exact integer arithmetic on sparse polynomials (no
imports from other files of the project), reads the multipliers lambda_r from CERT_JSON, expands
Q = sum_r lambda_r P_r exactly and checks that every coefficient of Q is >= 0 and Q != 0.
CERT_JSON fields: "variables", "equations", "multipliers"; optional "lines" (N, default 3) and "theta" (N x N, default
all ones; an entry is an integer or a list of [power, coefficient] pairs of a polynomial in the variable named by
"theta_variable", which is then one of the variables).  Masses sq, s1..sN absent from "variables" are the constant 1.
Prints VERIFIED on success.
"""
import sys
import json
import random

if sys.argv[1] == '--dump':
    cert = None
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    THETA = json.loads(sys.argv[3]) if len(sys.argv) > 3 else None
    TVAR = None
    VARS = (['k0'] + [f'k{l+1}' for l in range(N)] + ['a0', 'd0'] + [f'x{l+1}' for l in range(N)]
            + [f'y{l+1}' for l in range(N)] + ['z3'] + [f'{b}{l+1}' for b in 'awve' for l in range(N)]
            + ['sq'] + [f's{l+1}' for l in range(N)])
else:
    cert = json.load(open(sys.argv[1]))
    VARS = cert['variables']
    N = int(cert.get('lines', 3))
    THETA = cert.get('theta')
    TVAR = cert.get('theta_variable')
NV = len(VARS)
IDX = {v: i for i, v in enumerate(VARS)}
MASSES = ['sq'] + [f's{l+1}' for l in range(N)]


class Poly:
    __slots__ = ('t',)

    def __init__(self, t=None):
        self.t = {} if t is None else t

    @staticmethod
    def const(c):
        return Poly({(0,) * NV: c} if c else {})

    @staticmethod
    def var(name):
        if name not in IDX:            # masses fixed to 1 on a slice
            assert name in MASSES, name
            return Poly.const(1)
        e = [0] * NV
        e[IDX[name]] = 1
        return Poly({tuple(e): 1})

    def __add__(self, o):
        o = o if isinstance(o, Poly) else Poly.const(o)
        r = dict(self.t)
        for m, c in o.t.items():
            v = r.get(m, 0) + c
            if v:
                r[m] = v
            else:
                r.pop(m, None)
        return Poly(r)

    __radd__ = __add__

    def __neg__(self):
        return Poly({m: -c for m, c in self.t.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Poly) else Poly.const(o)))

    def __rsub__(self, o):
        return Poly.const(o) - self

    def __mul__(self, o):
        if not isinstance(o, Poly):
            return Poly({m: c * o for m, c in self.t.items()} if o else {})
        r = {}
        for m1, c1 in self.t.items():
            for m2, c2 in o.t.items():
                m = tuple(a + b for a, b in zip(m1, m2))
                r[m] = r.get(m, 0) + c1 * c2
        return Poly({m: c for m, c in r.items() if c})

    __rmul__ = __mul__


def S(xs):
    out = Poly()
    for x in xs:
        out = out + x
    return out


def theta_entry(ent):
    if isinstance(ent, int):
        return Poly.const(ent)
    assert TVAR is not None and TVAR in IDX
    out = Poly()
    for pw, cf in ent:
        e = [0] * NV
        e[IDX[TVAR]] = int(pw)
        out = out + Poly({tuple(e): int(cf)})
    return out


L = range(N)
if THETA is None:
    T = [[Poly.const(1) for m in L] for l in L]
else:
    assert len(THETA) == N and all(len(row) == N for row in THETA)
    T = [[theta_entry(THETA[l][m]) for m in L] for l in L]
    assert all(T[l][m].t == T[m][l].t for l in L for m in L), 'theta must be symmetric'
X = Poly.var
k0, a0, d0, z3, sq = X('k0'), X('a0'), X('d0'), X('z3'), X('sq')
k = [X(f'k{l+1}') for l in L]
x = [X(f'x{l+1}') for l in L]
y = [X(f'y{l+1}') for l in L]
a = [X(f'a{l+1}') for l in L]
w = [X(f'w{l+1}') for l in L]
v = [X(f'v{l+1}') for l in L]
e = [X(f'e{l+1}') for l in L]
s = [X(f's{l+1}') for l in L]
oth = lambda l: [m for m in L if m != l]  # noqa: E731
pairs = [(l, m) for l in L for m in L if l < m]

# geometry of K
zeta0 = a0 + d0
zeta = [S(T[l][m] * a[m] for m in oth(l)) + e[l] for l in L]
eta = [z3 + S(v[m] for m in oth(l)) for l in L]
xi = [y[l] + S(T[l][m] * w[m] for m in oth(l)) for l in L]
A0 = a0 + 4 * S(s[l] * x[l] for l in L) + 4 * S(T[l][m] * s[l] * s[m] for l, m in pairs)
A = [a[l] + 4 * sq * w[l] + 4 * s[l] * v[l] + 4 * sq * s[l] for l in L]
H0 = z3 + S(v) + sq
H = [y[l] + x[l] + S(T[l][m] * (w[m] + s[m]) for m in oth(l)) for l in L]
sg0 = k0 + 4 * H0
sg = [k[l] + 4 * H[l] for l in L]
c0 = 4 * A0 * sg0
c = [4 * A[l] * sg[l] for l in L]
al = [sq + v[l] for l in L]
be = [x[l] + S(T[l][m] * s[m] for m in oth(l)) for l in L]
Sh = [zeta[l] + 4 * al[l] * xi[l] + 4 * be[l] * eta[l] + 4 * al[l] * be[l] for l in L]
hW3 = d0 + 4 * S(w[m] * (y[m] + x[m]) for m in L) + 4 * S(T[l][m] * w[l] * w[m] for l, m in pairs)

P = {}
for l in L:
    P[f'C{l+1}'] = A0 * sg0 - A[l] * sg[l]
P['At0'] = c0 * sq - (16 * sq * sq * zeta0 + 16 * sq * S(A[l] * (y[l] + x[l]) for l in L)
                      + 4 * S(T[l][m] * A[l] * A[m] for l, m in pairs))
for l in L:
    P[f'At{l+1}'] = c[l] * s[l] - (16 * s[l] * s[l] * zeta[l] + 16 * s[l] * (A0 * eta[l] + A[l] * xi[l]) + 4 * A0 * A[l])
for l in L:
    P[f'L0_{l+1}'] = sg0 * x[l] - (Sh[l] - S(T[l][m] * (A[m] + 4 * s[m] * eta[m]) for m in oth(l)))
for l in L:
    P[f'Lp{l+1}'] = sg[l] * w[l] - (hW3 + 4 * S(s[m] * xi[m] for m in oth(l)))
for l in L:
    P[f'Le{l+1}'] = sg[l] * v[l] - (Sh[l] - S(T[l][m] * A[m] for m in oth(l)) - 4 * sq * (y[l] + x[l]))
P['D0'] = c0 * z3 - (sg0 * sg0 * a0 + 16 * sg0 * S(s[m] * eta[m] * x[m] for m in L)
                     + 64 * S(T[l][m] * s[l] * s[m] * eta[l] * eta[m] for l, m in pairs) - 16 * sq * sq * zeta0)
for l in L:
    gam = 4 * sq * (y[l] + x[l])
    dlt = 4 * s[l] * xi[l]
    P[f'D{l+1}'] = c[l] * y[l] - (sg[l] * sg[l] * a[l] + 4 * sg[l] * (gam * w[l] + dlt * v[l]) + 4 * gam * dlt
                                  - 16 * S(T[m][l] * s[m] * s[m] * zeta[m] for m in oth(l)))

if cert is None:
    print(json.dumps({'variables': VARS, 'residuals': {n: [[list(m), c] for m, c in p.t.items()] for n, p in P.items()}}))
    sys.exit(0)
assert sorted(P) == sorted(cert['equations']), 'equation names differ'
Q = Poly()
nmult = 0
for name, terms in cert['multipliers'].items():
    lam = Poly({tuple(m): int(cf) for m, cf in terms})
    nmult += len(terms)
    Q = Q + lam * P[name]
coeffs = list(Q.t.values())
neg = [cf for cf in coeffs if cf < 0]
degs = {}
for m in Q.t:
    degs[sum(m)] = degs.get(sum(m), 0) + 1
print(cert.get('description', ''))
print(f'lines on E_3: {N}; theta: {THETA if THETA is not None else "all 1"}')
print(f'variables: {NV}; multiplier terms: {nmult}')
print(f'Q: {len(coeffs)} monomials, all coefficients integers >= 0: {not neg}; '
      f'min {min(coeffs) if coeffs else None}, max {max(coeffs) if coeffs else None}; by degree {dict(sorted(degs.items()))}')
if 'Q_terms' in cert:
    stored = {tuple(m): int(cf) for m, cf in cert['Q_terms']}
    print('Q equals the stored list:', stored == Q.t)
# a random exact evaluation of the identity at integer points (sanity of the expansion code)
rng = random.Random(7)
ok_eval = True
for _ in range(3):
    pt = [rng.randint(-9, 9) for _ in range(NV)]

    def ev(p):
        tot = 0
        for m, cf in p.t.items():
            t = cf
            for vi, ex in enumerate(m):
                if ex:
                    t *= pt[vi] ** ex
            tot += t
        return tot
    lhs = sum(ev(Poly({tuple(m): int(cf) for m, cf in terms})) * ev(P[n]) for n, terms in cert['multipliers'].items())
    ok_eval &= (lhs == ev(Q))
print('identity re-checked at 3 random integer points:', ok_eval)
if coeffs and not neg and ok_eval:
    print('VERIFIED')
else:
    print('NOT VERIFIED')
