# Curated by Paata Ivanisvili
# Blind reconstruction B, evidence only: bodies of revolution K={|x1/A|^p+|x'|^p<=1} in R^n in the position r_2=0.
# Checks: covariance ratio (position ~ isotropic), S=int|grad G|^2 (direct and by eigenvalues), n^2 S, int(psi-phi), the integrated inequality, volume product.
import numpy as np
from scipy.special import eval_gegenbauer, gammaln
from scipy.optimize import brentq
NTH,NSS=4001,1201
def setup(n,N=None):
    N=N or NTH
    th=np.linspace(0,np.pi,N); lw=(n-2)*np.log(np.maximum(np.sin(th),1e-300)); w=np.exp(lw-lw.max()); w/=w.sum(); return th,w
def body(p,A,th,n): return bodycs(p,abs(np.cos(th))/A,abs(np.sin(th)))
def bodycs(p,c,s):                              # log of the radial function from c=|cos|/A, s=|sin|
    lr=-np.log(np.maximum(c,s)) if p==np.inf else -np.log(c**p+s**p)/p
    return lr
def run(n,p):
    th,w=setup(n); P2=lambda t:(n*t*t-1)/(n-1); t=np.cos(th)
    def rr(A): L=(n-1)*body(p,A,th,n); r=np.exp(L-L.max()); return r/(r*w).sum()
    f=lambda lA:(rr(np.exp(lA))*P2(t)*w).sum(); A=np.exp(brentq(f,np.log(.05),np.log(6*np.sqrt(n)))); r=rr(A)
    # covariance ratio  E Y1^2 / E Y2^2 for Y uniform in K
    L=(n+2)*body(p,A,th,n); q=np.exp(L-L.max())*w; ratio=(q*t*t).sum()/((q*(1-t*t)).sum()/(n-1))
    be=np.linspace(-1,1,NSS)*min(np.pi/2,10/np.sqrt(n)); ss=np.sin(be); lw=(n-3)*np.log(np.maximum(np.cos(be),1e-300)); ws=np.exp(lw-lw.max()); ws/=ws.sum()
    logr=(n-1)*body(p,A,th,n); m=np.log((np.exp(logr-logr.max())*w).sum())+logr.max()
    h=NSS//2; sp=ss[h:]; wp=ws[h:].copy(); wp[1:]*=2                 # even integrand: half range
    def G_(v): return np.array([np.dot(np.exp((n-1)*bodycs(p,np.sin(x)*sp/A,np.sqrt(np.maximum(1-(np.sin(x)*sp)**2,0)))-m),wp) for x in v])
    G_=(lambda g: lambda v: np.r_[g(v[:len(v)//2+1]),g(v[:len(v)//2+1])[-2::-1]])(G_)      # symmetry theta -> pi-theta
    G=G_(th); psi=-np.log(G); dG=np.gradient(G,th); S=(dG**2*w).sum()
    Sk=0
    for k in range(4,41,2):
        Pk=eval_gegenbauer(k,(n-2)/2,t)/eval_gegenbauer(k,(n-2)/2,1.0); nrm=(Pk*Pk*w).sum(); ck=(r*Pk*w).sum(); mu=np.prod([(2*i-1)/(n+2*i-3) for i in range(1,k//2+1)]); Sk+=k*(k+n-2)*mu**2*ck**2/nrm
    # phi(v)=min_u psi(u)-log cos(u-v), u in the same half plane (angles)
    phi=np.empty_like(psi)
    for i in range(len(th)):
        d=np.cos(th-th[i]); g=np.where(d>1e-3,psi-np.log(np.maximum(d,1e-3)),np.inf); j=int(g.argmin()); phi[i]=g[j]
        if 0<j<len(th)-1 and np.isfinite(g[j-1]+g[j+1]):                     # parabolic refinement of the grid minimum
            c2=g[j+1]-2*g[j]+g[j-1]; phi[i]=g[j]-(g[j+1]-g[j-1])**2/(8*c2) if c2>0 else g[j]
    de=psi-phi; dpsi=np.gradient(psi,th); dphi=np.gradient(phi,th); I1=((1-np.exp(-de))*w).sum(); I2=(dpsi*dphi*w).sum()
    vp=(np.exp(n*(phi-phi.max()))*w).sum()*(np.exp(-n*(psi-psi.min()))*w).sum()*np.exp(n*(phi.max()-psi.min()))
    return A,ratio,S,Sk,(de*w).sum(),I1,I2,vp,G.min(),G.max()
import sys
def row(n,p):
    A,ra,S,Sk,D,I1,I2,vp,g0,g1=run(n,p)
    print('%4d %5s %7.3f %8.3f  %.4e  %.4e %8.4f  %.3e  %.3e %.3e %s   %.6f %8.4f   %.3f %.3f'%(n,p,A,ra,S,Sk,n*n*S,D,I1,I2,'ok' if I1<=I2*(1+1e-2)+1e-12 else 'CHECK',vp,n*(1-vp),g0,g1)); sys.stdout.flush()
head='   n     p      A   cov.ratio   S(direct)   S(eigen)    n^2 S   int(psi-phi) int(1-e^-d)<=int<,>       |M||M°|/kappa^2  n(1-that)  min G max G'
print('Refinement test for the cylinder, n=40 (grid in theta, grid of the section integral):'); print(head)
for NTH,NSS in ((4001,1201),(4001,6001),(4001,24001),(8001,24001)): print(' grid',NTH,NSS); row(40,np.inf)
print('Table; theta grid 4001; section grid 12001, for the cylinder (p=inf) finer: 24001 (n<=40), 120001 (n=80)'); print(head)
NTH=4001
for n in (10,20,40,80):
    for p in (1.0,1.5,4.0,np.inf): NSS=12001 if p<np.inf else (24001 if n<=40 else 120001); row(n,p)
