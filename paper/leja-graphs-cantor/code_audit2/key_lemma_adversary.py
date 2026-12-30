# Curated by Paata Ivanisvili
# Corollary 6 of leja-graphs-cantor: maximize log I_tau(x_0,...,x_q) by a local search over the points AND their order,
# with |x_j-x_0| <= D (all j), |x_j-x_0| >= Delta (j<q), D/Delta = 10^3. The corollary: bounded independently of q.
import numpy as np,sys
def logI(x,lt):
    q=len(x)-1; L=np.log(np.abs(x[:,None]-x[None,:])+np.eye(q+1)); cum=np.vstack([np.zeros(q+1),np.cumsum(L,axis=0)])
    b=np.full(q+1,np.inf);b[0]=0.0
    for n in range(1,q+1): b[n]=np.min(b[:n]+lt+cum[n,n]-cum[:n,n])
    return b[q]-L[0,1:].sum()
D0,De=0.3,0.3e-3
def cantor(rng):                                                   # four-corner Cantor set, ratio 0.3, x_0=0
    k=rng.integers(0,7); w=np.array([0,1,1j,1+1j])*.7; z=w[rng.integers(1,4)]*.3**k
    for l in range(k+1,16): z+=w[rng.integers(4)]*.3**l
    return z
def gen(name,rng):
    while True:
        r=np.exp(rng.uniform(np.log(De),np.log(D0))); s=rng.choice([-1,1])
        if name=='ellipse': z=np.cos(s*r/.35)+.35j*np.sin(s*r/.35)-1
        elif name=='two circles': z=(np.exp(1j*s*2*r)-1)/2 if rng.random()<.6 else .02+0j+.12*(1+np.exp(1j*rng.uniform(0,2*np.pi)))
        elif name=='C^{1,1/2} curve': z=s*r+1j*(abs(r)**1.5*(1 if s>0 else .3))
        elif name=='Cantor': z=cantor(rng)
        elif name=='letter T (not claimed)': z=[r+0j,-r+0j,-1j*r][rng.integers(3)]
        elif name=='disc (control)': z=r*np.exp(2j*np.pi*rng.random())
        if De<=abs(z)<=D0: return z
def search(name,q,tau,it,seed):
    rng=np.random.default_rng(seed); lt=-np.log(tau); best=-1e9
    for start in range(3):
        x=np.array([0j]+[gen(name,rng) for _ in range(q)])
        if start==0: x[1:]=x[1:][np.argsort(np.abs(x[1:]))]        # near points first
        v=logI(x,lt)
        for i in range(it):
            y=x.copy(); m=rng.random(); j=rng.integers(1,q+1)
            if m<.6: y[j]=gen(name,rng)
            elif m<.8: k=rng.integers(1,q+1); y[j],y[k]=y[k],y[j]
            else: k=rng.integers(1,q+1); z=y[j]; y=np.insert(np.delete(y,j),k,z)
            if len(np.unique(y))<q+1: continue
            u=logI(y,lt)
            if u>=v or rng.random()<np.exp((u-v)/(0.3*(1-i/it)+1e-3)): x,v=y,u
            best=max(best,v)
    return best
qs=(6,12,24,48,96)
for tau in (1.0,0.5):
    for name in ('ellipse','two circles','C^{1,1/2} curve','Cantor','letter T (not claimed)','disc (control)'):
        print('tau=%.1f %-24s'%(tau,name),' '.join('q=%d: %6.2f'%(q,search(name,q,tau,int(4000*max(1,(q/12)**.5)),q)) for q in qs),' log(D/Delta)=%.2f'%np.log(D0/De),flush=True)
