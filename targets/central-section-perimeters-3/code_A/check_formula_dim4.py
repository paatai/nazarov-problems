# Curated by Paata Ivanisvili
# Numerical check of Lemma 2 of constructor_A3.md for n = 4 (sections are three-dimensional, S_u is a two-sphere):
# Delta_u I[Psi](u) = int_{S_u} { Psi_yy y_n^2 + 2 y_n Psi_yxi.grad_u y_n + Psi_xixi(grad_u y_n, grad_u y_n) + y_n^2 tr Psi_xixi + (Psi_y - div_u Psi_xi) y_nn }
# for Psi(y,xi) = e^{a y} phi(|xi|^2), I[Psi](u) = int_{S_u} Psi(y, grad_u y).
import numpy as np
rng=np.random.default_rng(5); n=4
M=np.eye(n)+.25*(lambda A:(A+A.T)/2)(rng.normal(size=(n,n))); T4=rng.normal(size=(4,n)); T4/=np.linalg.norm(T4,axis=1,keepdims=True); c4=rng.normal(size=4)*.12
def Y(x):
    r2=(x*x).sum(-1); Mx=x@M; m=(Mx*x).sum(-1); Id=np.eye(n)
    f=-.5*np.log(m/r2); g=-Mx/m[...,None]+x/r2[...,None]
    h=-M/m[...,None,None]+2*np.einsum('...i,...j->...ij',Mx,Mx)/(m**2)[...,None,None]+Id/r2[...,None,None]-2*np.einsum('...i,...j->...ij',x,x)/(r2**2)[...,None,None]
    for v,c in zip(T4,c4):
        a=x@v; f=f+c*a**4/r2**2; g=g+c*(4*a**3/r2**2)[...,None]*v-c*(4*a**4/r2**3)[...,None]*x
        h=h+c*((12*a**2/r2**2)[...,None,None]*np.outer(v,v)-(16*a**3/r2**3)[...,None,None]*(np.einsum('i,...j->...ij',v,x)+np.einsum('...i,j->...ij',x,v))-(4*a**4/r2**3)[...,None,None]*Id+(24*a**4/r2**4)[...,None,None]*np.einsum('...i,...j->...ij',x,x))
    return f,g,h
z,wz=np.polynomial.legendre.leggauss(60); nf=120; ph=np.arange(nf)*2*np.pi/nf; Z,PH=np.meshgrid(z,ph,indexing='ij'); S=np.sqrt(1-Z**2)
SP=np.stack([S*np.cos(PH),S*np.sin(PH),Z],-1).reshape(-1,3); WS=(wz[:,None]*np.ones(nf)*2*np.pi/nf).ravel()
def basis(u): return np.linalg.svd(u[None,:])[2][1:]          # orthonormal basis of u^perp (rows)
def I(u,a,phi):
    th=SP@basis(u); f,g,h=Y(th); gu=g-(g@u)[:,None]*u; return (WS*np.exp(a*f)*phi((gu*gu).sum(1))).sum()
def lap(F,u,h=4e-3):
    r=lambda e,s: np.cos(s)*u+np.sin(s)*e
    return sum((-F(r(e,2*h))+16*F(r(e,h))-30*F(u)+16*F(r(e,-h))-F(r(e,-2*h)))/(12*h*h) for e in basis(u))
def rhs(u,a,phi,d1,d2):      # phi as a function of t=|xi|^2
    th=SP@basis(u); f,g,h=Y(th); yn=g@u; gu=g-yn[:,None]*u; t=(gu*gu).sum(1); E=np.exp(a*f)
    hu=np.einsum('ijk,k->ij',h,u); ynn=hu@u; gyn=hu-ynn[:,None]*u            # grad_u y_n (tangent to S_u since h theta = -g ... handled by projection)
    P=np.eye(n)[None]-np.einsum('i,j->ij',u,u)[None]-np.einsum('ij,ik->ijk',th,th); gyn=np.einsum('ijk,ik->ij',P,hu); H=np.einsum('ija,iab,ibk->ijk',P,h,P)
    k=n-2                                                                 # dimension of S_u
    # Psi_xi = 2 E phi' xi ; Psi_xixi = E(2 phi' g + 4 phi'' xi xi)
    p,q1,q2=phi(t),d1(t),d2(t); xg=(gu*gyn).sum(1)
    v=a*a*E*p*yn**2+2*yn*2*a*E*q1*xg+E*(2*q1*(gyn*gyn).sum(1)+4*q2*xg**2)+yn**2*E*(2*q1*k+4*q2*t)
    div=2*a*E*q1*t+E*(2*q1*np.einsum('ijj->i',H)+4*q2*np.einsum('ij,ijk,ik->i',gu,H,gu)); v+=(a*E*p-div)*ynn
    return (WS*v).sum()
fs=[("sqrt(1+t), a=2",2,lambda t:np.sqrt(1+t),lambda t:.5/np.sqrt(1+t),lambda t:-.25*(1+t)**-1.5),("t^2, a=1",1,lambda t:t*t,lambda t:2*t,lambda t:2+0*t)]
for i in range(3):
    u=rng.normal(size=n); u/=np.linalg.norm(u)
    print(" ".join(f"{nm}: [{lap(lambda w:I(w,a,p),u):.7f} {rhs(u,a,p,p1,p2):.7f}]" for nm,a,p,p1,p2 in fs))
