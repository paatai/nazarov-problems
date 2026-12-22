"""Curated by Paata Ivanisvili

Exact computation for Proposition 4.9 of the paper, for all dimensions n at once (arithmetic in the field Q(n, b)).

For small t let K_t be the body with log rho = t x^4 + b t^2 x^6, x = <u, e>.  The program expands
    D(K) = -log E e^{n phi} - log E[e^{-n phi} (1+x phi')^{n-2} (1+x phi'-(1-x^2) phi''+(1-x^2) phi'^2)],   phi = log rho_K,
for K = K_t and for K = I K_t / kappa_{n-1}, that is, phi = log R(e^{(n-1) phi_t}), up to the order t^4.  It uses only
    E x^{2k} = 1*3*...*(2k-1) / (n(n+2)...(n+2k-2)),
    R(x^{2k}) = 1*3*...*(2k-1) / ((n-1)(n+1)...(n+2k-3)) * (1-x^2)^k .

Polynomials in x are dictionaries {exponent: coefficient}, power series in t are lists of such polynomials.
"""
from sympy import QQ, field, factor, symbols, Poly

ORD = 4
K, N, B = field("n,b", QQ)
one, zero = K(1), K(0)


def add(*ps):
    r = {}
    for p in ps:
        for k, v in p.items():
            r[k] = r.get(k, zero) + v
    return {k: v for k, v in r.items() if v != 0}


def scale(c, p):
    return {k: v*c for k, v in p.items()} if c != 0 else {}


def mul(p, q):
    r = {}
    for a, v in p.items():
        for c, w in q.items():
            r[a+c] = r.get(a+c, zero) + v*w
    return {k: v for k, v in r.items() if v != 0}


def sadd(*s):
    return [add(*[u[i] for u in s]) for i in range(ORD+1)]


def sscale(c, s):
    return [scale(c, p) for p in s]


def smul(s, u):
    r = [{} for _ in range(ORD+1)]
    for i in range(ORD+1):
        for j in range(ORD+1-i):
            r[i+j] = add(r[i+j], mul(s[i], u[j]))
    return r


ONE = [{0: one}] + [{} for _ in range(ORD)]


def compose(coef, s):
    """sum coef[k] s^k for a series s without a term of order 0"""
    assert not s[0]
    r, p = sscale(coef[0], ONE), ONE
    for k in range(1, ORD+1):
        p = smul(p, s)
        r = sadd(r, sscale(coef[k], p))
    return r


EXP = [one, one, one/2, one/6, one/24]
LOG = [zero, one, -one/2, one/3, -one/4]


def binomial_series(a):
    r = [one]
    for k in range(1, ORD+1):
        r.append(r[-1]*(a-(k-1))/k)
    return r


def moment(k, s):
    """1*3*...*(2k-1) / (s(s+2)...(s+2k-2))"""
    r = one
    for j in range(k):
        r = r*(2*j+1)/(s+2*j)
    return r


def mean(p):
    return sum((v*moment(a//2, N) for a, v in p.items() if a % 2 == 0), zero)


def radon(p):
    r = {}
    for a, v in p.items():
        assert a % 2 == 0
        w = {0: one}
        for _ in range(a//2):
            w = mul(w, {0: one, 2: -one})
        r = add(r, scale(v*moment(a//2, N-1), w))
    return r


def deriv(p):
    return {a-1: v*a for a, v in p.items() if a}


def log_of_mean(s):
    m = [{0: mean(p)} if mean(p) != 0 else {} for p in s]
    assert m[0] == {0: one}
    return [q.get(0, zero) for q in compose(LOG, [{}]+m[1:])]


def deficit(phi):
    d = [deriv(p) for p in phi]
    dd = [deriv(p) for p in d]
    xd = [mul({1: one}, p) for p in d]
    sq = smul(d, d)
    last = sadd(ONE, xd, [mul({0: one, 2: -one}, add(scale(-one, dd[i]), sq[i])) for i in range(ORD+1)])
    volume = log_of_mean(compose(EXP, sscale(N, phi)))
    polar = log_of_mean(smul(smul(compose(EXP, sscale(-N, phi)), compose(binomial_series(N-2), xd)), last))
    return [-(u+v) for u, v in zip(volume, polar)]


def intersection_body(phi):
    s = [radon(p) for p in compose(EXP, sscale(N-1, phi))]
    assert s[0] == {0: one}
    return compose(LOG, [{}]+s[1:])


if __name__ == "__main__":
    n, b, m = symbols("n b m")
    phi = [{}, {4: one}, {6: B}, {}, {}]
    dK = deficit(phi)
    dI = deficit(intersection_body(phi))
    c = 9*one/(N+1)**2
    diff = [u-c*v for u, v in zip(dI, dK)]
    assert dK[0] == dK[1] == 0 and diff[0] == diff[1] == diff[2] == diff[3] == 0
    a2 = dK[2].as_expr()
    print("D(K_t)                          = a t^2 + O(t^3),   a =", factor(a2))
    print("D(IK_t) - (3/(n+1))^2 D(K_t)    = gamma t^4 + O(t^5); the coefficients of t, t^2, t^3 vanish identically in n and b")
    gamma = diff[4].as_expr()
    best = -8*(n**2-4*n-7)/((n+1)*(n+12))
    num, den = gamma.as_numer_denom()
    q = Poly(num, b)
    A, L, C = [factor(x/den) for x in q.all_coeffs()]
    print("coefficient of b^2 in gamma:", A)
    print("maximum over b at b =", factor(-L/(2*A)))
    assert (best + L/(2*A)).together().as_numer_denom()[0].expand() == 0
    val = factor(gamma.subs(b, best))
    print("gamma for this b:", val)
    p = 27*n**10+1676*n**9+31974*n**8+316536*n**7+1807815*n**6+6059684*n**5+11431896*n**4+10201144*n**3+881728*n**2-4087680*n-2150400
    claim = 5184*(n-1)*(n-2)*p/((n+1)**3*(n+2)**4*(n+3)*(n+4)**2*(n+5)*(n+6)**2*(n+8)*(n+10)*(n+12)**2*(n+14))
    assert (val-claim).together().as_numer_denom()[0].expand() == 0
    print("this is the formula for gamma_n in the paper: True")
    coeffs = Poly(p.subs(n, m+3), m).all_coeffs()
    print("p(m+3) has only positive coefficients:", all(x > 0 for x in coeffs))
    for k in (3, 4, 5, 10, 100):
        print("n = %d: gamma_n / (a (3/(n+1))^2) = %.6g" % (k, float((claim/(a2*9/(n+1)**2)).subs(n, k))))
