# Curated by Paata Ivanisvili
# n = 7 (or any odd n): quadrilaterals whose directions lie in a group with a real character chi, chi(e^{i60}) = -1:
# multiples of 20 degrees: chi(e^{i20k}) = (-1)^k; multiples of 12 degrees: chi(e^{i12k}) = (-1)^k.
# Then N*l = 3L with an odd integer N, 1 <= |N| <= n (N odd because n is odd), l = sum chi(u_j) s_j.
# With s_3 = 1, s_4 = t the area gives 9 n A(t) = N^2 l(t)^2, L^2 = n A, A = 4 area/sqrt3: at most two t for each |N|.
# Each side of the triangle is a sum of sides of at most n pieces: L = sum a_j s_j, a_j >= 0, sum a_j <= n.
# We solve for t in interval arithmetic and check all vectors a.
import sys, itertools
from mpmath import iv, mp, mpf
iv.dps = 40
mp.dps = 40


def cosd(d):
    return iv.cos(iv.pi * d / 180)


def sind(d):
    return iv.sin(iv.pi * d / 180)


def shape_data(a, step):
    d = [0]
    for j in range(1, 4):
        d.append(d[-1] + 180 - a[j])
    # sides as (const, coeff of t): s_3 = 1, s_4 = t; closing: s_2 sin d_2 = -(sin d_3 + t sin d_4), s_1 = -(...)
    s3, s4 = (iv.mpf(1), iv.mpf(0)), (iv.mpf(0), iv.mpf(1))
    s2 = tuple(-(s3[i] * sind(d[2]) + s4[i] * sind(d[3])) / sind(d[1]) for i in (0, 1))
    s1 = tuple(-(s2[i] * cosd(d[1]) + s3[i] * cosd(d[2]) + s4[i] * cosd(d[3])) for i in (0, 1))
    s = [s1, s2, s3, s4]
    chi = [(-1) ** (e // step) for e in d]
    l = tuple(sum(c * q[i] for c, q in zip(chi, s)) for i in (0, 1))
    # A(t) = 4 area/sqrt3 as quadratic (c0, c1, c2): area = 1/2 sum over i<j of s_i s_j sin(d_j - d_i)
    C = [iv.mpf(0)] * 3
    for i in range(4):
        for j in range(i + 1, 4):
            w = sind(d[j] - d[i]) * 2 / iv.sqrt(3)
            p, q = s[i], s[j]
            C[0] += w * p[0] * q[0]
            C[1] += w * (p[0] * q[1] + p[1] * q[0])
            C[2] += w * p[1] * q[1]
    return d, s, l, C


def roots(c0, c1, c2):
    D = c1 ** 2 - 4 * c2 * c0
    if D.b < 0:
        return []
    assert D.a > 0, 'discriminant not separated from 0'
    r = iv.sqrt(D)
    assert not (c2.a <= 0 <= c2.b)
    return [(-c1 + r) / (2 * c2), (-c1 - r) / (2 * c2)]


def check(a, step, n, verbose=True):
    d, s, l, C = shape_data(a, step)
    found = []
    undecided = []
    near = mpf(1)
    for N in range(1, n + 1, 2):
        k = iv.mpf(N * N) / (9 * n)
        for t in roots(C[0] - k * l[0] ** 2, C[1] - 2 * k * l[0] * l[1], C[2] - k * l[1] ** 2):
            sides = [q[0] + q[1] * t for q in s]
            if any(x.b <= 0 for x in sides):
                continue
            if not all(x.a > 0 for x in sides):
                undecided.append((N, float(t.mid)))   # a side of length 0 within the precision
                continue
            ll = l[0] + l[1] * t
            L = abs(ll) * N / 3
            # vectors a with sum <= n and value L
            rep = []
            for v in itertools.product(range(n + 1), repeat=4):
                if 1 <= sum(v) <= n:
                    val = sum(c * x for c, x in zip(v, sides))
                    diff = val - L
                    if diff.a <= 0 <= diff.b:
                        rep.append(v)
                    else:
                        near = min(near, mpf(min(abs(diff.a), abs(diff.b))))
            found.append((N, float(t.mid), [round(float(x.mid), 5) for x in sides], round(float(L.mid), 5), rep))
    return found, near, undecided


if __name__ == '__main__':
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    sets = [((20, 80, 120, 140), 20), ((40, 60, 100, 160), 20), ((60, 72, 96, 132), 12)]
    for S, step in sets:
        for perm in ((S[1], S[2], S[3]), (S[1], S[3], S[2]), (S[2], S[1], S[3])):
            a = (S[0],) + perm
            f, near, und = check(a, step, n)
            print(a, 'n =', n, ': admissible shapes', len(f), '; with a representation of L:', sum(1 for x in f if x[4]),
                  '; smallest |sum - L| otherwise: %.2e' % float(near), '; undecided:', und, flush=True)
            for x in f:
                if x[4]:
                    print('    N =', x[0], 't =', round(x[1], 6), 'sides', x[2], 'L', x[3], 'representations', x[4])
