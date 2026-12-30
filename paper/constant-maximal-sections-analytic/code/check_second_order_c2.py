# Curated by Paata Ivanisvili
# Evidence only (no proof uses it). (A) Proposition 6.15: (P_K-M_K)/(V_f/2)-1 = O(eps), also at directions where V_f(u) is very small.
# (B) Remark 6.17: the body of revolution with h-yh'=(1+eps y^3)^{1/n} has constant projections; M_K is not constant.
import numpy as np, sys
from itertools import combinations
from scipy.special import roots_jacobi, binom
def quad(m,n1):                                  # quadrature on S^m
    if m==1: a=2*np.pi*np.arange(4*n1)/(4*n1); return np.c_[np.cos(a),np.sin(a)],np.full(4*n1,np.pi/(2*n1))
    X,W=quad(m-1,n1); y,w=roots_jacobi(n1,(m-2)/2,(m-2)/2)
    return np.vstack([np.c_[np.full(len(X),t),np.sqrt(1-t*t)*X] for t in y]),np.concatenate([v*W for v in w])
def sig(M,j): return sum(np.linalg.det(M[:,list(I)][:,:,list(I)]) for I in combinations(range(M.shape[1]),j))
def jet(Y,terms):                                # h(y)=r+sum c (b.y)^k r^{1-k}: value, gradient, Hessian
    r=np.linalg.norm(Y,axis=1); d=Y.shape[1]; I=np.eye(d); v=r.copy(); G=Y/r[:,None]; H=(I-Y[:,:,None]*Y[:,None,:]/r[:,None,None]**2)/r[:,None,None]
    for b,c,k in terms:
        p=Y @ b; v=v+c*p**k*r**(1-k); G=G+c*((k*p**(k-1)*r**(1-k))[:,None]*b+((1-k)*p**k*r**(-1.-k))[:,None]*Y)
        S=b[None,:,None]*Y[:,None,:]; S=S+np.swapaxes(S,1,2)
        H=H+c*((k*(k-1)*p**(k-2.)*r**(1-k))[:,None,None]*np.outer(b,b)+(k*(1-k)*p**(k-1)*r**(-1.-k))[:,None,None]*S+((1-k)*p**k*r**(-1.-k))[:,None,None]*I
              +((1-k)*(-1-k)*p**k*r**(-3.-k))[:,None,None]*Y[:,:,None]*Y[:,None,:])
    return v,G,H
def PMV(g,terms,X,W):                            # P_K(u), M_K(u), V_f(u) for u=g e_d
    n=g.shape[0]-1; E=X @ g[:,:n].T; u=g[:,-1]
    v,G,H=jet(E,terms); P=np.sum(W*v*sig(g[:,:n].T @ H @ g[:,:n],n-1))/n; F=G @ u; V=np.sum(W*F*F)-np.sum(W*F)**2/np.sum(W)
    s=np.sum(W*F)/np.sum(W); lam=np.zeros(len(X)); ds=1
    for it in range(60):
        for _ in range(50):
            v,G,H=jet(E+lam[:,None]*u,terms); Hu=H @ u; st=(G @ u-s)/(Hu @ u); lam=lam-st
            if abs(st).max()<1e-15: break
        Q=g[:,:n].T @ H @ g[:,:n]; q=(Hu @ g[:,:n]); D=sig(Q-q[:,:,None]*q[:,None,:]/(Hu @ u)[:,None,None],n-1)
        A=np.sum(W*(v-lam*s)*D)/n; dA=-np.sum(W*lam*D); ds=dA/np.sum(W); s=s+ds          # A'' is about -|Sigma|
        if abs(ds)<1e-15: break
    return P,A,V
def rot(d,rng): q,_=np.linalg.qr(rng.normal(size=(d,d))); q[:,0]*=np.sign(np.linalg.det(q)); return q
rng=np.random.default_rng(4)
print("(A)  d    eps     largest |(P-M)/(V/2)-1|/eps over 40 directions   smallest V/eps^2 among them")
for d in (3,4):
    X,W=quad(d-2,24 if d==3 else 20); e=np.eye(d)[0]; B=rng.normal(size=(3,d)); B/=np.linalg.norm(B,axis=1)[:,None]
    gs=[rot(d,rng) for _ in range(20)]
    for j in range(20):                          # directions close to the axis e, where V_f is small for f = zonal + small perturbation
        q,_=np.linalg.qr(np.c_[e+10.**(-1-j/5)*rng.normal(size=d),rng.normal(size=(d,d-1))]); q=np.c_[q[:,1:],q[:,0]]; q[:,0]*=np.sign(np.linalg.det(q)); gs.append(q)
    for eps in (2e-2,5e-3,1.25e-3):
        terms=[(e,eps,3),(e,.7*eps,2),(e,-.4*eps,5)]+[(b,1e-3*eps,3) for b in B]; R=[]
        for g in gs: P,M,V=PMV(g,terms,X,W); R.append((abs((P-M)/(V/2)-1)/eps,V/eps**2))
        R=np.array(R); ok=R[:,1]*eps**2>1e-10; print("    %2d  %.2e      %8.3f  (%d directions with V>1e-10)      %.1e"%(d,eps,R[ok,0].max(),ok.sum(),R[ok,1].min()))
print("(B)  d   eps    P_K-omega_n over 12 directions     range of M_K")
from math import gamma,pi
for d in (3,4,5):
    n=d-1; om=pi**(n/2)/gamma(n/2+1); X,W=quad(d-2,24 if d<5 else 14); eps=.05; e=np.eye(d)[0]
    terms=[(e,binom(1/n,j)*eps**j/(1-3*j),3*j) for j in range(1,9)]; Z=[PMV(rot(d,rng),terms,X,W)[:2] for _ in range(12)]; Z=np.array(Z)
    print("    %2d  %.2f   max |.| = %.1e                [%.6f, %.6f]"%(d,eps,abs(Z[:,0]-om).max(),Z[:,1].min(),Z[:,1].max()))
