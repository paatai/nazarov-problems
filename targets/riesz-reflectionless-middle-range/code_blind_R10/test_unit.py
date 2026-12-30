# Curated by Paata Ivanisvili
from fractions import Fraction as Fr
import mpmath as mp
mp.mp.dps=60
bad=0; tight=0; n=0; wid=0
for l in open('unit.txt'):
    v=[float.fromhex(x) for x in l.split()]; a,b,c,d=map(Fr,v[:4]); n+=1
    P=[a*c,a*d,b*c,b*d]
    ok=Fr(v[4])<=min(P) and Fr(v[5])>=max(P) and Fr(v[6])<=a+c and Fr(v[7])>=b+d and Fr(v[8])<=a-d and Fr(v[9])>=b-c
    if c>0 or d<0: ok=ok and Fr(v[10])<=min(1/c,1/d) and Fr(v[11])>=max(1/c,1/d)
    m=lambda x: mp.mpf(x)
    e=mp.exp(m(v[12])); ok=ok and m(v[13])<=e<=m(v[14]); wid=max(wid,float((m(v[14])-m(v[13]))/e))
    g=mp.log(m(v[15])); ok=ok and m(v[16])<=g<=m(v[17]); wid=max(wid,float(m(v[17])-m(v[16])))
    co,si=mp.cos(m(v[18])),mp.sin(m(v[18])); ok=ok and m(v[19])<=co<=m(v[20]) and m(v[21])<=si<=m(v[22]); wid=max(wid,float(m(v[20])-m(v[19])),float(m(v[22])-m(v[21])))
    bad+=not ok; tight+=(Fr(v[4])<min(P)) or (Fr(v[5])>max(P))
print('unit tests',n,'violations',bad,'; products with strict outward rounding',tight,'; largest width of exp(rel),log,cos,sin',wid)
