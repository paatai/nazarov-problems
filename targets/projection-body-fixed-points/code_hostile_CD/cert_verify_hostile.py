#!/usr/bin/env python3
"""Independent exact verifier for the Lemma F3 certificate (hostile audit CD).

Written from scratch: own sparse polynomial arithmetic over Fraction, own parser for the
multiplier strings in code_D/cert_F3.json. Nothing is imported from code_C/ or code_D/.

Equations P_r are rebuilt from constructor C's Prop. 2.2 (s_i = 1), in their ORIGINAL form
(not D's cancellation-free form), with c replaced by 4*A_i*sigma_i in the i-th equation and
sigma_i = kappa_i + 4*H_i:
  PA_i  = 16 zeta_i + 16 (A_j nu_ij + A_k nu_ik) + 4 A_j A_k - 4 A_i sigma_i          [(A_i)]
  PL_ij = kappa_i w^i_j - d_k - 4 w^j_i nu_kj - 4 z_j                                   [(L_ij)]
  PD_i  = sigma_i^2 a_i - 16 zeta_i + 16 sigma_i (nu_ki w^i_j + nu_ji w^i_k)
          + 64 nu_ki nu_ji - 4 A_i sigma_i z_i                                          [(D_i)]
  PC_ij = A_i sigma_i - A_j sigma_j                                                     [c agrees]
Multipliers: (a) typed here from the closed formulas of constructor_D.md section 4;
             (b) parsed from cert_F3.json. Both must agree.
Then Q := sum lambda_r P_r is expanded exactly and compared with the stored Q_terms.
"""
import json, sys, os, itertools, random
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
CERT = os.path.join(HERE, '..', 'code_D', 'cert_F3.json')

VARS = ['k0', 'k1', 'k2', 'a0', 'a1', 'a2', 'w01', 'w02', 'w10', 'w12', 'w20', 'w21',
        'z0', 'z1', 'z2', 'd0', 'd1', 'd2']
NV = len(VARS)
IDX = {v: n for n, v in enumerate(VARS)}


# ---------------- sparse polynomials: dict {exponent tuple: Fraction} ----------------
class P:
    __slots__ = ('t',)

    def __init__(self, t=None):
        self.t = {} if t is None else {e: c for e, c in t.items() if c != 0}

    @staticmethod
    def const(c):
        return P({(0,) * NV: F(c)})

    @staticmethod
    def var(name):
        e = [0] * NV
        e[IDX[name]] = 1
        return P({tuple(e): F(1)})

    def __add__(self, o):
        o = o if isinstance(o, P) else P.const(o)
        t = dict(self.t)
        for e, c in o.t.items():
            t[e] = t.get(e, 0) + c
        return P(t)

    __radd__ = __add__

    def __neg__(self):
        return P({e: -c for e, c in self.t.items()})

    def __sub__(self, o):
        o = o if isinstance(o, P) else P.const(o)
        return self + (-o)

    def __rsub__(self, o):
        return P.const(o) - self

    def __mul__(self, o):
        if not isinstance(o, P):
            o = F(o)
            return P({e: c * o for e, c in self.t.items()})
        t = {}
        for e1, c1 in self.t.items():
            for e2, c2 in o.t.items():
                e = tuple(x + y for x, y in zip(e1, e2))
                t[e] = t.get(e, 0) + c1 * c2
        return P(t)

    __rmul__ = __mul__

    def __eq__(self, o):
        o = o if isinstance(o, P) else P.const(o)
        return (self - o).t == {}

    def ev(self, vals):
        s = F(0)
        for e, c in self.t.items():
            m = c
            for n, k in enumerate(e):
                if k:
                    m *= vals[n] ** k
            s += m
        return s


# ---------------- a tiny recursive-descent parser for the JSON strings ----------------
def tokenize(s):
    toks, i = [], 0
    while i < len(s):
        ch = s[i]
        if ch.isspace():
            i += 1
        elif ch.isdigit():
            j = i
            while j < len(s) and s[j].isdigit():
                j += 1
            toks.append(('num', int(s[i:j])))
            i = j
        elif ch.isalpha():
            j = i
            while j < len(s) and (s[j].isalnum() or s[j] == '_'):
                j += 1
            toks.append(('var', s[i:j]))
            i = j
        elif ch in '+-*/()':
            if ch == '*' and i + 1 < len(s) and s[i + 1] == '*':
                toks.append(('op', '**'))
                i += 2
            else:
                toks.append(('op', ch))
                i += 1
        else:
            raise ValueError('bad char %r in %r' % (ch, s))
    return toks


def parse(s):
    toks = tokenize(s)
    pos = [0]

    def peek():
        return toks[pos[0]] if pos[0] < len(toks) else (None, None)

    def take():
        t = toks[pos[0]]
        pos[0] += 1
        return t

    def expr():
        v = term()
        while peek() in (('op', '+'), ('op', '-')):
            op = take()[1]
            w = term()
            v = v + w if op == '+' else v - w
        return v

    def term():
        v = factor()
        while peek() in (('op', '*'), ('op', '/')):
            op = take()[1]
            w = factor()
            if op == '*':
                v = v * w
            else:  # only division by an integer constant is allowed
                assert len(w.t) == 1 and (0,) * NV in w.t, 'non-constant divisor'
                v = v * (F(1) / w.t[(0,) * NV])
        return v

    def factor():
        if peek() == ('op', '-'):
            take()
            return -factor()
        if peek() == ('op', '+'):
            take()
            return factor()
        b = atom()
        if peek() == ('op', '**'):
            take()
            k = take()
            assert k[0] == 'num'
            r = P.const(1)
            for _ in range(k[1]):
                r = r * b
            return r
        return b

    def atom():
        t = take()
        if t[0] == 'num':
            return P.const(t[1])
        if t[0] == 'var':
            return P.var(t[1])
        if t == ('op', '('):
            v = expr()
            assert take() == ('op', ')')
            return v
        raise ValueError('unexpected token %r' % (t,))

    v = expr()
    assert pos[0] == len(toks), 'trailing tokens'
    return v


# ---------------- the system, rebuilt from C's Prop. 2.2 (s = 1) ----------------
k = [P.var('k%d' % i) for i in range(3)]
a = [P.var('a%d' % i) for i in range(3)]
z = [P.var('z%d' % i) for i in range(3)]
d = [P.var('d%d' % i) for i in range(3)]
w = [[None] * 3 for _ in range(3)]
for i in range(3):
    for j in range(3):
        if i != j:
            w[i][j] = P.var('w%d%d' % (i, j))


def third(i, j):
    return 3 - i - j


A = [None] * 3
H = [None] * 3
for i in range(3):
    j, kk = (i + 1) % 3, (i + 2) % 3
    A[i] = a[i] + 4 * w[i][j] + 4 * w[i][kk] + 4          # face area of K at e_i
    H[i] = z[i] + w[j][i] + w[kk][i] + 1                    # h_K(e_i)
nu = [[None] * 3 for _ in range(3)]
for i in range(3):
    for j in range(3):
        if i != j:
            nu[i][j] = z[j] + w[i][j]                       # h_{N_i}(e_j)
sig = [k[i] + 4 * H[i] for i in range(3)]
zeta = [a[i] + d[i] for i in range(3)]

PA, PL, PD, PC = {}, {}, {}, {}
for i in range(3):
    j, kk = (i + 1) % 3, (i + 2) % 3
    c_i = 4 * A[i] * sig[i]
    PA[i] = 16 * zeta[i] + 16 * (A[j] * nu[i][j] + A[kk] * nu[i][kk]) + 4 * A[j] * A[kk] - c_i
    PD[i] = (sig[i] * sig[i] * a[i] - 16 * zeta[i]
             + 16 * sig[i] * (nu[kk][i] * w[i][j] + nu[j][i] * w[i][kk])
             + 64 * nu[kk][i] * nu[j][i] - c_i * z[i])
for i in range(3):
    for j in range(3):
        if i != j:
            kk = third(i, j)
            PL[(i, j)] = k[i] * w[i][j] - d[kk] - 4 * w[j][i] * nu[kk][j] - 4 * z[j]
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    PC[(i, j)] = A[i] * sig[i] - A[j] * sig[j]

# ---------------- multipliers from the closed formulas of constructor_D.md section 4 ----------------
# math indices 1,2,3 <-> code 0,1,2.  S_+ = w^1_2 + w^2_3 + w^3_1, S_- = w^2_1 + w^3_2 + w^1_3.
Splus = w[0][1] + w[1][2] + w[2][0]
Sminus = w[1][0] + w[2][1] + w[0][2]
lam = {}
for i in range(3):
    lam[('D', i)] = 4 * A[i]
for i in range(3):
    for j in range(3):
        if i != j:
            kk = third(i, j)
            S = Splus if j == (i + 1) % 3 else Sminus
            lam[('L', i, j)] = 8 * (4 * d[kk] - A[j] * k[j] - 16 * (1 + S))
for i in range(3):
    j, kk = (i + 1) % 3, (i + 2) % 3
    t = 4 * d[i] + 2 * a[i] * (w[j][i] + w[kk][i])
    for (p, q) in [(j, kk), (kk, j)]:
        t = t + a[p] * (F(1, 2) * k[p] + 2 * H[p] + 2) - 2 * (k[p] + 4) * w[p][q]
    lam[('K', i)] = t
for (i, j) in [(0, 1), (0, 2), (1, 2)]:
    kk = third(i, j)
    lam[('C', i, j)] = 2 * (a[j] * (sig[j] + 4 + 4 * w[i][kk]) - a[i] * (sig[i] + 4 + 4 * w[j][kk])
                            + 4 * (d[i] - d[j]) + 4 * k[kk] * (w[kk][i] - w[kk][j])
                            + 16 * (w[i][j] * w[j][kk] - w[j][i] * w[i][kk])
                            + 16 * (w[i][kk] - w[j][kk]))


def keyname(key):
    if key[0] in ('D', 'K'):
        return '%s%d' % key
    return '%s%d%d' % key


def main():
    out = []
    ok = True
    cert = json.load(open(CERT))
    assert cert['variables'] == VARS, 'variable order differs'
    # (b) multipliers from the JSON strings
    jl = {name: parse(s) for name, s in cert['multipliers'].items()}
    names = sorted(keyname(kk) for kk in lam)
    if sorted(jl) != names:
        out.append('MULTIPLIER NAMES DIFFER: %s vs %s' % (sorted(jl), names))
        ok = False
    for key, lv in lam.items():
        nm = keyname(key)
        same = (lv == jl[nm])
        out.append('multiplier %-4s closed formula == JSON: %s' % (nm, same))
        ok &= same

    # expand Q from MY equations and the closed-formula multipliers
    Q = P()
    for key, lv in lam.items():
        if key[0] == 'D':
            Q = Q + lv * PD[key[1]]
        elif key[0] == 'K':
            Q = Q + lv * PA[key[1]]
        elif key[0] == 'L':
            Q = Q + lv * PL[(key[1], key[2])]
        else:
            Q = Q + lv * PC[(key[1], key[2])]
    # stored Q
    Qs = P({tuple(e): F(c) for e, c in cert['Q_terms']})
    same = (Q == Qs)
    out.append('expanded sum lambda_r P_r == stored Q_terms: %s' % same)
    ok &= same
    coefs = list(Q.t.values())
    out.append('number of monomials of Q: %d' % len(coefs))
    out.append('all coefficients > 0: %s; min %s, max %s; all integers: %s'
               % (all(c > 0 for c in coefs), min(coefs), max(coefs), all(c.denominator == 1 for c in coefs)))
    ok &= all(c > 0 for c in coefs)
    degs = {}
    for e in Q.t:
        degs[sum(e)] = degs.get(sum(e), 0) + 1
    out.append('monomials by total degree: %s' % dict(sorted(degs.items())))
    out.append('Q(1,...,1) = %s' % Q.ev([F(1)] * NV))
    # the monomials w^1_2 w^2_3 etc. (code w01 w12, ...)
    for pair in [('w01', 'w12'), ('w12', 'w20'), ('w20', 'w01'), ('w10', 'w21'), ('w21', 'w02'), ('w02', 'w10')]:
        e = [0] * NV
        for v in pair:
            e[IDX[v]] += 1
        out.append('coefficient of %s*%s in Q: %s' % (pair[0], pair[1], Q.t.get(tuple(e), 0)))
    # degree-2 part of Q, compared with the formula for Q_2 in constructor_D.md section 4
    Q2 = P({e: c for e, c in Q.t.items() if sum(e) == 2})
    Q2f = 1024 * (w[0][1] * w[1][2] + w[1][2] * w[2][0] + w[2][0] * w[0][1]
                  + w[1][0] * w[2][1] + w[2][1] * w[0][2] + w[0][2] * w[1][0])
    for i in range(3):
        for j in range(3):
            if i != j:
                kk = third(i, j)
                Q2f = Q2f + 512 * w[i][j] * z[kk]          # 512 sum w^i_j z_k, {i,j,k} distinct
                Q2f = Q2f + 256 * d[i] * w[j][i]           # 256 sum_{i!=j} d_i w^j_i
                Q2f = Q2f + 256 * a[i] * z[j]              # 256 sum_{i!=j} a_i z_j
                Q2f = Q2f + 96 * a[i] * d[j]               # 96 sum_{i!=j} a_i d_j
    for (i, j) in [(0, 1), (0, 2), (1, 2)]:
        Q2f = Q2f + 256 * a[i] * a[j]
    for i in range(3):
        others = [l for l in range(3) if l != i]
        for l in others:
            m = [x for x in range(3) if x != i and x != l][0]
            Q2f = Q2f + 384 * a[i] * (w[l][i] + w[l][m])   # 384 sum_i a_i sum_{l!=i} (w^l_i + w^l_m)
    out.append('degree-2 part of Q equals the printed Q_2 formula: %s' % (Q2 == Q2f))
    if not (Q2 == Q2f):
        diff = Q2 - Q2f
        out.append('   Q_2 - formula = ' + ', '.join('%s*%s' % (c, '*'.join(VARS[n] + ('^%d' % x if x > 1 else '')
                                                                      for n, x in enumerate(e) if x))
                                                    for e, c in sorted(diff.t.items())))
    # every monomial of Q must contain a w (otherwise Q could vanish with all w>0? no -- but check structure)
    no_w = [e for e in Q.t if all(e[IDX[v]] == 0 for v in VARS if v.startswith('w'))]
    out.append('monomials of Q containing no w-variable: %d' % len(no_w))

    # random-point recheck of the identity sum lambda P = Q (exact rationals), independent of expansion order
    rng = random.Random(20261210)
    bad = 0
    for _ in range(100):
        vals = [F(rng.randint(-50, 50), rng.randint(1, 30)) for _ in range(NV)]
        lhs = F(0)
        for key, lv in lam.items():
            Pr = PD[key[1]] if key[0] == 'D' else PA[key[1]] if key[0] == 'K' else \
                PL[(key[1], key[2])] if key[0] == 'L' else PC[(key[1], key[2])]
            lhs += lv.ev(vals) * Pr.ev(vals)
        if lhs != Qs.ev(vals):
            bad += 1
    out.append('random exact point checks (100 points, signed rationals): failures = %d' % bad)
    ok &= (bad == 0)

    # prism boundary family: only C_m != 0, z = d = 0, kappa_m = 0, kappa_i = a_m + 4 w^m_j (the third index j)
    for m in range(3):
        vals = {v: F(0) for v in VARS}
        am = F(rng.randint(1, 20), rng.randint(1, 7))
        vals['a%d' % m] = am
        o = [x for x in range(3) if x != m]
        for x in o:
            vals['w%d%d' % (m, x)] = F(rng.randint(1, 20), rng.randint(1, 7))
        for i in o:
            jj = [x for x in o if x != i][0]
            vals['k%d' % i] = am + 4 * vals['w%d%d' % (m, jj)]
        vv = [vals[v] for v in VARS]
        res = [PA[i].ev(vv) for i in range(3)] + [PD[i].ev(vv) for i in range(3)] + \
              [PL[kk].ev(vv) for kk in PL] + [PC[kk].ev(vv) for kk in PC]
        out.append('prism family m=%d: all 15 residuals zero: %s; Q there = %s'
                   % (m, all(r == 0 for r in res), Q.ev(vv)))

    # S_3-invariance of Q: k_i, a_i, z_i, d_i -> index p(i); w^i_j -> w^{p(i)}_{p(j)}
    s3 = True
    for p in itertools.permutations(range(3)):
        image = []
        for v in VARS:
            image.append(IDX[v[0] + str(p[int(v[1])])] if v[0] != 'w' else IDX['w%d%d' % (p[int(v[1])], p[int(v[2])])])
        Qp = {}
        for e, cf in Q.t.items():
            f = [0] * NV
            for n, x in enumerate(e):
                f[image[n]] += x
            Qp[tuple(f)] = cf
        s3 &= (Qp == Q.t)
    out.append('Q is invariant under all 6 permutations of the indices: %s' % s3)
    out.append('VERDICT: %s' % ('CERTIFICATE VERIFIED (independent)' if ok else 'FAILED'))
    print('\n'.join(out))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
