# Curated by Paata Ivanisvili
"""Second checker, n = 4: (1) the boxes cover all solutions that are not balls; (2) the numbers in (G6), (G7), 2.5.
usage: python3 cover4.py cert_n4/*.json        Exact rationals only."""
import sys
from common import *
from cover3 import cover_ok, poly_positive, pmul, padd, scal


def numbers():
    f = fmpq
    out = []
    I0 = [I1, f(-3, 2), I1, f(-1, 4)]                                              # int (1-kv)^3
    I2 = [f(1, 3), f(-3, 4), f(3, 5), f(-1, 6)]                                    # int v^2 (1-kv)^3
    b = padd(scal(f(4, 3), I0), [f(-1, 3)])
    c = padd([I1], scal(-1, b))
    J2 = padd(scal(f(1, 3), pmul(b, pmul(b, b))), pmul(c, padd(scal(f(1, 4), pmul(b, b)), scal(f(1, 10), pmul(b, c)), scal(f(1, 60), pmul(c, c)))))
    out.append(('(G6) 1.412^2 J_2 - I_2 > 0 on [0,1]', poly_positive(padd(scal(f(1412, 1000) ** 2, J2), scal(-1, I2)))))
    out.append(('(G6) with 1.411 in place of 1.412 it is false', not poly_positive(padd(scal(f(1411, 1000) ** 2, J2), scal(-1, I2)))))
    out.append(('(G7) .9954^-4 < 1.019', 1 / f(9954, 10000) ** 4 < f(1019, 1000)))
    L, H = f(991, 1000), f(1019, 1000)
    D = lambda v: 1 / (v + v ** 2 + v ** 3)
    K1 = 9 * H ** 8 * (1 + 3 * H / L) * D(L)
    out.append(('2.5 K_1 = %.4f < 14.506' % float(K1), K1 < f(14506, 1000)))
    Gam = f(1, 7) + (f(1, 3) - f(1, 7)) * f(9, 4) * (1 - L ** 3) * (H ** 3 - 1)
    Jc = (1 / L + L * L / 2 - f(3, 2)) / (1 - L ** 3)                               # -P(L)/(1-L^3), P(v) = -(1/v + v^2/2 - 3/2)
    A0 = D(H)
    l = (D(L) - A0) / Jc
    s = Gam + H * H * Jc * K1 * K1 / (4 * l)
    out.append(('2.5 A_0 < 1/3 (monotony in (iii)), l > 0', A0 < f(1, 3) and l > 0))
    out.append(('2.5 final: %.6f < A_0 = %.6f' % (float(s), float(A0)), s < A0))
    return out


if __name__ == '__main__':
    ok, msg = cover_ok(sys.argv[1:], 1 / fmpq(1412, 1000), fmpq(9954, 10000), fmpq(1412, 1000), 3)
    print('cover n = 4:', 'COMPLETE' if ok else 'INCOMPLETE', '-', msg)
    N = numbers()
    for t, r in N:
        print('OK  ' if r else 'BAD ', t)
    sys.exit(0 if ok and all(r for _, r in N) else 1)
