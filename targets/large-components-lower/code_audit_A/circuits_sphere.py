# Random spherical harmonics f_n in an annulus r <= d(x,.) <= K r: frequency of a circuit of {f_n>0}
# (= no crossing of {f_n<0}) and of at least two crossing components of {f_n>0} (four nodal arcs).
# Exact law of f_n (all orders m that matter), polar grid, 4-connectivity for one sign and 8 for the other.
# n=0 stands for the local limit, the random plane wave (Bessel functions instead of Legendre functions).
# Evidence only; nothing in the proofs depends on it.
import numpy as np, sys, time
from scipy.special import sph_harm_y, jv
from scipy.ndimage import label
rng=np.random.default_rng(7)
S4=np.array([[0,1,0],[1,1,1],[0,1,0]]); S8=np.ones((3,3),int)
def crossing_labels(mask,st):
    lab,k=label(mask,structure=st)
    par=np.arange(k+1)
    def find(a):
        while par[a]!=a: par[a]=par[par[a]]; a=par[a]
        return a
    L,R=lab[:,-1],lab[:,0]; n=len(L)
    for i in range(n):
        if L[i]:
            for di in ((0,) if st is S4 else (-1,0,1)):
                if 0<=i+di<n and R[i+di]:
                    a,b=find(L[i]),find(R[i+di])
                    if a!=b: par[a]=b
    top={find(a) for a in np.unique(lab[0]) if a}; bot={find(a) for a in np.unique(lab[-1]) if a}
    return len(top&bot)
def run(n,x0,K,N,h=0.45,tmax=150):
    x1=K*x0
    nr=int(np.ceil((x1-x0)/h))+1; xs=np.linspace(x0,x1,nr)
    M=int(x1+6*x1**(1/3)+12); M=min(n,M) if n else M; Nphi=1
    while Nphi<max(2*np.pi*x1/h,2*M+2): Nphi*=2
    m=np.arange(0,M+1)
    if n: lam=np.nan_to_num(np.real(sph_harm_y(n,m[None,:],(xs/n)[:,None],0.0)))*np.sqrt(4*np.pi/(2*n+1))
    else: lam=jv(m[None,:],xs[:,None])
    lam[:,1:]*=np.sqrt(2)
    var=(lam**2).sum(1)
    circ=four=0; done=0; t0=time.time()
    for _ in range(N):
        a=rng.standard_normal(M+1); b=rng.standard_normal(M+1); b[0]=0
        c=np.zeros((nr,Nphi//2+1),complex); c[:,:M+1]=lam*(a-1j*b)/2; c[:,0]*=2
        f=np.fft.irfft(c,Nphi,axis=1)*Nphi
        if rng.random()<.5: sp,sn=S4,S8
        else: sp,sn=S8,S4
        pc=crossing_labels(f>0,sp); nc=crossing_labels(f<0,sn)
        circ+=(nc==0)+(pc==0); four+=(pc>=2); done+=1
        if time.time()-t0>tmax: break
    p=circ/(2*done); a4=four/done
    print("n=%d nr=%.1f K=%g grid %dx%d modes %d var in [%.6f,%.6f] samples %d: P(circuit)=%.4f (+-%.4f)  P(four arcs)=%.4f"%(n,x0,K,nr,Nphi,M,var.min(),var.max(),done,p,np.sqrt(p*(1-p)/(2*done)),a4),flush=True)
if __name__=="__main__":
    for (n,x0,K,N) in ((300,5,2,3000),(300,10,2,3000),(600,10,4,1500),(600,5,8,800),(0,5,4,3000),(0,10,4,2000),(0,20,4,700),(0,5,8,1500),(0,10,8,700),(0,5,16,500)):
        run(n,x0,K,N)
