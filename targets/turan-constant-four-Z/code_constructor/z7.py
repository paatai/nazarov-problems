# Curated by Paata Ivanisvili
# Test of Proposition 5: cost of one removal step, int log|p'/p - i lam| dw_E - log|p'(b)/p(b) - i lam|, against log(4/|E|); random lists with gaps in [g0,2g0], E = small intervals near the zeros of p, b = 0
import sys,random,math
import numpy as np
from flint import acb,arb,acb_mat,ctx
ctx.prec=300
random.seed(int(sys.argv[1])); g0=float(sys.argv[2]); dl=float(sys.argv[3]); worst=-9
def roots(a,b,y): return np.sort(np.roots((y-1)*np.poly(a)-(y+1)*np.poly(b)).real)
for it in range(int(sys.argv[4])):
    m=random.choice([1,2,3,4,6,8,10]); lam=[0.0]
    for _ in range(m): lam.append(lam[-1]+g0*random.uniform(1,random.choice([1.0,2.0])))
    K=random.randint(1,min(m,4)); cs=sorted(random.uniform(.05,.99) for _ in range(K)); ln=[random.random()+.05 for _ in range(K)]; s=sum(ln); ln=[dl*x/s for x in ln]
    a=np.array([c-l/2 for c,l in zip(cs,ln)]); b=np.array([c+l/2 for c,l in zip(cs,ln)])
    if K>1 and np.any(a[1:]<=b[:-1]+1e-4) or a[0]<=0 or b[-1]>1: continue
    tz=[]
    for j in range(m):
        i=j%K; tz.append(random.uniform(a[i],b[i]))
    row=lambda x:[(acb(0,1)*arb(l)*arb(x)).exp() for l in lam]
    A=acb_mat(m+1,m+1,[z for t in tz for z in row(t)]+row(-.313)); c=A.solve(acb_mat(m+1,1,[acb(0)]*m+[acb(1)]))
    def ld(x):
        e=[c[i,0]*z for i,z in enumerate(row(x))]; p=sum(e,acb(0)); d=sum((acb(0,1)*arb(l)*z for l,z in zip(lam,e)),acb(0)); q=d/p; return complex(float(q.real.mid()),float(q.imag.mid()))
    d=float(np.sum(b-a)); M=240; g=np.cos((np.arange(M)+.5)*np.pi/M); X=np.array([roots(a,b,y) for y in g])
    T=np.prod((X[...,None]-a)/(X[...,None]-b),axis=-1); dl_=np.sum(1/(X[...,None]-a)-1/(X[...,None]-b),axis=-1); w=1/((-2*T*dl_/(T-1)**2)*(d/2))/M
    v0=ld(0.0); L=max([lam[0],lam[-1]],key=lambda l:abs(v0-1j*l))
    F=sum(w.flat[i]*math.log(abs(ld(float(X.flat[i]))-1j*L)) for i in range(X.size))
    cost=F-math.log(abs(v0-1j*L))-math.log(4/d)
    if cost>worst: worst=cost; print("%.4f m=%d K=%d delta=%.3g gaps %s"%(cost,m,K,d,[round(lam[i+1]-lam[i],2) for i in range(m)]),flush=True)
