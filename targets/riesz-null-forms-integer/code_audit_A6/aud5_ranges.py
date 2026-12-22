"""Bookkeeping of Theorem 13.  Rules: (R1) restriction (s1,d), s1<d<=d1; (R2) Theorem 3(ii): s<=s1-1, d-s<=d1-s1; (R3) duality for the forms VL;
(R4) Theorem 8(a): (s,d) positive, 2s-d>=1 => (d-s,d) positive; (R5) min(s,d-s)<=m in every dimension (m=13 [A],[D]; m=14 Theorem 12).
End points of all intervals are integers (or half-integers through (R4)), so quarter-integers are enough for real s."""
from fractions import Fraction as Fr
T2 = [(15,56),(17,56),(19,56),(21,53),(23,53),(25,53),(27,53),(29,53),(31,53),(33,53),(35,53),(37,53),(43,57),(49,57)]
A3 = [(49,65),(61,76),(101,115),(201,214),(401,412)]; F60 = [(s,60) for s in (17,19,21,23,25,27,31)]
def make(pairs, m):
    base = pairs+[(d-s, d) for s, d in pairs]
    def rule(s, d): return min(s, d-s) <= m or any((s == a and d <= b) or (s <= a-1 and d-s <= b-a) for a, b in base)
    return lambda s, d: rule(s, d) or (2*(d-s)-d >= 1 and rule(d-s, d))
def report(name, ok):
    di = next(d for d in range(3, 300) if any(not ok(n, d) for n in range(2, d)))
    dr = next(d for d in range(3, 300) if any(not ok(Fr(k, 4), d) for k in range(5, 4*d)))
    opn = [n for n in range(2, di) if not ok(n, di)]; opr = [Fr(k, 4) for k in range(5, 4*dr) if not ok(Fr(k, 4), dr)]
    print('%s\n   all integers for d <= %d; open at d=%d: %s\n   all real s for d <= %d; open quarter-integers at d=%d: %s' % (name, di-1, di, opn, dr-1, dr, ' '.join(map(str, opr))))
full = make(T2+A3+F60, 14); report('Everything (Theorems 1, 3, 7, 8, 12, 13)', full)
report('Without the pairs of [A3]', make(T2+F60, 14)); report('With (49,65) as the only pair of [A3]', make(T2+A3[:1]+F60, 14))
report('With min(s,d-s) <= 13 instead of 14', make(T2+A3+F60, 13)); report('Only min(s,d-s) <= 14, (49,65) and the seven forms in dimension 60', make(A3[:1]+F60, 14))
report('Only min(s,d-s) <= 13, (49,65) and the seven forms in dimension 60', make(A3[:1]+F60, 13)); report('Without the new forms (state after [A5])', make(T2+A3, 14))
print('Largest d0 such that (n,d) is settled for all d <= d0, n = 15,...,30; and the same for (d-n,d):')
g = lambda n, F: next(d-1 for d in range(n+2, 2000) if not F(n, d)); c = lambda n, F: next(d-1 for d in range(n+2, 2000) if not F(d-n, d))
print('   ', ' '.join('%d:%d/%d' % (n, g(n, full), c(n, full)) for n in range(15, 31)))
