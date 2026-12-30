# Curated by Paata Ivanisvili
# adversarial eigenvalue test of Theorem 16: maximize (E+(1/2)log T)/(pi T) over Sigma (1-5 components, |Sigma|=T fixed) for critical shapes S; intervals give about 1-1.27/T at S=interval
import numpy as np, time, sys
from advP import aD
shapes={'(1/4|.0369|3/4), critical two-interval shape':[(0,.25),(.2869,1.0369)],'(1/4|.038|1/2|.0558|1/4)':[(0,.25),(.288,.788),(.8438,1.0938)],'(1/4|.0002|1/2|.0369|1/4)':[(0,.25),(.2502,.7502),(.7871,1.0371)],'four equal, gaps .0006,.02,.05':[(0,.25),(.2506,.5006),(.5206,.7706),(.8206,1.0706)]}
rng=np.random.default_rng(4); T=float(sys.argv[1]); lim=float(sys.argv[2])
def build(p,n):
    w=np.exp(p[:n]); w=w/w.sum()*T; g=np.exp(p[n:2*n-1]); x=0.;o=[]
    for i in range(n): o.append((x,x+w[i])); x+=w[i]+(g[i] if i<n-1 else 0)
    return o
def val(S,p,n):
    Sg=build(p,n)
    if Sg[-1][1]>2.2*T: return -1
    return (aD(S,Sg)[0]+.5*np.log(T))/np.pi/T
print('reference: interval x interval %.4f'%((aD([(0,1.)],[(0,T)])[0]+.5*np.log(T))/np.pi/T))
for name,S in shapes.items():
    t0=time.time(); best=(0,); n1=(aD(S,[(0,T)])[0]+.5*np.log(T))/np.pi/T; c=0
    while time.time()-t0<lim:
        n=int(rng.integers(2,6)); p=np.concatenate([rng.uniform(-2.5,0,n),rng.uniform(np.log(.02),np.log(2.),n-1)]); f=val(S,p,n); s=.6
        for _ in range(45):
            q=p+s*rng.normal(size=2*n-1)*(rng.random(2*n-1)<.5); q[n:]=np.clip(q[n:],np.log(.002),np.log(6.)); g=val(S,q,n); c+=1
            if g>f: f,p=g,q
            else: s*=.965
            if time.time()-t0>lim: break
        if f>best[0]: best=(f,n,np.round(build(p,n),2).tolist())
    print('%-46s Sigma=interval: %.4f   best found: %.4f  n=%s %s  (%d evaluations)'%(name,n1,best[0],best[1],best[2],c),flush=True)
