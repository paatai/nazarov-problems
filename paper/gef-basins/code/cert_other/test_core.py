"""negative and positive controls for the certificate routines (expected values in the comments)"""
from cert_core import *
d = Fraction(287, 200); r = Fraction(3, 2)
F = Fam([-d**2 * r**4, 0, r**4, 0, -d**2, 0, 1], eps=2.0**-30, R0=2.5)
# 1. self-intersecting polygon (bow tie) must be rejected
bow = [0j, 1 + 1j, 1 + 0j, 1j]
print('bow tie simple?', polygon_simple(bow)[0])
sqr = [0j, 1 + 0j, 1 + 1j, 1j]
print('square simple?', polygon_simple(sqr)[0])
# 2. winding around the zero b = 1.435 must be rejected; a square away from zeros accepted
box_b = [1.3 - 0.1j, 1.6 - 0.1j, 1.6 + 0.1j, 1.3 + 0.1j]
print('winding zero around b?', winding_zero(F, box_b)[0], winding_zero(F, box_b)[1])
box_0 = [-0.2 - 0.2j, 0.2 - 0.2j, 0.2 + 0.2j, -0.2 + 0.2j]
print('winding zero around 0 (no zero)?', winding_zero(F, box_0)[0])
# 3. wall with the wrong side must fail
fr = Frame(0.2925076361800j, math.pi)
P0 = 0.03 + 0.3095j
Lw, ok = build_wall(F, P0, +1, +1, 0.04, 1.435, 0.1)
print('left wall as left:', certify_wall(F, Lw, +1, +1)[0], ' as right:', certify_wall(F, Lw, +1, -1)[0])
# 4. krawczyk at a non-critical point must fail
print('krawczyk at 0.5+0.5j:', krawczyk(F, 0.5 + 0.5j, 1e-3)[0])
# 5. rouche around a non-zero must fail; trap disk outward at a zero must fail
print('rouche at 0.8:', rouche_disk(F, 0.8, 0.1)[0], ' trap outward at b:', trap_disk(F, 1.435, 0.1, 64, inward=False)[0])
# 6. cone block too large must fail (Re psi~ < 1 somewhere)
print('cone block 0.3x0.3:', cone_block(F, fr, 0.3, 0.3, 0.5, 20, 20)[0])
# 7. grid squares of the unit square with h = 1/4: 32 meet an edge, 4 are interior (must print True)
e, i = polygon_cells(sqr, 0.25)
print('unit square: 32 edge and 4 interior squares?', (len(e), len(i)) == (32, 4))
# 8. grad != 0 cover: squares around the saddle sigma or the zero b must be refused, squares right of T0 accepted
hc = 2.0 ** -7
for name, V in (('around sigma', [-0.02 + 0.28j, 0.02 + 0.28j, 0.02 + 0.30j, -0.02 + 0.30j]),
                ('around b', [1.42 - 0.01j, 1.45 - 0.01j, 1.45 + 0.01j, 1.42 + 0.01j]),
                ('right of T0', [0.04 + 0.28j, 0.06 + 0.28j, 0.06 + 0.30j, 0.04 + 0.30j])):
    e, i = polygon_cells(V, hc)
    print('grad != 0 cover %s:' % name, cover_cells(F, e + i, hc)[0])
