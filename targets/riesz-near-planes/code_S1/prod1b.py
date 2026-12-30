# Curated by Paata Ivanisvili
from prod1 import *
def amaxf(j,m):
    F=lambda a: m*(2*(Phi(bfroma(a))-Phi(a)))**j-1
    return brentq(F,1e-9,0.9999) if F(0.9999)<0 else 0.9999
print('n=1: union of m orthogonal copies of w^{(x)s}')
for m in (2,3,4,6,8,16,32,64,128,256,512,1024,4096):
    for j in range(8,80):
        a=amaxf(j,m); t=min((trace(aa,bfroma(aa),j,m,1)[0],aa) for aa in (a,0.9*a,0.8*a,0.6*a))
        if t[0]<0:
            print('m=%d s=%d d=%d tr/c=%.3e a=%.3f amax=%.3f'%(m,j,j*m,t[0],t[1],a),flush=True); break
print('all (j,m,n) with s<=24')
res=[]
for s in range(8,25):
    for j in range(1,s+1):
        if s%j: continue
        n=s//j
        for m in (2,3,4,5,6,7,8,10,12,16,20,24,32,48,64,100,200):
            a=amaxf(j,m); t=min((trace(aa,bfroma(aa),j,m,n)[0],aa) for aa in (a,0.9*a,0.8*a))
            res.append((s,t[0],j,m,n,t[1]))
    r=sorted([x for x in res if x[0]==s],key=lambda x:x[1])[:3]
    print(s,[(('%.3e'%x[1]),'j=%d m=%d n=%d a=%.3f'%x[2:]) for x in r],flush=True)
