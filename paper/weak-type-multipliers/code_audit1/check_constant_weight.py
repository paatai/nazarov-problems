# Osekowski's two-sided function (4.1) of [Os14]: is it concave along all steps with |eps|<=1 (not only eps=+-1)?  exact rational test
from fractions import Fraction as F
import random
random.seed(3)
def B(f,g,m):
    f,g=abs(f),abs(g)
    if f+g>=1 or m>=(f*f-g*g+1)/2: return F(1)
    if m<f*f-g*g+g: return 1-(1-g-m)**2/((1-g)**2-f*f)
    return 2*m-f*f+g*g
bad=0; n=0; worst=F(0)
for _ in range(400000):
    d=60
    f,g=F(random.randint(-80,80),d),F(random.randint(-80,80),d); m=abs(f)+F(random.randint(0,60),d)
    df=F(random.randint(-60,60),d); e=F(random.randint(-12,12),12); dm=F(random.randint(-60,60),d)
    a=(f+df,g+e*df,m+dm); b=(f-df,g-e*df,m-dm)
    if a[2]<abs(a[0]) or b[2]<abs(b[0]): continue
    n+=1; v=(B(*a)+B(*b))/2-B(f,g,m)
    if v>0: bad+=1; worst=max(worst,v)
print('steps tested:',n,' violations:',bad,' largest:',float(worst))
