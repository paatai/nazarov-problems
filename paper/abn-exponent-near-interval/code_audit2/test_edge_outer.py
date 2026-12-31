# Curated by Paata Ivanisvili
# Tests of Lemma 5.4(a),(c), Lemma 5.5, Lemma 4.2 for random sets.
import numpy as np
from martin import Martin, gc
rng=np.random.default_rng(12345)
def rand_near(r,n,M):
    """n short components of total measure M in (1/2,1/2+r) and (-1/2-r,-1/2)"""
    while True:
        side=rng.integers(0,2,n)*2-1
        w=rng.dirichlet(np.ones(n))*M
        E=[(-.5,.5)]
        for s in (-1,1):
            ws=w[side==s]; k=len(ws)
            if k==0: continue
            free=r-ws.sum()
            if free<=0: break
            g=rng.dirichlet(np.ones(k+1)*0.7)*free
            x=.5
            for i in range(k):
                x+=max(g[i],1e-5*r); a=x; x+=ws[i]
                E.append((a,x) if s>0 else (-x,-a))
        else:
            E=sorted(E)
            if all(E[i+1][0]-E[i][1]>1e-9 for i in range(len(E)-1)) and E[-1][1]<.5+r: return E
def epm(U):
    e={1:0.,-1:0.}
    for a,b in U.E:
        if abs(0.5*(a+b))<.5: continue
        x,w=gc(400); t=.5*(a+b)+.5*(b-a)*x
        v=U.u(t)*np.sqrt((t-a)*(b-t))/np.sqrt(t*t-.25)
        e[1 if a>0 else -1]+=2/np.pi*np.sum(v)*w
    return e[-1],e[1]
wa=0; wc=0; w42=0
for it in range(150):
    r=10**rng.uniform(-4,-2); n=int(rng.integers(1,6)); M=r*10**rng.uniform(-2,-.05)
    U=Martin(rand_near(r,n,M)); em,ep=epm(U)
    wa=max(wa,(em+ep)/((1+2*r)*M))
    near=max(U.comp_max(j)[0] for j in range(U.N) if abs(U.cen[j])>.5)
    w42=max(w42,near/np.sqrt(2*M), (abs(U.max()[1]))/(2*np.sqrt(M)))
    for Lam in (4,8,16):
        ab=Lam*np.sqrt(r)
        if ab>1: continue
        for ph in np.linspace(-1.5,1.5,7):
            b=ab*np.exp(1j*ph); z=.5*np.cos(b)
            ex=U.uz(z)-(.5*np.sin(b)).real
            q=(ex/( (1/b).real)-ep)/((Lam**-2+ab**2)*M)
            wc=max(wc,q)
print("Lemma 5.4(a): max (e_-+e_+)/((1+2r)M) =",wa)
print("Lemma 5.4(c): largest constant needed =",wc)
print("Lemma 4.2: largest quotients (height on N, position) =",w42)
# Lemma 5.5
best=0
for it in range(200):
    rho=10**rng.uniform(-2,0); eta=10**rng.uniform(-6,-3)*rho
    n=int(rng.integers(1,5)); w=rng.dirichlet(np.ones(n))*eta
    pos=.5+rho*(1+rng.exponential(1,n)); 
    if rng.random()<.5: pos=pos*(rng.integers(0,2,n)*2-1)
    E=[(-.5,.5)]+[(p-wi/2,p+wi/2) for p,wi in zip(pos,w)]
    E=sorted(E)
    if any(E[i+1][0]-E[i][1]<=1e-9 for i in range(len(E)-1)): continue
    U=Martin(E); far=sum(b-a for a,b in E if abs(.5*(a+b))>.5)
    best=max(best,far/(2*U.d()))
print("Lemma 5.5: max measure/(2 d) =",best)
