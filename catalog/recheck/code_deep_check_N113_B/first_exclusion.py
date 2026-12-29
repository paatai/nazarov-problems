# Curated by Paata Ivanisvili
"""Lemma 5.2 (first exclusion): conditions (5.7) for n = 3..52, plus the standing facts
g_n < 4 (n=3..474), n B_n > 2, B_n < 2.15 (n=23..57).  Everything is an Arb comparison."""
from base import *

assert all(lt(g(n), 4) for n in range(3, 475)); 
print("g_n<4 for n=3..474; g_3=%s g_22=%s g_47=%s g_474=%s" % tuple(g(n).str(6, radius=False) for n in (3,22,47,474)))
assert all(gt(n*Bn(n), 2) and gt(un(n), 1) for n in range(3, 475))
assert all(lt(Bn(n), '2.15') for n in range(23, 475))
print("n B_n>2, u_n>1 for 3..474; B_n<2.15 for 23..474; B_23=%s B_57=%s" % (Bn(23).str(6, radius=False), Bn(57).str(6, radius=False)))
def test(n, choice, A0):
    z = zeta(n, choice)
    c1 = lt((n+2)*z, 1); c2 = gt(-z*A0*A0.log()/(1-A0), cplus(n))
    v = F(n, Rn(n)*A0**z); return c1 and c2 and lt(v, A0) and lt(A0, 1), v, z
for n in range(3, 53):
    if n <= 22: ch, A0 = 1, Amin(n)
    elif n <= 46: ch, A0 = 2, A('-2.51').exp()
    else: ch, A0 = 2, A('-2.30').exp()
    ok, v, z = test(n, ch, A0)
    print(n, ch, "A0=", A0.str(10, radius=False), " F_n=", v.str(10, radius=False), " (n+2)zeta=", ((n+2)*z).str(5, radius=False), " OK" if ok else " FAIL")
    assert ok
assert lt(A('-2.51').exp(), '.0813') and lt(A('-2.30').exp(), '.1003')
ok, v, z = test(23, 1, Amin(23)); print("n=23 with the first choice and A_min:", ok, v.str(8, radius=False), Amin(23).str(8, radius=False))
