# Curated by Paata Ivanisvili
# Section 5 (Theorem 4): the trapezoid and the hexagon, checked in rational arithmetic.
# Usage: python3 polygons.py
from fractions import Fraction as F
PLO, PHI = F(314159265358979, 10**14), F(314159265358980, 10**14)          # PLO < pi < PHI
def atan(x, up):                                                            # bound for arctan x, 0 <= x <= 1, partial sums of the alternating series
    s, t, k = F(0), F(x), 0
    n = 40 if x < F(9, 10) else 400
    for k in range(n): s += (-1)**k*t/(2*k+1); t *= x*x
    return s+t/(2*n+1) if up else s                                         # n is even: s is a lower bound, s + next term an upper bound
def area_moment(v):
    A = M = F(0)
    for (x0, y0), (x1, y1) in zip(v, v[1:]+v[:1]): c = x0*y1-x1*y0; A += c/2; M += c*(y0+y1)/6
    return A, M
def g(v, a, H, p): A, M = area_moment(v); assert 3*M > A*H; return (p*a*H*H+3*M)/((p+3)*(A+p*a*H))
d2 = lambda p, q: (p[0]-q[0])**2+(p[1]-q[1])**2
# trapezoid
a, H = F(3, 53), F(45, 53); L = [(-a, F(0)), (a, F(0)), (F(25, 53), H), (-F(25, 53), H)]
assert max(d2(p, q) for p in L for q in L) == 1
s = H*(F(1, 2)+atan(F(22, 45), False)/PHI); g5 = g(L, a, H, 5)
assert s > F(5474, 10000) and g5 == F(765, 4558) and s-g5 > F(3, 8) and s > F(1, 2)
print("trapezoid: diam = 1, s_L >= %.6f, g_5 = %s = %.6f, s_L-g_5-3/8 >= %.6f" % (s, g5, g5, s-g5-F(3, 8)))
# hexagon
V = [(F(15, 113), F(-112, 113)), (F(280, 449), F(351, 449)), (F(12, 37), F(35, 37))]
assert all(x*x+y*y == 1 for x, y in V)
h = F(112, 113); a, y1, y2 = V[0][0], V[1][1]+h, V[2][1]+h; w = [(x, y+h) for x, y in V]; L = [(-x, y) for x, y in w[:1]]+w+[(-x, y) for x, y in w[:0:-1]]
t1, t2 = (V[1][0]-V[0][0])/y1, (V[1][0]-V[2][0])/(y2-y1)
# t2 > 1: delta_2 = pi/2-arctan(1/t2)
s = y2/2+(y1*atan(t1, False)-(y2-y1)*(PHI/2-atan(1/t2, False)))/PHI if y1*atan(t1, False) > (y2-y1)*(PHI/2-atan(1/t2, False)) else None
g7 = g(L, a, y2, 7)
assert s is not None and s > F(10651, 10000) and g7 < F(2635, 10000) and s-g7 > F(4, 5)
print("hexagon: vertices on the unit circle, s_L >= %.6f, g_7 = %.6f, s_L-g_7-4/5 >= %.6f" % (s, g7, s-g7-F(4, 5)))
print("ALL TRUE")
