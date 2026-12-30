# Curated by Paata Ivanisvili
# (M*) in dimension 1, exponent 0<th<1 (necessary for (M*)_{k+th,k+1}, by products with R^k): minimize S(lam)=∬x sgn(x-y)|x-y|^{-th}e^{-x^2/2}dlam dlam
# over lam>=0 (piecewise constant density, not necessarily symmetric) with Theta(z,t)<=Theta(0,1)=1.  Nonconvex QP, SLSQP from random starts.
import numpy as np, sys
from scipy.special import erf
from scipy.optimize import minimize
th=float(sys.argv[1]); sym=int(sys.argv[2]); starts=int(sys.argv[3]); rng=np.random.default_rng(int(1000*th)+sym)
pos=np.concatenate([[0],np.geomspace(0.02,0.4,8),np.linspace(0.5,3.2,22),[3.6,4.2,5.0]])
ed=pos if sym else np.concatenate([-pos[:0:-1],pos]); P,Q=ed[:-1],ed[1:]; K=len(P)
u,w=np.polynomial.legendre.leggauss(6); sub=np.sin(0.5*np.pi*np.linspace(0,1,7))**2
X=[];W=[];B=[]
for j in range(K):
    e=P[j]+(Q[j]-P[j])*sub
    for i in range(6): X.append(0.5*(e[i+1]-e[i])*u+0.5*(e[i+1]+e[i]));W.append(0.5*(e[i+1]-e[i])*w);B.append(np.full(6,j))
X=np.concatenate(X);W=np.concatenate(W);B=np.concatenate(B); S=np.zeros((K,len(X)));S[B,np.arange(len(X))]=1
G=lambda v:np.abs(v)**(1-th)/(1-th)
ker=G(X[:,None]-P)-G(X[:,None]-Q)
if sym: ker=2*(ker+G(X[:,None]+Q)-G(X[:,None]+P))
M=(S*(W*X*np.exp(-X*X/2))) @ ker; M=0.5*(M+M.T)
def row(z,t):
    r=np.sqrt(2*t); f=lambda z:np.sqrt(np.pi*t/2)*(erf((Q-z)/r)-erf((P-z)/r)); v=f(z)+(f(-z) if sym else 0); return t**(-th/2)*v
T0=row(0,1.0)
Z=[(z*np.sqrt(max(t,1)),t) for t in np.exp(np.linspace(-9,6,60)) for z in (np.linspace(0,4,60) if sym else np.linspace(-4,4,119))]
C=np.array([row(z,t) for z,t in Z]); mask=C.max(1)>0; C=C[mask]
D1=(row(0,1.001)-row(0,0.999))/0.002; Dz=None if sym else (row(0.001,1.0)-row(-0.001,1.0))/0.002
cons=[dict(type='eq',fun=lambda c:T0 @ c-1,jac=lambda c:T0),dict(type='eq',fun=lambda c:D1 @ c,jac=lambda c:D1),dict(type='ineq',fun=lambda c:1-C @ c,jac=lambda c:-C)]
if not sym: cons.append(dict(type='eq',fun=lambda c:Dz @ c,jac=lambda c:Dz))
best=None; vals=[]
for tr in range(starts):
    mid=0.5*(P+Q); c0=np.abs(mid)**(th-1)*np.exp(rng.normal(0,1.0)*np.cos(rng.uniform(0,4)*mid+rng.uniform(0,6)))*(rng.random(K)<rng.uniform(0.4,1)); c0/=max(T0 @ c0,1e-9)
    r=minimize(lambda c:(c @ M @ c,2*M @ c),c0,jac=True,bounds=[(0,None)]*K,constraints=cons,method='SLSQP',options=dict(maxiter=250,ftol=1e-10))
    v=max((C @ r.x-1).max(),abs(T0 @ r.x-1),abs(D1 @ r.x))
    if v<1e-5: vals.append(r.fun); best=(r.fun,r.x) if best is None or r.fun<best[0] else best
print('theta',th,'sym',sym,'admissible runs',len(vals),'smallest S %.5f'%(best[0] if best else np.nan),' S of |x|^(th-1): %.5f'%((lambda c:(c @ M @ c)/(T0 @ c)**2)((Q**th-P**th)/th/(Q-P)) if sym else np.nan),' quantiles',np.round(np.quantile(vals,[0,0.25,0.5]),4) if vals else None,flush=True)
if best is not None and sym: print('   density (x, c>1e-3):',[(round(float(0.5*(p+q)),2),round(float(c),3)) for p,q,c in zip(P,Q,best[1]) if c>1e-3][:24])
