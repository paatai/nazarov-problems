# Numerical test (evidence only, not used in the proof) of Statements 1.1, 1.2 and of every intermediate inequality of the proof of 1.2.
# Bodies: convex hulls of symmetric point sets, brought into isotropic position. rho is evaluated on a product grid of S^2.
import numpy as np
from scipy.spatial import ConvexHull
rng=np.random.default_rng(11)
N=160; x,w=np.polynomial.legendre.leggauss(N); ph=(np.arange(2*N)+.5)*np.pi/N
def sph(x,ph): s=np.sqrt(1-x**2); return np.stack([s*np.cos(ph),s*np.sin(ph),x],-1)
X,P=np.meshgrid(x,ph,indexing='ij'); T=sph(X,P).reshape(-1,3); W=np.repeat(w,2*N)/(4*N)            # average over S^2
n2=36; x2,w2=np.polynomial.legendre.leggauss(n2); ph2=(np.arange(2*n2)+.5)*np.pi/n2
X2,P2=np.meshgrid(x2,ph2,indexing='ij'); U=sph(X2,P2).reshape(-1,3); W2=np.repeat(w2,2*n2)/(4*n2)
tt=(np.arange(600)+.5)*np.pi/600
def frame(u):
    e=np.eye(3)[np.argmin(np.abs(u))]; a=np.cross(u,e); a/=np.linalg.norm(a); return a,np.cross(u,a)
circ=np.array([np.outer(np.cos(tt),a)+np.outer(np.sin(tt),b) for a,b in map(frame,U)])                # points of the great circles
def body(V): 
    H=ConvexHull(V); return H,H.equations[:,:3],-H.equations[:,3]
def rho(eq,off,th): 
    out=np.empty(len(th))
    for i in range(0,len(th),20000): out[i:i+20000]=1/np.max(th[i:i+20000]@eq.T/off,axis=1)
    return out
def isotropic(V):
    for _ in range(3):
        H,eq,off=body(V); r=rho(eq,off,T); m=np.einsum('i,ij,ik->jk',W*r**5,T,T); l,O=np.linalg.eigh(m); V=V@(O@np.diag(l**-.5)@O.T)
    return V
kap=7+2*np.sqrt(2); b1,b2=1/18,1/6
def P2norm2(f):      # squared L^2 norm (average) of the degree 2 part
    G=np.einsum('i,ij,ik->jk',W*f,T,T); G=G-np.eye(3)*np.trace(G)/3; return 7.5*np.sum(G*G)
print('body: Q=R/r | s^3(m a^3)^4/(v^2 (m a^4)^3) [>=1] | slacks of the steps (all must be >=0)')
def test(name,V):
    V=isotropic(np.vstack([V,-V])); H,eq,off=body(V); r=rho(eq,off,T); k=1/np.sum(W*r); V=V*k; H,eq,off=body(V); r=rho(eq,off,T)
    R,rm=np.linalg.norm(V,axis=1).max(),off.min(); Q=R/rm; s=H.area/(4*np.pi); v=np.sum(W*r**3); v0=H.volume/(4*np.pi/3)
    a=np.array([np.mean(rho(eq,off,c)**2) for c in circ]); mu=np.sum(W*r**2); a3,a4=np.sum(W2*a**3),np.sum(W2*a**4)
    grad=None; c=1/(1+np.sqrt(10/3)); nn=np.sum(W*(r-1)**2); E1=P2norm2(r); E2=P2norm2(r**2)
    Xl=nn+c*(20*nn-14*E1); Y=3*nn+np.sum(W*(r-1)**3); va=np.sum(W2*(a-np.sum(W2*a))**2); Hq=a4**3/a3**4
    p5=1+r+r**2+r**3+r**4; e1=np.sum(W*((r-1)*(1-b1*p5))**2); e2=np.sum(W*((r-1)*(1+r-b2*p5))**2)
    Z=kap*(9/64*np.sum(W*(r**2-1)**2)+7/64*e2); X=nn+c*(20*nn-14*e1)
    sl=dict(pinch=np.sqrt(10/3)-Q,s_ge_1X=s-(1+Xl),E1=e1-E1,E2=e2-E2,varA=9/64*np.sum(W*(r**2-mu)**2)+7/64*E2-va,amax=np.sqrt(2)*mu-a.max(),amin=a.min()-mu/np.sqrt(2.7),H=1+kap*va/mu**2-Hq,final=3*X-2*Y-Z)
    print(f'{name:22s} Q={Q:.4f} | {s**3/(v0**2*Hq):.5f} | '+' '.join(f'{q}={z:.4f}' for q,z in sl.items())+f' | vol err {v/v0-1:.1e} mean a err {np.sum(W2*a)/mu-1:.1e}')
    assert min(sl.values())>-2e-3
e=np.eye(3); cube=np.array([[i,j,k] for i in (1,-1) for j in (1,-1) for k in (1,-1)],float)
test('cube',cube); test('octahedron',e); test('cuboctahedron',np.array([[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]],float))
test('rhombic dodecahedron',np.vstack([cube,2*e])); g=(1+5**.5)/2
test('icosahedron',np.array([[0,1,g],[0,-1,g],[1,g,0],[-1,g,0],[g,0,1],[g,0,-1]])); 
q=np.linspace(0,2*np.pi,61)[:-1]; C=np.stack([np.cos(q),np.sin(q),0*q],1)
test('double cone',np.vstack([C,[0,0,1]])); test('cylinder',np.vstack([C+[0,0,1],C-[0,0,1]])); test('hexagonal prism',np.vstack([C[::10]+[0,0,1],C[::10]-[0,0,1]]))
test('hexagonal bipyramid',np.vstack([C[::10],[0,0,1]])); test('ball with two spikes',np.vstack([(lambda z:z/np.linalg.norm(z,axis=1)[:,None])(rng.normal(size=(400,3))),[0,0,2.2]]))
for i in range(12): test(f'random {6+3*i} points',rng.normal(size=(6+3*i,3)))
for i in range(4): test(f'random sphere {8*(i+1)}',(lambda z:z/np.linalg.norm(z,axis=1)[:,None])(rng.normal(size=(8*(i+1),3))))
# Statement 1.1 for ellipsoids: equality, S^3 (int A^3)^4 = 144 pi^2 |K|^2 (int A^4)^3 ; dS_K = C A_K^4 du
for d in ((1,1,1),(1,2,3),(1,1,5),(.3,1,2)):
    D=np.array(d,float); hh=lambda u: np.sqrt(np.sum((u*D)**2,1)); A=np.pi*D.prod()/hh(T); f=D.prod()**2/hh(T)**4   # density of S_K, reciprocal Gauss curvature
    S=4*np.pi*np.sum(W*f); I3,I4=4*np.pi*np.sum(W*A**3),4*np.pi*np.sum(W*A**4); V=4*np.pi/3*D.prod()
    print('ellipsoid',d,'f/A^4 const:',np.ptp(f/A**4)/np.mean(f/A**4),' S^3 I3^4/(144 pi^2 V^2 I4^3) =',S**3*I3**4/(144*np.pi**2*V**2*I4**3))
