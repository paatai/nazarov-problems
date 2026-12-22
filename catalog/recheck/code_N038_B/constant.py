# reader B: enclosure of (18/pi) sum 8^-j (1+16^-j/4)^(-3/2) with integer and rational arithmetic only
from fractions import Fraction as F
from math import isqrt
S=10**60
def sqrt_lo(x): return F(isqrt((x.numerator*S*S)//x.denominator),S)
def sqrt_hi(x): return F(isqrt((x.numerator*S*S)//x.denominator)+1,S)
lo=hi=F(0); J=45
for j in range(J):
    x=1+F(1,4*16**j)           # a_j = 8^-j x^(-3/2) ; a_j^2 = 64^-j x^-3
    y=F(1,64**j)/x**3; lo+=sqrt_lo(y); hi+=sqrt_hi(y)
hi+=F(8,7)*F(1,8**J)           # tail: a_j < 8^-j
def atan(inv,n,upper):         # alternating series for arctan(1/inv); even number of terms = lower, odd = upper
    m=2*n+1 if upper else 2*n
    return sum(F((-1)**k,(2*k+1)*inv**(2*k+1)) for k in range(m))
pl=16*atan(5,45,False)-4*atan(239,20,True); ph=16*atan(5,45,True)-4*atan(239,20,False)
L,H=18*lo/ph,18*hi/pl
def dec(x,d): return str(x.numerator*10**d//x.denominator)
print("lower",dec(L,40)); print("upper",dec(H,40)); 
a=F(490166747677412907822,10**20); b=F(490166747677412907823,10**20)
print("claimed enclosure strict:", a<L and H<b, " width",float(H-L)); print("pi enclosure",float(ph-pl))
