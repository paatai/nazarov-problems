# Curated by Paata Ivanisvili
"""Exact leading terms of the functionals on slowly varying modulations (formal jets).
Only rational arithmetic is used (polynomial rings over QQ).

Jacobi, A = x^4.  Put (t = eps*n)
    q_n     = (-1)^n eps s(t) + eps^3 v(t),
    p_n - 1 = (-1)^n eps r(t) - c eps^2 s(t)^2 + eps^3 u(t),
expand the local density of  Lambda = tr(Phi(J)-Phi(J_0)) - 4 sum log p_n  in eps, average over
the parity of n, and reduce modulo total derivatives with the Euler operator (variational
derivative).  Checked: orders eps^1..eps^3 vanish; order eps^4 is (8c-1)^2 s^4/2;
order eps^5 vanishes for c = 1/8; order eps^6 for c = 1/8 is the coercive form printed below.

Circle, W = (1-cos)^2(1+cos), complex alpha, h = eps^{1/2}:
    alpha_j = eps B(t) + (-1)^j eps^{3/2} G(t).
"""
import time

from sympy import QQ, factorial
from sympy.polys.rings import ring

ORD = 6  # highest jet kept


def make_ring(fields, extra):
    names = ["%s%d" % (f, i) for f in fields for i in range(ORD + 1)] + extra
    R, *g = ring(names, QQ)
    jets = {f: g[a * (ORD + 1):(a + 1) * (ORD + 1)] for a, f in enumerate(fields)}
    ext = g[len(fields) * (ORD + 1):]
    return R, jets, ext


class Ser:
    """Truncated power series in h with coefficients in the polynomial ring R."""

    def __init__(self, R, c, N):
        self.R, self.N = R, N
        self.c = {i: v for i, v in c.items() if i <= N and v != 0}

    def __add__(self, o):
        if not isinstance(o, Ser):
            o = Ser(self.R, {0: self.R.one * o}, self.N)
        d = dict(self.c)
        for i, v in o.c.items():
            d[i] = d.get(i, self.R.zero) + v
        return Ser(self.R, d, self.N)

    __radd__ = __add__

    def __neg__(self):
        return Ser(self.R, {i: -v for i, v in self.c.items()}, self.N)

    def __sub__(self, o):
        return self + (-o if isinstance(o, Ser) else -o)

    def __rsub__(self, o):
        return (-self) + o

    def __mul__(self, o):
        if not isinstance(o, Ser):
            return Ser(self.R, {i: v * o for i, v in self.c.items()}, self.N)
        d = {}
        for i, v in self.c.items():
            for j, w in o.c.items():
                if i + j <= self.N:
                    d[i + j] = d.get(i + j, self.R.zero) + v * w
        return Ser(self.R, d, self.N)

    __rmul__ = __mul__

    def __pow__(self, n):
        out = Ser(self.R, {0: self.R.one}, self.N)
        for _ in range(n):
            out = out * self
        return out


def total_derivative(R, f, jets):
    out = R.zero
    for jet in jets.values():
        for i in range(ORD):
            df = f.diff(jet[i])
            if df != 0:
                out = out + df * jet[i + 1]
    return out


def euler(R, f, jet, jets):
    out = R.zero
    for i in range(ORD + 1):
        term = f.diff(jet[i])
        for _ in range(i):
            term = total_derivative(R, term, jets)
        out = out + term * (-1) ** i
    return out


def is_null(R, f, jets):
    """f is a total derivative iff all variational derivatives vanish (and no constant)."""
    return all(euler(R, f, jet, jets) == 0 for jet in jets.values())


def jacobi():
    N = 6
    R, J, ext = make_ring(["r", "s", "u", "v"], ["c"])
    c = ext[0]
    r, s, u, v = J["r"], J["s"], J["u"], J["v"]
    zero = R.zero

    def tay(jet, n, power, coef=1):
        d = {}
        for i in range(ORD + 1):
            if power + i <= N:
                d[power + i] = jet[i] * QQ(n ** i * coef) / QQ(int(factorial(i)))
        return Ser(R, d, N)

    dens = Ser(R, {}, N)
    for par in (0, 1):
        def sg(n):
            return 1 if (n + par) % 2 == 0 else -1

        def P(n):
            ss = tay(s, n, 1)
            return tay(r, n, 1, sg(n)) - (ss * ss) * c + tay(u, n, 3) + 1

        def q(n):
            return tay(s, n, 1, sg(n)) + tay(v, n, 3)

        pc = {n: P(n) for n in range(-2, 4)}
        qc = {n: q(n) for n in range(-2, 4)}

        def ell(n):
            return pc[n + 1] * pc[n + 2] - 1

        def kk(n):
            return pc[n] ** 2 + pc[n + 1] ** 2 + qc[n] ** 2 - 2

        def mm(n):
            return pc[n + 1] * (qc[n] + qc[n + 1])

        k0, l0, lm2 = kk(0), ell(0), ell(-2)
        m0, m1, mm1 = mm(0), mm(1), mm(-1)
        L, Lm = l0 + 1, lm2 + 1
        d = (k0 ** 3) * QQ(1, 6) + k0 * (m0 ** 2 + mm1 ** 2 + L ** 2 + Lm ** 2) * QQ(1, 2) \
            + m0 * m1 * L + (k0 ** 2 + 2 * (m0 ** 2) + 2 * (L ** 2)) * QQ(1, 2) - 1 - k0
        lg = Ser(R, {}, N)
        for i in range(1, 7):
            lg = lg + (l0 ** i) * QQ((-1) ** (i + 1), i)
        dens = dens + (d - 2 * lg) * QQ(1, 2)
    co = {i: dens.c.get(i, zero) for i in range(N + 1)}
    print("Jacobi, A = x^4:")
    for i in range(4):
        print("  order eps^%d vanishes mod total derivatives: %s" % (i, is_null(R, co[i], J)))
    t4 = (8 * c - 1) ** 2 * s[0] ** 4 * QQ(1, 2)
    print("  order eps^4 = (8c-1)^2 s^4/2 mod total derivatives:", is_null(R, co[4] - t4, J))

    def subs_c(f):
        return f.compose(c, R(QQ(1, 8)))

    print("  order eps^5 vanishes for c = 1/8:", is_null(R, subs_c(co[5]), J))
    z2 = 4 * r[0] ** 2 + s[0] ** 2
    zp2 = 4 * r[1] ** 2 + s[1] ** 2
    zz = 4 * r[2] ** 2 + s[2] ** 2
    rezz = (4 * r[0] * r[1] + s[0] * s[1]) ** 2 - 4 * (r[0] * s[1] - s[0] * r[1]) ** 2
    nls = zz * QQ(1, 2) + z2 * zp2 + rezz * QQ(1, 4) + z2 ** 3 * QQ(1, 16)
    t6 = (nls + (8 * u[0] - s[0] * s[1]) ** 2 * QQ(1, 2)
          + (4 * v[0] + 2 * r[0] * s[1]) ** 2 * QQ(1, 2))
    diff = subs_c(co[6]) - t6
    ok = is_null(R, diff, J)
    print("  order eps^6 = |z''|^2/2 + |z|^2|z'|^2 + Re(zbar^2 z'^2)/4 + |z|^6/16")
    print("       + (8u - s s')^2/2 + (4v + 2 r s')^2/2,  z = 2r + i s:", ok)
    if not ok:
        for nm, jet in J.items():
            print("   residual E_%s:" % nm, euler(R, diff, jet, J))


def circle():
    N = 12
    R, J, _ = make_ring(["b", "d", "g", "k"], ["dummy"])
    b, d_, g, k_ = J["b"], J["d"], J["g"], J["k"]
    zero = R.zero

    def tay(jet, n, power, coef=1):
        d = {}
        for i in range(ORD + 1):
            if power + 2 * i <= N:
                d[power + 2 * i] = jet[i] * QQ(n ** i * coef) / QQ(int(factorial(i)))
        return Ser(R, d, N)

    dens = Ser(R, {}, N)
    for par in (0, 1):
        def sg(j):
            return 1 if (j + par) % 2 == 0 else -1

        al = {j: (tay(b, j, 2) + tay(g, j, 3, sg(j)), tay(d_, j, 2) + tay(k_, j, 3, sg(j)))
              for j in range(-3, 4)}

        def rho(j):
            a2 = al[j][0] ** 2 + al[j][1] ** 2
            return 1 - a2 * QQ(1, 2) - (a2 ** 2) * QQ(1, 8) - (a2 ** 3) * QQ(1, 16)

        rh = {j: rho(j) for j in range(-2, 3)}

        def k(j):
            return (al[j][0] * al[j - 1][0] + al[j][1] * al[j - 1][1]) * (-2)

        def ell(j):
            return rh[j] * rh[j + 1] - 1

        def m(j):
            return tuple(rh[j] * (al[j + 1][c] - al[j - 1][c]) for c in (0, 1))

        k0, l0, lm2 = k(0), ell(0), ell(-2)
        m0, m1, mm = m(0), m(1), m(-1)
        X, Y = k0 - l0 - lm2, l0 - lm2
        Z = tuple(m1[c] - m0[c] for c in (0, 1))
        cub = (k0 ** 3) * QQ(-1, 3) - k0 * (l0 ** 2 + lm2 ** 2) - (l0 ** 3) * QQ(4, 3) \
            - k0 * (m0[0] ** 2 + m0[1] ** 2 + mm[0] ** 2 + mm[1] ** 2) \
            - (m0[0] * m1[0] + m0[1] * m1[1]) * l0 * 2
        dens = dens + (X ** 2 + Y ** 2 + Z[0] ** 2 + Z[1] ** 2 + cub) * QQ(1, 2)
    co = {i: dens.c.get(i, zero) for i in range(N + 1)}
    print("Circle, W = (1-cos)^2(1+cos), complex coefficients, 8*functional, h = eps^{1/2}:")
    low = [i for i in range(N) if co[i] != 0]
    print("  orders below h^12 with a nonzero density:", low)
    print("  order h^10 = 16|G'|^2 mod total derivatives:",
          is_null(R, co[10] - 16 * (g[1] ** 2 + k_[1] ** 2), J))
    B2 = b[0] ** 2 + d_[0] ** 2
    Bp2 = b[1] ** 2 + d_[1] ** 2
    ReB = b[0] * b[1] + d_[0] * d_[1]
    ImB = b[0] * d_[1] - d_[0] * b[1]
    G2 = g[0] ** 2 + k_[0] ** 2
    target = (4 * (b[2] ** 2 + d_[2] ** 2) + 32 * B2 * Bp2 + 8 * (ReB ** 2 - ImB ** 2)
              + 8 * B2 ** 3 + 16 * G2 ** 2)
    diff = co[N] - target
    ok = is_null(R, diff, J)
    print("  order h^12 = eps^6: 4(|B''|^2 + 8|B|^2|B'|^2 + 2Re(Bbar^2 B'^2) + 2|B|^6)")
    print("       + 16|G|^4  mod total derivatives:", ok)
    if not ok:
        for nm, jet in J.items():
            print("   residual E_%s:" % nm, euler(R, diff, jet, J))


if __name__ == "__main__":
    t = time.time()
    jacobi()
    print("  time %.1f s" % (time.time() - t))
    t = time.time()
    circle()
    print("  time %.1f s" % (time.time() - t))
