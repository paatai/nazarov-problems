# Curated by Paata Ivanisvili
# Hostile audit A of N233: lower bounds for sup_{phi in C_eps} (mean of the M largest eigenvalues of (phi^(b-a))_{A x A}), A random, #A = n^p
import numpy as np, sys
rng=np.random.default_rng(int(sys.argv[4]) if len(sys.argv)>4 else 1)
def proj_lin(G,eps,iters=300):
    # maximize mean(phi*G) over |phi|<=1, |phi^|<=eps (ADMM)
    L=len(G); s=np.std(G)+1e-12; g=(G-np.mean(G))/s; psi=np.zeros(L); u=np.zeros(L); rho=1.0
    for it in range(iters):
        phi=np.clip(psi-u+g/rho,-1,1)
        F=np.fft.fft(phi+u)/L; a=np.abs(F); F=np.where(a>eps,F*eps/np.maximum(a,1e-300),F)
        psi=np.real(np.fft.ifft(F*L)); u=u+phi-psi
    return psi/max(1,np.max(np.abs(psi)))
def run(n,p,M,eps,starts=3,rounds=25):
    N=int(n**p); A=np.sort(rng.choice(np.arange(1,n+1),N,replace=False)); L=2*n
    D=(A[:,None]-A[None,:])%L; best=0
    for st in range(starts):
        # start: M random vectors
        U=np.linalg.qr(rng.standard_normal((N,M))+1j*rng.standard_normal((N,M)))[0]; val=0
        for r in range(rounds):
            C=np.zeros((L,M),complex); C[A]=U; V=np.fft.ifft(C,axis=0)*L; G=np.sum(np.abs(V)**2,axis=1)/M
            phi=proj_lin(G,eps); F=np.fft.fft(phi)/L; T=F[D]; T=(T+T.conj().T)/2
            w,W=np.linalg.eigh(T); U=W[:,-M:]; v=np.mean(w[-M:])
            if v<val+1e-4: break
            val=v
        best=max(best,val)
    return N,best
p=float(sys.argv[1]); eps=float(sys.argv[2]); ns=[int(x) for x in sys.argv[3].split(',')]
for n in ns:
    out=[]
    for M in [1,2,4,8,16,32]:
        N,b=run(n,p,M,eps); out.append("M=%d: %.3f"%(M,b))
    print("p=%.2f eps=%.2f n=%d N=%d  "%(p,eps,n,N),"  ".join(out),flush=True)
