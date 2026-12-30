# Curated by Paata Ivanisvili
# Theorem 2 (dimension bound), numerical sanity test: minimise (1/M) sum_j int_Z |f_j|^2 over orthonormal f_1..f_M in L^2_A and Z with mu(Z)=m (alternating).
import numpy as np, sys, time
def run(n,p,m,Ms,starts,rng,iters=80):
    N=int(np.floor(n**p)); A=np.sort(rng.choice(np.arange(1,n+1),N,replace=False)); G=8*n; ne=int(round(m*G)); idx=(A[:,None]-A[None,:])%G
    out={}
    for M in Ms:
        if 2*M>N: continue
        best=9.; eff=0
        for st in range(starts):
            X=rng.normal(size=(N,M))+1j*rng.normal(size=(N,M))
            if st%3==1: # localised start: few elements
                k=min(N,int(M+rng.integers(0,3*M+2))); mask=np.zeros(N,bool); mask[rng.choice(N,k,replace=False)]=True; X*=mask[:,None]
            if st%3==2:
                # start from a random periodic set {||D x||<m/2}
                D=int(rng.integers(1,n)); x=np.arange(G)*D/G; E=np.abs(x-np.round(x))<=m/2
                h=np.fft.fft(E.astype(float))/G; w,V=np.linalg.eigh(h[idx]); X=V[:,:M]
            Q,_=np.linalg.qr(X); val=9.
            for it in range(iters):
                f=np.zeros((G,M),complex); f[A]=Q; v=(np.abs(np.fft.ifft(f,axis=0)*G)**2).sum(1)
                E=np.argpartition(v,ne-1)[:ne]; ind=np.zeros(G); ind[E]=1; h=np.fft.fft(ind)/G
                w,V=np.linalg.eigh(h[idx]); Q=V[:,:M]; new=w[:M].mean()
                if val-new<1e-5*new: val=min(val,new); break
                val=new
            if val<best: best=val; wa=(np.abs(Q)**2).sum(1); eff=M*M/np.sum(wa**2)
        out[M]=(best,eff)
    return N,out
p=float(sys.argv[1]); m=float(sys.argv[2]); starts=int(sys.argv[3]); rng=np.random.default_rng(int(sys.argv[4]))
for n in [int(x) for x in sys.argv[5].split(",")]:
    t=time.time(); N,o=run(n,p,m,[1,2,4,8,16],starts,rng)
    print(f"p={p} m={m} n={n} #A={N}: "+"  ".join(f"M={M}: {o[M][0]:.2e} (eff.terms {o[M][1]:.0f})" for M in o)+f"  time {time.time()-t:.0f}s",flush=True)
