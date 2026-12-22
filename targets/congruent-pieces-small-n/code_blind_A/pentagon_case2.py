# Curated by Paata Ivanisvili
# Pentagon with cyclic angles (120, 60, 60, y, 300-y), 120 < y < 180.  Corners 1..5, side j from corner j to j+1.
# Directions of the sides: 0, 120, 240, 60-y, 300.  Corner 1 at 0, P2 = s1, P3 = s1 + s2 w, P4 = P3 + s3 w^2, P5 = s5 w.
# (i) numerical check of: closing <=> s4 = |V|, V = s1 + (s2-s5) w + s3 w^2;  area*4/sqrt3 = A = Q + 2 s1 (s5 - s3),
#     Q = s1 b + b s3 + s1 s3, b = s2 - s5;  D^2 - s4^2 = 3Q, D = s1 + s2 + s3 - s5.
# (ii) n = 7, y != 150: with L = 1, N_1 (D - s4) = 3 = N_-1 (D + s4) (N odd, |N| <= 7), 7A = 1, a1 s1 + a2 s2 = 1:
#     exact solution of the polynomial system for every integer datum; report all solutions with positive sides and
#     120 < y < 180.
import cmath, math, random, itertools, sys
import sympy as sp

W = cmath.exp(2j * math.pi / 3)


def polygon(s1, s2, s3, s5):
    b = s2 - s5
    V = s1 + b * W + s3 * W ** 2
    s4 = abs(V)
    P = [0, s1, s1 + s2 * W, s1 + s2 * W + s3 * W ** 2, s5 * W]
    area = sum((P[i].conjugate() * P[(i + 1) % 5]).imag for i in range(5)) / 2 if isinstance(P[0], complex) else \
        sum((complex(P[i]).conjugate() * complex(P[(i + 1) % 5])).imag for i in range(5)) / 2
    d4 = cmath.phase(-V) * 180 / math.pi          # direction of side 4 = 60 - y (mod 360)
    y = (60 - d4) % 360
    return s4, area, y


if __name__ == '__main__':
    random.seed(0)
    worst = 0
    for t in range(2000):
        s1, s2, s3, s5 = [random.uniform(0.1, 2) for _ in range(4)]
        s4, area, y = polygon(s1, s2, s3, s5)
        if not (120 < y < 180):
            continue
        b = s2 - s5
        Q = s1 * b + b * s3 + s1 * s3
        A = Q + 2 * s1 * (s5 - s3)
        D = s1 + s2 + s3 - s5
        worst = max(worst, abs(4 * area / math.sqrt(3) - A), abs(D * D - s4 * s4 - 3 * Q))
    print('identity check (max error):', worst)

    s1, s3, s5 = sp.symbols('s1 s3 s5')
    n = 7
    sols = []
    count = 0
    for N1, Nm in itertools.product([v for v in range(-n, n + 1) if v % 2], repeat=2):
        l1, lm = sp.Rational(3, N1), sp.Rational(3, Nm)
        if not lm > l1:
            continue                       # s4 = (l_-1 - l_1)/2 > 0
        D, s4 = (l1 + lm) / 2, (lm - l1) / 2
        Q = l1 * lm / 3
        for a1 in range(0, n + 1):
            for a2 in range(0, n + 1 - a1):
                if a1 + a2 == 0:
                    continue
                count += 1
                b = D - s1 - s3
                s2 = b + s5
                eqs = [sp.expand(s1 * b + b * s3 + s1 * s3 - Q),
                       sp.expand(Q + 2 * s1 * (s5 - s3) - sp.Rational(1, n)),
                       sp.expand(a1 * s1 + a2 * s2 - 1)]
                G = sp.groebner(eqs, s5, s3, s1, order='lex')
                if list(G.exprs) == [1]:
                    continue
                if not G.is_zero_dimensional:
                    print('NOT ZERO-DIMENSIONAL', N1, Nm, a1, a2, G.exprs)
                    continue
                for so in sp.solve(list(G.exprs), [s5, s3, s1], dict=True):
                    vals = [complex(sp.N(so[v], 30)) for v in (s1, s3, s5)]
                    if any(abs(v.imag) > 1e-20 for v in vals):
                        continue
                    v1, v3, v5 = [v.real for v in vals]
                    v2 = float(D) - v1 - v3 + v5
                    if min(v1, v2, v3, v5) <= 1e-12:
                        continue
                    S4, area, y = polygon(v1, v2, v3, v5)
                    ok = 120 < y < 180 and abs(S4 - float(s4)) < 1e-9
                    sols.append((N1, Nm, a1, a2, v1, v2, v3, float(s4), v5, y, ok))
    print('systems solved:', count, ' positive real solutions:', len(sols))
    for x in sols:
        print('  N1=%d N-1=%d a=(%d,%d) sides=(%.5f, %.5f, %.5f, %.5f, %.5f) y=%.4f  %s' % (x[:4] + x[4:10] + ('ADMISSIBLE' if x[10] else 'y out of range or s4 mismatch',)))
