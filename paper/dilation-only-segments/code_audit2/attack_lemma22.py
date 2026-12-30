# Curated by Paata Ivanisvili
# Paper audit 2: random attack on Lemma 2.2 / Remark 2.3 (three intervals) on a grid; evidence only.
import numpy as np, time
rng=np.random.default_rng(11); n=160
def dens():
    t=(np.arange(n)+.5)/n; k=rng.integers(1,5)
    f=np.min([rng.normal(0,1)*rng.choice([.3,3,12])*(t-rng.random())+rng.normal(0,.3) for _ in range(k)],axis=0)
    p=np.exp(f-f.max()); return p/p.sum()
def ok(q,c,dl):
    # |Q cap [t,y]| <= dl |t-y| for grid points t in closure of C'', all grid y
    Q=np.concatenate([[0],np.cumsum(q)]); g=Q-dl*np.arange(n+1)           # need g(y)-g(t)<=0 for y>t ; and Q(t)-Q(y)<=dl(t-y) for y<t
    ed=np.zeros(n+1,bool); ed[:-1]|=c; ed[1:]|=c; idx=np.where(ed)[0]
    sm=np.maximum.accumulate(g[::-1])[::-1]                                # max over y>=t
    h=Q-dl*np.arange(n+1); mi=np.minimum.accumulate(h)                     # min over y<=t of Q(y)-dl y ; need Q(t)-dl t <= Q(y)-dl y
    return (sm[idx]<=g[idx]+1e-9).all() and (h[idx]<=mi[idx]+1e-9).all()
worst=-9; cnt=0; t0=time.time(); tight=[]
while time.time()-t0<75:
    p=dens(); dl=rng.choice([.05,.2,.5,.8,.95]); c=np.zeros(n,bool)
    for _ in range(rng.integers(1,3)):
        a=rng.integers(0,n); b=min(n,a+rng.integers(1,n)); c[a:b]=True
    if rng.random()<.5: c[:]=False; c[:rng.integers(1,n-5)]=True
    if c.all(): continue
    q=np.zeros(n,int); free=np.where(~c)[0]
    order=free[np.argsort(-p[free]+ (rng.random(len(free))*p.max()*rng.choice([0,.3,1])))]
    for i in order:
        q[i]=1
        if not ok(q,c,dl): q[i]=0
    b=p[c].sum(); d=1-b**dl-p[q==1].sum(); m=max(dl,1-b**dl)
    if d<-1e-9: print('NEGATIVE d',d,dl); break
    z=(~c)&(q==0); i=0
    while i<n:
        if z[i]:
            j=i
            while j<n and z[j]: j+=1
            L=j-i
            for w in range(1,L//3+1):
                for st in range(1,(L-w)//2+1,max(1,L//12)):
                    for a in range(i,j-w-2*st+1,max(1,L//10)):
                        l1,l2,l3=p[a:a+w].sum(),p[a+st:a+st+w].sum(),p[a+2*st:a+2*st+w].sum(); cnt+=1
                        r=(l2-np.sqrt(l1*l3))*m-d
                        if r>worst: worst=r; arg=(dl,round(b,3),d,l2-np.sqrt(l1*l3))
            i=j
        else: i+=1
print('triples',cnt,' largest value of (l2-sqrt(l1 l3))*max(delta,1-b^delta) - d =',worst,arg)
