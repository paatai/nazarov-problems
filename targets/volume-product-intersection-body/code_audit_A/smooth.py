# (1) linear covariance f_{TK}/A_{TK}^4 at Tx = |det T|^{-2} f_K/A_K^4 at x for a smooth non-ellipsoid; (2) Proposition 1 = affine isoperimetric inequality; equality for ellipsoids in every position.
import numpy as np
rng=np.random.default_rng(3); a=rng.normal(size=(7,3))
class Body:                                                                  # N(x)=(sum <a_i,x>^4)^(1/4), K={N<=1}
    def __init__(s,a): s.a=a
    def N(s,x): return (np.sum((x@s.a.T)**4,-1))**.25
    def f_at(s,x):                                                           # 1/(Gauss curvature) and unit normal at the boundary point x, level set F=sum <a_i,x>^4=1
        c=s.a@x; g=4*s.a.T@c**3; Hs=12*(s.a.T*c**2)@s.a; adj=np.array([[Hs[(j+1)%3,(i+1)%3]*Hs[(j+2)%3,(i+2)%3]-Hs[(j+1)%3,(i+2)%3]*Hs[(j+2)%3,(i+1)%3] for j in range(3)] for i in range(3)])
        G=g@adj@g/np.linalg.norm(g)**4; return 1/G,g/np.linalg.norm(g)
    def A(s,u,m=4000):
        q=np.linalg.svd(u[None])[2][1:]; t=np.arange(m)*np.pi/m; w=np.cos(t)[:,None]*q[0]+np.sin(t)[:,None]*q[1]; return np.pi*np.mean(s.N(w)**-2)
K=Body(a); T=rng.normal(size=(3,3))+1.5*np.eye(3); TK=Body(a@np.linalg.inv(T)); dev=0; vals=[]
for i in range(50):
    x=rng.normal(size=3); x/=K.N(x); f,u=K.f_at(x); F,v=TK.f_at(T@x); p,q=f/K.A(u)**4,F/TK.A(v)**4; vals.append(p); dev=max(dev,abs(q/(p/np.linalg.det(T)**2)-1))
print('covariance: largest relative deviation from the factor |det T|^-2 at 50 points:',dev,'; f/A^4 of this body varies between',min(vals),'and',max(vals))
z,wz=np.polynomial.legendre.leggauss(400); m=800; ph=(np.arange(m)+.5)*2*np.pi/m; Z,P=np.meshgrid(z,ph,indexing='ij'); s=np.sqrt(1-Z**2); u=np.stack([s*np.cos(P),s*np.sin(P),Z],-1).reshape(-1,3); W=np.repeat(wz[:,None],m,1).ravel()*2*np.pi/m
for ax in ((1,1,1),(1.6,1,.8),(1,1,10),(1,1,.1),(1,3,9)):
    ax=np.array(ax,float); D=ax.prod(); h=np.sqrt((u**2)@ax**2); A=np.pi*D/h; f=D**2/h**4; S=W@f; vol=4*np.pi/3*D
    print('ellipsoid',ax,'S^3 (int A^3)^4/(144 pi^2 |K|^2 (int A^4)^3) =',S**3*(W@A**3)**4/(144*np.pi**2*vol**2*(W@A**4)**3),' f/A^4 constant:',np.ptp(f/A**4)/np.mean(f/A**4)<1e-12)
# Proposition 1 for any K whose f_K is replaced by a density f>0: it says (int f^(3/4))^4<=144 pi^2 |K|^2 (affine isoperimetric inequality); test on the body above, f as a function on the boundary
x=u/K.N(u)[:,None]; rho=1/K.N(u); c=x@K.a.T; g=4*(c**3)@K.a; ng=np.linalg.norm(g,axis=1); cosal=np.einsum('ij,ij->i',g,u)/ng; Hs=12*np.einsum('ni,ij,ik->njk',c**2,K.a,K.a)
adj=np.stack([np.stack([Hs[:,(j+1)%3,(i+1)%3]*Hs[:,(j+2)%3,(i+2)%3]-Hs[:,(j+1)%3,(i+2)%3]*Hs[:,(j+2)%3,(i+1)%3] for j in range(3)],-1) for i in range(3)],-2); G=np.einsum('ni,nij,nj->n',g,adj,g)/ng**4
Om=W@(rho**2/cosal*G**.25); vol=W@rho**3/3; print('affine surface area test (int G^(1/4) dS)^4/(144 pi^2 |K|^2) =',Om**4/(144*np.pi**2*vol**2),'<= 1; Gauss-Bonnet int G dS/(4 pi) =',W@(rho**2/cosal*G)/4/np.pi)
