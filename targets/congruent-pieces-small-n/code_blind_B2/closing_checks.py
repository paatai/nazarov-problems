# Curated by Paata Ivanisvili
# Exact checks (field Q(e^{i15}), resp. floating point for shapes with a free angle) of the closing relations and of
# the inequalities between side lengths used in the report.
import math, random, itertools
from field24 import E, W, I, sin, cos, S2, S3, Fr

val = lambda z: complex(E.of(z)).real
c15, s15 = cos(1), sin(1)
one, zero = E((1,)), E()


def dirs(a):
    """angles in degrees -> directions of the sides 1..k; side j joins the corners j, j+1; side 1 has direction 0"""
    d = [0]
    for j in range(1, len(a)):
        d.append(d[-1] + 180 - a[j])
    assert d[-1] + 180 - a[0] == 360
    return d


def closed(a, v):
    d = dirs(a)
    return sum((E.of(x) * W(q // 15) for x, q in zip(v, d)), E()) == 0


def show(name, a, rows, ineq):
    """rows: side vectors for unit values of the free sides; ineq: list (text, coefficient vector of (left - right) in the sides)"""
    ok = all(closed(a, v) for v in rows)
    res = []
    for text, w in ineq:
        co = [sum((E.of(x) * E.of(y) for x, y in zip(w, v)), E()) for v in rows]
        res.append((text, [round(val(c), 4) for c in co], all(val(c) > 1e-9 or c == 0 for c in co) and any(val(c) > 1e-9 for c in co)))
    print(name, a, 'closing relations exact:', ok)
    for r in res:
        print('     %-22s coefficients in the free sides %s positive: %s' % r)
    assert ok and all(r[2] for r in res)


a, b, c, d, e = 30, 90, 120, 135, 165
r3, r2 = S3, S2
e_ = lambda j: tuple(int(i == j) for i in range(5))
sub = lambda i, j: tuple(int(m == i) - int(m == j) for m in range(5))
# sides (1,2,3,4,5); free sides 2,3,4; rows = side vectors for (s2,s3,s4) = unit vectors
show('(a,b,d,e,c)', (a, b, d, e, c), [(r3, 1, 0, 0, 2), (2 * c15, 0, 1, 0, r2), (r3, 0, 0, 1, 1)],
     [('|ab| > |ec|', sub(0, 3)), ('|ca| > |ec|', sub(4, 3))])
show('(a,b,e,d,c)', (a, b, e, d, c), [(r3, 1, 0, 0, 2), (2 * c15, 0, 1, 0, 2 * c15), (r3, 0, 0, 1, 1)],
     [('|ab| > |dc|', sub(0, 3)), ('|ca| > |dc|', sub(4, 3))])
show('(a,b,e,c,d)', (a, b, e, c, d), [(r3, 1, 0, 0, 2), (2 * c15, 0, 1, 0, 2 * c15), (r2, 0, 0, 1, 2 * s15)],
     [('|ab| > |ec|', sub(0, 2)), ('|da| > |ec|', sub(4, 2)), ('|ab| > |cd|', sub(0, 3))])
show('(a,b,c,e,d)', (a, b, c, e, d), [(r3, 1, 0, 0, 2), (r3, 0, 1, 0, 1), (r2, 0, 0, 1, 2 * s15)],
     [('|ab| > |ed|', sub(0, 3))])
show('(a,b,d,c,e)', (a, b, d, c, e), [(r3, 1, 0, 0, 2), (2 * c15, 0, 1, 0, r2), (2 * s15, 0, 0, 1, -2 * s15)],
     [('|ab| > |dc|', sub(0, 2))])
show('(a,b,c,d,e)', (a, b, c, d, e), [(r3, 1, 0, 0, 2), (r3, 0, 1, 0, 1), (2 * s15, 0, 0, 1, -2 * s15)], [('|ab| > |cd|', sub(0, 2))])
# in the order (a,b,c,d,e): |ab| = (r3/2)|cd| + cos15 |de| + (r3/2)|ea|
for v in [(r3, 1, 0, 0, 2), (r3, 0, 1, 0, 1), (2 * s15, 0, 0, 1, -2 * s15)]:
    v = [E.of(x) for x in v]
    assert v[0] == r3 * Fr(1, 2) * v[2] + c15 * v[3] + r3 * Fr(1, 2) * v[4]
print('     |ab| = (r3/2)|cd| + cos15|de| + (r3/2)|ea|: exact')
t3 = r3 * Fr(1, 3)
show('P2', (60, 90, 120, 150, 120), [(t3, 1, 0, 0, 2 * t3), (2 * t3, 0, 1, 0, t3), (1, 0, 0, 1, 0)],
     [('a > d', sub(0, 3)), ('a > c', sub(0, 2)), ('e > b', sub(4, 1))])
show('P3', (60, 90, 150, 120, 120), [(t3, 1, 0, 0, 2 * t3), (1, 0, 1, 0, 1), (1, 0, 0, 1, 0)],
     [('a > d', sub(0, 3)), ('a > c', sub(0, 2)), ('e > c', sub(4, 2))])
s4 = lambda i, j: tuple(int(m == i) - int(m == j) for m in range(4))
show('Q', (60, 60, 150, 90), [(1, 1, 0, 1), (2 * t3, 0, 1, t3)], [('a > b', s4(0, 1)), ('d > b', s4(3, 1))])
show('Q', (30, 45, 120, 165), [(2 * c15, 1, 0, r2), (2 * s15, 0, 1, -2 * s15)], [('|ab| - |ea| + |ce| > 0', (1, 0, 1, -1))])
show('Q', (30, 45, 165, 120), [(2 * c15, 1, 0, r2), (r3, 0, 1, 1)],
     [('|ab| > |ec|', s4(0, 2)), ('|ca| > |ec|', s4(3, 2)), ('|ab| > |ca|', s4(0, 3))])

# floating point: (60,40,160,100) and the shapes with a free angle
random.seed(5)
D = math.radians


def close_err(ang, s):
    return abs(sum(x * complex(math.cos(D(q)), math.sin(D(q))) for x, q in zip(s, dirs(ang))))


w = 0
for _ in range(1000):
    b_, c_ = random.random(), random.random()
    d_ = (b_ * math.sin(D(40)) + c_ * math.sin(D(20))) / math.sin(D(60))
    a_ = d_ / 2 + b_ * math.cos(D(40)) + c_ * math.cos(D(20))
    w = max(w, close_err((60, 40, 160, 100), (a_, b_, c_, d_)))
k1 = math.cos(D(40)) + math.sin(D(40)) / (2 * math.sin(D(60)))
k2 = math.cos(D(20)) + math.sin(D(20)) / (2 * math.sin(D(60)))
print('(60,40,160,100): closing error %.0e; a = %.4f b + %.4f c' % (w, k1, k2))
w, m = 0, 9
for _ in range(1000):                              # P1: (120,60,60,y,300-y) = trapezoid minus a triangle with the angle 120 at O
    e_1, f_1, s3, s5 = [random.random() for _ in range(4)]
    s4_ = math.sqrt(e_1 * e_1 + f_1 * f_1 + e_1 * f_1)
    y = 180 - math.degrees(math.acos((e_1 * e_1 + s4_ * s4_ - f_1 * f_1) / (2 * e_1 * s4_)))
    s = (s3 + e_1, s3 + e_1 + s5 + f_1, s3, s4_, s5)
    w = max(w, close_err((120, 60, 60, y, 300 - y), s))
    m = min(m, s[1] - s[3], s[0] - s[2])
print('P1: closing error %.0e; min of s2 - s4 and s1 - s3 on 1000 random shapes: %.4f' % (w, m))
w = 0
for _ in range(1000):                              # (60,120,y,z,90), y + z = 270
    y = random.uniform(90, 180)
    b_, c_, d_ = [random.random() for _ in range(3)]
    e__ = b_ + 2 / math.sqrt(3) * c_ * math.sin(D(240 - y)) + d_ / math.sqrt(3)
    a_ = math.sqrt(3) / 2 * d_ + e__ / 2 - b_ / 2 - c_ * math.cos(D(240 - y))
    w = max(w, close_err((60, 120, y, 270 - y, 90), (a_, b_, c_, d_, e__)))
print('(60,120,y,270-y,90): closing error %.0e' % w)

# (30,45,120,165) with |ea| = |ce| = 1: is (m |ab| + m' |bc|)^2 / A rational?
q = (r2 + r3 - 1) * Fr(1, 2)
p = 2 * c15 * q + 2 * s15
assert r2 * q - 2 * s15 == 1 and p == (1 + r3 + r2 * r3) * Fr(1, 2)
s = [p, q, one, one]
dd = dirs((30, 45, 120, 165))
assert closed((30, 45, 120, 165), s)
A = sum((s[i] * s[j] * sin((dd[j] - dd[i]) // 15) for i, j in itertools.combinations(range(4), 2)), E()) * sin(4).inv()


def coords(z):
    """coordinates in the basis 1, sqrt2, sqrt3, sqrt6 of K"""
    basis = [one, S2, S3, S2 * S3]
    M = [[bb.x[i] for bb in basis] + [z.x[i]] for i in range(8)]
    r = 0
    for col in range(4):
        piv = next(i for i in range(r, 8) if M[i][col] != 0)
        M[r], M[piv] = M[piv], M[r]
        M[r] = [v / M[r][col] for v in M[r]]
        for i in range(8):
            if i != r:
                M[i] = [v - M[i][col] * u for v, u in zip(M[i], M[r])]
        r += 1
    assert all(M[i][4] == 0 for i in range(4, 8))
    return [M[i][4] for i in range(4)]


rows = [coords(p * p), coords(2 * p * q), coords(q * q), coords(-A)]


print('(30,45,120,165), |ea| = |ce| = 1: |ab| = %.5f, |bc| = %.5f, A = %.5f' % (val(p), val(q), val(A)))
for nme, r in zip(('|ab|^2', '2|ab||bc|', '|bc|^2', '-A'), rows):
    print('     %-10s in the basis 1, r2, r3, r6: %s' % (nme, [str(v) for v in r]))
# coefficient of r6 in (m|ab| + m'|bc|)^2 - n A is (m^2 + m'^2)/2
assert [r[3] for r in rows] == [Fr(1, 2), 0, Fr(1, 2), 0]
print("     coefficient of r6 in (m|ab| + m'|bc|)^2 is (m^2 + m'^2)/2, in A it is 0: no solution for any n")
