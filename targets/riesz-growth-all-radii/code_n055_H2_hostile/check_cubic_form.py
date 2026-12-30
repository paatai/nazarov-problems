# Curated by Paata Ivanisvili
# own test of Lemma 3.2, (3.3): h(nu) <= C int V.W dnu with V = K_s*nu, W = K_3*nu, for random positive measures (Gaussian clusters) in R^d.
# int V.W dnu = E[K_s(x-z).K_3(x-y)], h(nu) = E[max(|x-y|,|x-z|)^(-s-3)]/(s+3) with independent x, y, z ~ nu; stratified over triples of clusters.
import numpy as np
rng=np.random.default_rng(7)
def trial(d,s,n,kind):
    m=rng.integers(2,5)
    if kind==0: c=rng.normal(size=(m,d))/np.sqrt(d)*np.exp(rng.uniform(-2,2,m))[:,None]          # random positions
    else: e=np.zeros(d); e[0]=1.; c=np.outer(np.cumsum(np.exp(rng.uniform(-2,2,m))),e)             # collinear clusters
    sig=np.exp(rng.uniform(-3,.5,m))/np.sqrt(d); w=np.exp(rng.normal(0,2,m)); w/=w.sum(); S=lambda i:c[i]+sig[i]*rng.normal(size=(n,d))
    J=vJ=h=0.
    for i in range(m):
        for j in range(m):
            for l in range(m):
                x,y,z=S(i),S(j),S(l); a,b=x-y,x-z; ra,rb=np.linalg.norm(a,axis=1),np.linalg.norm(b,axis=1); W=w[i]*w[j]*w[l]
                val=np.sum(a*b,1)*ra**-4*rb**(-s-1); J+=W*val.mean(); vJ+=W*W*val.var()/n; h+=W*(np.maximum(ra,rb)**(-s-3)).mean()/(s+3)
    return J,np.sqrt(vJ),h
for d in (12,16,30):
    for s in (3.1,3.5,4.0):
        for kind in (0,1):
            R=[trial(d,s,3000,kind) for _ in range(40)]; good=[h/J for J,e,h in R if e<.1*abs(J)]
            print('d=%d s=%.1f %s: %d of 40 runs with error < 10 per cent, largest h/int V.W = %.3f, clearly negative forms: %d'%(d,s,('random   ','collinear')[kind],len(good),max(good),sum(J+3*e<0 for J,e,h in R)))
