# Curated by Paata Ivanisvili
# Attack on the claim (star): J=[0,1], t0=1, F a finite union of intervals, f(t)=e^{iht}-r e^{i phi} (d=2 pi/h).
# D(F,f) = int log|f/f(1)| d mu_F - log(|F|/4) must be >= 0 (for m>=2 the proofs give >= log 4 - 1.3812, resp. log 4 - 1.3688).
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0)
def nodes(M): return np.sin((np.arange(M)+.5)*np.pi/(2*M))**2
V={M:nodes(M) for M in (1500,20000)}
def D(iv,d,x,r,M=1500):
    a=iv[:,0]; l=iv[:,1]-iv[:,0]; c=np.concatenate([[0],np.cumsum(l)]); be=c[-1]
    y=be*V[M]; k=np.minimum(np.searchsorted(c,y,side='right')-1,len(a)-1); t=a[k]+(y-c[k])
    s0=np.sin(np.pi*(1-x)/d)**2; g=((1-r)**2+4*r*np.sin(np.pi*(t-x)/d)**2)/((1-r)**2+4*r*s0)
    return .5*np.mean(np.log(np.maximum(g,1e-300)))-np.log(be/4)
def clean(iv):
    iv=np.clip(iv,0,1); iv=iv[iv[:,1]-iv[:,0]>1e-9]
    if len(iv)==0: return None
    iv=iv[np.argsort(iv[:,0])]; out=[list(iv[0])]
    for p in iv[1:]:
        if p[0]<=out[-1][1]: out[-1][1]=max(out[-1][1],p[1])
        else: out.append(list(p))
    return np.array(out)
def make(par,m,d):
    # par: position of t0 in the period (zeta in (0,1/2] or beyond), log half lengths left/right of the zeros, asymmetries
    z=par[0]; x=1-z*d; Z=x-d*np.arange(m); w=np.exp(par[1:1+2*m]).reshape(m,2)*d
    return clean(np.stack([Z-w[:,0],Z+w[:,1]],1)),x
best={}
for trial in range(int(sys.argv[2]) if len(sys.argv)>2 else 400):
    m=int(rng.choice([1,2,2,2,3,3,4,5,8,20]))
    z=rng.uniform(.02,.98); d=rng.uniform(.98,1.3)/(m-1+z+rng.uniform(0,.6)); r=1. if rng.random()<.8 else float(np.exp(rng.normal(0,.7)))
    par=np.concatenate([[z],rng.uniform(-7,-.5,2*m)]); val=9e9; st=.8
    F,x=make(par,m,d)
    if F is None: continue
    val=D(F,d,x,r)
    for it in range(350):
        q=par+rng.normal(0,st,par.shape)*(rng.random(par.shape)<max(.3,2/len(par))); q[0]=np.clip(par[0]+rng.normal(0,.05*st),.005,.995)
        dd=d*np.exp(rng.normal(0,.05*st)); rr=r if r==1 else r*np.exp(rng.normal(0,.1*st))
        G,xx=make(q,m,dd)
        if G is None or G[:,1].max()>1+1e-12: continue
        v=D(G,dd,xx,rr)
        if v<val: par,d,r,val,x,F=q,dd,rr,v,xx,G
        elif it%40==39: st*=.75
    # number of relevant zeros as in Step 2
    ze=min((1-x)/d%1,1-(1-x)/d%1); r0=ze*d; Zs=x+d*np.arange(-60,60); mm=int(np.sum((Zs-r0<1)&(Zs+r0>0)))
    v=D(F,d,x,r,20000)
    if mm not in best or v<best[mm][0]: best[mm]=(v,d,ze,r,F[:,1].sum()-F[:,0].sum(),len(F))
for k in sorted(best): print('relevant zeros m=%d: min D = %.5f   (d=%.3f zeta=%.3f r=%.2f |F|=%.4f, %d intervals)'%((k,)+best[k]))
