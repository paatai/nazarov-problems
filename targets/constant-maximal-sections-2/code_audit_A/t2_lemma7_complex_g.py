# Curated by Paata Ivanisvili
# Independent test of Lemma 7(c): P(g) - A(g,s_*(g)) = V_f(g)/2 + O(eps^3) for REAL and COMPLEX g, d=3,4,5.
# h(y)=r+eps*sum c_j (b_j.y)^{k_j} r^{1-k_j}, r=sqrt(y.y) (bilinear). The Hessian of the section's support function
# is computed exactly as a Schur complement, so no numerical differentiation is used.
import numpy as np
from itertools import combinations
rng=np.random.default_rng(5)
def quad_sphere(m,n1=24):                       # nodes, weights on S^m in R^{m+1}
    if m==1:
        a=2*np.pi*np.arange(4*n1)/(4*n1); return np.c_[np.cos(a),np.sin(a)],np.full(4*n1,2*np.pi/(4*n1))
    X,W=quad_sphere(m-1,n1)
    from scipy.special import roots_jacobi
    y,w=roots_jacobi(n1,(m-2)/2,(m-2)/2)        # int g(y)(1-y^2)^{(m-2)/2}dy
    P=[];Q=[]
    for yi,wi in zip(y,w):
        P.append(np.c_[np.full(len(X),yi),np.sqrt(1-yi*yi)*X]); Q.append(wi*W)
    return np.vstack(P),np.concatenate(Q)
def hjet(Y,eps,b,c,k):                          # value, gradient, Hessian of h at the rows of Y (complex)
    d=Y.shape[1]; r2=np.sum(Y*Y,1); r=np.sqrt(r2+0j); I=np.eye(d)
    v=r.copy(); G=Y/r[:,None]; H=(I[None]-Y[:,:,None]*Y[:,None,:]/r2[:,None,None])/r[:,None,None]
    for bj,cj,kj in zip(b,c,k):
        p=Y @ bj; e=eps*cj
        v=v+e*p**kj*r**(1-kj)
        G=G+e*((kj*p**(kj-1)*r**(1-kj))[:,None]*bj+((1-kj)*p**kj*r**(-1-kj))[:,None]*Y)
        by=bj[None,:,None]*Y[:,None,:]; by=by+np.swapaxes(by,1,2)
        H=H+e*((kj*(kj-1)*p**(kj-2)*r**(1-kj))[:,None,None]*np.outer(bj,bj)+(kj*(1-kj)*p**(kj-1)*r**(-1-kj))[:,None,None]*by
              +((1-kj)*p**kj*r**(-1-kj))[:,None,None]*I+((1-kj)*(-1-kj)*p**kj*r**(-3-kj))[:,None,None]*(Y[:,:,None]*Y[:,None,:]))
    return v,G,H
def sig(M,j):                                   # elementary symmetric function = sum of principal minors
    return sum(np.linalg.det(M[:,list(I)][:,:,list(I)]) for I in combinations(range(M.shape[1]),j))
def expiX(d,t,rng):                             # k1 a_t k2
    def rot():
        q,_=np.linalg.qr(rng.normal(size=(d,d))); q[:,0]*=np.sign(np.linalg.det(q)); return q
    a=np.eye(d,dtype=complex); a[0,0]=a[-1,-1]=np.cosh(t); a[-1,0]=-1j*np.sinh(t); a[0,-1]=1j*np.sinh(t)
    return rot() @ a @ rot()
def run(d,t,eps,b,c,k,g,X,W):
    n=d-1; m=len(X); Xd=np.c_[X,np.zeros(m)]; ed=np.zeros(d); ed[-1]=1
    v,G,H=hjet(Xd @ g.T,eps,b,c,k); Hx=np.einsum('ia,mij,jb->mab',g,H,g)[:,:n,:n]
    P=np.sum(W*v*sig(Hx,n-1))/n; F=G @ (g @ ed); V=np.sum(W*F*F)-np.sum(W*F)**2/np.sum(W)
    s=0j; lam=np.zeros(m,complex)
    def A(s,lam):
        for _ in range(60):
            v,G,H=hjet((Xd+lam[:,None]*ed) @ g.T,eps,b,c,k); e=G @ (g @ ed)-s
            HH=np.einsum('ia,mij,jb->mab',g,H,g); st=e/HH[:,-1,-1]; lam=lam-st
            if np.max(abs(st))<1e-15: break
        v,G,H=hjet((Xd+lam[:,None]*ed) @ g.T,eps,b,c,k); HH=np.einsum('ia,mij,jb->mab',g,H,g)
        S=HH[:,:n,:n]-HH[:,:n,-1][:,:,None]*HH[:,:n,-1][:,None,:]/HH[:,-1,-1][:,None,None]
        D=sig(S,n-1); return np.sum(W*(v-lam*s)*D)/n,-np.sum(W*lam*D),lam
    s0,s1=0j,1e-3+0j; a0,d0,lam=A(s0,lam); a1,d1,lam=A(s1,lam)
    for _ in range(30):
        if abs(d1-d0)<1e-300 or abs(s1-s0)<1e-15: break
        s2=s1-d1*(s1-s0)/(d1-d0); s0,d0=s1,d1; s1=s2; a1,d1,lam=A(s1,lam)
    return P,a1,V,s1
if __name__=="__main__":
    print(" d  t     eps     |P-A-V/2|      /eps^3      |V|/eps^2    |s_*-mean F|/eps^2")
    for d in (3,4,5):
        X,W=quad_sphere(d-2,16 if d==5 else 28)
        b=rng.normal(size=(5,d)); b/=np.linalg.norm(b,axis=1)[:,None]; c=rng.normal(size=5); k=[3,2,5,4,3]
        for t in (0.0,0.4,0.9):
            g=expiX(d,t,rng)
            for eps in (4e-3,1e-3,2.5e-4):
                P,A,V,s=run(d,t,eps,b,c,k,g,X,W); n=d-1
                Fm=None
                print("%2d %.1f %.2e  %.3e   %9.4f   %9.4f"%(d,t,eps,abs(P-A-V/2),abs(P-A-V/2)/eps**3,abs(V)/eps**2))
