# Curated by Paata Ivanisvili
# numerical test of the identities (1.4),(1.5) and of the inequality (1.6) of constructor_A2.md for polytopes (Fibonacci grid, 2*10^5 points)
import numpy as np
from scipy.spatial import ConvexHull
M=200000;i=np.arange(M)+.5;z=1-2*i/M;ph=np.pi*(1+5**.5)*i;U=np.c_[np.sqrt(1-z*z)*np.cos(ph),np.sqrt(1-z*z)*np.sin(ph),z]
a=np.array([.36,.48,.8])
def test(name,P,sym=True):
    P=np.vstack([P,-P]) if sym else P;H=ConvexHull(P);A=H.equations[:,:3]/(-H.equations[:,3:]);A=np.unique(np.round(A,10),axis=0)
    h=np.empty(M);x2=np.empty(M);rh=np.empty(M);a2=np.empty(M)
    for s in range(0,M,20000):
        T=U[s:s+20000]@P.T;j=T.argmax(1);h[s:s+20000]=T.max(1);x2[s:s+20000]=(P[j]**2).sum(1)
        T=U[s:s+20000]@A.T;j=T.argmax(1);rh[s:s+20000]=1/T.max(1);a2[s:s+20000]=(A[j]**2).sum(1)
    R=np.sqrt(x2);t2=x2/h**2-1;Dps=t2.mean();Dph=(a2*rh**2-1).mean();e=np.log(h/rh).mean()
    first=(2*(R-h)/h+2*R*(x2-h*h)/h**3).mean();s=U@a
    # E A_h[grad h,grad h]/(rho h^2) from (1.4) and from (1.5)
    I4=(first-Dph)/2
    Om=(R*h*h).max();best=None
    for be in np.linspace(-.6,.6,25):
        # Lambda = be*s^2 : Laplacian be(2-6s^2), Q = 4be^2(2-20s^2+24s^4)
        rhs=first+2*(x2*be*(2-6*s*s)).mean()+2*Om*(h*4*be*be*(2-20*s*s+24*s**4)).mean()
        best=rhs if best is None else min(best,rhs)
    print('%-12s e=%.5f<=D_psi=%.5f, D_phi=%.5f | (1.6) Lambda=0: %.5f, best beta: %.5f  slack %.5f'%(name,e,Dps,Dph,first,best,best-Dph))
g=(1+5**.5)/2;rng=np.random.default_rng(1)
test('cube',np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1.]]));test('octahedron',np.eye(3))
test('icosahedron',np.array([(0,1,g),(0,-1,g),(1,g,0),(-1,g,0),(g,0,1),(g,0,-1)]))
test('box 1,1.3,1.6',np.array([[1,1,1],[1,1,-1],[1,-1,1],[-1,1,1.]])*[1,1.3,1.6])
for k in (8,20): Q=rng.normal(size=(k,3));Q/=np.linalg.norm(Q,axis=1)[:,None];test('random %d'%k,Q*[1,1.1,1.3])
r=np.linspace(0,2*np.pi,400,endpoint=False)
test('ball, 2 caps',np.vstack([np.c_[np.sqrt(1-zz**2)*np.cos(r),np.sqrt(1-zz**2)*np.sin(r),0*r+zz] for zz in np.linspace(0,.88,40)]))
test('not symmetric',np.vstack([rng.normal(size=(30,3))+[.2,.1,0]]),sym=False)
