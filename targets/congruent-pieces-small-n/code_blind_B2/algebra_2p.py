# Curated by Paata Ivanisvili
# Exact checks of the parametrisations, of l = sum chi(u_j) s_j (chi(u) = u^3) and of A = 4 area/sqrt3 for quadrilaterals whose
# angles are multiples of 30 degrees.  All side vectors are linear in two parameters (x, y); quadratic forms are compared at (1,0),(0,1),(1,1).
import itertools
from field24 import E, W, I, sin, cos, S3, Fr
from closing_checks import dirs, closed

is60 = sin(4).inv()
t3 = S3 * Fr(1, 3)


def area(a, s):
    d = dirs(a)
    return sum((E.of(s[i]) * s[j] * sin((d[j] - d[i]) // 15) for i, j in itertools.combinations(range(4), 2)), E()) * is60


def ell(a, s):
    return sum((E.of(x) * W(3 * (q // 15)) for x, q in zip(s, dirs(a))), E())


CASES = [
    # name, angles, side vector, l, A
    ('(60,90,120,90)', (60, 90, 120, 90), lambda x, y: (S3 * x - y, x + S3 * y, x - S3 * y, S3 * x + y),
     lambda x, y: 2 * S3 * (x - I * y), lambda x, y: E.of(4 * (x * x - y * y))),
    ('(60,30,120,150)', (60, 30, 120, 150), lambda x, y: (S3 * x - y, E.of(x), x - S3 * y, E.of(y)),
     lambda x, y: S3 * (x + I * y), lambda x, y: E.of(x * x - y * y)),
    ('(60,120,90,90)', (60, 120, 90, 90), lambda x, y: (E.of(2 * y), E.of(x), S3 * y, E.of(x + y)),
     lambda x, y: 3 * y + I * S3 * y, lambda x, y: E.of(2 * y * (2 * x + y))),
    ('(60,120,150,30)', (60, 120, 150, 30), lambda x, y: (E.of(y), E.of(x), S3 * y, E.of(x + 2 * y)),
     lambda x, y: 3 * y - I * S3 * y, lambda x, y: E.of(y * (2 * x + 2 * y))),
    ('(60,120,30,150)', (60, 120, 30, 150), lambda x, y: (E.of(y), E.of(x + y), S3 * y, E.of(x)),
     lambda x, y: -I * S3 * y, lambda x, y: E.of(y * (2 * x + y))),
    ('(60,120,60,120)', (60, 120, 60, 120), lambda x, y: (E.of(x), E.of(y), E.of(x), E.of(y)),
     lambda x, y: E(), lambda x, y: E.of(2 * x * y)),
    ('(60,60,120,120)', (60, 60, 120, 120), lambda x, y: (E.of(x + y), E.of(y), E.of(x), E.of(y)),
     lambda x, y: E.of(3 * y), lambda x, y: E.of(y * (2 * x + y))),
    ('(30,90,120,120)', (30, 90, 120, 120), lambda x, z: (S3 * z, E.of(x), E.of(z - x), E.of(z + x)),
     lambda x, z: S3 * z - 3 * I * x, lambda x, z: E.of(z * z + 2 * x * z - x * x)),
    ('(30,120,90,120)', (30, 120, 90, 120), lambda x, y: (x + S3 * y, E.of(x), E.of(y), y + S3 * x),
     lambda x, y: S3 * (y - I * x), lambda x, y: x * x + y * y + 2 * S3 * x * y),
]
if __name__ == '__main__':
    print('--- algebra_2p ---')
    for name, a, s, l, A in CASES:
        ok = True
        for x, y in ((1, 0), (0, 1), (1, 1)):
            v = s(x, y)
            ok &= closed(a, v) and ell(a, v) == l(x, y) and area(a, v) == A(x, y)
        print(name, 'directions', dirs(a), 'chi(u_j) =', [str(complex(W(3 * (q // 15)))) for q in dirs(a)], ' sides, l, A exact:', ok)
        assert ok
