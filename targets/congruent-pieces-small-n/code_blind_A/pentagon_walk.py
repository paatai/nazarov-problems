# Curated by Paata Ivanisvili
# Boundary test for pentagons with angles 60 (A), 120 (B), x, y, z, x+y+z = 360, 0 < x, y, z < 180.
# Which corners can lie on the boundary of the triangle depends only on the vertex types with sum 60 and 180:
#  * at most one of x, y, z is <= 60, and then the other two are > 120 (their sum is >= 300).
#  * Case I: all of x, y, z > 60.  A type with sum 60 is one corner A.  A type with sum 180 has angles >= 60, so it is
#    (60,60,60), (60,120) or a pair (a, 180-a) with a, 180-a in {x,y,z,120,60}; two different angles of {x,y,z} have
#    sum > 180, so only a = 90 or a in {60,120} occurs.  The test depends only on which of x, y, z equal 90 or 120:
#    none; one 120; all 120; one 90 (no 120); {90,120,150}.
#  * Case II: x = 60.  Then y, z in (120,180) never occur in a type of sum 60 or 180 (180-y < 60).
#  * Case III: x < 60.  Then y + j x = 180 (j >= 1) would give z = 180 + (j-1)x >= 180; so y, z never occur in types
#    of sum 60 or 180, and those types depend only on whether 60/x, 120/x, 180/x are integers (60/x integer iff both
#    120/x and 180/x are).  Multiplicities enter the test only through "at least 1" and "at least 2".
#    Representatives: x = 50 (none), 40 (120/x only), 45 (180/x only), 30 (all).
# For each class we run the test of boundary_walk.py on a representative and print the types of sum 60 and 180 to
# check that the representative has exactly the types of its class.
from boundary_walk import possible, orders

CLASSES = [
    ('I: x,y,z > 60, none 90 or 120', (60, 120, 100, 110, 150)),
    ('I: exactly one of x,y,z = 120, none 90', (60, 120, 120, 100, 140)),
    ('I: x = y = z = 120', (60, 120, 120, 120, 120)),
    ('I: exactly one of x,y,z = 90, none 120', (60, 120, 90, 100, 170)),
    ('I: {x,y,z} = {90,120,150}', (60, 120, 90, 120, 150)),
    ('II: x = 60', (60, 120, 60, 140, 160)),
    ('III: x < 60, 120/x and 180/x not integers', (60, 120, 50, 140, 170)),
    ('III: x < 60, 120/x integer, 60/x not', (60, 120, 40, 150, 170)),
    ('III: x < 60, 180/x integer, 60/x not', (60, 120, 45, 140, 175)),
    ('III: x < 60, 60/x integer', (60, 120, 30, 160, 170)),
]

if __name__ == '__main__':
    for name, a in CLASSES:
        assert sum(a) == 540
        res = [(o,) + possible(o) for o in orders(a)]
        T1, T3 = res[0][2], res[0][3]
        # types of the representative in terms of angles
        ty = lambda T, o: sorted({tuple(sorted(o[i] for i in range(5) for _ in range(m[i]))) for m in T})
        print(name, '| representative', a, '| types 60:', ty(T1, res[0][0]), '180:', ty(T3, res[0][0]))
        for o, p, t1, t3 in res:
            if p:
                print('     order', o, 'NOT excluded')
        print('     excluded orders:', sum(1 for r in res if not r[1]), 'of', len(res), flush=True)
