# Curated by Paata Ivanisvili
# L^2 kernel K(tau) = sup |p(0)|^2/int_E |p|^2, p in H_{tau Lambda}, E a finite union of intervals in [0,1]:
# (MON) tau -> K(tau) nonincreasing? (GAP) does K increase when the first gap is closed (moving the components left of the gap to the right)? (X) K <= value for polynomials and the interval [1-|E|,1]
import numpy as np, flint, sys, time
from flint import acb, acb_mat, arb
flint.ctx.prec=700
def gram(lam,E):
    n=len(lam); G=acb_mat(n,n)
    for i in range(n):
        for j in range(n):
            d=arb(lam[j])-arb(lam[i])
            if i==j: G[i,j]=acb(sum((arb(b)-arb(a) for a,b in E),arb(0)))
            else: G[i,j]=sum((((acb(0,1)*d*arb(b)).exp()-(acb(0,1)*d*arb(a)).exp())/(acb(0,1)*d) for a,b in E),acb(0))
    return G
def lK(lam,E):
    n=len(lam); one=acb_mat([[1]]*n); return float((one.transpose()*(gram(lam,E).inv()*one))[0,0].real.log())
rng=np.random.default_rng(int(sys.argv[1])); t0=time.time(); st={}
while time.time()-t0<float(sys.argv[2]):
    m=int(rng.integers(1,9)); n=m+1; t=rng.integers(0,5)
    lam=np.sort(rng.random(n)) if t==0 else np.sort(np.where(np.arange(n)<rng.integers(1,n),0,1)+2e-3*rng.random(n)) if t==1 else np.arange(n)+0. if t==2 else np.sort(np.round(rng.random(n)*3)+2e-3*rng.random(n)) if t==3 else np.concatenate([[0],.5+2e-3*rng.random(n-2),[1]]) if n>2 else np.arange(n)+0.
    if lam[-1]-lam[0]<.1: continue
    lam=(lam-lam[0])/(lam[-1]-lam[0]); K=int(rng.integers(1,4)); c=np.sort(rng.random(2*K)); c[-1]=1.
    if np.min(np.diff(c))<.02: continue
    E=[(c[2*i],c[2*i+1]) for i in range(K)]; leb=sum(b-a for a,b in E)
    pol=np.log(sum((2*k+1)*np.polynomial.legendre.legval((2-leb)/leb,[0]*k+[1])**2 for k in range(n))/leb)
    for s in (.5,1.,1.5,2.,3.,4.,5.,6.):
        L=lam*s*m; k0=lK(L,E); k1=lK(L*1.01,E); r=st.setdefault(s,[0,-9,None,9,None,-99,None]); r[0]+=1; d=(k1-k0)/.01/m
        if d>r[1]: r[1]=d; r[2]=(m,int(t),np.round(c,2).tolist())
        if K>1:
            e=.01*(c[2]-c[1]); g=(lK(L,[(c[0]+e,c[1]+e)]+E[1:])-k0)/e/m
            if g<r[3]: r[3]=g; r[4]=(m,int(t),np.round(c,2).tolist())
        x=(k0-pol)/m
        if x>r[5]: r[5]=x; r[6]=(m,int(t),np.round(c,2).tolist())
for s in sorted(st): r=st[s]; print("s=%.1f (%d): max dlogK/dlog tau/m %.4f %s | min gap derivative %.4f %s | max (logK-logK_pol,int)/m %.4f %s"%(s,r[0],r[1],r[2],r[3],r[4],r[5],r[6]))
