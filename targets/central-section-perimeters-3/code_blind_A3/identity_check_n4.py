"""Floating-point check (evidence only) of (3.1) and (3.2) of blind_reconstruction_A3.md for n=4, from the definitions:
 S(u) = area of the boundary of K cap u^perp = int_{S_u} rho^2 sqrt(1+|grad_u log rho|^2);  zeta = 1/2 int |<x,u>| g(u) du;
 left = int S g;  right = int e^{2z}(Lap zeta+3 zeta) + 1/2 int e^{2z}[|grad z|^2 Lap zeta - Hess zeta(grad z,grad z) + 2 zeta |grad z|^2] + Q."""
import numpy as np
rng=np.random.default_rng(7)
def leg(n,a=-1,b=1): x,w=np.polynomial.legendre.leggauss(n); return (a+b)/2+(b-a)/2*x,(b-a)/2*w
def sphere2(m):
    z,w=leg(m); p=(np.arange(2*m)+.5)*np.pi/m; s=np.sqrt(1-z*z); return np.stack([np.outer(s,np.cos(p)).ravel(),np.outer(s,np.sin(p)).ravel(),np.repeat(z,2*m)],1),np.repeat(w,2*m)*np.pi/m
def sphere3(m):                                     # x = (cos t, sin t * y), weight sin^2 t dt dy
    t,w=leg(m,0,np.pi); Y,v=sphere2(m); return np.concatenate([np.repeat(np.cos(t),len(Y))[:,None],np.repeat(np.sin(t),len(Y))[:,None]*np.tile(Y,(m,1))],1),np.repeat(w*np.sin(t)**2,len(Y))*np.tile(v,m)
X,W=sphere3(12); Y,V=sphere2(12); print("points",len(X),len(Y)," |S^3|/2pi^2 =",W.sum()/(2*np.pi**2))
def poly(m,degs):
    a=rng.normal(size=(m,4)); a/=np.linalg.norm(a,axis=1)[:,None]; c=rng.normal(size=m)/m; d=rng.choice(degs,m)
    return (lambda P:((P@a.T)**d)@c),(lambda P:(((P@a.T)**(d-1))*d*c)@a)
f0,G0=poly(5,[2,4]); g0,_=poly(5,[2,4]); mg=(W*g0(X)).sum()/W.sum(); g=lambda U:g0(U)-mg
def frames(P):                                      # orthonormal basis of x^perp by quaternion multiplication
    a,b,c,d=P.T; return np.stack([np.stack([-b,a,-d,c],1),np.stack([-c,d,a,-b],1),np.stack([-d,-c,b,a],1)],1)
Fr=frames(X)
def zet(P,k=16):                                    # 1/2 int |<x,u>| g = int_0^1 s (1-s^2)^{1/2} ds int_{S^2} g(s x + sqrt(1-s^2) y) dy ; s = sin a
    a,w=leg(k,0,np.pi/2); out=np.zeros(len(P)); F=frames(P)
    for ai,wi in zip(a,w):
        U=np.sin(ai)*P[:,None,:]+np.cos(ai)*np.einsum('qj,ijk->iqk',Y,F); out+=wi*np.sin(ai)*np.cos(ai)**2*(g(U.reshape(-1,4)).reshape(len(P),-1)@V)
    return out
Z=zet(X); eps=.7; lin=quad=Q=left=0.
for s in range(0,len(X),288):
    i=slice(s,s+288); x=X[i]; C=np.einsum('qj,ijk->iqk',Y,Fr[i]); C1=C.reshape(-1,4); gC=g(C1).reshape(len(x),-1)
    Rg=gC@V; A=np.einsum('iq,q,iqk,iql->ikl',gC,V,C,C); z=eps*f0(x); D=eps*G0(x); D-=(D*x).sum(1)[:,None]*x; p2=(D**2).sum(1); AG=np.einsum('ikl,ik,il->i',A,D,D)
    lap=Rg-3*Z[i]; HG=AG-Z[i]*p2; e=np.exp(2*z)*W[i]
    lin+=(e*(lap+3*Z[i])).sum(); quad+=.5*(e*(p2*lap-HG+2*Z[i]*p2)).sum()
    T=p2[:,None]-np.einsum('ik,iqk->iq',D,C)**2; Q+=(e*((gC*(np.sqrt(1+T)-1-T/2))@V)).sum()
    zc=eps*f0(C1); d=eps*G0(C1); d-=(d*C1).sum(1)[:,None]*C1; U=np.repeat(x,len(Y),0); d-=(d*U).sum(1)[:,None]*U
    left+=(W[i]*g(x)*((np.exp(2*zc)*np.sqrt(1+(d**2).sum(1))).reshape(len(x),-1)@V)).sum()
# check that zeta really satisfies Lap zeta + 3 zeta = R g : compare int zeta*h with h a test polynomial through -Lap
h0,H0=poly(4,[2,4]); h=h0(X); gradh=H0(X); gradh-=(gradh*X).sum(1)[:,None]*X
def lapl(P,t=1e-3):                                 # spherical Laplacian of h by second differences along three orthogonal geodesics
    F=frames(P); return sum((h0(np.cos(t)*P+np.sin(t)*F[:,k])+h0(np.cos(t)*P-np.sin(t)*F[:,k])-2*h0(P)) for k in range(3))/t**2
Rgall=np.concatenate([g(np.einsum('qj,ijk->iqk',Y,Fr[s:s+288]).reshape(-1,4)).reshape(-1,len(Y))@V for s in range(0,len(X),288)])
print("(3.1) weak form: int zeta(Lap h+3h) =",(W*Z*(lapl(X)+3*h)).sum()," int h R g =",(W*h*Rgall).sum())
print(f"(3.2) n=4: left {left:.9f}  right {lin+quad+Q:.9f}  (lin {lin:.6f}, quad {quad:.6f}, Q {Q:.2e})")
