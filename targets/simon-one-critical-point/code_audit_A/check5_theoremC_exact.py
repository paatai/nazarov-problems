# Curated by Paata Ivanisvili
# Theorem C: exact rational computation of the mean per site of the parts of degree 2, 3, 4 of H_A for
# p_n = 1, q_n = eta1 (-1)^n + eta2 cos(kappa n), A = (y(4-y^2))^4 (k=2), as polynomials in u = 2-2cos(kappa) = e^2.
# mean <J^L e_n,e_n>: momentum representation, J_0 = z+1/z, V shifts z by the characters -1, zeta, 1/zeta.
# sum over l_0+...+l_r = L-r of prod a_i^{l_i} is the complete homogeneous symmetric polynomial (computed by recursion).
from fractions import Fraction as F
from itertools import product
from math import comb


def pmul(P, Q):
    R = {}
    for (i, j), a in P.items():
        for (k, l), b in Q.items():
            t = (i + k, j + l)
            R[t] = R.get(t, 0) + a * b
    return {k: v for k, v in R.items() if v != 0}


def padd(P, Q):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, 0) + v
    return {k: v for k, v in R.items() if v != 0}


def Phi_coeffs(A):
    """Phi' = zA - (1/pi) int (A(t)-A(z))/(t-z) sqrt(4-t^2) dt, exact"""
    mom = lambda k: 0 if k % 2 else F(2 * comb(k, k // 2), k // 2 + 1)
    d = [F(0)] * (len(A) + 1)
    for k, a in enumerate(A):
        d[k + 1] += a
        for i in range(k):
            d[k - 1 - i] -= a * mom(i)
    return [F(0)] + [d[k] / (k + 1) for k in range(len(d))]


def poly_pow(base, n):
    P = [F(1)]
    for _ in range(n):
        Q = [F(0)] * (len(P) + len(base) - 1)
        for i, a in enumerate(P):
            for j, b in enumerate(base):
                Q[i + j] += a * b
        P = Q
    return P


def mean_part(Phi, n1, n2):
    """coefficient of eta1^n1 eta2^n2 in the mean per site: Laurent polynomial in zeta (dict)"""
    r = n1 + n2
    Lmax = len(Phi) - 1
    tot = {}
    # step k: (sign, zeta-power, weight)
    for seq in product((0, 1, -1), repeat=r):
        if sum(1 for s in seq if s == 0) != n1:
            continue
        if n1 % 2 or sum(seq) != 0:
            continue
        w = F(1, 2 ** n2)
        # partial products of characters
        sg, pw = 1, 0
        facs = [(1, 0)]
        for s in seq:
            if s == 0:
                sg = -sg
            else:
                pw += s
            facs.append((sg, pw))
        # a_i = z chi_i + 1/(z chi_i)
        a = [{(1, p): s, (-1, -p): s} for s, p in facs]
        nmax = Lmax - r
        h = [{(0, 0): 1}] + [{} for _ in range(nmax)]
        for ai in a:
            new = [dict(h[0])]
            for n in range(1, nmax + 1):
                new.append(padd(h[n], pmul(ai, new[n - 1])))
            h = new
        for n in range(nmax + 1):
            c = Phi[n + r]
            if c == 0:
                continue
            for (i, j), v in h[n].items():
                if i == 0:
                    tot[j] = tot.get(j, 0) + w * c * v
    return {k: v for k, v in tot.items() if v != 0}


def to_u(P):
    """symmetric Laurent polynomial in zeta -> polynomial in u = 2 - zeta - 1/zeta (list low->high)"""
    P = dict(P)
    if not P:
        return [F(0)]
    d = max(abs(k) for k in P)
    out = [F(0)] * (d + 1)
    # (2 - zeta - 1/zeta)^k has top coefficient (-1)^k zeta^k
    pows = [{0: F(1)}]
    for k in range(d):
        Q = {}
        for i, a in pows[-1].items():
            for j, b in ((0, F(2)), (1, F(-1)), (-1, F(-1))):
                Q[i + j] = Q.get(i + j, 0) + a * b
        pows.append(Q)
    for k in range(d, -1, -1):
        c = P.get(k, F(0)) * (-1) ** k
        assert P.get(k, 0) == P.get(-k, 0)
        out[k] = c
        for i, a in pows[k].items():
            P[i] = P.get(i, F(0)) - c * a
    assert all(v == 0 for v in P.values())
    return out


def show(name, L):
    print("  %s = %s" % (name, " + ".join("(%s) u^%d" % (c, i) for i, c in enumerate(L) if c != 0) or "0"))


def conv(P, Q):
    R = [F(0)] * (len(P) + len(Q) - 1)
    for i, a in enumerate(P):
        for j, b in enumerate(Q):
            R[i + j] += a * b
    return R


for k in (2, 3):
    A = poly_pow([F(0), F(4), F(0), F(-1)], 2 * k)
    Phi = Phi_coeffs(A)
    print("A = (y(4-y^2))^%d ; e_ij = coefficient of eta1^i eta2^j in the mean of H_A per site, u = e^2 = 4 sin^2(kappa/2)" % (2 * k))
    parts = {}
    for i, j in ((2, 0), (0, 2), (1, 1), (3, 0), (2, 1), (1, 2), (0, 3), (4, 0), (3, 1), (2, 2), (1, 3), (0, 4)):
        parts[i, j] = to_u(mean_part(Phi, i, j))
        show("e_%d%d" % (i, j), parts[i, j])
    # prediction of second-order perturbation theory: two gaps of half-width eta1 eta2/(2e) at +-e: A(e)/(4 e^2)
    pred = [F(0)] * (k - 1) + [F(1, 4) * c for c in conv([F(1)], poly_pow([F(4), F(-1)], 2 * k))]
    show("A(e)/(4e^2)", pred)
    diff = [(parts[2, 2][i] if i < len(parts[2, 2]) else 0) - (pred[i] if i < len(pred) else 0) for i in range(max(len(pred), len(parts[2, 2])))]
    show("e_22 - A(e)/(4e^2)", diff)

# numerical illustration of the ratio H/N for k=2 with eta = kappa^{5/2}
print("ratio (per site) of the quadratic+quartic part of the mean of H_A to kappa^8 eta^2 + eta^6, k=2, eta=kappa^{5/2}:")
A = poly_pow([F(0), F(4), F(0), F(-1)], 4)
Phi = Phi_coeffs(A)
e02, e22, e04 = [to_u(mean_part(Phi, *t)) for t in ((0, 2), (2, 2), (0, 4))]
ev = lambda L, u: sum(float(c) * u ** i for i, c in enumerate(L))
import math
for kap in (0.2, 0.1, 0.05, 0.025, 0.0125):
    u = 4 * math.sin(kap / 2) ** 2
    eta = kap ** 2.5
    num = ev(e02, u) * eta ** 2 + (ev(e22, u) + ev(e04, u)) * eta ** 4
    print("   kappa=%g  %.4f   mixed term / (64 kappa^2 eta^4) = %.4f" % (kap, num / (kap ** 8 * eta ** 2 + eta ** 6), ev(e22, u) / (64 * kap ** 2)))
