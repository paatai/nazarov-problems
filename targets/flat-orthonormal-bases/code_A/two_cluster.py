# Curated by Paata Ivanisvili
# Illustration only: H=P_{n-1}+e^{iDx}P_{n-1} on 3I=[-1,2]; mean of sup_I|u_j|^2 for a random orthonormal basis and for a crude
# successive choice of flat unit vectors. Evidence, not proof.
import numpy as np, sys
rng=np.random.default_rng(0)
def basis(n,D):
    N=2*n; Mq=8*N+int(2*D)+60; t,w=np.polynomial.legendre.leggauss(Mq); x=0.5+1.5*t; w=1.5*w
    L=np.polynomial.legendre.legvander(t,n-1); A=np.hstack([L,L*np.exp(1j*D*x)[:,None]])*np.sqrt(w)[:,None]
    U,s,V=np.linalg.svd(A,full_matrices=False); r=int((s>1e-12*s[0]).sum()); U=U[:,:r]/np.sqrt(w)[:,None]
    return U,(x>=0)&(x<=1),r
def greedy(F):
    N=F.shape[1]; Q=np.zeros((N,0),complex); sups=[]
    for k in range(N):
        best=None
        for t in range(3):
            c=rng.normal(size=N)+1j*rng.normal(size=N); c-=Q@(Q.conj().T@c); c/=np.linalg.norm(c)
            for it in range(25):
                v=F@c; m=abs(v).max(); a=np.maximum(abs(v)-0.75*m,0)*np.exp(1j*np.angle(v)); g=F.conj().T@a; g-=Q@(Q.conj().T@g)
                ng=np.linalg.norm(g)
                if ng<1e-14: break
                c2=c-0.15*g/ng; c2-=Q@(Q.conj().T@c2); c2/=np.linalg.norm(c2)
                if abs(F@c2).max()<m: c=c2
                else: break
            m=abs(F@c).max()
            if best is None or m<best[0]: best=(m,c)
        sups.append(best[0]); Q=np.hstack([Q,best[1][:,None]])
    return np.array(sups)
for n in [int(a) for a in sys.argv[1:]] or [6,12,24,48]:
    U,I,r=basis(n,n); R=np.linalg.qr(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)))[0]
    print('n',n,'numerical dim',r,'max_I K/N %.2f'%((abs(U[I])**2).sum(1).max()/r),'random: mean sup^2 %.2f'%((abs(U[I]@R).max(0)**2).mean()),'flat choice: mean sup^2 %.2f'%((greedy(U[I])**2).mean()),flush=True)
