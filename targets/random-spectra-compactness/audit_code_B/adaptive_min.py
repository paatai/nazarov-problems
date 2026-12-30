# Curated by Paata Ivanisvili
# Sanity test of the statement of Theorem 1: adaptive minimisation of int_E|P|^2 / int|P|^2 over P (spectrum in A_n) and E (mu(E)=m).
# Grid of 8n points; alternate: E = the m-fraction of the grid where |P|^2 is smallest, P = lowest eigenvector of the compression to E.
import numpy as np, sys, time, os
os.environ["OMP_NUM_THREADS"]="1"
def run(n,p,m,starts,rng,iters=60):
    N=int(np.floor(n**p)); A=np.sort(rng.choice(np.arange(1,n+1),N,replace=False))
    G=8*n; ne=int(round(m*G)); idx=(A[:,None]-A[None,:])%G
    best=1.0; bestP=None
    for st in range(starts):
        kind=st%4
        if kind==0: c=rng.normal(size=N)+1j*rng.normal(size=N)
        elif kind==1: # few terms, consecutive elements
            c=np.zeros(N,complex); k=rng.integers(2,min(12,N)+1); i=rng.integers(0,N-k+1); c[i:i+k]=rng.normal(size=k)+1j*rng.normal(size=k)
        elif kind==2: # few random terms
            c=np.zeros(N,complex); k=rng.integers(2,min(12,N)+1); i=rng.choice(N,k,replace=False); c[i]=rng.normal(size=k)+1j*rng.normal(size=k)
        else: c=np.exp(2j*np.pi*rng.random()*np.arange(N)*rng.random())*(1+0.1*rng.normal(size=N))
        val=9.
        for it in range(iters):
            f=np.zeros(G,complex); f[A]=c; v=np.abs(np.fft.ifft(f)*G)**2
            E=np.argpartition(v,ne-1)[:ne]
            ind=np.zeros(G); ind[E]=1.
            h=np.fft.fft(ind)/G   # hat 1_E(r)
            M=h[idx]              # <1_E e_{a'}, e_a> = hat(a-a')
            w,V=np.linalg.eigh(M)
            c=V[:,0]; new=w[0]
            if val-new<1e-6*max(new,1e-12): val=min(val,new); break
            val=new
        if val<best: best=val; bestP=c.copy()
    pr=np.abs(bestP)**2; eff=1/np.sum(pr**2)
    return N,best,eff
if __name__=="__main__":
    p=float(sys.argv[1]); m=float(sys.argv[2]); starts=int(sys.argv[3]); seed=int(sys.argv[4]); ns=[int(x) for x in sys.argv[5].split(",")]
    rng=np.random.default_rng(seed)
    for n in ns:
        t=time.time(); N,b,eff=run(n,p,m,starts,rng)
        print(f"p={p} m={m} n={n} #A={N} starts={starts} min ratio={b:.3e} effective number of terms={eff:.1f} time={time.time()-t:.0f}s",flush=True)
