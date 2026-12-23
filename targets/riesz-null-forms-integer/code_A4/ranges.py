# Curated by Paata Ivanisvili
"""Bookkeeping for Theorem 10 of constructor_A4.md: which pairs (s,d) are positive by Theorems 1 and 3 of [A], Theorem 7 of [A3] and Theorems 8 and 9.

Rules (d integer, s real): (R1) min(s,d-s) <= 13;  (R2) for a pair (s1,d1) of the list: s = s1, d <= d1;  (R3) for such a pair: 1 < s <= s1-1, d-s <= d1-s1;
(R4) the list is closed under (s1,d1) -> (d1-s1,d1) (Theorem 8; all kernels of the tables are of the form VL with (K1), (K2));
(R5) if (s,d) is positive and 2s-d >= 1, then (d-s,d) is positive (Theorem 8(a)).
All end points are integers, so exact arithmetic with half-integers is enough: a union of closed intervals and points is tested on the points k/4 (end points and interior points).
"""
T2 = [(15, 56), (17, 56), (19, 56), (21, 53), (23, 53), (25, 53), (27, 53), (29, 53), (31, 53), (33, 53), (35, 53), (37, 53), (43, 57), (49, 57)]
T4 = [(49, 65), (61, 76), (101, 115), (201, 214), (401, 412)]
LIST = sorted(set(T2 + T4 + [(d - s, d) for s, d in T2 + T4]))


def pos0(s4, d):                                   # s = s4/4
    if min(s4, 4 * d - s4) <= 52:
        return True
    return any((s4 == 4 * a and d <= b) or (s4 <= 4 * (a - 1) and 4 * d - s4 <= 4 * (b - a)) for a, b in LIST)


def pos(s4, d):
    if pos0(s4, d):
        return True
    dual = 4 * d - s4                              # order d-s ; use (R5) for the pair (dual,d)
    return 2 * dual - 4 * d >= 4 and dual > 4 and pos0(dual, d)


def bad(d, step):
    return [s4 / 4 for s4 in range(4 + step, 4 * d, step) if not pos(s4, d)]


if __name__ == "__main__":
    print("closed list:", LIST)
    di = next(d for d in range(3, 200) if bad(d, 4))
    dr = next(d for d in range(3, 200) if bad(d, 1))
    print("all integers s, 1 < s < d, are covered for d <=", di - 1, "; first uncovered:", [(int(s), di) for s in bad(di, 4)])
    print("all real s, 1 < s < d, are covered for d <=", dr - 1, "; first uncovered (multiples of 1/4):", [(s, dr) for s in bad(dr, 1)])
    print("largest S with: all real s <= S and all d with d-s <= m are covered (m = codimension bound)")
    row = []
    for m in range(13, 46):
        S = 13
        while S < 450 and all(pos(s4, d) for s4 in range(4 * S + 1, 4 * S + 5) for d in range(s4 // 4 + 1, (s4 + 4 * m) // 4 + 1)):
            S += 1
        row.append((m, S if S < 450 else "all"))
    print(row)
    row = []
    for n in range(13, 60):
        d = n + 1
        while d < 700 and pos(4 * n, d):
            d += 1
        row.append((n, d - 1 if d < 700 else "all"))
    print("integers n: (n, all d up to)", row)
