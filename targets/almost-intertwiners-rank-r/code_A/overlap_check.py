# Curated by Paata Ivanisvili
# Evidence only (N013). Finite matrices: U1=diag(alpha), U2=diag(beta), K=B A^* of rank r, X_{jk}=K_{jk}/(alpha_k-beta_j) solves X U1-U2 X=K.
# Build (for ||X||<1) the space G=H1+H2 with Gram operator [[1,X*],[X,1]], the unitary colligation, W1, W2, the function F, and check:
# W1,W2 unitary; W1 J1=J1 U1; W2 J2=J2 U2; rank(W1-W2)=r; X=J2^*J1; Re F>=P[M_A]; 4 Re F^{-1}>=P[M_B].
import numpy as np
from scipy.linalg import sqrtm, null_space
rng=np.random.default_rng(3)
def run(n1,n2,r,scale):
    al=np.exp(2j*np.pi*rng.uniform(size=n1)); be=np.exp(2j*np.pi*rng.uniform(size=n2))
    A=rng.normal(size=(n1,r))+1j*rng.normal(size=(n1,r)); B=rng.normal(size=(n2,r))+1j*rng.normal(size=(n2,r))
    X=(B@A.conj().T)/(al[None,:]-be[:,None]); c=np.linalg.norm(X,2)/scale; X=X/c; B=B/c
    n=n1+n2; G=np.block([[np.eye(n1),X.conj().T],[X,np.eye(n2)]]); Gh=sqrtm(G); Gi=np.linalg.inv(Gh)   # coordinates y=Gh h are orthonormal
    V=np.diag(np.concatenate([al,be])); U2=np.diag(be)
    u=np.hstack([A.conj().T,B.conj().T@U2])/np.sqrt(2); w=np.hstack([A.conj().T,-B.conj().T@U2])/np.sqrt(2)
    # orthonormal coordinates
    Vt=Gh@V@Gi; ut=u@Gi; wt=w@Gi
    Dm=np.vstack([np.eye(n),ut]); Rm=np.vstack([Vt,wt])            # columns: graph vectors, isometry Dm->Rm
    print("isometry defect",np.abs(Dm.conj().T@Dm-Rm.conj().T@Rm).max())
    NP=null_space(Dm.conj().T); NR=null_space(Rm.conj().T)
    Q,_=np.linalg.qr(rng.normal(size=(r,r))+1j*rng.normal(size=(r,r)))
    pinv=np.linalg.pinv(Dm); Vtil=Rm@pinv+NR@Q@NP.conj().T
    A0,B0,C0,D0=Vtil[:n,:n],Vtil[:n,n:],Vtil[n:,:n],Vtil[n:,n:]
    I=np.eye(r); W1=A0+B0@np.linalg.inv(I-D0)@C0; W2=A0-B0@np.linalg.inv(I+D0)@C0
    J1=Gh[:,:n1]; J2=Gh[:,n1:]
    a=(np.sqrt(2)*np.linalg.inv(I-D0)@C0).conj().T; b=np.sqrt(2)*B0@np.linalg.inv(I+D0)
    e=lambda M:np.abs(M).max()
    print("unitary",e(W1.conj().T@W1-np.eye(n)),e(W2.conj().T@W2-np.eye(n)),"intertw",e(W1@J1-J1@np.diag(al)),e(W2@J2-J2@U2),"rank",np.linalg.matrix_rank(W1-W2,tol=1e-8),"W1-W2=ba*",e(W1-W2-b@a.conj().T),"J2*J1=X",e(J2.conj().T@J1-X),"J1*a=A",e(J1.conj().T@a-A),"J2*b=B",e(J2.conj().T@b-B))
    cc=W1.conj().T@b; Gam=np.linalg.lstsq(a,cc,rcond=None)[0]; F0=2*np.linalg.inv(Gam).conj().T
    mn1=mn2=mm=9
    for _ in range(400):
        z=np.sqrt(rng.uniform())*np.exp(2j*np.pi*rng.uniform())
        F=F0+2*z*a.conj().T@np.linalg.solve(W1-z*np.eye(n),a); Fi=np.linalg.inv(F)
        PA=(A.conj().T*((1-abs(z)**2)/np.abs(al-z)**2))@A; PB=(B.conj().T*((1-abs(z)**2)/np.abs(be-z)**2))@B
        H=lambda M:(M+M.conj().T)/2
        mn1=min(mn1,np.linalg.eigvalsh(H(F)-PA)[0]); mn2=min(mn2,np.linalg.eigvalsh(4*H(Fi)-PB)[0])
        mm=min(mm,4-np.linalg.eigvalsh(sqrtm(PA)@PB@sqrtm(PA)).max())
    print("n1,n2,r",n1,n2,r,"||X||",np.linalg.norm(X,2)," min eig(Re F-P[M_A])",mn1," min eig(4Re F^-1-P[M_B])",mn2," min(4-A2 product)",mm)
run(3,4,2,0.95); run(5,5,1,0.9); run(6,7,3,0.99); run(2,3,2,0.5)
