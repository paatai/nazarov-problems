# Curated by Paata Ivanisvili
# adversarial sanity check of Prop. 1 for thinned random F in {0,1}^r: maximise P(|f|<=eps) over some structured f
import numpy as np
rng=np.random.default_rng(5)
r=11; X=((np.arange(2**r)[:,None]>>np.arange(r))&1); F=X[rng.random(2**r)<(2/3)**(r/2)]
D=(F[:,None,:]!=F[None,:,:]).sum(2); keep=[]
for i in range(len(F)):
    if all(D[i,j]>=2 for j in keep): keep.append(i)
F=F[keep]; print('r',r,'|F|',len(F),'min distance',(F[:,None,:]!=F[None,:,:]).sum(2)[~np.eye(len(F),dtype=bool)].min())
M=400000; Z=np.exp(2j*np.pi*rng.random((M,r)))
def dist(c):
    f=np.zeros(M,complex)
    for a,m in zip(c,F): 
        if a!=0: f+=a*np.prod(np.where(m==1,Z,1),axis=1)
    f=np.abs(f)/np.linalg.norm(c); return [float((f<=e).mean()) for e in (.3,.1,.03,.01,.003)]
print('eps = .3 .1 .03 .01 .003')
print('all ones ',dist(np.ones(len(F))))
print('random   ',dist(rng.normal(size=len(F))))
for k in (2,4,8):
    best=None
    for t in range(6):
        c=np.zeros(len(F)); idx=rng.choice(len(F),k,replace=False); c[idx]=rng.choice([-1,1],k); d=dist(c)
        if best is None or d[3]>best[3]: best=d
    print('%d terms  '%k,best)
