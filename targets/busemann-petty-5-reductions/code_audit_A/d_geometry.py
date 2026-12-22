# Curated by Paata Ivanisvili
# Theorem D, floating-point tests (illustration): (1) the geometric form of the density of Delta(p^{-2}), n=3, on a smooth non-ellipsoidal body and on an ellipsoid;
# (2) the inequality of Section 1.6: if theta^{-1}G0 <= D^2(p^2/2) <= theta G0 then n|grad p|_M^2 - p Delta_M p >= (n+1)/theta - n theta, M=G0^{-1}.
import numpy as np
rng=np.random.default_rng(5); n=3
A=np.array([[1.,.3,-.2],[.3,1.4,.1],[-.2,.1,.8]])
bodies={'ellipsoid':lambda x:np.sqrt(x@A@x),'l_4-type':lambda x:(x[0]**4+1.6*x[1]**4+.7*x[2]**4+.9*x[0]**2*x[1]**2+.4*x[1]**2*x[2]**2+.6*x[0]**2*x[2]**2)**.25,
        'perturbed ball':lambda x:np.linalg.norm(x)*(1+.03*(x[0]**4+x[1]**4+x[2]**4)/np.linalg.norm(x)**4)}
def grad(f,x,h=1e-5): return np.array([(f(x+h*e)-f(x-h*e))/(2*h) for e in np.eye(3)])
def hess(f,x,h=1e-3):
    H=np.zeros((3,3)); E=np.eye(3)
    for i in range(3):
        for j in range(3): H[i,j]=(f(x+h*E[i]+h*E[j])-f(x+h*E[i]-h*E[j])-f(x-h*E[i]+h*E[j])+f(x-h*E[i]-h*E[j]))/(4*h*h)
    return (H+H.T)/2
for name,p in bodies.items():
    err=0; lo=9; hi=0; dens=9; gap=9
    for _ in range(400):
        x=rng.normal(size=3); x/=p(x); g=grad(p,x); H=hess(p,x); nu=g/np.linalg.norm(g); h=x@nu; xt=x-h*nu
        P=np.eye(3)-np.outer(nu,nu); II=lambda v:v@H@v/np.linalg.norm(g); mean=np.trace(P@H@P)/np.linalg.norm(g)
        lhs=np.trace(hess(lambda y:p(y)**-2,x)); rhs=2*(3-h*mean-II(xt)/h)/h**2; err=max(err,abs(lhs-rhs)); dens=min(dens,rhs)
        w=np.linalg.eigvalsh(hess(lambda y:p(y)**2/2,x)); lo=min(lo,w[0]); hi=max(hi,w[-1])
        gap=min(gap,3*g@g-np.trace(H))
    G=np.sqrt(lo*hi); th=np.sqrt(hi/lo)                          # G0 = G*Id, theta^2 = hi/lo
    print('%-15s |Delta(p^-2) - geometric form| <= %.1e;  min density %.3f;  Hessian ratio theta^2 = %.3f (threshold 4/3);  min(n|grad p|^2 - p Delta p)/G0-scale = %.3f >= %.3f: %s'%(name,err,dens,th**2,gap/G,4/th-3*th,gap/G>=4/th-3*th-1e-3))
