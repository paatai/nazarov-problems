# numerical check of the identities on a smooth even function y on S^2 (floating point, not part of the proof)
import numpy as np
from numpy.polynomial.legendre import leggauss
rng=np.random.default_rng(3)
# y = even polynomial of degree 4 in x (restricted to the sphere)
A2=rng.normal(size=(3,3))*.12; A2=(A2+A2.T)/2
T=[(rng.normal(size=3),rng.normal()*.05) for _ in range(5)]
def y_all(P):
    """value, tangential gradient (vector), covariant hessian as 3x3 matrix on the tangent plane; P shape (...,3)"""
    f=np.einsum('...i,ij,...j',P,A2,P); g=2*P@A2; H=np.broadcast_to(2*A2,P.shape[:-1]+(3,3)).copy()
    for w,c in T:
        s=P@w; f=f+c*s**4; g=g+4*c*(s**3)[...,None]*w; H=H+12*c*(s**2)[...,None,None]*np.outer(w,w)
    # covariant hessian of restriction: P H P - <g,x> P
    I=np.eye(3)-P[...,:,None]*P[...,None,:]; r=np.einsum('...i,...i',g,P)
    gt=np.einsum('...ij,...j',I,g); Ht=np.einsum('...ij,...jk,...kl',I,H,I)-r[...,None,None]*I
    return f,gt,Ht
def frame(u):
    e=np.array([1.,0,0]) if abs(u[0])<.8 else np.array([0,1.,0]); e=e-(e@u)*u; e/=np.linalg.norm(e); return e,np.cross(u,e)
N=400; ts=np.arange(N)*2*np.pi/N
def circle(u):
    e,f=frame(u); th=np.cos(ts)[:,None]*e+np.sin(ts)[:,None]*f; ta=-np.sin(ts)[:,None]*e+np.cos(ts)[:,None]*f; return th,ta
def per(u):
    th,ta=circle(u); y,v,H=y_all(th); a=np.einsum('ij,ij->i',v,ta); return np.sum(np.exp(y)*np.sqrt(1+a*a))*2*np.pi/N
def E2(u):
    th,ta=circle(u); y,v,H=y_all(th); n=np.broadcast_to(u,th.shape)
    a=np.einsum('ij,ij->i',v,ta); b=v@u; Hq=lambda p,q:np.einsum('ij,ijk,ik->i',p,H,q)
    Qtt=1+a*a-Hq(ta,ta); Qnt=a*b-Hq(n,ta); Qnn=1+b*b-Hq(n,n); dQ=Qtt*Qnn-Qnt**2; s=np.sqrt(1+a*a); r=np.exp(y)
    return np.sum(r*(b*b*(2+3*a*a)/s+(1+b*b)/s**3*Qtt-2*a*b*(1/s+1/s**3)*Qnt-dQ/s**3))*2*np.pi/N
u=rng.normal(size=3); u/=np.linalg.norm(u); e,f=frame(u); h=2e-3
rot=lambda w,t:np.cos(t)*u+np.sin(t)*w
lap=sum((per(rot(w,h))+per(rot(w,-h))-2*per(u))/h**2 for w in (e,f))
lap2=sum((per(rot(w,2*h))+per(rot(w,-2*h))-2*per(u))/(2*h)**2 for w in (e,f))
print('E2: finite differences',(4*lap-lap2)/3,' formula',E2(u))
# sphere quadrature
gx,gw=leggauss(60); ph=np.arange(120)*2*np.pi/120
P=np.array([[np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z] for z in gx for t in ph]); W=np.repeat(gw,120)*2*np.pi/120
y,v,H=y_all(P); X=np.einsum('ij,ij->i',v,v); r=np.exp(y); g=np.eye(3)-P[:,:,None]*P[:,None,:]
Q=g+v[:,:,None]*v[:,None,:]-H; trQ=np.einsum('ijj->i',Q); trQ2=np.einsum('ijk,ikj->i',Q,Q); dQ=(trQ**2-trQ2)/2; XQ11=np.einsum('ij,ijk,ik->i',v,Q,v); XQ22=X*trQ-XQ11
S=lambda f:np.sum(f*W)
# Phi = rho^1.3 (1+X)^-.7 ; divergence identity
Ph=r**1.3*(1+X)**-.7; PhX=-.7*r**1.3*(1+X)**-1.7; Phy=1.3*Ph
print('Phi identity',S(Phy*X+2*PhX*(X*(1+X)-XQ11)+Ph*(2+X-trQ)),' size',S(abs(Ph*(2+X))))
Th=r**-.4/(1+X); ThX=-r**-.4/(1+X)**2; Thy=-.4*Th
print('Theta identity',S((2*Th+Thy+2*(1+X)*ThX)*XQ22+Th*trQ-2*(Th+X*ThX)*dQ),' size',S(abs(2*Th*dQ)))
# pairing: for even w and G: int_{S2} R^{-1}w(u) I[G](u) = int_{S2} [ w <G> + (1/4pi) int |D|G A^w ].  Test with w = even polynomial of degree 4 via zonal pieces
from scipy.special import eval_legendre
dirs=[(rng.normal(size=3)) for _ in range(4)]; dirs=[d/np.linalg.norm(d) for d in dirs]; co=rng.normal(size=4); deg=[2,4,6,2]
w=lambda P:sum(c*eval_legendre(k,P@d) for c,d,k in zip(co,dirs,deg)); 
kf=lambda P:sum(c*eval_legendre(k,P@d)/(2*np.pi*eval_legendre(k,0.)) for c,d,k in zip(co,dirs,deg))
M=64; psi=np.arange(M)*2*np.pi/M
gl,gwl=leggauss(80); rr=(gl+1)*np.pi/2; rw=gwl*np.pi/2
def absD(G): F=np.fft.fft(G,axis=-1); return np.real(np.fft.ifft(F*np.abs(np.fft.fftfreq(M,1/M)),axis=-1))
def pair_check(Gfun):
    lhs=0;rhs=0
    for i in range(0,len(P),1 if len(P)<3000 else 1):
        pass
    # random subset is not possible (identity holds only after integration for the outer sum; but the inner identity (P) holds for every theta)
    th=P[1234]; e,f=frame(th); ta=np.cos(psi)[:,None]*e+np.sin(psi)[:,None]*f; uu=np.cross(th,ta); G=Gfun(psi)
    lhs=np.sum(G*kf(uu))*2*np.pi/M
    Aw=np.array([np.sum((w(np.cos(rr)[:,None]*th+np.sin(rr)[:,None]*t)-w(th))/np.sin(rr)*rw) for t in ta])
    rhs=w(th)*np.mean(G)+np.sum(absD(G)*Aw)*2*np.pi/M/(4*np.pi)
    return lhs,rhs
print('pairing (P)',pair_check(lambda p:1/(1+.8*np.cos(p-.3)**2)**1.5+.3*np.cos(2*p+1)))
# identity (I6): int_{S2} R^{-1}w (Delta+2)I[F a^2] = int F [ X tr M - M(v,v) ],  M = Hess w + w g   -- total test by quadrature, F = rho^1.7
def I6int(u):
    th,ta=circle(u); y,v,H=y_all(th); n=np.broadcast_to(u,th.shape); a=np.einsum('ij,ij->i',v,ta); b=v@u; Hq=lambda p,q:np.einsum('ij,ijk,ik->i',p,H,q)
    Htt,Hnt,Hnn=Hq(ta,ta),Hq(n,ta),Hq(n,n); F=np.exp(1.7*y); F1=1.7*F; F2=1.7**2*F
    return np.sum(F2*a*a*b*b+4*F1*a*b*Hnt+2*F*(a*a+b*b)-F1*a*a*Hnn-2*F*(Htt*Hnn-Hnt**2))*2*np.pi/N
def IF(u):
    th,ta=circle(u); y,v,H=y_all(th); a=np.einsum('ij,ij->i',v,ta); return np.sum(np.exp(1.7*y)*a*a)*2*np.pi/N
lap=sum((IF(rot(w_,h))+IF(rot(w_,-h))-2*IF(u))/h**2 for w_ in (e,f)); lap2=sum((IF(rot(w_,2*h))+IF(rot(w_,-2*h))-2*IF(u))/(2*h)**2 for w_ in (e,f))
print('I6 integrand: fd',(4*lap-lap2)/3+2*IF(u),' formula',I6int(u))
gx2,gw2=leggauss(24); P2=np.array([[np.sqrt(1-z*z)*np.cos(t),np.sqrt(1-z*z)*np.sin(t),z] for z in gx2 for t in np.arange(48)*2*np.pi/48]); W2=np.repeat(gw2,48)*2*np.pi/48
lhs=sum(wi*kf(q[None])[0]*I6int(q) for q,wi in zip(P2,W2))
wv=w(P)
# Hessian of w: from zonal pieces
def hessw(P):
    M_=np.zeros((len(P),3,3)); I=np.eye(3)-P[:,:,None]*P[:,None,:]
    for c,d,k in zip(co,dirs,deg):
        from numpy.polynomial import legendre as Lg
        cc=np.zeros(k+1); cc[k]=1; d1=Lg.legval(P@d,Lg.legder(cc)); d2=Lg.legval(P@d,Lg.legder(cc,2)); dt=d-(P@d)[:,None]*P
        M_+=c*(d2[:,None,None]*dt[:,:,None]*dt[:,None,:]-(d1*(P@d))[:,None,None]*I)
    return M_+wv[:,None,None]*I
Mw=hessw(P); rhs=S(r**1.7*(X*np.einsum('ijj->i',Mw)-np.einsum('ij,ijk,ik->i',v,Mw,v)))
print('I6 total: lhs',lhs,' rhs',rhs)
