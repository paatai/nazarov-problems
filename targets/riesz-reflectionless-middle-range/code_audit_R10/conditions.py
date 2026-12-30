# Curated by Paata Ivanisvili
# exact test (rational numbers) of (H2), (4.1), the exponents of H and the linear condition at x, term by term, from the certificate file
import sys
from fractions import Fraction as Fr
L=open(sys.argv[1]).read().strip().split('\n'); h=[Fr(int(x),1000) for x in L[1].split()[:9]]; s,s1,e,m,i0,j0,eta,eta1,eta2=h
T=[(w[0],int(w[1]),*[Fr(int(q),1000) for q in w[2:5]],int(w[5]),Fr(int(w[6]),10**9)) for w in (l.split() for l in L[2:])]
kap=s1-s; n0=1-kap/2; N=s1+1; jd=s+1-e-m; cz=-2*jd-2+j0; A=s+s1+2*e; tau1=max(e+j0,s+1-m)
print('s,s\',e,m',*[float(q) for q in (s,s1,e,m)],'kappa',float(kap),'n0',float(n0),'A',float(A),'tau1',float(tau1),'j_d',float(jd),'c_z',float(cz))
assert 2<s1<4-s and 0<n0<1 and 3*s<A<2+2*s and tau1<min(1+e,A-2*s) and s1-1+e>s and 0<i0<=s+1 and j0>=0 and m>0
assert 0<eta and 0<eta1<kap and j0<s1-1 and jd<s1-1 and cz>-N and eta2>0 and max(j0,jd)<s1-1
cnt={}; lead=Fr(0); worst={}
def req(name,have,need,ty):          # exponent of growth: near x and 0 'have' >= 'need'; at infinity the decay exponent
    d=have-need; worst[(ty,name)]=min(worst.get((ty,name),d),d); assert d>=0,(ty,name,have,need)
for ty,c,l,j,g,k,co in T:
    cnt[ty]=cnt.get(ty,0)+1
    if ty=='H': req('x',l,-i0,ty); req('0',j,-j0,ty); req('inf',-(l+j+g),m,ty); assert k==0; continue
    x=l+k+(1 if c==1 else 0); o=j+(1 if c==0 else 0); i=-(l+j+g+2*k+1)
    if ty=='B' and c==0 and l==-s-1 and k==0: lead+=co
    nx={'A':-s-2+eta/2,'B':-s-1-eta1/2,'C':-s-eta1}[ty]; no={'A':-j0-1,'B':-jd-1,'C':cz+1}[ty]; ni={'A':m+1,'B':(N+m+eta2)/2,'C':N+eta2-1}[ty]
    req('x',x,nx,ty); req('0',o,no,ty); req('inf',i,ni,ty)
print('terms',cnt,'; smallest slack in (4.1),(H1):',{a+' '+b:float(v) for (a,b),v in worst.items()}); print('sum of leading coefficients',lead,'n0*e/2 =',n0*e/2, lead==n0*e/2)
