# Curated by Paata Ivanisvili
# (1) The four weight certificates of Section 3.2, case II.4 (exact integers).  (2) The identity (2.2) and (2.4) on a real dissection into six
# congruent right trapezoids that is not edge to edge (coordinates: Z. He, manuscript of 10 December 2026, p. 5; point (x,y) = (x, sqrt3*y)).
# (3) The infeasible two-parameter family of pentagon.py.
import cmath, math


def types(a, tau):
    out = []

    def rec(j, rest, cur):
        if j == len(a) - 1:
            if rest % a[j] == 0:
                out.append(tuple(cur + [rest // a[j]]))
            return
        for m in range(rest // a[j] + 1):
            rec(j + 1, rest - m * a[j], cur + [m])
    rec(0, tau, [])
    return out


for a, w in (((30, 80, 110, 140), (3, -4, -1, 2)), ((30, 66, 96, 168), (1, 0, 1, -2)), ((30, 72, 102, 156), (1, 0, 1, -2)), ((20, 72, 92, 176), (1, 0, 1, -2))):
    dot = lambda m: sum(x * y for x, y in zip(w, m))
    ok = sum(w) == 0 and all(dot(m) > 0 for m in types(a, 60)) and all(dot(m) >= 0 for m in types(a, 180) + types(a, 360))
    print("certificate", w, "for", a, ":", ok, " corner types", types(a, 60))
r3 = math.sqrt(3)
P0 = [complex(x, r3 * y) for x, y in ((1 / 3, 0), (2 / 3, 0), (2 / 3, 1 / 6), (1 / 2, 1 / 6))]
P1 = [complex(4 / 3 - z.real, z.imag) for z in P0]
c = complex(1 / 2, r3 / 6)
pieces = [[c + (z - c) * cmath.exp(2j * math.pi * k / 3) for z in Q] for k in range(3) for Q in (P0, P1)]
area = lambda Q: sum((Q[i].conjugate() * Q[(i + 1) % 4]).imag for i in range(4)) / 2
print("areas sum to the triangle:", abs(sum(abs(area(Q)) for Q in pieces) - r3 / 4) < 1e-12)
tot, P, R = 0, 0, 0
for Q in pieces:                                       # traverse counterclockwise; kappa = (direction of side 1 = P0P1)^3
    direct = area(Q) > 0
    s = [Q[(i + 1) % 4] - Q[i] for i in range(4)]
    if not direct:
        s = [-z for z in s]
    tot += sum((z / abs(z)) ** 3 * abs(z) for z in s)
    k = (s[0] / abs(s[0])) ** 3
    P, R = (P + k, R) if direct else (P, R + k)
u = [Q0 / abs(Q0) for Q0 in (P0[1] - P0[0], P0[2] - P0[1], P0[3] - P0[2], P0[0] - P0[3])]
l = sum((x / u[0]) ** 3 * abs(P0[(i + 1) % 4] - P0[i]) for i, x in enumerate(u))
print("identity (2.2): sum of chi*length = %s, P*l + R*conj(l) = %s, 3L = 3;  P = %s, R = %s" % (complex(round(tot.real, 9), round(tot.imag, 9)), complex(round((P * l + R * l.conjugate()).real, 9), round((P * l + R * l.conjugate()).imag, 9)), complex(round(P.real, 6), round(P.imag, 6)), complex(round(R.real, 6), round(R.imag, 6))))
print("two-parameter family {2e5+e4, e1+e2+e3}: 2a5+a4 = 6 and a4+a5 = 9-6 = 3 give a5 = 3 (180 degrees), excluded")
