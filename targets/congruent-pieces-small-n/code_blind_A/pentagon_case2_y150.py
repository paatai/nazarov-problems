# Curated by Paata Ivanisvili
# Pentagon (120,60,60,150,150), n odd: all directions are multiples of 30 deg, chi(u) = u^3, l = D + i s4,
# D = s1+s2+s3-s5.  Closing: s1 = (b+s3)/2, s4 = (sqrt3/2)(b-s3), b = s2-s5, so D = (3/2)(b+s3) > 0.
# (4): with p = P1-R1, q = P2+R2, rp = P1+R1, t = P2-R2: p s4 + q D = 0, 3L = rp D - t s4.  For odd n, p != 0.
# Scale D = 1: rho = s4 = -q/p > 0, lam = L = (rp + t q/p)/3 > 0, s1 = 1/3, s3 = 1/3 - rho/sqrt3,
# s2 = 2/3 + kap, s5 = 1/3 - rho/sqrt3 + kap, kap = (3/2)(lam^2/n - (1-rho^2)/3)  (from L^2 = n A).
# Only sides 1 and 2 can lie on the boundary of the triangle: lam = a1/3 + a2 (2/3 + kap), a1 + a2 <= n.
# All of this is rational; positivity of s3 and s5 is decided exactly (3 rho^2 < 1 etc.).
import sys
from fractions import Fraction as F

n = int(sys.argv[1]) if len(sys.argv) > 1 else 7
seen, hits, data = set(), [], 0
for n1 in range(n + 1):
    n2 = n - n1
    for p in range(-n1, n1 + 1, 1):
        if (p - n1) % 2 or p == 0:
            continue
        for rp in range(-n1, n1 + 1):
            if (rp - n1) % 2 or (rp - p) % 2 or abs(rp + p) > 2 * n1 or abs(rp - p) > 2 * n1:
                continue
            # P1 = (rp+p)/2 with |P1| <= #direct real etc.; it is enough that |P1|+|R1| <= n1:
            if abs(rp + p) // 2 + abs(rp - p) // 2 > n1:
                continue
            for q in range(-n2, n2 + 1):
                if (q - n2) % 2:
                    continue
                for t in range(-n2, n2 + 1):
                    if (t - q) % 2 or abs(t + q) // 2 + abs(t - q) // 2 > n2:
                        continue
                    data += 1
                    rho = F(-q, p)
                    if rho <= 0 or 3 * rho * rho >= 1:
                        continue                   # s4 > 0 and s3 > 0
                    lam = (rp + F(t * q, p)) / 3
                    if lam <= 0:
                        continue
                    kap = F(3, 2) * (lam * lam / n - (1 - rho * rho) / 3)
                    if F(2, 3) + kap <= 0:
                        continue
                    # s5 = 1/3 + kap - rho/sqrt3 > 0  <=>  1/3 + kap > 0 and (1/3+kap)^2 > rho^2/3
                    u = F(1, 3) + kap
                    if u <= 0 or 3 * u * u <= rho * rho:
                        continue
                    key = (rho, lam)
                    if key in seen:
                        continue
                    seen.add(key)
                    reps = [(a1, a2) for a1 in range(n + 1) for a2 in range(n + 1 - a1)
                            if a1 + a2 and F(a1, 3) + a2 * (F(2, 3) + kap) == lam]
                    if reps:
                        hits.append((rho, lam, kap, reps))
print('n =', n, 'data', data, 'admissible shapes', len(seen), 'with a side representation:', len(hits))
for h in hits:
    print('  rho', h[0], 'L/D', h[1], 'kappa', h[2], 'reps', h[3], 'sides', [round(float(x), 5) for x in
          (F(1, 3), F(2, 3) + h[2], 1 / 3 - float(h[0]) / 3 ** 0.5, h[0], 1 / 3 - float(h[0]) / 3 ** 0.5 + float(h[2]))])
