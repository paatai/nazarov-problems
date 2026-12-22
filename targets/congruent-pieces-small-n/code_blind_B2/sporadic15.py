# Curated by Paata Ivanisvili
# Quadrilaterals whose angles are multiples of 15 degrees; character chi(e^{i15m}) = zeta_8^m (that is u -> u^3).
# A closed quadrilateral is v = v3 q0 + v4 q1, with q0, q1 over K = Q(sqrt2, sqrt3).
# M(v) = P l(v) + R lbar(v),  l(v) = sum eta_j v_j,  G(P,R) = C0 M(q1)^2 - C1 M(q0) M(q1) + C2 M(q0)^2  (= area form at the zero of M).
# For nu in Gal(K/Q) (given by 15m -> 15 k m, k = 1, 5, 7, 11) let G_nu be the form with all elements of K conjugated and eta_j unchanged.
# Printed: norms of Res(G_nu, G_nu') from Q(zeta_24) to Q, factored.
import itertools, math
from sympy import factorint
from field24 import E, W, I, sin, cos, S3, Fr


def shape(a, k=1):
    """a: angles / 15.  Returns directions / 15, q0, q1, C0, C1, C2 (conjugated by k), eta."""
    d = [0]
    for j in range(1, 4):
        d.append(d[-1] + 12 - a[j])
    assert d[-1] + 12 - a[0] == 24
    sn = lambda m: sin(k * m)
    isn = sn(d[1]).inv()
    q = []
    for e in (2, 3):
        s2 = -(sn(d[e]) * isn)
        s1 = -(s2 * cos(k * d[1]) + cos(k * d[e]))
        v = [s1, s2, E(), E()]
        v[e] = E((1,))
        q.append(v)
    for v in q:                                          # closing equations
        assert sum((v[j] * cos(k * d[j]) for j in range(4)), E()) == 0
        assert sum((v[j] * sn(d[j]) for j in range(4)), E()) == 0
    is60 = sn(4).inv()
    C = [E(), E(), E()]
    for i, j in itertools.combinations(range(4), 2):     # A(v) = sum_{i<j} v_i v_j sin(d_j-d_i)/sin60
        w = sn(d[j] - d[i]) * is60
        C[0] = C[0] + w * q[0][i] * q[0][j]
        C[1] = C[1] + w * (q[0][i] * q[1][j] + q[1][i] * q[0][j])
        C[2] = C[2] + w * q[1][i] * q[1][j]
    eta = [W(3 * m) for m in d]
    return d, q, C, eta


def form(a, k):
    """coefficients of P^2, PR, R^2 in G_nu"""
    d, q, C, eta = shape(a, k)
    l = [sum((eta[j] * v[j] for j in range(4)), E()) for v in q]
    lb = [sum((eta[j].conj(23) * v[j] for j in range(4)), E()) for v in q]
    p0, p1, r0, r1 = l[0], l[1], lb[0], lb[1]
    return (C[0] * p1 * p1 - C[1] * p0 * p1 + C[2] * p0 * p0,
            2 * C[0] * p1 * r1 - C[1] * (p0 * r1 + p1 * r0) + 2 * C[2] * p0 * r0,
            C[0] * r1 * r1 - C[1] * r0 * r1 + C[2] * r0 * r0)


def resultant(f, g):
    a, b, c = f
    x, y, z = g
    return (a * z - c * x) * (a * z - c * x) - (a * y - b * x) * (b * z - c * y)


def fac(r):
    r = Fr(r)
    if r == 0:
        return '0'
    m = dict(factorint(abs(r.numerator)))
    for p, e in factorint(r.denominator).items():
        m[p] = m.get(p, 0) - e
    return ' * '.join('%d^%d' % (p, e) for p, e in sorted(m.items()) if e) or '1'


if __name__ == '__main__':
    import random
    random.seed(4)
    for deg in ((15, 90, 120, 135), (15, 90, 135, 120), (30, 45, 120, 165), (30, 45, 165, 120)):
        a = tuple(x // 15 for x in deg)
        d, q, C, eta = shape(a)
        # floating point check of closing, area and l
        worst = 0
        for _ in range(100):
            x, y = random.uniform(-1, 1), random.uniform(-1, 1)
            v = [(complex(q[0][j]) * x + complex(q[1][j]) * y).real for j in range(4)]
            pt, pts = 0j, []
            for j in range(4):
                pts.append(pt)
                pt += v[j] * complex(math.cos(math.radians(15 * d[j])), math.sin(math.radians(15 * d[j])))
            area = sum((pts[i].conjugate() * pts[(i + 1) % 4]).imag for i in range(4)) / 2
            A = (complex(C[0]) * x * x + complex(C[1]) * x * y + complex(C[2]) * y * y).real
            worst = max(worst, abs(pt), abs(4 * area / math.sqrt(3) - A))
        F = {k: form(a, k) for k in (1, 5, 7, 11)}
        dens = sorted({p for f in F.values() for c in f for v in c.x for p in factorint(v.denominator)})
        print(deg, 'directions', [15 * x for x in d], ' geometry check %.0e' % worst, ' primes in denominators of the forms:', dens)
        base = sorted({p for k in (1, 5, 7, 11) for v in [x for u in shape(a, k)[1] for x in u] + shape(a, k)[2] for z in v.x for p in factorint(z.denominator)})
        print('    primes in the denominators of q0, q1 and of the coefficients of A (all conjugates):', base)
        good = []
        for k, m in itertools.combinations((1, 5, 7, 11), 2):
            N = resultant(F[k], F[m]).norm()
            s = fac(N)
            print('    conjugations', k, m, ': norm of the resultant =', s)
            if N != 0 and set(factorint(abs(N.numerator))) <= {2, 3}:
                good.append((k, m))
        print('    pairs whose resultant has a norm with the primes 2, 3 only:', good)
