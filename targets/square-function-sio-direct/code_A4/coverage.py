# Curated by Paata Ivanisvili
# constructor_A4.md, Corollary 3: which pairs (s,d) follow from the 14 pairs of Table 2 of
# riesz-null-forms-integer/constructor_A.md, from the pairs with s = 13, and from their duals (d1-s1, d1).
# A positive pair (s1,d1) gives: s = s1, d <= d1; and all real s <= s1-1 with d-s <= d1-s1 (Theorem 3 there).
T2 = {15: 56, 17: 56, 19: 56, 21: 53, 23: 53, 25: 53, 27: 53, 29: 53, 31: 53, 33: 53, 35: 53, 37: 53, 43: 57, 49: 57}
pairs = [(s1, d1 - s1) for s1, d1 in T2.items()]
both = pairs + [(k, s) for s, k in pairs]

def covered(d, rect):
    pts, ivs = [], []
    for m in range(1, d):                       # integer points s = m, and open unit intervals (m, m+1)
        k = d - m
        ok = m <= 13 or k <= 13 or any((m == s1 or m <= s1 - 1) and k <= k1 for s1, k1 in rect)
        if m > 1 and not ok: pts.append(m)
        ok = m + 1 <= 13 or d - m <= 13 or any(m + 1 <= s1 - 1 and d - m <= k1 for s1, k1 in rect)
        if not ok: ivs.append((m, m + 1))
    return pts, ivs

for name, rect in (("Table 2 only", pairs), ("Table 2 and duals", both)):
    print(name)
    for d in range(49, 60):
        p, i = covered(d, rect)
        print(f"  d={d}: integers not covered {p}; open intervals of s not covered {i}")
