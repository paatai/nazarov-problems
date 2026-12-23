# Kergin operator of Lemma 5.1 for g = sum of exponentials: second-order interpolation and sup bound 2
import numpy as np, math, itertools
rng=np.random.default_rng(3)
def dd_exp(v):   # int over simplex of exp(sum sigma_i v_i) = divided difference of exp at v (by matrix exponential of bidiagonal)
    n=len(v); M=np.diag(np.array(v,complex))+np.diag(np.ones(n-1),1)
    from scipy.linalg import expm
    return expm(M)[0,n-1]
def kergin(lam,y,w):  # g=exp(<lam,z>)
    s=0; pr=1
    for j in range(len(y)):
        s+=pr*dd_exp([np.dot(lam,a) for a in y[:j+1]]); pr*=np.dot(lam,w-y[j])
    return s
worst=0; err=0; gerr=0
for t in range(60):
    m=2; k=rng.integers(1,5); r=1.0
    xs=[]
    for _ in range(k):
        p=rng.normal(size=m); p*=r*rng.random()/np.linalg.norm(p); xs.append(p)
    if rng.random()<.4 and k>1: xs[1]=xs[0]+1e-3*rng.normal(size=m); xs[1]/=max(1,np.linalg.norm(xs[1]))
    y=[p for p in xs for _ in range(2)]
    lam=(rng.normal(size=m)+1j*rng.normal(size=m))*10**rng.uniform(-1,0.3)
    sup=math.exp(12*r*np.linalg.norm(lam))   # sup over the complex ball of radius 12r of |exp(<lam,z>)|
    for p in xs:
        err=max(err,abs(kergin(lam,y,p)-np.exp(lam@p))/abs(np.exp(lam@p)))
        for i in range(m):
            h=1e-5; e=np.zeros(m); e[i]=h
            gd=(kergin(lam,y,p+e)-kergin(lam,y,p-e))/(2*h); gerr=max(gerr,abs(gd-lam[i]*np.exp(lam@p))/abs(np.exp(lam@p))/max(1,abs(lam).max()))
    for _ in range(30):
        w=rng.normal(size=m)+1j*rng.normal(size=m); w*=r/np.linalg.norm(w)
        worst=max(worst,abs(kergin(lam,y,w))/sup)
print('value err',err,'gradient err',gerr,'max |Lg|_r/sup|g|',worst,'(<=2)')
