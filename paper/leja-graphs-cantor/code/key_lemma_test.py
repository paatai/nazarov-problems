# Curated by Paata Ivanisvili
# Exact evaluation of I_tau (min over chains, dynamic programming) for test configurations; Corollary 6 predicts log I_tau <= C log(eD/Delta)
# on curves and Cantor sets; the "stack" in the disc (centre and concentric circles) is the known counterexample for the plane.
import numpy as np
def logI(x,tau=1.0):
    q=len(x)-1; x=np.asarray(x)
    L=np.log(np.abs(x[:,None]-x[None,:])+np.eye(q+1))       # L[i,j]=log|x_i-x_j|
    cum=np.vstack([np.zeros(q+1),np.cumsum(L,axis=0)])        # cum[j,k]=sum_{i<j} log|x_i-x_k|
    best=np.full(q+1,np.inf); best[0]=0.0                      # best[n]: chains 0=n_0<...<n_m=n
    lt=-np.log(tau)
    for n in range(1,q+1):
        best[n]=np.min(best[:n]+lt+cum[n,n]-cum[:n,n])
    return best[q]-L[0,1:].sum()
def bitrev(p):
    k=np.arange(2**p); r=np.zeros(2**p)
    for b in range(p): r+=((k>>b)&1)/2.0**(b+1)
    return r
def report(name,x):
    x=np.asarray(x); d=np.abs(x[1:]-x[0]); D=d.max(); De=d[:-1].min()
    a=logI(x); b=logI(x,0.3)
    print("%-34s q=%5d log(eD/Delta)=%6.2f  logI_1=%7.2f ratio %5.2f | tau=0.3: %7.2f ratio %5.2f"%(name,len(x)-1,1+np.log(D/De),a,a/(1+np.log(D/De)),b,b/(1+np.log(D/De))))
rng=np.random.default_rng(1)
ell=lambda t: np.cos(2*np.pi*t)+0.3j*np.sin(2*np.pi*t)
for p in (5,7,9,11):
    t=bitrev(p); s=0.5/2**p
    report("ellipse, bit reversal",np.concatenate([[ell(0.0)],ell(t+s)]))
    report("ellipse, random order",np.concatenate([[ell(0.0)],ell(rng.permutation(t)+s)]))
    report("ellipse, far points first",np.concatenate([[ell(0.0)],ell((t+s)[np.argsort(-np.abs(ell(t+s)-ell(0.0)))])]))
    two=np.concatenate([np.exp(2j*np.pi*(t+s)),3+np.exp(2j*np.pi*(t+s))]); y0=np.exp(0j)
    report("two circles, one after the other",np.concatenate([[y0],two]))
    report("two circles, random",np.concatenate([[y0],rng.permutation(two)]))
    report("two circles, alternating",np.concatenate([[y0],np.column_stack([3+np.exp(2j*np.pi*(t+s)),np.exp(2j*np.pi*(t+s))]).ravel()]))
for m in (3,4,5,6):
    c=np.array([0j]); r=0.3
    for k in range(m): c=np.concatenate([c+w*r**k for w in (0,1,1j,1+1j)])*1.0
    for nm,o in (("natural",np.arange(1,len(c))),("random",1+rng.permutation(len(c)-1)),("far first",1+np.argsort(-np.abs(c[1:]-c[0])))):
        report("four-corner Cantor 0.3, "+nm,c[np.concatenate([[0],o])])
for p in (3,4,5,6):
    v=np.exp(2j*np.pi*bitrev(p)); LL=p
    report("CONTROL disc stack p=L=%d"%p,np.concatenate([[0]]+[v*3.0**(k-LL) for k in range(1,LL+1)]))
