"""Closure of the settled pairs under the rules: restriction (s1,d), s1<d<=d1; Theorem 3(ii): s<=s1-1, d-s<=d1-s1; duality.
Pairs of the tables: [A] Table 2 and [A3] Table 4 as listed in constructor_A4.md, Section 5.  Real s: exact, all end points are integers,
so it is enough to test integers and half-integers."""
from fractions import Fraction as Fr
T = [(15,56),(17,56),(19,56),(21,53),(23,53),(25,53),(27,53),(29,53),(31,53),(33,53),(35,53),(37,53),(43,57),(49,57),(49,65),(61,76),(101,115),(201,214),(401,412)]
base = T+[(d-s, d) for s, d in T]                                   # duality for the forms VL
def rule(s, d, m):                                                   # m: order/codimension settled in all dimensions
    if min(s, d-s) <= m: return True
    return any((s == a and d <= b) or (s <= a-1 and d-s <= b-a) for a, b in base)
def settled(s, d, m):                                                # Theorem 8(a): (s,d) positive, 2s-d>=1  =>  (d-s,d) positive
    return rule(s, d, m) or (2*(d-s)-d >= 1 and rule(d-s, d, m))
for m in (13, 14):
    print('all dimensions: min(s,d-s) <= %d' % m)
    dr = next(d for d in range(3, 200) if any(not settled(Fr(k, 2), d, m) for k in range(3, 2*d)))
    di = next(d for d in range(3, 200) if any(not settled(n, d, m) for n in range(2, d)))
    print('   all real s settled for d <= %d;  first open half-integers s at d=%d: %s' % (dr-1, dr, [str(Fr(k, 2)) for k in range(3, 2*dr) if not settled(Fr(k, 2), dr, m)]))
    print('   all integers settled for d <= %d; first open integers at d=%d: %s' % (di-1, di, [n for n in range(2, di) if not settled(n, di, m)]))
print('integers n: largest d0 such that (n,d) is settled for all d <= d0 (before / now)')
for n in range(13, 22):
    f = lambda m: next((d-1 for d in range(n+1, 1000) if not settled(n, d, m)), 'all')
    g = lambda m: next((d-1 for d in range(n+2, 1000) if not settled(d-n, d, m)), 'all')
    print('   n=%d: %s / %s ;   codimension %d: d <= %s / %s' % (n, f(13), f(14), n, g(13), g(14)))
s = Fr(27, 2); print('s=13.5: before d <=', next(d-1 for d in range(14, 1000) if not settled(s, d, 13)), ' codimension 13.5 (s=d-13.5): before d <=', next(d-1 for d in range(16, 1000) if not settled(d-s, d, 13)))

print('\nRange on the sheets before Theorem 12: the 14 pairs of [A], their duals, and min(s,d-s) <= 13 (no pairs of [A3], no duality for real s)')
A14 = T[:14]; b14 = A14+[(d-s, d) for s, d in A14]
def sheet(s, d): return min(s, d-s) <= 13 or any((s == a and d <= b) or (s <= a-1 and d-s <= b-a) for a, b in b14)
print('   integer n=14: d <=', next(d-1 for d in range(15, 999) if not sheet(14, d)), ';  n=d-14: d <=', next(d-1 for d in range(16, 999) if not sheet(d-14, d)))
for t in (Fr(53, 4), Fr(27, 2), Fr(55, 4)):
    print('   s=%s: d-s <= %s ;  d-s=%s: s <= %s' % (t, max(d-t for d in range(15, 400) if all(sheet(t, x) for x in range(15, d+1))), t, max(d-t for d in range(15, 400) if all(sheet(x-t, x) for x in range(15, d+1)))))
