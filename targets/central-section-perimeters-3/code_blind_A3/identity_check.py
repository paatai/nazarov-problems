"""Floating-point check (evidence only) of the exact identity (3.3) of blind_reconstruction_A3.md for n=3:
 int S(u) g(u) du = int e^z (Lap zeta + 2 zeta) + 1/2 int e^z [ |grad z|^2 Lap zeta - Hess zeta(grad z,grad z) + zeta |grad z|^2 ] + Q4,
where zeta = 1/2 int |<x,u>| g(u) du, S(u) = perimeter of the section by u^perp of the star body with rho=e^z,
 Q4 = int e^z int_{S_x} g(u) r(|grad z|^2-<grad z,u>^2) du dx,  r(t)=sqrt(1+t)-1-t/2.
z and g are even trigonometric polynomials; everything is computed by quadrature from the definitions (no expansion in the size of z)."""
import numpy as np
rng=np.random.default_rng(5)
def poly(k,m):                                   # even polynomial sum c_j <a_j,x>^k_j with gradient (Euclidean)
    a=rng.normal(size=(m,3)); a/=np.linalg.norm(a,axis=1)[:,None]; c=rng.normal(size=m)/m; d=rng.choice([2,4,6][:k],m)
    f=lambda X:((X@a.T)**d)@c
    G=lambda X:(((X@a.T)**(d-1))*d*c)@a
    return f,G
f0,G0=poly(3,6); g0,_=poly(3,6)
nz=80; zz,ww=np.polynomial.legendre.leggauss(nz); pp=(np.arange(2*nz)+.5)*np.pi/nz
X=np.stack([np.outer(np.sqrt(1-zz**2),np.cos(pp)).ravel(),np.outer(np.sqrt(1-zz**2),np.sin(pp)).ravel(),np.repeat(zz,2*nz)],1); W=np.repeat(ww,2*nz)*np.pi/nz
mg=(W*g0(X)).sum()/(4*np.pi); g=lambda U:g0(U)-mg                     # int g = 0
nt=96; t=(np.arange(nt)+.5)*2*np.pi/nt; ct,st=np.cos(t),np.sin(t)
def frame(x):
    a=np.where((np.abs(x[:,:1])<.9),np.array([[1.,0,0]]),np.array([[0,1.,0]])); e=np.cross(x,a); e/=np.linalg.norm(e,axis=1)[:,None]; return e,np.cross(x,e)
e1,e2=frame(X); C=ct[None,:,None]*e1[:,None,:]+st[None,:,None]*e2[:,None,:]          # circle S_x for every node x
gC=g(C.reshape(-1,3)).reshape(len(X),nt)
Rg=gC.sum(1)*2*np.pi/nt; A=np.einsum('ij,ijk,ijl->ikl',gC,C,C)*2*np.pi/nt             # int_{S_x} g, int_{S_x} g u(x)u = D^2 zeta~ (x)
K=np.abs(X[:200]@X.T); zeta=.5*(K*W)@g(X); print("Laplace(zeta~)=R g is used as a definition; check of trace: max|tr A-Rg| =",abs(np.trace(A,axis1=1,axis2=2)-Rg).max())
# zeta itself from Rg = Lap_S zeta + 2 zeta:   zeta = <x, grad zeta~>; needed only in int zeta*(...) ; get it by quadrature of |<x,u>|
def zet(P):
    out=np.zeros(len(P)); E1,E2=frame(P); s,w=np.polynomial.legendre.leggauss(40); s=(s+1)/2; w=w/2
    for si,wi in zip(s,w):                      # u = si*x + sqrt(1-si^2)*(circle), both signs of <x,u> equal by evenness
        U=si*P[:,None,:]+np.sqrt(1-si*si)*(ct[None,:,None]*E1[:,None,:]+st[None,:,None]*E2[:,None,:]); out+=wi*si*g(U.reshape(-1,3)).reshape(len(P),nt).sum(1)*2*np.pi/nt
    return out                                   # 1/2 * 2 * int_0^1 s ds int g
Z=zet(X)
for eps in(.6,.3,.15):
    f=lambda Y:eps*f0(Y); z=f(X); G=eps*G0(X); G=G-(G*X).sum(1)[:,None]*X; p2=(G**2).sum(1)
    Y=C.reshape(-1,3); zC=f(Y); GC=eps*G0(Y); GC=GC-(GC*Y).sum(1)[:,None]*Y; U=np.repeat(X,nt,0); tau=np.cross(U,Y); dz=(GC*tau).sum(1)
    S=(np.exp(zC)*np.sqrt(1+dz**2)).reshape(len(X),nt).sum(1)*2*np.pi/nt       # S(u), u = X
    left=(W*S*g(X)).sum()
    lin=(W*np.exp(z)*Rg).sum(); AG=np.einsum('ikl,ik,il->i',A,G,G); quad=.5*(W*np.exp(z)*(p2*Rg-AG)).sum()
    lap=Rg-2*Z; HG=AG-Z*p2; quad2=.5*(W*np.exp(z)*(p2*lap-HG+Z*p2)).sum()
    s=np.einsum('ik,ijk->ij',G,C); T=p2[:,None]-s**2; Q4=(W*np.exp(z)*(gC*(np.sqrt(1+T)-1-T/2)).sum(1)*2*np.pi/nt).sum()
    print(f"eps={eps}: sup|grad z|={np.sqrt(p2.max()):.3f}; left {left:.10f}; right {lin+quad+Q4:.10f}; parts lin {lin:.6f}, quad {quad:.6f} (second form {quad2:.6f}), Q4 {Q4:.2e}")
