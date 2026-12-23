# Curated by Paata Ivanisvili
"""Bookkeeping for Theorem 13 of constructor_A6.md (the rules (R2)-(R5) are those of code_A4/ranges.py).
(R1) (s,d) is positive if min(s,d-s) <= 14 (constructor_A5.md);  (R2) for a pair (s1,d1) of the list: s = s1, d <= d1;  (R3) for such a pair: 1 < s <= s1-1, d-s <= d1-s1;
(R4) the list contains with (s1,d1) also (d1-s1,d1) (Theorem 8 of constructor_A4.md);  (R5) if (s,d) is positive and 2s-d >= 1, then (d-s,d) is positive (Theorem 8(a) there).
End points are multiples of 1/2, so it is enough to test s in multiples of 1/4."""
T2 = [(15, 56), (17, 56), (19, 56), (21, 53), (23, 53), (25, 53), (27, 53), (29, 53), (31, 53), (33, 53), (35, 53), (37, 53), (43, 57), (49, 57)]
T4 = [(49, 65), (61, 76), (101, 115)]
T6 = [(17, 60), (19, 60), (21, 60), (23, 60), (25, 60), (27, 60), (31, 60)]


def closed(T):
    return sorted(set(T + [(d - s, d) for s, d in T]))


def make(LIST, m0):
    def pos0(s4, d):
        if min(s4, 4 * d - s4) <= 4 * m0:
            return True
        return any((s4 == 4 * a and d <= b) or (s4 <= 4 * (a - 1) and 4 * d - s4 <= 4 * (b - a)) for a, b in LIST)

    def pos(s4, d):
        dual = 4 * d - s4
        return pos0(s4, d) or (2 * dual - 4 * d >= 4 and dual > 4 and pos0(dual, d))
    return pos


def first_bad(pos, step):
    for d in range(3, 300):
        bad = [s4 / 4 for s4 in range(4 + step, 4 * d, step) if not pos(s4, d)]
        if bad:
            return d, bad


if __name__ == "__main__":
    for name, LIST, m0 in (("before (A, A3, A4)", closed(T2 + T4), 13), ("with A5", closed(T2 + T4), 14), ("with A5 and A6", closed(T2 + T4 + T6), 14)):
        pos = make(LIST, m0)
        di, bi = first_bad(pos, 4)
        dr, br = first_bad(pos, 1)
        print("%s: all integers s for d <= %d (first open: d = %d, s = %s); all real s for d <= %d (first open: d = %d, s near %s)" % (name, di - 1, di, [int(x) for x in bi], dr - 1, dr, br[:4]))
    pos = make(closed(T2 + T4 + T6), 14)
    for d in range(60, 78):
        print("d = %d: open integers s:" % d, [s for s in range(2, d) if not pos(4 * s, d)])
