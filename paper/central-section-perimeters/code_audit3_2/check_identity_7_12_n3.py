# Curated by Paata Ivanisvili
# Identity (7.12) for n=3 and a body that is not of revolution: int g(u) int_{S_u} e^z (1+|grad_u z|^2/2) dx du = the two local integrals.
# Also: Lemma 7.5(b) for ellipsoids, int |grad z|^3 |Hess z| <= (2n+6) int |grad z|^3.
import numpy as np
from scipy.special import eval_legendre as P
rng=np.random.default_rng(5); unit=lambda v:v/np.linalg.norm(v)
Z=[(2,.11,unit(rng.normal(size=3))),(4,-.05,unit(rng.normal(size=3))),(2,.07,unit(rng.normal(size=3))),(6,.02,unit(rng.normal(size=3)))]   # z = sum c P_l(<x,a>)
ZE=[(2,.7,unit(rng.normal(size=3))),(4,.4,unit(rng.normal(size=3))),(8,.3,unit(rng.normal(size=3)))]                                       # zeta (mean 0)
def d1(l,t): return l*(t*P(l,t)-P(l-1,t))/(t*t-1)
def val(F,X): return sum(c*P(l,a@X) for l,c,a in F)
def gra(F,X):
    g=0
    for l,c,a in F: t=a@X; g=g+c*d1(l,t)*(a[:,None]-t*X)
    return g
def hes(F,X,V):                     # Hessian on the sphere applied to the tangent field (V,V)
    s=0
    for l,c,a in F: t=a@X; p1=d1(l,t); s=s+c*((2*t*p1-l*(l+1)*P(l,t))/(1-t*t)*(a@V)**2-t*p1*(V*V).sum(0))
    return s
lap=lambda F,X:sum(-l*(l+1)*c*P(l,a@X) for l,c,a in F)
# C g = zeta: R g=(Delta+2)zeta, R has the multiplier 2 pi P_l(0)
G=[(l,c*(2-l*(l+1))/(2*np.pi*P(l,0)),a) for l,c,a in ZE]
x,w=np.polynomial.legendre.leggauss(64); N=128; p=(np.arange(N)+.3)*2*np.pi/N; T,Q=np.meshgrid(x,p,indexing='ij'); r=np.sqrt(1-T*T); X=np.array([r*np.cos(Q),r*np.sin(Q),T]).reshape(3,-1); W=(w[:,None]*np.ones(N)*2*np.pi/N).ravel()
s=(np.arange(160)+.5)*2*np.pi/160; left=0; full=0
for i in range(X.shape[1]):
    u=X[:,i]; e=unit(np.cross(u,[.3,.5,.8])); v=np.cross(u,e); Y=np.outer(e,np.cos(s))+np.outer(v,np.sin(s)); D=gra(Z,Y); q=(D*D).sum(0)-(u@D)**2; ez=np.exp(val(Z,Y)); gu=val(G,u[:,None])[0]*W[i]*2*np.pi/160
    left+=gu*np.sum(ez*(1+q/2)); full+=gu*np.sum(ez*np.sqrt(1+q))
D=gra(Z,X); D2=(D*D).sum(0); ez=np.exp(val(Z,X)); ze=val(ZE,X); L=lap(ZE,X)
right=np.sum(W*ez*(L+2*ze))+.5*np.sum(W*ez*(D2*L-hes(ZE,X,D)+ze*D2))
print('(7.12), n=3: left %.12f  right %.12f  difference %.1e;  int g per_K = %.6f, so Q = %.6f; max|grad z| = %.3f'%(left,right,abs(left-right),full,full-left,np.sqrt(D2.max())))
for ax in ((1,1.2,1.5),(1,1.6,1.9),(1,1.05,2.2)):
    A=np.diag(1/np.array(ax)**2); AX=A@X; f=(X*AX).sum(0); g=-(AX-f*X)/f; g2=(g*g).sum(0)      # z=-(1/2) log <Ax,x>
    t1=np.cross(X.T,[.2,.4,.9]).T; t1/=np.linalg.norm(t1,axis=0); t2=np.cross(X.T,t1.T).T
    h=lambda a,b:-((a*(A@b)).sum(0)-f*(a*b).sum(0))/f+2*(a*AX).sum(0)*(b*AX).sum(0)/f**2
    a,b,c=h(t1,t1),h(t1,t2),h(t2,t2); nm=np.abs((a+c)/2)+np.sqrt(((a-c)/2)**2+b*b)
    print('Lemma 7.5(b), ellipsoid %s: max|grad z|=%.2f, quotient %.3f <= 12, largest eigenvalue of Hess z = %.3f <= 1+G^2 = %.3f'%(ax,np.sqrt(g2.max()),np.sum(W*g2**1.5*nm)/np.sum(W*g2**1.5),((a+c)/2+np.sqrt(((a-c)/2)**2+b*b)).max(),1+g2.max()))
