# Rows of the table in Step 5 (sheet N113): T1 exact, T2,T3,T4 rounded up, the bound computed from the rounded entries.
from fractions import Fraction as F
from math import ceil
q=lambda x:1+x+x**2+x**3+x**4; g=lambda x:1+x-q(x)/6; up=lambda x:F(ceil(x*1000),1000)
N=[F(1,2),F(7,10),F(9,10),F(11,10),F(27,20),F(37,20)]; m=None
for a,b in zip(N,N[1:]):
    T1=20-2*b; T2=up(F(147,10)*max((1-q(a)/18)**2,(1-q(b)/18)**2)); T3=up(F(45,32)*(1+b)**2); T4=up(F(35,32)*max(abs(min(g(a),g(b))),abs(1+b-q(a)/6))**2); L=T1-T2-T3-T4; m=L if m is None else min(m,L)
    print(f'$[{float(a):g},\\,{float(b):g}]$ & ${float(q(a)):.4f}$ & ${float(q(b)):.4f}$ & ${float(T1):.3f}$ & ${float(T2):.3f}$ & ${float(T3):.3f}$ & ${float(T4):.3f}$ & ${float(L):.3f}$\\\\')
print('smallest bound',float(m)); assert m>F(34,100)
