# Curated by Paata Ivanisvili
# Pentagon with cyclic angles (120, 60, 60, y, 300-y), side j from corner j to j+1, directions 0, 120, 240, 60-y, 300.
# Numerical check, on random closed pentagons of this kind with 120 < y < 180, of the identities of Section 8:
#   s4 = |s1 + b w + s3 w^2|, w = e^{i 120 deg}, b = s2 - s5;   D^2 - s4^2 = 3Q;   4 area/sqrt3 = Q + 2 s1 (s5 - s3),
#   D = s1 + s2 + s3 - s5,  Q = s1 b + b s3 + s1 s3.
import cmath, math, random

random.seed(1)
W = cmath.exp(2j * math.pi / 3)
worst, count = 0.0, 0
while count < 5000:
    s1, s2, s3, s5 = [random.uniform(0.05, 2) for _ in range(4)]
    b = s2 - s5
    V = s1 + b * W + s3 * W ** 2                       # P4 + s4 e^{i(60-y)} = P5 = s5 w  gives  V = -s4 e^{i(60-y)}
    y = (60 - math.degrees(cmath.phase(-V))) % 360
    if not 120 < y < 180:
        continue
    count += 1
    s4 = abs(V)
    P = [0j, s1 + 0j, s1 + s2 * W, s1 + s2 * W + s3 * W ** 2, s5 * W]
    e4 = cmath.exp(1j * math.radians(60 - y))
    closing = abs(P[3] + s4 * e4 - P[4])
    area = sum((P[i].conjugate() * P[(i + 1) % 5]).imag for i in range(5)) / 2
    D, Q = s1 + s2 + s3 - s5, s1 * b + b * s3 + s1 * s3
    worst = max(worst, closing, abs(D * D - s4 * s4 - 3 * Q), abs(4 * area / math.sqrt(3) - Q - 2 * s1 * (s5 - s3)))
print('pentagons checked:', count, ' maximal error in the three identities: %.1e' % worst)
