# Curated by Paata Ivanisvili
# Exponent arithmetic of Section 5 (exact fractions). Powers of n (resp. R).
from fractions import Fraction as F
import math
bad=[]
def chk(name,cond):
    if not cond: bad.append(name)
for num in range(1,100):
    eps=F(num,100); th=eps/6; k=math.ceil(F(10)/th); th0=th/40
    m=math.ceil(1+F(120)/th); m+= (m%2==0)
    chk('4theta<eps',4*th<eps); chk('delta>=n^-2',-4*th-1>=-2)
    chk('near points',-4*th+F(3,2)*th==-F(5,2)*th)
    chk('(5.4) term',F(3,2)-th/20*F(m-1,2)<=-1)
    # delta*L > n^-theta  =>  L^{-1/2} < n^{(theta-4theta)/2}
    chk('L^-1/2',(th-4*th)/2==-F(3,2)*th)
    chk('pi(dL)^1/2',(th/20-4*th)/2==th/40-2*th)
    chk('pi^-1/2k',F(10,2*k)<=th/2)
    a=th/2+2*th0+th/40-2*th; b=th/2+2*th0-F(3,2)*th
    chk('a=-1.425',a==-F(1425,1000)*th); chk('b=-0.95',b==-F(95,100)*th)
    chk('both<=-theta/2',max(a,b)<=-th/2)
    chk('pi<n^-10',-10*(1-F(1,2*k))+2*th0+F(1,2)<=-1)
    # plane, strip s<=L R^{-theta/20}, L<=2R (exponent 1)
    pref=1+th/2+2*th0
    chk('0.55',pref==1+F(55,100)*th)
    t1=pref-2*th+1; t2=pref+F(1,2)
    chk('t1',t1==2-F(145,100)*th and t1<2); chk('t2',t2<=F(3,2)+th and t2<2)
    chk('strip d<=Y',1+th+F(1,2)<2)
    chk('final',2-4*th>2-eps)
print('failures:',sorted(set(bad)) or 'none','for eps=0.01..0.99')
