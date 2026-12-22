# Curated by Paata Ivanisvili.
# Audit 1: numbers in the text (evidence only)
import numpy as np, mpmath as mp
from fractions import Fraction as F
from math import sqrt, pi, e, log
# ---- Section 4 in exact arithmetic
a, b, z = F(14,25), F(7,25), F(9,40)
assert a*a+2*a*b == 2*a*a
h_c = -2 - F(16,3)*z; s_c = z + F(8,3)*z*z; c0 = F(3,2)+F(8,3)+4*z; b_c = -z
print("(4.4): coefficients h, s, const, b:", h_c, s_c, c0, b_c)
print("sum: const", a*a+a*c0+4*b, float(a*a+a*c0+4*b), " h", 2*a*b+a*h_c, float(2*a*b+a*h_c), " s", b*b-b+a*s_c, " b", 1-b+a*b_c, float(1-b+a*b_c))
tot = a*a+a*c0+4*b + 2*(1-b+a*b_c)
print("bound at h=0.99:", float(tot + (2*a*b+a*h_c)*F(99,100)), " at h=1:", float(tot + (2*a*b+a*h_c)))
print("14 sqrt2/25 =", 14*sqrt(2)/25, " sqrt3-1 =", sqrt(3)-1)
# ---- r_0
x = mp.findroot(lambda x: 8*x**6-76*x**4+54*x**2+1, 0.89); print("root", x)
al = np.linspace(0, sqrt(2), 2000001); bb = np.sqrt(np.maximum(4-al**2,0))-sqrt(2); bb = np.maximum(bb,0)
f = 0.5*(al**(2/3)+bb**(2/3))**1.5; i = f.argmax(); print("max_A f/2 =", f[i], " at", al[i], bb[i])
# ---- Lemma 3.1, Remark 3.4
print("2 sqrt(pi/(2-sqrt2)) =", 2*sqrt(pi/(2-sqrt(2))), "; Remark 3.4 constant at n=1:", (1+4.64)/sqrt(pi), " limit:", 4.64/sqrt(pi))
print("4/sqrt(2 pi) =", 4/sqrt(2*pi), "; (log 2)^2/6 =", log(2)**2/6, " 1/16 =", 1/16)
# checks of kappa inequality
from math import lgamma
def lk(n): return n/2*log(pi)-lgamma(n/2+1)
assert all(lk(n) <= -0.5*log(pi*n)+n/2*log(2*pi*e/n)+1e-12 for n in range(1,3000))
assert all(lk(m)-lk(m+1) <= 0.5*log((m+2)/(2*pi))+1e-12 for m in range(1,3000))
