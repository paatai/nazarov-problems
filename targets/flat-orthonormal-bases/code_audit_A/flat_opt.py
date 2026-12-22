# Curated by Paata Ivanisvili
# Hostile audit A of N187, Theorem 1: search for a flat orthonormal basis by minimising the entrywise p-norm of A U over O(N) or U(N)
# (p = 4,8,...,256; Riemannian gradient descent, QR retraction). Evidence only. Printed: B = Bessel constant, max row norm,
# sqrt(N)*max|<v_j,a_y>| for a Haar-random basis and for the best basis found.
import numpy as np, sys, time
def haar(N,cplx,rng):
    G=rng.normal(size=(N,N))+(1j*rng.normal(size=(N,N)) if cplx else 0)
    Q,R=np.linalg.qr(G); d=np.diag(R); return Q*(d/abs(d))
def opt(A,cplx,rng,its=250,starts=1,ps=(4,8,16,32,64,128,256)):
    N=A.shape[1]; best=np.inf; bU=None
    for s in range(starts):
        U=haar(N,cplx,rng); t=1.0
        for p in ps:
            def val(U):
                M=abs(A@U); m=M.max(); return np.log(m)+np.log(((M/m)**p).sum())/p
            f=val(U)
            for it in range(its):
                M=A@U; a=abs(M); m=a.max(); w=(a/m)**(p-2)*M/m; w/=((a/m)**p).sum()
                G=(A.conj().T@w)/m; Om=G@U.conj().T; Om=(Om-Om.conj().T)/2; ng=np.linalg.norm(Om)
                if ng<1e-9: break
                while True:
                    Q,R=np.linalg.qr(U-t*(Om/ng)@U); d=np.diag(R); V=Q*(d/abs(d)); g=val(V)
                    if g<f-1e-4*t*ng: U=V; f=g; t*=1.7; break
                    t/=2
                    if t<1e-7: break
                if t<1e-7: t=1e-2; break
            mm=abs(A@U).max()
            if mm<best: best=mm; bU=U.copy()
    return best,bU
def hadamard(N):
    H=np.array([[1.0]])
    while len(H)<N: H=np.block([[H,H],[H,-H]])
    return H/np.sqrt(N)
def fam(name,N,cplx,rng):
    I=np.eye(N)
    if name=='I': return I
    if name=='I+Hadamard': return np.vstack([I,hadamard(N)])
    if name=='I+H+random unitary': return np.vstack([I,hadamard(N),haar(N,cplx,rng)])
    if name.startswith('gauss'):                       # n = c N independent uniform unit vectors
        c=int(name[5:]); G=rng.normal(size=(c*N,N))+(1j*rng.normal(size=(c*N,N)) if cplx else 0); return G/np.linalg.norm(G,axis=1)[:,None]
    if name=='near-repeated x4':                       # 4 copies of an orthonormal basis, each perturbed by 0.3
        G=np.vstack([I]*4)+0.3*rng.normal(size=(4*N,N))/np.sqrt(N); return G/np.linalg.norm(G,axis=1)[:,None]
    if name=='tiny: 16N of norm 1/4 + I':
        G=rng.normal(size=(16*N,N)); G/=4*np.linalg.norm(G,axis=1)[:,None]; return np.vstack([I,G])
    if name=='blocks of 4: all signs':                 # block sums of the 8 vectors (+-1,..)/2 of R^4 (antipodal pairs once), B=2
        S=np.array([[1,a,b,c] for a in (1,-1) for b in (1,-1) for c in (1,-1)])/2.0; return np.kron(np.eye(N//4),S)
    if name=='one unit vector + rank-one spread':
        v=rng.normal(size=N); v/=np.linalg.norm(v); P=I-np.outer(v,v); return np.vstack([v,P*0.5])
    if name=='contraction (random spectrum)':
        U=haar(N,cplx,rng); V=haar(N,cplx,rng); return (U*rng.random(N))@V
if __name__=='__main__':
    Ns=[int(a) for a in sys.argv[1].split(',')]; fl=sys.argv[2]; t0=time.time()
    names=['I','I+Hadamard','I+H+random unitary','gauss1','gauss2','gauss4','near-repeated x4','tiny: 16N of norm 1/4 + I','blocks of 4: all signs','one unit vector + rank-one spread','contraction (random spectrum)']
    for name in names:
        for N in Ns:
            rng=np.random.default_rng(7*N+len(name)); c=fl=='C'; A=fam(name,N,c,rng)
            B=np.linalg.norm(A,2)**2; r=np.linalg.norm(A,axis=1).max(); rnd=abs(A@haar(N,c,rng)).max(); b,U=opt(A,c,rng)
            print('%-36s F=%s N=%3d #Y=%4d B=%6.2f max|a|=%.2f  random %.2f  found %.2f'%(name,fl,N,len(A),B,r,rnd*N**.5,b*N**.5),flush=True)
    print('time %.0f s'%(time.time()-t0))
