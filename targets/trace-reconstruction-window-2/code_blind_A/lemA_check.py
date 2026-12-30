# Curated by Paata Ivanisvili
# exact rational verification of the numerical facts used for Lemma A
from fractions import Fraction as Fr
pi_lo, pi_hi = Fr(314159,100000), Fr(314160,100000)
# (i)
x = pi_lo/Fr(212,100)                      # lower bound for pi/2.12
s, term = Fr(1), Fr(1)
for j in range(1,25):
    term = term*x/j; s += term             # s <= e^x
tau_hi = 1/s                               # e^{-pi/2.12} <= tau_hi
at_hi = tau_hi - tau_hi**3/3 + tau_hi**5/5 # arctan(tau) <= (alternating series)
cover = 1 - 4/pi_lo*at_hi
w = Fr(20023,10000)
tail = (1/pi_lo)*(1/(2600-w)+1/(2600+w))
print('tau_hi',float(tau_hi),'cover',float(cover),'tail',float(tail),'cover-2tail',float(cover-2*tail), cover-2*tail>Fr(715,1000))
# (ii)
a = Fr(212,100)-w; b = Fr(212,100)+w
at_a = a-a**3/3                            # arctan a >= a-a^3/3
ib = 1/b
at_b = pi_lo/2 - (ib-ib**3/3+ib**5/5)      # arctan b = pi/2-arctan(1/b)
M = (at_a+at_b)/pi_hi
print('M_lo',float(M), M>=Fr(4615,10000))
M0=Fr(4615,10000); c=1/Fr(2895,1000); d=4/Fr(715,1000)
fmin = Fr(579,100)*M0-(1+d*M0)**2/(4*c*d)
print('fmin',float(fmin), fmin>Fr(1012,1000), 'Rmax', float(2*Fr(1002,1000)/Fr(715,1000)))
import math
print('log2(5.84)',math.log(5.84,2),'log2(5.84)+0.001-1',math.log(5.84,2)-0.999)
print('2.002/0.9999',2.002/0.9999, '1-4rho^2', 1-4/2.002**2)
