# Curated by Paata Ivanisvili
# Theorem 6(b), Proposition 3.1: f = sqrt(1-s) g_L + sqrt(s) (xi cos(L x1) + eta sin(L x1)) on T^2.
# e_L(T) = mean number of nodal domains given T = (xi^2+eta^2)^{1/2}; it must be of order L^2 for small T and tend to 0 (times L^2) for large T,
# so that Var N >= c(s) L^4.
import numpy as np
from scipy import ndimage as ndi
rng=np.random.default_rng(5)
def domains(f):
    n=0
    for A in (f>0,f<0):
        L,k=ndi.label(A)
        par=list(range(k+1))
        def find(a):
            while par[a]!=a: par[a]=par[par[a]]; a=par[a]
            return a
        for a,b in list(zip(L[0,:],L[-1,:]))+list(zip(L[:,0],L[:,-1])):
            if a and b:
                ra,rb=find(a),find(b)
                if ra!=rb: par[ra]=rb
        n+=len({find(i) for i in range(1,k+1)})
    return n
s=0.5
for L,M in ((16,256),(32,512)):
    k=np.fft.fftfreq(M,1/M); kx,ky=np.meshgrid(k,k,indexing='ij'); r=np.hypot(kx,ky)/L
    chi=np.where(r<1,np.exp(-1/np.maximum(1-r**2,1e-12)),0); amp=chi/np.sqrt((chi**2).sum())
    x1=2*np.pi*np.arange(M)/M
    row=[]
    for T in (0,1,2,3,4,6):
        v=[]
        for _ in range(12):
            F=np.fft.fft2((rng.standard_normal((M,M))+1j*rng.standard_normal((M,M)))*amp)
            for g in (F.real,F.imag): v.append(domains(np.sqrt(1-s)*g+np.sqrt(s)*T*np.cos(L*x1)[:,None]))
        row.append(f"T={T}: {np.mean(v)/L**2:.4f}")
    print(f"s={s} L={L}  mean number of nodal domains / L^2:  "+"  ".join(row))
