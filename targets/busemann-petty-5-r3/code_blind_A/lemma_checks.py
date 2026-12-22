# Curated by Paata Ivanisvili
# Blind reconstruction A: tests of the formulas used in Lemmas 4, 5 and 6 (claim A) for concrete bodies.
import numpy as np
rng=np.random.default_rng(1)
def quad(nt,nf):
    z,w=np.polynomial.legendre.leggauss(nt); f=2*np.pi*np.arange(nf)/nf; Z,F=np.meshgrid(z,f,indexing='ij'); s=np.sqrt(1-Z**2)
    return np.stack([s*np.cos(F),s*np.sin(F),Z],-1).reshape(-1,3),np.repeat(w,nf)/(2*nf)
U,W=quad(80,160); mean=lambda F:(W*F).sum()
rho=lambda x:((x**2)@np.array([1,.8,1.2])+.6*np.sqrt((x**4).sum(-1)))**-.5
def expm(Q,t): l,V=np.linalg.eigh(Q); return (V*np.exp(t*l))@V.T
Q=rng.normal(size=(3,3)); Q=(Q+Q.T)/2; Q-=np.trace(Q)/3*np.eye(3); Q*=.4/np.linalg.norm(Q)
# Lemma 5: G(t)=<rho_K^2 |e^{tQ}u|^{-1}> = <rho^2 of e^{tQ}K>, G', G''
G=lambda t:mean(rho(U)**2/np.linalg.norm(U@expm(Q,t),axis=1))
def Xt(t): return rho(U@expm(Q,-t))**2
q=lambda z:np.einsum('ni,ij,nj->n',z,Q,z); g=3*q(U)**2-2*((U@Q)**2).sum(1); t=.7; h=1e-3
print('G(t) two ways',G(t),mean(Xt(t)))
print("G'  ",(G(t+h)-G(t-h))/(2*h),-mean(Xt(t)*q(U)))
print("G'' ",(G(t+h)-2*G(t)+G(t-h))/h**2,mean(Xt(t)*g))
print('<g>/|Q|^2 , -4/15:',mean(g)/np.sum(Q*Q),-4/15)
M=expm(Q,2)-np.eye(3); print('quadratic form mean square',mean(np.einsum('ni,ij,nj->n',U,M,U)**2),(2*np.sum(M*M)+np.trace(M)**2)/15)
# Lemma 6(a): arccosh(|e^Q y||e^-Q v|) <= arccosh(|y||v|)+Delta
worst=-9
for _ in range(20000):
    y=rng.normal(size=3); v=rng.normal(size=3); c=y@v
    if c<=0: continue
    v=v/c; Qr=rng.normal(size=(3,3)); Qr=(Qr+Qr.T)/2; Qr-=np.trace(Qr)/3*np.eye(3); Qr*=rng.uniform(0,.5); l=np.linalg.eigvalsh(Qr)
    a=np.arccosh(max(1,np.linalg.norm(y)*np.linalg.norm(v))); b=np.arccosh(max(1,np.linalg.norm(expm(Qr,1)@y)*np.linalg.norm(expm(Qr,-1)@v))); worst=max(worst,b-a-(l[2]-l[0]))
print('Lemma 6(a): max(lhs-rhs) =',worst,'(<=0)')
# Section 6.2: harmonic components of h_{Pi K}: eta = 2 sum tau_l D_l, etabar = 2 sum tau_l P_l(0) D_l for a density D
P={4:lambda t:(35*t**4-30*t**2+3)/8,6:lambda t:(231*t**6-315*t**4+105*t**2-5)/16}
D=1+.4*P[4](U@np.array([.6,.64,.48]))+.3*P[6](U@np.array([0,.6,.8])); xs=rng.normal(size=(4,3)); xs/=np.linalg.norm(xs,axis=1)[:,None]
for x in xs:
    d4=.4*P[4](x@np.array([.6,.64,.48])); d6=.3*P[6](x@np.array([0,.6,.8]))
    # integrate |<x,v>| in coordinates adapted to x (polynomial on each half): rotate the grid so that x is the pole
    a=np.cross(x,[1,0,0]); a/=np.linalg.norm(a); b=np.cross(x,a); zz,ww=np.polynomial.legendre.leggauss(20); zz=(zz+1)/2; ww=ww/2; ff=2*np.pi*np.arange(32)/32
    V=np.array([[np.sqrt(1-s*s)*(np.cos(f)*a+np.sin(f)*b)+s*x for f in ff] for s in zz]); DV=1+.4*P[4](V@np.array([.6,.64,.48]))+.3*P[6](V@np.array([0,.6,.8]))
    eta=2*(ww[:,None]*zz[:,None]*DV/32).sum()-1; print('eta',eta,2*(-d4/48+d6/128))
