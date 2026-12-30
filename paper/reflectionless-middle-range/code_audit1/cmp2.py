# Curated by Paata Ivanisvili
# The exact term list of the second program (gen11.py, file terms11.txt.exact) evaluated at random points and compared with own_M.py.
import random,mpmath as mp
from fractions import Fraction as Fr
from own_M import Cert
random.seed(7); c=Cert('/tmp/mr/run/cert_S_1333_1400.txt'); L=open('/tmp/mr/run/terms11.txt.exact').read().split('\n'); f=lambda x:mp.mpf(Fr(x).numerator)/Fr(x).denominator
w=L[0].split(); g0,g1=Fr(w[1]),Fr(w[2]); items=[]; i=1
while i<len(L) and L[i].strip():
    h=L[i].split(); ch=h[1]; e=(int(h[2]),int(h[3])); tau=tuple(map(int,h[4:7])); kz,n,m=map(int,h[7:10]); i+=1; D=[]; T=[]
    for _ in range(m): x=L[i].split(); D.append((int(x[1]),Fr(x[2]))); i+=1
    for _ in range(n): x=L[i].split(); T.append((tuple(map(int,x[:7])),Fr(x[7]))); i+=1
    items.append((ch,e,tau,kz,D,T))
print('items',len(items),'terms',sum(len(x[5]) for x in items))
def terms(ch,v,th,s):
    z=(s-mp.mpf('1.4')-f(g0))/f(g1); sg=s-mp.mpf('1.4'); C,S=mp.cos(th),mp.sin(th); half=mp.mpf(1)/2
    if ch=='I': r=v; P=mp.sqrt(1+2*v*C+v*v); cc=(1+P*P)/2; X=1/mp.sqrt(1+r*r); Y=1/(1+mp.sqrt(1+r*r)); v1=P
    elif ch=='0': P=v; r=mp.sqrt(1-2*v*C+v*v); cc=(1+P*P)/2; X=1/mp.sqrt(1+r*r); Y=1/(1+mp.sqrt(1+r*r)); v1=r
    else: P=1/v; r=mp.sqrt(1-2*P*C+P*P); cc=(1+P*P)/2/P**2; X=P/mp.sqrt(1+r*r); Y=P/(1+mp.sqrt(1+r*r)); v1=r/P
    M={}
    for (h,e,tau,kz,D,T) in items:
        if h!=ch: continue
        t=mp.mpf(0)
        for k,co in T: t+=f(co)*v**(mp.mpf(k[0])/1000)*v1**(mp.mpf(k[1])/1000)*cc**(mp.mpf(k[2])/2000)*C**k[3]*S**k[4]*X**k[5]*Y**k[6]
        for E,co in D: t+=f(co)*v**(mp.mpf(E)/1000)*(v1**(mp.mpf(110)/1000)-1)/v
        M[e]=M.get(e,0)+t*z**kz*v**(tau[0]*sg)*v1**(tau[1]*sg)*cc**(tau[2]*sg)
    return M
def own(ch,v,th,s):
    sp,l,m,i0,j0,eta,eta1,eta2=c.par(s); n0=1-(sp-s)/2; jd=s+1-l-m
    if ch=='I': p=(1+v*mp.cos(th),v*mp.sin(th)); w=(s+1,i0,s+3-eta,s+1+eta1); base=v
    elif ch=='0': p=(v*mp.cos(th),v*mp.sin(th)); w=(j0,j0,j0+2,2*jd+2-j0); base=v
    else: p=(mp.cos(th)/v,mp.sin(th)/v); w=(m,m,m+2,sp+1+eta2); base=1/v
    r=mp.sqrt((p[0]-1)**2+p[1]**2); C,S=(p[0]-1)/r,p[1]/r; k=[base**(x/2) for x in w]
    b=lambda x:((k[0]*x[0]+n0*k[2]*x[2]/r)*C-k[1]*x[1]*S,(k[0]*x[0]+n0*k[2]*x[2]/r)*S+k[1]*x[1]*C,k[2]*x[2],k[3]*x[3])
    return c.M(p,s,b)
worst=0; n=0
for ch in ('I','0','inf'):
    for _ in range(25):
        lv=-random.choice([random.random(),5*random.random(),60*random.random(),120*random.random()]); lv-=.7*(ch=='I'); mp.mp.dps=int(90+abs(lv)*2.5); v=mp.exp(mp.mpf(lv)); th=mp.mpf(random.uniform(.01,3.13)); s=mp.mpf(random.uniform(1.333,1.4)); a=terms(ch,v,th,s); b=own(ch,v,th,s)
        for (i,j),x in a.items(): worst=max(worst,abs(x-b[i][j])/(1+abs(x))); n+=1
        if (0,1) not in a: worst=max(worst,abs(b[0][1]))
print('points 75, entries',n,'largest difference',mp.nstr(worst,3))
