"""Independent EXACT verification of the certificates (no sympy).

* The twelve equations are re-typed here directly from the displayed formulas of the statement (R2), in the statement's
  notation; kappa_i is a separate variable k_i, sigma_i := k_i + 4 H_i, and E_i := c - 4 A_i sigma_i (definition of kappa_i).
* Polynomials are dicts {exponent tuple: Fraction}; the certificate files are parsed by evaluating the printed multiplier
  expressions with this polynomial class.
* Checks: (1) Q := sum_r lambda_r P_r is expanded exactly; all its coefficients are >= 0 and Q != 0;
          (2) Q equals the polynomial printed in the certificate file (exact comparison);
          (3) spot check: sum_r lambda_r(x) P_r(x) == Q(x) at random rational points (exact Fractions).
"""
import re
import sys
import random
from fractions import Fraction

NAMES = (['c'] + [f'a{i}' for i in (1, 2, 3)] + [f'w{i}{j}' for i in (1, 2, 3) for j in (1, 2, 3) if i != j]
         + [f'z{i}' for i in (1, 2, 3)] + [f'd{i}' for i in (1, 2, 3)] + [f'k{i}' for i in (1, 2, 3)])
IDX = {n: t for t, n in enumerate(NAMES)}
NV = len(NAMES)


class P:
    __slots__ = ('t',)

    def __init__(self, t=None):
        self.t = {} if t is None else {m: v for m, v in t.items() if v != 0}

    @staticmethod
    def const(x):
        return P({(0,) * NV: Fraction(x)}) if x != 0 else P()

    @staticmethod
    def var(n):
        e = [0] * NV
        e[IDX[n]] = 1
        return P({tuple(e): Fraction(1)})

    def _c(self, o):
        return o if isinstance(o, P) else P.const(o)

    def __add__(self, o):
        o = self._c(o)
        t = dict(self.t)
        for m, v in o.t.items():
            t[m] = t.get(m, 0) + v
        return P(t)
    __radd__ = __add__

    def __neg__(self):
        return P({m: -v for m, v in self.t.items()})

    def __sub__(self, o):
        return self + (-self._c(o))

    def __rsub__(self, o):
        return self._c(o) - self

    def __mul__(self, o):
        o = self._c(o)
        t = {}
        for m1, v1 in self.t.items():
            for m2, v2 in o.t.items():
                m = tuple(x + y for x, y in zip(m1, m2))
                t[m] = t.get(m, 0) + v1 * v2
        return P(t)
    __rmul__ = __mul__

    def __pow__(self, n):
        r = P.const(1)
        for _ in range(n):
            r = r * self
        return r

    def __truediv__(self, x):
        return self * Fraction(1, 1) * P.const(Fraction(1) / Fraction(x))

    def ev(self, x):
        s = Fraction(0)
        for m, v in self.t.items():
            term = v
            for e, xv in zip(m, x):
                if e:
                    term *= xv**e
            s += term
        return s


V = {n: P.var(n) for n in NAMES}
c = V['c']
a = {i: V[f'a{i}'] for i in (1, 2, 3)}
z = {i: V[f'z{i}'] for i in (1, 2, 3)}
d = {i: V[f'd{i}'] for i in (1, 2, 3)}
k = {i: V[f'k{i}'] for i in (1, 2, 3)}
w = {(i, j): V[f'w{i}{j}'] for i in (1, 2, 3) for j in (1, 2, 3) if i != j}


def oth(i):
    return [m for m in (1, 2, 3) if m != i]


# statement notation
def A_(i):
    j, kk = oth(i)
    return a[i] + 4 * w[(i, j)] + 4 * w[(i, kk)] + 4          # A_i = a_i + 4 w^i_j + 4 w^i_k + 4


def H_(i):
    j, kk = oth(i)
    return z[i] + w[(j, i)] + w[(kk, i)] + 1                  # H_i = z_i + w^j_i + w^k_i + 1


def nu(i, j):
    return z[j] + w[(i, j)]                                   # nu_ij = z_j + w^i_j


def zeta(i):
    return a[i] + d[i]


def sig(i):
    return k[i] + 4 * H_(i)                                   # sigma_i = kappa_i + 4 H_i


EQ = {}
for i in (1, 2, 3):
    j, kk = oth(i)
    EQ[f'E{i}'] = c - 4 * A_(i) * sig(i)
    # (A_i)  c = 16 zeta_i + 16 (A_j nu_ij + A_k nu_ik) + 4 A_j A_k
    EQ[f'A{i}'] = c - (16 * zeta(i) + 16 * (A_(j) * nu(i, j) + A_(kk) * nu(i, kk)) + 4 * A_(j) * A_(kk))
for i in (1, 2, 3):
    for j in oth(i):
        kk = 6 - i - j
        # (L_ij)  kappa_i w^i_j = d_k + 4 w^j_i nu_kj + 4 z_j
        EQ[f'L{i}{j}'] = k[i] * w[(i, j)] - (d[kk] + 4 * w[(j, i)] * nu(kk, j) + 4 * z[j])
for i in (1, 2, 3):
    j, kk = oth(i)
    s = sig(i)
    # (D_i)  c z_i = sigma_i^2 a_i - 16 zeta_i + 16 sigma_i (nu_ki w^i_j + nu_ji w^i_k) + 64 nu_ki nu_ji
    EQ[f'D{i}'] = c * z[i] - (s * s * a[i] - 16 * zeta(i) + 16 * s * (nu(kk, i) * w[(i, j)] + nu(j, i) * w[(i, kk)])
                              + 64 * nu(kk, i) * nu(j, i))

# derived (c-free) basis used by cert_red_sym.txt
for i in (1, 2, 3):
    j, kk = oth(i)
    EQ[f'K{i}'] = EQ[f'A{i}'] - EQ[f'E{i}']
    EQ[f'Dst{i}'] = -(EQ[f'D{i}'] - z[i] * EQ[f'E{i}'])
for i in (1, 2, 3):
    for j in (1, 2, 3):
        if i != j:
            EQ[f'C{i}{j}'] = A_(i) * sig(i) - A_(j) * sig(j)


def parse_cert(fname):
    mult, Qtxt = {}, None
    lines = open(fname).read().splitlines()
    for t, line in enumerate(lines):
        mm = re.match(r'lambda\[(\w+)\] = (.*)$', line)
        if mm:
            mult[mm.group(1)] = mm.group(2)
        if line.startswith('# Q'):
            Qtxt = lines[t + 1]
    ns = dict(V)
    lam = {n: (eval(s.replace('^', '**'), {}, ns) if s.strip() != '0' else P()) for n, s in mult.items()}
    lam = {n: (l if isinstance(l, P) else P.const(l)) for n, l in lam.items()}
    Qfile = eval(Qtxt, {}, ns)
    return lam, Qfile


def check(fname):
    lam, Qfile = parse_cert(fname)
    Q = P()
    for n, l in lam.items():
        Q = Q + l * EQ[n]
    coeffs = list(Q.t.values())
    ok1 = len(coeffs) > 0 and min(coeffs) >= 0
    ok2 = (Q - Qfile).t == {}
    rnd = random.Random(12345)
    ok3 = True
    for _ in range(5):
        x = [Fraction(rnd.randint(-50, 50), rnd.randint(1, 30)) for _ in range(NV)]
        lhs = sum((l.ev(x) * EQ[n].ev(x) for n, l in lam.items()), Fraction(0))
        ok3 &= lhs == Q.ev(x)
    print(f'{fname}: multipliers for {sorted(n for n in lam if lam[n].t)}')
    print(f'   Q has {len(coeffs)} terms; min coefficient {min(coeffs)}; max {max(coeffs)}; '
          f'(1) nonnegative & nonzero: {ok1}; (2) equals printed Q: {ok2}; (3) random-point identity: {ok3}')
    return ok1 and ok2 and ok3


if __name__ == '__main__':
    files = sys.argv[1:] or ['cert_kappa_2.txt', 'cert_red_sym.txt']
    allok = all(check(f) for f in files)
    print('INDEPENDENT EXACT VERIFICATION:', 'PASSED' if allok else 'FAILED')
