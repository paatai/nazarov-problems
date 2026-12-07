"""Exact rational arithmetic for the construction of the paper (shared by the check scripts).

Everything here uses fractions.Fraction or Python integers; no floating point enters any
quantity that is compared.  Floats appear only in printed ratios.

Notation follows the paper: p_{n,k}(x) = C(n,k) x^k (1-x)^(n-k), Delta_n(x) = max(sqrt(x(1-x)/n), 1/n),
q = r + 1, mu_{n,j}(k) = k-th degree-n Bernstein coefficient of (y - k/n)^j (Lemma 4.1),
lambda_{n,k} = coefficient functional of Section 5 with step h_{n,k} = largest power of 2 that is
<= Delta_n(k/n)/2 (so Delta/4 < h <= Delta/2, as allowed in Section 5).
"""
from fractions import Fraction as Fr
from math import comb, factorial, isqrt, floor


# ----------------------------------------------------------------------------------------------
# basic quantities
def delta2(n, x):
    """Delta_n(x)^2 as an exact Fraction."""
    x = Fr(x)
    return max(x * (1 - x) / n, Fr(1, n * n))


def delta_float(n, x):
    return float(delta2(n, x)) ** 0.5


def dyadic_step(n, x):
    """Largest 2^-e (e >= 0) with 2^-e <= Delta_n(x)/2, i.e. 4^-e <= Delta_n(x)^2/4."""
    t = delta2(n, x) / 4
    e = 0
    while Fr(1, 4 ** e) > t:
        e += 1
    return Fr(1, 2 ** e)


def mu(n, k, j):
    """mu_{n,j}(k) = c_k^{(n)}((y-k/n)^j), formula (4.3): sum_i C(k,i)C(n-k,j-i)(1-x)^i(-x)^(j-i)/C(n,j)."""
    x = Fr(k, n)
    s = Fr(0)
    for i in range(0, j + 1):
        if i <= k and j - i <= n - k:
            s += comb(k, i) * comb(n - k, j - i) * (1 - x) ** i * (-x) ** (j - i)
    return s / comb(n, j)


def mu_dual(n, k, j):
    """Independent formula: y^i = sum_k [C(k,i)/C(n,i)] p_{n,k}, expanded binomially."""
    x = Fr(k, n)
    return sum(comb(j, i) * (-x) ** (j - i) * Fr(comb(k, i), comb(n, i)) for i in range(j + 1))


def bern_coeffs_of_poly(P, n):
    """Degree-n Bernstein coefficients of the polynomial with power-basis coefficients P (len <= n+1)."""
    return [sum(Fr(P[i]) * Fr(comb(k, i), comb(n, i)) for i in range(len(P))) for k in range(n + 1)]


def elevate_coeffs(c, n):
    """E_{m->n} applied to a coefficient vector c of length m+1: (E c)_k = sum_j H_{n,m}(k,j) c_j."""
    m = len(c) - 1
    return [sum(Fr(comb(m, j) * comb(n - m, k - j), comb(n, k)) * c[j]
                for j in range(max(0, k - (n - m)), min(k, m) + 1)) for k in range(n + 1)]


# ----------------------------------------------------------------------------------------------
# Lagrange data for nodes 0,1,...,q
def poly_mul(a, b):
    out = [Fr(0)] * (len(a) + len(b) - 1)
    for i, ai in enumerate(a):
        for j, bj in enumerate(b):
            out[i + j] += ai * bj
    return out


def lagrange_derivs_at_0(q):
    """D[i][j] = j-th derivative at t = 0 of the Lagrange basis polynomial ell_i for the nodes 0..q."""
    D = []
    for i in range(q + 1):
        p = [Fr(1)]
        for l in range(q + 1):
            if l != i:
                p = poly_mul(p, [Fr(-l, i - l), Fr(1, i - l)])
        D.append([factorial(j) * p[j] for j in range(q + 1)])
    return D


_LAG = {}


def lag(q):
    if q not in _LAG:
        _LAG[q] = lagrange_derivs_at_0(q)
    return _LAG[q]


def lambda_nodes_weights(n, k, q):
    """Nodes z_{k,i} and weights w_{k,i} with lambda_{n,k}(g) = sum_i w_{k,i} g(z_{k,i}) (Section 5)."""
    x = Fr(k, n)
    h = dyadic_step(n, x)
    sg = 1 if x <= Fr(1, 2) else -1
    nodes = [x + sg * i * h / q for i in range(q + 1)]
    L = lag(q)
    m = [mu(n, k, j) for j in range(q + 1)]
    w = []
    for i in range(q + 1):
        s = Fr(0)
        for j in range(q + 1):
            s += L[i][j] * (Fr(sg * q) / h) ** j * m[j] / factorial(j)
        w.append(s)
    return nodes, w


def lambdas(f, n, q):
    """lambda_{n,k}(f), k = 0..n, for an exact function f (Fraction -> Fraction)."""
    out = []
    for k in range(n + 1):
        z, w = lambda_nodes_weights(n, k, q)
        out.append(sum(wi * f(zi) for wi, zi in zip(w, z)))
    return out


# ----------------------------------------------------------------------------------------------
# test functions: g = sum_{j<J} 2^-j psi(2^j y), psi(y) = {y}(1-{y})(1/2-{y});  G_r = r-fold antiderivative
def _frac(v):
    fl = v.numerator // v.denominator
    return fl, v - fl


def psi0(v):
    _, w = _frac(v)
    return w * (1 - w) * (Fr(1, 2) - w)


def psi1(v):
    _, w = _frac(v)
    return w * w * (1 - w) * (1 - w) / 4


def psi2(v):
    fl, w = _frac(v)
    return Fr(fl, 120) + (w ** 3 / 3 - w ** 4 / 2 + w ** 5 / 5) / 4


PSI = {0: psi0, 1: psi1, 2: psi2}
J_TERMS = 30
M_G = Fr(32, 5)  # rigorous Zygmund constant of g (any truncation): < 6.385 (see the paper, Section 8)


def G(r, y, J=J_TERMS):
    """G_r(y) = sum_{j<J} 2^(-j(r+1)) Psi_r(2^j y); G_r' = G_{r-1}, G_0 = g."""
    y = Fr(y)
    s = Fr(0)
    for j in range(J):
        s += Fr(1, 2 ** (j * (r + 1))) * PSI[r](y * 2 ** j)
    return s


# ----------------------------------------------------------------------------------------------
# barrier phi_n(x) = theta n^-alpha + (x(1-x)/n)^(alpha/2)
def phi_exact(n, k, alpha, theta):
    """Exact value for even alpha (a Fraction)."""
    assert alpha % 2 == 0
    x = Fr(k, n)
    return Fr(theta) / n ** alpha + (x * (1 - x) / n) ** (alpha // 2)


def sqrt_bounds(a, P):
    """Rational lower/upper bounds for sqrt(a), a >= 0 rational, with denominators 2^P (directed rounding)."""
    a = Fr(a)
    num = a.numerator * 4 ** P
    den = a.denominator
    # sqrt(a) * 2^P = sqrt(num/den) ; lo = floor, hi = ceil
    t = num // den  # floor(num/den)
    lo = isqrt(t)
    while (lo + 1) ** 2 * den <= num:
        lo += 1
    while lo * lo * den > num:
        lo -= 1
    hi = lo if lo * lo * den == num else lo + 1
    return Fr(lo, 2 ** P), Fr(hi, 2 ** P)


def phi_bounds(n, k, alpha, theta, P=200):
    """Rigorous rational bounds lo <= phi_n(k/n) <= hi (exact if alpha is even)."""
    if alpha % 2 == 0:
        v = phi_exact(n, k, alpha, theta)
        return v, v
    x = Fr(k, n)
    w = (x * (1 - x) / n) ** alpha  # phi - theta n^-a = sqrt(w)
    lo, hi = sqrt_bounds(w, P)
    base = Fr(theta) / n ** alpha
    return base + lo, base + hi


def binom_eval(coeffs, x):
    """sum_k coeffs[k] p_{n,k}(x) exactly, x a Fraction; uses a common denominator for speed."""
    from math import lcm
    n = len(coeffs) - 1
    x = Fr(x)
    p, qd = x.numerator, x.denominator
    L = 1
    for c in coeffs:
        L = lcm(L, Fr(c).denominator)
    tot = 0
    for k, c in enumerate(coeffs):
        c = Fr(c)
        tot += (c.numerator * (L // c.denominator)) * comb(n, k) * p ** k * (qd - p) ** (n - k)
    return Fr(tot, L * qd ** n)
