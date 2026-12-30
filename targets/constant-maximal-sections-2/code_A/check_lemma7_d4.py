# Curated by Paata Ivanisvili
# Check of Lemma 7(c) of constructor_A2.md for d=4 (S=S^2, n=3), at real and complex g:
#   P(g) - A(g,s_*) - (1/2) V_f(g) = O(eps^3)   for f = eps * (cubic form) on S^3.
import numpy as np
rng=np.random.default_rng(1)
T=rng.normal(size=(4,4,4)); T=sum(T.transpose(p) for p in [(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)])/6
T/=abs(T).max()
def H2(y,eps):
    # value, gradient, Hessian of H(y)=r(1+eps*p(y/r)) = r + eps*p(y)/r^2 ; y: (...,4) complex
    r2=np.einsum('...i,...i',y,y); r=np.sqrt(r2)
    I=np.eye(4); yy=y[...,:,None]*y[...,None,:]
    Hr=(I-yy/r2[...,None,None])/r[...,None,None]; gr=y/r[...,None]
    p2=np.einsum('ijk,...i->...jk',T,y); p1=np.einsum('...jk,...j->...k',p2,y); p=np.einsum('...k,...k',p1,y)
    gp=3*p1; Hp=6*p2
    q=1/r2; gq=-2*y/r2[...,None]**2; Hq=-2*I/r2[...,None,None]**2+8*yy/r2[...,None,None]**3
    val=r+eps*p*q
    grad=gr+eps*(gp*q[...,None]+p[...,None]*gq)
    hess=Hr+eps*(Hp*q[...,None,None]+p[...,None,None]*Hq+gp[...,:,None]*gq[...,None,:]+gq[...,:,None]*gp[...,None,:])
    return val,grad,hess
# quadrature on S^2 in span(e1,e2,e3)
nt=16
xg,wg=np.polynomial.legendre.leggauss(nt); ph=2*np.pi*np.arange(2*nt)/(2*nt)
X=np.array([[np.sqrt(1-c*c)*np.cos(a),np.sqrt(1-c*c)*np.sin(a),c] for c in xg for a in ph]); W=np.repeat(wg,2*nt)*np.pi/nt
X4=np.hstack([X,np.zeros((len(X),1))]); e4=np.array([0,0,0,1.0])
def s2(M): # sum of principal 2x2 minors of 3x3 matrices
    tr=np.einsum('...ii',M); return (tr**2-np.einsum('...ij,...ji',M,M))/2
def Avol(g,s,eps):
    lam=np.full(len(X),s,dtype=complex)
    ge=g @ e4
    for _ in range(8):
        y=(X4+lam[:,None]*e4) @ g.T
        v,gr,h=H2(y,eps)
        d=gr @ ge-s; dd=np.einsum('i,...ij,j',ge,h,ge)
        lam=lam-d/dd
    y=(X4+lam[:,None]*e4) @ g.T; v,gr,h=H2(y,eps)
    hs=v-lam*s
    hh=np.einsum('ia,...ij,jb->...ab',g,h,g)
    M=hh[:,:3,:3]-hh[:,:3,3][:,:,None]*hh[:,3,:3][:,None,:]/hh[:,3,3][:,None,None]
    return np.sum(W*hs*s2(M))/3
def Pvol(g,eps):
    y=X4 @ g.T; v,gr,h=H2(y,eps); hh=np.einsum('ia,...ij,jb->...ab',g,h,g)
    return np.sum(W*v*s2(hh[:,:3,:3]))/3
def V(g,eps):
    y=X4 @ g.T
    p2=np.einsum('ijk,...i->...jk',T,y); p1=np.einsum('...jk,...j->...k',p2,y)
    F=eps*3*p1 @ (g @ e4)   # y.(g e4)=0, so the derivative of p along g e4
    return np.sum(W*F**2)-np.sum(W*F)**2/(4*np.pi)
def rot(t,seed):
    q,_=np.linalg.qr(np.random.default_rng(seed).normal(size=(4,4)))
    if np.linalg.det(q)<0: q[:,0]*=-1
    a=np.eye(4,dtype=complex); a[0,0]=a[3,3]=np.cosh(t); a[3,0]=-1j*np.sinh(t); a[0,3]=1j*np.sinh(t)
    return q @ a
def crit(g,eps):
    s=0j; h=1e-3
    for _ in range(4):
        f0=Avol(g,s,eps); fp=Avol(g,s+h,eps); fm=Avol(g,s-h,eps)
        s=s-(fp-fm)/(2*h)/((fp-2*f0+fm)/h**2)
    return s,Avol(g,s,eps)
for t in (0.0,0.6):
    g=rot(t,5)
    for eps in (0.04,0.02,0.01):
        s,A=crit(g,eps); P=Pvol(g,eps); v=V(g,eps)
        r=P-A-v/2
        print(f"t={t} eps={eps}: P-A={P-A:.6e} V/2={v/2:.6e} remainder/eps^3={r/eps**3:.4f}")
