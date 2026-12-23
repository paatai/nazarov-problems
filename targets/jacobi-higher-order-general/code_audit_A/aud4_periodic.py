# Curated by Paata Ivanisvili
# Independent test of Theorem B for m=2,3 against Theorem 6 of the sheet (BV modulo a period N=2m) and against the energy density itself.
# For a 2m-periodic J near J_0 the smooth coordinates are the edges E_+-2, E_-+2 and complex gap parameters G_1..G_{2m-1}, |G_l|=g_l/2
# (compression of the Bloch matrix to the nearly degenerate pair).  We open ONE of them by the amount eps, all others exactly closed, and
# compute per period: e = density of 2H_A (A=A_m), D = density of |X|^2+|Y|^2+|Z|^2+tr S^3 (local form (1.2)); expected order eps^(mu+2).
import numpy as np
from scipy.optimize import fsolve, least_squares
from numpy.polynomial import Polynomial as Po
from aud_blocks import sqrtm_sym
from aud3_tools import TU, Phi_a0
def bloch(p,q,th):                       # p[j] couples j-1,j ; period N
    N=len(p); H=np.diag(q).astype(complex)
    for j in range(N): H[j-1,j]+=p[j]*(np.exp(1j*th) if j==0 else 1); H[j,j-1]+=p[j]*(np.exp(-1j*th) if j==0 else 1)
    return H
def coords(v,N):
    p,q=1+v[:N],v[N:]; w=np.linalg.eigvalsh; e0=w(bloch(p,q,0)); eN=w(bloch(p,q,np.pi)); out=[e0[-1]-2, (e0 if N%2==0 else eN)[0]+2]
    for l in range(1,N):                 # energy 2cos(pi l/N): Bloch angle 0 (l even) or pi (l odd)
        th=0 if l%2==0 else np.pi; H=bloch(p,q,th); W,V=np.linalg.eigh(H); ph=np.pi*l/N; j=np.arange(N)
        i=np.argsort(abs(W-2*np.cos(ph)))[:2]; Pj=V[:,i]@V[:,i].conj().T
        g=np.exp(1j*1.0)*0+1; e=np.exp(1j*ph*j)/np.sqrt(N)
        if l%2==1: pass
        # free waves with the right quasi-periodicity (gauge: phase only across the bond N-1,0)
        B0=np.stack([e,e.conj()],1); R=Pj@B0; Gm=R.conj().T@R; U=R@np.linalg.inv(sqrtm_c(Gm)); C=U.conj().T@H@U
        out+= [C[0,1].real,C[0,1].imag]
    return np.array(out)
def sqrtm_c(P):
    w,V=np.linalg.eigh(P); return (V*np.sqrt(w))@V.conj().T
def densities(p,q,m,Ph,a0):
    N=len(p); K=12*m//N*2+6; n=N*K; pp=np.tile(p,K); qq=np.tile(q,K); J=np.diag(qq)+np.diag(pp[1:],1)+np.diag(pp[1:],-1); J0=np.diag(np.ones(n-1),1)+np.diag(np.ones(n-1),-1)
    def mat(P_,M_):
        R=np.zeros_like(M_)
        for c in P_.coef[::-1]: R=R@M_+c*np.eye(n)
        return R
    s=n//2//N*N; h=(np.diag(mat(Ph,J)-mat(Ph,J0))[s:s+N]).sum()-a0*np.log(p).sum()
    G=mat(TU(m)[0],J); i0=s//m-6; I=np.eye(m); A=np.array([G[i*m:i*m+m,i*m+m:i*m+2*m] for i in range(i0,i0+14)]); B=np.array([G[i*m:i*m+m,i*m:i*m+m] for i in range(i0,i0+14)])
    L=sqrtm_sym(A@A.swapaxes(1,2)); R=sqrtm_sym(A.swapaxes(1,2)@A); V=np.linalg.solve(L,A); Tt=lambda X:X.T; d=np.zeros(4)
    Nn=[(R[i]@L[i+1]+L[i+1]@R[i])/2-I for i in range(13)]; mu=[(-1)**(i+1)*(B[i]@A[i]+A[i]@B[i+1]) for i in range(13)]
    for i in range(5,5+N//m):
        P1=V[i]@Nn[i]@V[i].T; P2=V[i-1].T@Nn[i-2]@V[i-1]; X=2*I-R[i-1]@R[i-1]-L[i]@L[i]-B[i]@B[i]-P1-P2; Y=P1-P2; Z=V[i]@V[i+1]@mu[i+1].T-mu[i]; S=(R[i-1]-L[i])@(R[i-1]-L[i])+B[i]@B[i]
        d+=[(X**2).sum(),(Y**2).sum(),(Z**2).sum(),np.trace(S@S@S)]
    return 2*h,d
if __name__=="__main__":
    rng=np.random.default_rng(3)
    for m in (1,2,3):
        N=2*m; Tm,Um=TU(m); A=m*Tm**4*Um**2; Ph,a0=Phi_a0(A); names=['E_+-2','E_-+2']+[f"gap at {2*np.cos(np.pi*l/N):+.3f}" for l in range(1,N)]; mult=[0,0]+[4 if l%2 else 2 for l in range(1,N)]
        for c in range(N+1):
            res=[]
            for eps in (.16,.08,.04,.02):
                tgt=np.zeros(2*N)
                if c<2: tgt[c]=eps
                else: ph=rng.uniform(0,2*np.pi); ph=1.1 if N//2!=c-1 else ph; tgt[2+2*(c-2)]=eps*np.cos(ph); tgt[3+2*(c-2)]=eps*np.sin(ph)
                best=None
                for t in range(6):
                    r=least_squares(lambda v:coords(v,N)-tgt,rng.normal(size=2*N)*eps*.3,xtol=1e-15,ftol=1e-15,gtol=1e-15)
                    if abs(r.fun).max()<1e-12: best=r.x; break
                if best is None: res.append((eps,np.nan,np.nan,np.nan)); continue
                e,d=densities(1+best[:N],best[N:],m,Ph,a0); res.append((eps,e,d.sum(),d[3]))
            r=np.array(res); o=lambda x:np.log2(x[:-1]/x[1:])
            print(f"m={m} {names[c]:16s} mult {mult[c]}: order of 2H {np.round(o(r[:,1]),2)}  order of M+tr S^3 {np.round(o(r[:,2]),2)}  ratio 2H/(M+trS^3) {np.round(r[:,1]/r[:,2],3)}  share of tr S^3 {np.round(r[:,3]/r[:,2],2)}",flush=True)
