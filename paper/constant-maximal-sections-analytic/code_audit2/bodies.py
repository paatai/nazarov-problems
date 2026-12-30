# Curated by Paata Ivanisvili
# Convex bodies near the ball in R^d given by h_K = 1 + f, f = sum of c * Re or complex (a.v)^k with null vectors a (harmonic polynomials).
# H(z) = |z| (1 + f(z/|z|)) with exact gradient and Hessian. Section {<y,u> = s}, u = e_d: support function h_s(x) = H(x + q u) - s q with d/dq H = s;
# Hessian of h_s in R^n (n = d-1): H_xx - H_xq H_qx / H_qq; volume = (1/n) int_{S^{n-1}} h_s e_{n-1}(Hess h_s). Works for real and for complex f and s.
import numpy as np
def sphere(n,m):
    """product quadrature on S^{n-1} in R^n: nodes (N,n), weights"""
    th=2*np.pi*(np.arange(2*m)+.5)/(2*m); X=np.stack([np.cos(th),np.sin(th)],1); W=np.full(2*m,np.pi/m)
    for k in range(3,n+1):
        # x = (sqrt(1-t^2) y, t), measure (1-t^2)^((k-3)/2) dt: Gauss-Gegenbauer by Golub-Welsch
        lam=(k-2)/2.; j=np.arange(1,m); be=np.sqrt(j*(j+2*lam-1)/(4*(j+lam)*(j+lam-1))) if k>3 else j/np.sqrt(4.*j*j-1)
        t,V=np.linalg.eigh(np.diag(be,1)+np.diag(be,-1)); from math import gamma,pi
        w=V[0]**2*(np.sqrt(pi)*gamma((k-1)/2.)/gamma(k/2.))
        X=np.concatenate([np.concatenate([np.sqrt(1-ti*ti)*X,np.full((len(X),1),ti)],1) for ti in t]); W=np.concatenate([wi*W for wi in w])
    return X,W
class Body:
    def __init__(s,terms,real=True): s.terms=terms; s.real=real   # terms: list of (c,a,k), a.a=0
    def H(s,Z):
        """value, gradient, Hessian of |z|(1+f(z/|z|)) at rows of Z (complex Z allowed; |z| = sqrt(z.z))"""
        Z=np.asarray(Z,dtype=complex); d=Z.shape[1]; r2=(Z*Z).sum(1); r=np.sqrt(r2); I=np.eye(d)
        v=r.copy(); g=Z/r[:,None]; h=(I[None]-Z[:,:,None]*Z[:,None,:]/r2[:,None,None])/r[:,None,None]
        for c,a,k in s.terms:
            for cc,aa in (((c/2,a),(np.conj(c)/2,np.conj(a))) if s.real else ((c,a),)):
                L=Z @ aa; m=1-k; P=L**k; P1=k*L**(k-1); P2=k*(k-1)*L**(k-2) if k>1 else 0*L
                R=cc*r**m; v=v+P*R; g=g+(P1*R)[:,None]*aa+(P*R*m/r2)[:,None]*Z
                az=aa[None,:,None]*Z[:,None,:]; h=h+(P2*R)[:,None,None]*np.outer(aa,aa)+(P1*R*m/r2)[:,None,None]*(az+az.transpose(0,2,1))+(P*R*m/r2)[:,None,None]*I+(P*R*m*(m-2)/r2**2)[:,None,None]*(Z[:,:,None]*Z[:,None,:])
        return v,g,h
def esym(A,j):
    """e_j of matrices A (N,n,n) via Newton identities"""
    p=[];B=A
    for i in range(j): p.append(np.trace(B,axis1=1,axis2=2)); B=B @ A
    e=[np.ones(len(A),dtype=A.dtype)]
    for m in range(1,j+1): e.append(sum((-1)**(i-1)*e[m-i]*p[i-1] for i in range(1,m+1))/m)
    return e[j]
def section(K,X,W,s,q0=None):
    """volume of the section at height s, the solution q(x,s), and d/ds of the volume = int (-q) e_{n-1}"""
    N,n=X.shape; q=np.zeros(N,dtype=complex) if q0 is None else q0.copy()
    for it in range(60):
        Z=np.concatenate([X.astype(complex),q[:,None]],1); v,g,h=K.H(Z); dq=(g[:,-1]-s)/h[:,-1,-1]; q=q-dq
        if abs(dq).max()<1e-15: break
    Z=np.concatenate([X.astype(complex),q[:,None]],1); v,g,h=K.H(Z); hs=v-s*q
    A=h[:,:n,:n]-h[:,:n,-1][:,:,None]*h[:,-1,:n][:,None,:]/h[:,-1,-1][:,None,None]; D=esym(A,n-1)
    return (W*hs*D).sum()/n,q,-(W*q*D).sum()
def projection(K,X,W):
    N,n=X.shape; Z=np.concatenate([X.astype(complex),np.zeros((N,1))],1); v,g,h=K.H(Z); return (W*v*esym(h[:,:n,:n],n-1)).sum()/n, g[:,-1]
def critical(K,X,W,s0):
    """critical point of s -> section volume (Newton with secant derivative of the exact first derivative)"""
    s=s0;q=None
    for it in range(40):
        A,q,d1=section(K,X,W,s,q); e=1e-6; d2=(section(K,X,W,s+e,q)[2]-section(K,X,W,s-e,q)[2])/(2*e); st=d1/d2; s=s-st
        if abs(st)<1e-15: break
    return section(K,X,W,s,q)[0],s
def null(rng,d):
    a=rng.normal(size=d);a/=np.linalg.norm(a);b=rng.normal(size=d);b-=a*(a @ b);b/=np.linalg.norm(b);return a+1j*b
