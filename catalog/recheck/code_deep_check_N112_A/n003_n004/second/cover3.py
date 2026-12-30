# Curated by Paata Ivanisvili
"""Second checker, n = 3: (1) the boxes cover all solutions that are not balls; (2) the numbers in (F6), (F7), Prop. 1.5.
usage: python3 cover3.py cert_n3/*.json        Exact rationals only."""
import json
import sys
from common import *


def cover_ok(files, lo, hi, ratio, expo):
    """Every solution has lo <= L < hi and H <= min(L^-expo, ratio*L). Boxes sorted by L_1; on the part [u,v] of a box that is
    used, H* >= min(u^-expo, ratio*v) is enough (the first bound decreases in L, the second one increases)."""
    B = []
    for fn in files:
        C = json.load(open(fn))
        if C['opts'].get('k2', 0) != 0:
            return False, 'box with a restriction on k: ' + fn
        B.append((dec(C['L1']), dec(C['L2']), dec(C['H']), fn.split('/')[-1]))
    B.sort(key=lambda b: (b[0], b[1]))
    at = lo
    for l1, l2, H, name in B:
        if l2 <= at:
            continue
        if l1 > at:
            return False, 'gap [%s, %s]' % (at, l1)
        u, v = at, min(l2, hi)
        if H < min(1 / u ** expo, ratio * v):
            return False, 'H* too small: ' + name
        at = l2
        if at >= hi:
            return True, 'boxes cover [%s, %s]' % (lo, hi)
    return False, 'gap [%s, %s]' % (at, hi)


def poly_positive(p, a=fmpq(0), b=fmpq(1), depth=0):
    """p > 0 on [a,b]: exact Taylor bound at the centre, bisection"""
    if depth > 30:
        return False
    c, h = (a + b) / 2, (b - a) / 2
    q = p[:]
    n = len(q)
    for i in range(n):                                        # Taylor shift by c (Horner)
        for k in range(n - 2, i - 1, -1):
            q[k] += c * q[k + 1]
    if q[0] - sum((abs(q[k]) * h ** k for k in range(1, n)), O) > 0:
        return True
    return poly_positive(p, a, c, depth + 1) and poly_positive(p, c, b, depth + 1)


def pmul(p, q):
    r = [O] * (len(p) + len(q) - 1)
    for i, s in enumerate(p):
        for k, t in enumerate(q):
            r[i + k] += s * t
    return r


def padd(*ps):
    r = [O] * max(map(len, ps))
    for p in ps:
        for i, s in enumerate(p):
            r[i] += s
    return r


def scal(c, p):
    return [fmpq(c) * s for s in p]


def numbers():
    f = fmpq
    out = []
    # (F6): I_2(k) = int v^2 (1-kv)^2; J_2 = c-form; 1.69 J_2 - I_2 > 0 on [0,1]
    I2 = [f(1, 3), f(-1, 2), f(1, 5)]
    c = [O, f(3, 2), f(-1, 2)]
    c2 = pmul(c, c)
    J2 = padd([f(1, 3)], scal(f(-2, 3), c), scal(f(1, 2), c2), scal(f(-2, 15), pmul(c, c2)))
    D = padd(scal(f(169, 100), J2), scal(-1, I2))
    given = [f(23, 100), f(-119, 100), f(1087, 480), f(-2028, 1000), f(97175, 100000), f(-2535, 10000), f(169, 6000)]
    out.append(('(F6) coefficients of the text', D == given))
    out.append(('(F6) 1.69 J_2 - I_2 > 0 on [0,1]', poly_positive(D)))
    # (F7)
    L, H = f(997, 1000), f(102, 100)
    out.append(('(F7) 0.997^-3 < 1.0091 < 1.02', 1 / L ** 3 < f(10091, 10000) < H))
    # Prop. 1.5
    d, K0 = H / (L + H), f(2443, 1000)
    out.append(('1.5 (1-d) K_0^2 > K_0 + d', (1 - d) * K0 ** 2 > K0 + d))
    D2 = f(64, 25) * H ** 6 * K0 ** 2
    left = 1 / (H * (H + 1)) - f(5, 16) - f(15, 16) * (3 * H / 4) ** 2 * (1 - L * L) * (H * H - 1)
    right = (1 - L * L) * (H * d / 2) * (1 + K0 ** 2) * f(16, 25) * D2
    out.append(('1.5 final: left %.5f > right %.5f' % (float(left), float(right)), left > right))
    return out


if __name__ == '__main__':
    ok, msg = cover_ok(sys.argv[1:], fmpq(10, 13), fmpq(997, 1000), fmpq(13, 10), 2)
    print('cover n = 3:', 'COMPLETE' if ok else 'INCOMPLETE', '-', msg)
    N = numbers()
    for t, r in N:
        print('OK  ' if r else 'BAD ', t)
    sys.exit(0 if ok and all(r for _, r in N) else 1)
