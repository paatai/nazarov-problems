# Curated by Paata Ivanisvili
# Hostile audit of n017_CS: dimension of the space of POLYNOMIAL local annihilators N (degree <= d) for several operators.
# For K random real wave packets f_i (f^ concentrated away from 0) the linear functionals N -> int <N F_i, F_i> dx are computed with the FFT;
# the kernel of this K x (number of coefficients) matrix is the space of polynomial annihilators.
import numpy as np, itertools, sys
rng=np.random.default_rng(5)
def grids(n,X,G):
    x=np.linspace(-X,X,G,endpoint=False); k=np.fft.fftfreq(G,d=2*X/G)*2*np.pi
    return np.meshgrid(*([x]*n),indexing='ij'), np.meshgrid(*([k]*n),indexing='ij'), (2*X/G)**n
def nullity(n,X,G,symbols,d,extra=25,w=(.55,.9),cen=(3.5,6.),name=''):
    xs,ks,dv=grids(n,X,G); r=np.sqrt(sum(k**2 for k in ks)); r[(0,)*n]=1; om=[k/r for k in ks]
    M=[np.ones_like(r)+0j]+[s(om) for s in symbols]
    for m in M: m[(0,)*n]=0
    pairs=[(j,k) for j in range(len(M)) for k in range(j,len(M))]
    mons=[g for g in itertools.product(range(d+1),repeat=n) if sum(g)<=d]
    P=[np.prod([xs[i]**g[i] for i in range(n)],axis=0) if sum(g) else np.ones_like(xs[0]) for g in mons]
    unk=len(pairs)*len(mons); K=unk+extra; A=np.zeros((K,unk)); S=np.zeros((K,unk))
    for i in range(K):
        f=np.zeros_like(xs[0])
        for _ in range(3):
            wd=rng.uniform(*w); c=rng.normal(size=n); c*=rng.uniform(*cen)/np.linalg.norm(c); x0=rng.normal(size=n)*.8
            f+=rng.normal()*np.exp(-wd**2*sum((xs[a]-x0[a])**2 for a in range(n))/2)*np.cos(sum(c[a]*xs[a] for a in range(n))+rng.uniform(0,6.3))
        fh=np.fft.fftn(np.fft.ifftshift(f)); F=[np.fft.fftshift(np.fft.ifftn(m*fh)).real for m in M]
        A[i]=[ (p*F[j]*F[k]).sum()*dv for (j,k) in pairs for p in P]
        S[i]=[ np.abs(p*F[j]*F[k]).sum()*dv for (j,k) in pairs for p in P]
    # scale by the integrals of the absolute values (NOT by the column norms: a column may vanish identically, e.g. int f R_1 f = 0)
    A/=np.linalg.norm(S,axis=0)[None,:]
    s=np.linalg.svd(A,compute_uv=False); s=s/s[0]
    nul=int((s<1e-7).sum())
    print(f'{name:58s} n={n} deg<={d}: unknowns {unk:3d}, nullity {nul:3d}   (singular values around the gap: {s[-nul-1] if nul<unk else 0:.1e} | {s[-nul] if nul else 0:.1e})',flush=True)
    return nul
R=lambda j:(lambda om:-1j*om[j])
ang=lambda om:np.arctan2(om[1],om[0])
if __name__=='__main__':
    # calibration n = 1: the Hilbert transform, expected 2(d+1)
    for d in (1,2,3): nullity(1,40,1024,[lambda om:-1j*np.sign(om[0])],d,name='Hilbert transform (expected 2(d+1))')
    for d in (1,2,3):
        nullity(2,14,128,[R(0)],d,name='one Riesz transform R1 (C1(ii): 1)')
        nullity(2,14,128,[lambda om:-om[0]*om[1]],d,name='R1R2 (C1(i): 0)')
        nullity(2,14,128,[lambda om:np.exp(1j*1.3*om[1])],d,name='m = exp(1.3 i sin t), unimodular (C1(iii): 1)')
        nullity(2,14,128,[lambda om:.4+.7*np.exp(1j*(1.3*om[1]+.5*om[1]**3))],d,name='m = s + rho exp(i psi), circle, s != 0 (C1(iii): 1)')
        nullity(2,14,128,[lambda om:.3-1j*om[0]+.5*om[0]*om[1]],d,name='generic m (C1(i): 0)')
        nullity(2,14,128,[R(0),R(1)],d,name='Riesz vector n=2 (Killing fields of R^3: 6; 3 const)')
        nullity(2,14,128,[lambda om:np.cos(2*ang(om)),lambda om:np.sin(2*ang(om))],d,name='Beurling as real system (cos 2t, sin 2t)')
