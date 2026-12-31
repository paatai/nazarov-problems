# Curated by Paata Ivanisvili
# Question of Section 6 with the bound (1+cot^(2n)(pi gamma/4))/2.  Q = min_{A,p} (int_A|p|^2/int_T|p|^2) * (1+kappa)/(2 kappa), kappa = tan^(2n)(pi gamma/4); Q < 1 would be a counterexample.
# For every frequency set the set A is optimised by alternating minimisation (A = sublevel set of |p|, p = lowest eigenvector on A), and the frequencies by random moves; no bound on the number of arcs.
# Only gamma with n(1-gamma) > 0.88 is of interest: for n(1-gamma) <= 0.88 the answer is yes by the Cauchy-Schwarz inequality.
import numpy as np, sys, time
rng=np.random.default_rng(77); m=2048; Z=np.exp(2j*np.pi*np.arange(m)/m)
def opt(lam,g,cs,itmax=40):
    lam=np.array(lam); V=np.exp(2j*np.pi*(np.outer(np.arange(m),lam)%m)/m); b=(9.,None); k=int(g*m)
    for c in cs:
        old=9.
        for _ in range(itmax):
            a=np.abs(V @ c)**2; o=np.argpartition(a,k); rho=np.zeros(m); rho[o[:k]]=1.; rho[o[k]]=g*m-k
            w,U=np.linalg.eigh((V.conj().T*rho) @ V/m); c=U[:,0]
            if old-w[0]<1e-12*abs(w[0])+1e-17: break
            old=w[0]
        if w[0]<b[0]: b=(w[0],c)
    return b
def arc(n,g):      # exact value for n consecutive integers and an arc of measure g
    k=np.arange(n)[:,None]-np.arange(n)[None,:]; return np.linalg.eigvalsh(g*np.sinc(k*g))[0]
rc=lambda n: rng.normal(size=n)+1j*rng.normal(size=n)
def start(n):
    k=rng.integers(0,4)
    if k==0: return sorted(rng.choice(n+4,n,replace=False))
    if k==1: return sorted(rng.choice(int(rng.integers(2*n,12*n)),n,replace=False))
    if k==2:
        q=int(rng.integers(2,4)); cen=np.sort(rng.choice(200,q,replace=False)); L=sorted(set(int(cen[i]+j) for i in range(q) for j in range(n//q+(i<n%q)))); return L if len(L)==n else sorted(rng.choice(n+4,n,replace=False))
    return list(np.cumsum(np.concatenate([[0],1+rng.geometric(.3,n-1)*rng.integers(0,2,n-1)])))
if __name__=='__main__':
    T=float(sys.argv[1]); allmin=(9.,)
    for n in range(3,9):
        t1=time.time(); best=(9.,); bn=(9.,); rr=(9.,); cnt=0
        while time.time()-t1<T/6:
            g=float(rng.choice([.4,.5,.6,.7,.8,.85,.9])); 
            if n*(1-g)<=.88: continue
            kap=np.tan(np.pi*g/4)**(2*n); f=(1+kap)/(2*kap); ref=arc(n,g); L=start(n); mu,c=opt(L,g,[rc(n),rc(n)]); cnt+=1
            for s in range(14):
                L2=list(L); i=int(rng.integers(0,n)); L2[i]=int(L2[i]+rng.choice([-1,1,-2,2,-5,5]))
                if len(set(L2))<n: continue
                L2=sorted(L2); mu2,c2=opt(L2,g,[c,rc(n)]); cnt+=1; d=np.diff(L2); ap=np.all(d==d[0])
                if not ap and mu2*f<bn[0]: bn=(mu2*f,g,[int(x-L2[0]) for x in L2])
                if not ap and mu2/ref<rr[0]: rr=(mu2/ref,g,[int(x-L2[0]) for x in L2])
                if mu2<=mu: L,mu,c=L2,mu2,c2
            if mu*f<best[0]: best=(mu*f,g,[int(x-L[0]) for x in L])
        print('n=%d: %d frequency sets; smallest Q = %.4f %s; smallest Q without arithmetic progressions = %.4f %s; smallest mu/mu(consecutive, arc) without arithmetic progressions = %.4f %s'%(n,cnt,best[0],best[1:],bn[0],bn[1:],rr[0],rr[1:]),flush=True)
