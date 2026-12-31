# Curated by Paata Ivanisvili
# Integrator's own check that the cells and steps (R1) to (R6) of the blind report (Section 3.8) cover the domain 0 <= a1 <= a3 <= pi/2-a1/2, a3 >= 1/10.
# Exact sweep in rational numbers: the a1-axis is cut at all end points; in each strip the needed interval of a3 must be covered.  pi is enclosed.
# The logs print six decimals.  cover.cpp ends each column at pi/2-a1/2+10^-9, printed for example as 1.570796; this explains the gap 3.3e-07 in the output for (R1), (R2).
# Usage: python3 cover_domain.py ../code_blind_part4/
import re,sys
from fractions import Fraction as Q
C=sys.argv[1] if len(sys.argv)>1 else './'; PL,PU=Q('3.14159265358979'),Q('3.14159265358980')   # PL < pi < PU
rd=lambda f:[tuple(map(Q,l.split()[1:5])) for l in open(C+f) if re.match(r'OK \d',l)]
main=rd('cover_main.out')+rd('cover_col2.out'); eq=rd('cover_eq.out'); print('cells',len(main),'+',len(eq))
def strips(cells,A,B,lo,hi,eps):  # needed: a3 in [lo(u),hi(u)] for a1 in [u,v]; returns the largest gap
    xs=sorted({A,B}|{x for c in cells for x in c[:2] if A<x<B}); gap=Q(0)
    for u,v in zip(xs,xs[1:]):
        z=lo(u); e=hi(u)
        for x1,y1,x3,y3 in sorted((c for c in cells if c[0]<=u and c[1]>=v),key=lambda c:c[2]):
            if x3<=z+eps: z=max(z,y3)
        gap=max(gap,e-z)
    return gap
T=Q(1,10); top=lambda a:PU/2-a/2
for eps in (Q(0),Q(1,10**6)): print('(R1), (R2), 0 <= a1 <= .945: tolerance %s, largest gap at the upper end %.2e'%(eps,float(strips(main,Q(0),Q('.945'),lambda a:max(a,T),top,eps))))
# (R5)+(R6), .945 <= a1 <= 1.0021
dia=[(Q('.945'),Q('.985'),Q('.945'),Q('1.0165')),(Q('.985'),Q('1.015'),Q('.985'),Q('1.0312')),(Q('1.015'),Q('1.0352'),Q('1.015'),Q('1.0413'))]
print('(R5), (R6), .945 <= a1 <= 1.0021: largest gap %.2e'%float(strips(dia+eq,Q('.945'),Q('1.0021'),lambda a:a,top,Q(0))))
# (R4)+(R5), 1.0021 <= a1 <= 1.0352: a3 <= pi/6+a1/2 by (R5), a3 >= pi/6+a1/2 by (R4), s=(pi/3-a1)/2 in [.006,.0226]
print('(R5) reaches pi/6+a1/2:',all(y3>=PU/6+y1/2 for x1,y1,x3,y3 in dia),'; (R4):',(PU/3-Q('1.0021'))/2<=Q('.0226'),'; (R3):',(PU/3-Q('1.0352'))/2<=Q('.006'))
