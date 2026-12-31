# Curated by Paata Ivanisvili
# Test 4: transition. One atom, holes [a,b] and [-d,-c]; is 0 in the disc exactly when the explicit injective maps can reach c = 0 (up to the small rest)?
import numpy as np
from combdisc import solve
from test1 import two
from test3 import crange
pi=np.pi
for (a,b,d) in ((1.,1.5,1.5),(1.,1.5,1.8),(1.,1.5,2.2),(1.,1.5,2.6),(1.,1.5,3.),(1.,1.5,4.)):
    c,m1,mr,ml,A,C1=two(a,b,d); c0=-A*C1/m1; LA=pi*(1-mr-ml)
    lo,hi=crange(a,b,c,d,A,c0)
    p,pp=solve([('A',LA),('N',2*pi*ml),('A',LA),('N',2*pi*mr)],m1,nmid=16,ratio=0.55,hmin=1e-7)
    cs=-(p+pp).real; R=(p-pp).real
    print("a,b,c,d = %.2f %.2f %.4f %.2f m1=%.4f c(Z_0)=%.5f; disc: centre %.5f radius %.5f, real part %.5f to %.5f, criterion %s; explicit maps: %.5f to %.5f, reach 0: %s"%(a,b,c,d,m1,c0,cs,R,cs-R,cs+R,abs(cs)<=R,lo,hi,lo<=0<=hi))
