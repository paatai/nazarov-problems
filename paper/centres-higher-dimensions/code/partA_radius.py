# Curated by Paata Ivanisvili
# Program 1 for Theorem A (Section 4 of HIGHER_2.md): the inequality (4.7), that is E(s) < 0 for -3/5 <= s <= 3/5, where delta = arcsin s, cos a = 4/5 - s/3, 0 <= a <= pi/2, and
#   E(s) = 3 (a-delta) cos(delta) + (3/2)(sin(2a+delta) - sin(3 delta)) - (24/5)(sin(a+delta) - sin(2 delta)) - cos(a+delta)^2 cos(a).
# The parameter is a: s = 12/5 - 3 cos a increases from -3/5 to 3/5 for 0 <= a <= arccos(3/5). So no root and no arccos has to be cut off anywhere.
# Method: [0, a_max], a_max >= arccos(3/5), is divided into N equal pieces; on each piece E is evaluated once in ball arithmetic (a ball that contains the whole piece).
# A piece is accepted only if the upper end of the resulting ball is < -1/500; an undefined value (nan) makes this comparison false, and the program stops with an error.
# Run:  python3 partA_radius.py     (needs the package python-flint)      Expected last line:
#   E(s) < -1/500 for -3/5 <= s <= 3/5: PROVED, 6000 pieces, largest upper bound -0.0126
import sys
from flint import arb, ctx
ctx.prec = 80
def E(a):
    s = arb(12)/5-3*a.cos(); dl = s.asin()
    return 3*(a-dl)*dl.cos()+arb(3)/2*((2*a+dl).sin()-(3*dl).sin())-arb(24)/5*((a+dl).sin()-(2*dl).sin())-(a+dl).cos()**2*a.cos()
N = 6000; amax = arb((arb(3)/5).acos().upper()); h = amax/N; worst = -9.       # amax is an upper bound of arccos(3/5); the N pieces [hi,h(i+1)] cover [0,amax]
for i in range(N):
    v = E(h*(i+arb(1)/2)+h/2*arb(0, 1))
    if not v < -arb(1)/500: sys.exit('NOT PROVED at piece %d: %s' % (i, v))
    worst = max(worst, float(v.upper()))
print('values at s = -3/5, 0, 3/5:', E(arb(0)).str(6), E((arb(4)/5).acos()).str(6), E((arb(3)/5).acos()).str(6))
print('E(s) < -1/500 for -3/5 <= s <= 3/5: PROVED, %d pieces, largest upper bound %.4f' % (N, worst))
