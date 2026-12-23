# Curated by Paata Ivanisvili
# Exact checks (rational arithmetic) for Proposition 7.1 and for the optional one-sided example.
from fractions import Fraction as F


def f(u, v):                       # two-sided level sets, coordinates u=x+y, v=x-y, cost factor 4
    if abs(u) >= 1 or abs(v) >= 1:
        return 1 - 2 * abs(u + v)
    a, b = max(abs(u), abs(v)), min(abs(u), abs(v))
    if u * v >= 0:
        return -a - b - a * b
    if b <= F(1, 2):
        return (a - b) * (1 / (1 - b) - 2)
    return (2 * a - 1) * (2 * b - 1)


def H(u, v):
    return (1 if abs(u - v) >= 2 else 0) - 2 * abs(u + v)


def f1(p, q):                      # one-sided level sets, coordinates p, q, cost factor 1
    a, b = min(p, q), max(p, q)
    if a <= 0:
        return 1 - (b - a)
    if b <= 1:
        return (1 - a) * (1 - b)
    return (b - a) * (1 / b - 1)


def H1(p, q):
    return (1 if p + q <= 0 else 0) - abs(q - p)


def test(g, h, lo, hi, n, name):
    pts = [F(k, n) for k in range(lo * n, hi * n + 1)]
    bad = low = 0
    for x in pts:
        for y in pts:
            z = g(x, y)
            low += z < h(x, y)
            for d in (F(1, n), F(5, n), F(17, n), F(41, n)):
                bad += 2 * z < g(x + d, y) + g(x - d, y)
                bad += 2 * z < g(x, y + d) + g(x, y - d)
    print(name, 'lattice points', len(pts) ** 2, 'violations of concavity', bad, 'of the lower bound', low)


test(f, H, -2, 2, 30, 'Proposition 7.1:')
test(f1, H1, -3, 6, 12, 'one-sided example:')
c = F(7, 12)
A = lambda s: f(c + s, F(0)) / 2 + f(c - s, F(0))
B = lambda s: f(c, s) / 2 + f(c, -s)
S = [F(k, 480) for k in range(-1440, 1441)]
print('A: max', max(map(A, S)), ' B: max on the lattice %.9f' % max(map(B, S)), ' 290>17^2:', 290 > 17 ** 2)
ok = all(B(1 - t) == F(3, 4) - (29 * t + 10 / t) / 24 for t in (F(k, 100) for k in range(50, 101)))
print('formula for B on [0,1/2]:', ok, '; lower bound in (ii):', (1 - F(13, 6)) / 2 + (1 - F(11, 6)) / 11, '=', -F(2, 3) + F(1, 132))
A1 = lambda s: f1(1 + s, F(3)) / 2 + F(3, 4) * f1(1 - s, F(3))
B1 = lambda s: f1(F(1), 3 + s) / 2 + F(3, 4) * f1(F(1), 3 - s)
print('A1: max', max(map(A1, S)), ' B1: max on the lattice %.9f' % max(map(B1, S)), ' B1(0), B1(1), B1(2):', B1(F(0)), B1(F(1)), B1(F(2)))
T = [F(k, 100) for k in range(100, 301)]
print('formula for B1 on [0,2]:', all(B1(3 - t) == -F(1, 2) - t / 4 - 3 / (4 * t) - 1 / (2 * (6 - t)) for t in T),
      '; tangent bound:', all(1 / (6 - t) - F(1, 8) - t / 16 == (t - 2) ** 2 / (16 * (6 - t)) for t in T))
print('73/80 < 3 sqrt6/8 < 15/16:', F(73, 80) ** 2 < F(54, 64) < F(15, 16) ** 2)
print('lower bound in the one-sided (ii):', f1(F(0), F(7, 2)) / 2 + F(3, 4) * F(1, 5) * f1(F(0), F(5, 2)), '; f1(2,5/2) =', f1(F(2), F(5, 2)))
