# Curated by Paata Ivanisvili
# random test of Proposition 2.1:  int_E log^+( |sin tau|/|sin s| ) d nu <= log(4L/eps) , I=[s0,tau], nu = transplanted arcsine law
import numpy as np
rng=np.random.default_rng(7)
def margin(s0,tau,iv,n=4000):
    """iv: list of disjoint intervals (sorted) = E"""
    iv=[(a,b) for a,b in iv if b-a>1e-9]; len_=np.array([b-a for a,b in iv]); e=len_.sum(); cum=np.concatenate([[0],np.cumsum(len_)])
    # integrate in phi : x=e(1-cos phi)/2 , breakpoints: ends of intervals and zeros of sin
    br=[0.0]
    for (a,b),c in zip(iv,cum):
        br.append(c)
        k0=int(np.ceil(a/np.pi));
        for k in range(k0,int(np.floor(b/np.pi))+1): br.append(c+k*np.pi-a)
        br.append(c+b-a)
    br=np.unique(np.clip(br,0,e)); ph=np.arccos(np.clip(1-2*br/e,-1,1))
    g,w=np.polynomial.legendre.leggauss(24); q=(g+1)/2; tot=0; S=abs(np.sin(tau))
    for p0,p1 in zip(ph[:-1],ph[1:]):
        if p1-p0<1e-12: continue
        for (u,v) in ((p0,(p0+p1)/2),(p1,(p0+p1)/2)):       # graded towards both ends
            y=u+(v-u)*q**4; wt=w/2*4*q**3*abs(v-u)
            x=e*np.sin(y/2)**2; j=np.clip(np.searchsorted(cum,x,side='right')-1,0,len(iv)-1)
            s=np.array([iv[i][0] for i in j])+(x-cum[j])
            tot+=np.sum(wt*np.maximum(0,np.log(S/np.maximum(np.abs(np.sin(s)),1e-300))))
    return np.log(4*(tau-s0)/e)-tot/np.pi
best=9
for trial in range(60000):
    m=rng.integers(5)
    L=[0.5,1.5,3.5,6,12][m]*(0.3+rng.random()); s0=np.pi*rng.random(); tau=s0+L
    k=rng.integers(1,6)
    if rng.random()<0.5:
        p=np.sort(s0+L*rng.random(2*k)); iv=[(p[2*i],p[2*i+1]) for i in range(k)]
    else:                       # E close to the zeros
        eta=10**(-2.5*rng.random()); iv=[]
        for z in np.arange(np.ceil((s0-1)/np.pi),np.floor((tau+1)/np.pi)+1)*np.pi:
            a=max(s0,z-eta*rng.random()); b=min(tau,z+eta*rng.random())
            if b>a: iv.append((a,b))
        if not iv: continue
        ok=all(iv[i][1]<=iv[i+1][0] for i in range(len(iv)-1))
        if not ok: continue
    if sum(b-a for a,b in iv)<1e-7: continue
    v=margin(s0,tau,iv)
    if v<best: best=v;arg=(s0,tau,iv)
print("minimum of log(4L/eps)-U over random configurations:",best,arg)
