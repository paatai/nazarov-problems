# Curated by Paata Ivanisvili
# Hostile audit A4, Corollaries 2 and 3: exact coverage of the pairs (s,d), s real, d integer, 1 < s < d.
# Written from the statements only (Theorems 1, 3 of riesz-null-forms-integer; Theorem 1 of constructor_A4.md); rational endpoints,
# open and closed ends kept apart.  Rules:
#   (R0) 1 < s <= 13;           (R0*) 0 < d-s <= 13 (Corollary 2);
#   (R1) (s1,d1) positive, d <= d1, s1 < d  => (s1,d);
#   (R2) (s1,d1) positive, 1 <= j = s1-s, 1 < s < d <= d1-j  => (s,d), that is  d-(d1-s1) <= s <= s1-1.
from fractions import Fraction as F
T2 = {15:56,17:56,19:56,21:53,23:53,25:53,27:53,29:53,31:53,33:53,35:53,37:53,43:57,49:57}
direct = [(s,d-s) for s,d in T2.items()]            # (order, codimension)
dual = [(k,s) for s,k in direct]
def sets(d, rects, codim13=True):
    S = [(F(1),False,F(13),True)]                   # (1,13]
    if codim13: S.append((F(d-13),True,F(d),False)) # [d-13,d)
    else: S.append((F(d-3),True,F(d),False))        # Theorem 1(c) of [N]
    for s1,k1 in rects:
        if s1 < d <= s1+k1: S.append((F(s1),True,F(s1),True))
        lo,hi = F(d-k1),F(s1-1)
        if lo <= hi: S.append((lo,True,hi,True))
    return S
def gaps(d, S):
    """complement of the union in (1,d) as a list of (a, a_included, b, b_included)"""
    pts = sorted({F(1),F(d)} | {x for a,_,b,_ in S for x in (a,b) if 1 < x < d})
    inside = lambda x: any((a < x or (a == x and ca)) and (x < b or (x == b and cb)) for a,ca,b,cb in S)
    cells = []                                      # alternate points and open intervals
    for i,p in enumerate(pts):
        if 1 < p < d: cells.append((p,p,inside(p)))
        if i+1 < len(pts): cells.append((p,pts[i+1],inside((p+pts[i+1])/2)))
    out = []
    for a,b,ok in cells:
        if ok: continue
        if a == b:
            if out and out[-1][2] == a and not out[-1][3]: out[-1][3] = True
            else: out.append([a,True,a,True])
        else:
            if out and out[-1][2] == a and out[-1][3]: out[-1][2:] = [b,False]
            else: out.append([a,False,b,False])
    return out
fmt = lambda g: ' '.join(('[' if c else '(')+f'{a},{b}'+(']' if e else ')') if a != b else '{'+str(a)+'}' for a,c,b,e in g) or 'none'
if __name__ == '__main__':
    import json
    for name,rects,c13 in (('[N] alone (14 pairs, s<=13, d-s<=3)',direct,False),('Corollaries 2 and 3 (28 pairs, min(s,d-s)<=13)',direct+dual,True)):
        print(name)
        first_real = first_int = None
        for d in range(2,75):
            g = gaps(d, sets(d,rects,c13)) if d > 2 else []
            ints = [m for m in range(2,d) if any((a < m or (a == m and ca)) and (m < b or (m == b and cb)) for a,ca,b,cb in g)]
            if g and first_real is None: first_real = d
            if ints and first_int is None: first_int = d
            if 50 <= d <= 58: print(f'  d={d}: open real s: {fmt(g)};  open integers: {ints}')
        print('  first d with an open real s:', first_real, '; first d with an open integer s:', first_int)
    # Corollary 2 by brute force from (d'-13,d') and rule (R2), on a grid of step 1/8
    bad = 0
    for d in range(2,80):
        for n in range(8+1,8*d):
            s = F(n,8)
            if d-s <= 13:
                ok = any(d < dp and 1 <= (dp-13)-s <= dp-d for dp in range(15, d+16)) or any(dp == d and s == dp-13 for dp in range(15,d+1)) or any(dp >= d and s == dp-13 for dp in range(15,d+16))
                bad += not ok
    print('Corollary 2, exceptions on the grid:', bad)
