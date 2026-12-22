# Curated by Paata Ivanisvili
# Independent implementation (hostile audit A) of the block quantities.  Used by the other scripts.
import numpy as np
def sqrtm_sym(P):
    w,V=np.linalg.eigh(P); return (V*np.sqrt(w)[...,None,:])@np.swapaxes(V,-1,-2)
T=lambda X:np.swapaxes(X,-1,-2)
def full(A,B,pad):                        # dense two-sided matrix: blocks 0..n-1, padded by free blocks on both sides
    n,m=A.shape[0],A.shape[1]; N=n+2*pad; G=np.zeros((N*m,N*m))
    for i in range(N):
        a=A[i-pad] if 0<=i-pad<n else np.eye(m); b=B[i-pad] if 0<=i-pad<n else np.zeros((m,m))
        G[i*m:i*m+m,i*m:i*m+m]=b
        if i+1<N: G[i*m:i*m+m,(i+1)*m:(i+1)*m+m]=a; G[(i+1)*m:(i+1)*m+m,i*m:i*m+m]=a.T
    return G
def F_direct(A,B,pad=8):                  # F(G) from the definition: tr[Phi(G)-Phi(G0)] near the perturbation - 4 sum log|det A|
    m=A.shape[1]; G=full(A,B,pad); G0=full(0*A+np.eye(m),0*B,pad)
    Ph=lambda G:(lambda G2:(G2@G2@G2)/6-(G2@G2)/2-G2)(G@G)
    d=np.diag(Ph(G)-Ph(G0)).copy(); k=4*m   # the outer 4 blocks feel the ends of the finite matrix only for both G and G0
    assert abs(d[:k]).max()<1e-12 and abs(d[-k:]).max()<1e-12
    return d.sum()-4*np.log(abs(np.linalg.det(A))).sum()
def gauge(A,B):                           # O_i=I on the left, O_{i+1}=V_i^T O_i
    n,m=A.shape[:2]; O=np.eye(m); At=np.zeros_like(A); Bt=np.zeros_like(B)
    for i in range(n):
        P=sqrtm_sym(A[i]@A[i].T); V=np.linalg.solve(P,A[i]); At[i]=O.T@P@O; Bt[i]=O.T@B[i]@O; O=V.T@O
    return At,Bt
def quantities(A,B,ext=4):                # symmetric A; arrays with free blocks added on both sides
    n,m=A.shape[:2]; I=np.eye(m); pad=np.repeat(I[None],ext,0); z=np.zeros((ext,m,m))
    A=np.concatenate([pad,A,pad]); B=np.concatenate([z,B,z]); N=len(A); idx=np.arange(N)
    sg=(-1.0)**(idx+1)
    Ap=np.roll(A,-1,0); Am=np.roll(A,1,0); Bp=np.roll(B,-1,0)
    L=A@Ap-I; h=(L+T(L))/2; k=2*I-Am@Am-A@A-B@B; mu=sg[:,None,None]*(B@A+A@Bp)
    h2=np.roll(h,2,0); X=k-h-h2; Y=h-h2; Z=T(np.roll(mu,-1,0))-mu; D=Am-A; S=D@D+B@B
    return dict(A=A,B=B,L=L,h=h,k=k,mu=mu,X=X,Y=Y,Z=Z,D=D,S=S)
tr=lambda X:np.trace(X,axis1=-2,axis2=-1)
def MS(q): return sum((q[c]**2).sum() for c in 'XYZ'), tr(q['S']@q['S']@q['S']).sum()
