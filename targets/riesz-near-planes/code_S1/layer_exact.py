# Curated by Paata Ivanisvili
# exact check of the layered example in R^k, s=k-1 (codimension 1): nu = |x|^{-1}(1-f(|x|))dx + sum_j l*delta(x_1=p_j) |x|^{-1}f(|x|)dx', p_j=l(j+1/2)
# coordinates (p,r), p=x_1, r=|x'|, x' in R^n, n=k-1. f=1 for |x|>sqrt(k)+W. trace = - int tau^{-1/2} E_mu[x.grad Theta] dtau
import numpy as np, sys
from bess import logLam, ratLam
from scipy.special import gammaln
import fam2
k=int(float(sys.argv[1])); m=float(sys.argv[2]); eps=1.0; s=k-1; n=k-1; ell=np.sqrt(2*np.pi)*m
# optimized profile f from the reduced problem
res,D=fam2.run(k,eps,[(ell,0.0)],verbose=True); h=res[0][6]; rc=D['rc']; q=np.sqrt(k)
f=lambda R: 1-np.interp(R,rc,h,left=h[0],right=0.0)
G=lambda R: 1-f(R)                                         # gas share, supported in |x|<q+6
# grids
dr=0.045; R=np.arange(q-7.5,q+7.5,dr); lay=ell*(np.arange(-7,7)+0.5); dp=0.12; P=np.arange(-6,6+1e-9,dp)
beps=np.exp(eps/2*np.log(2)+gammaln(k/2)-gammaln((k-eps)/2))      # 1/E|N|^{-1}
lom=np.log(2)+0.5*n*np.log(np.pi)-gammaln(n/2)                    # |S^{n-1}|
dens=lambda p,r: 1/np.sqrt(p*p+r*r)
# full layers: nu_L = sum_j l delta_{p_j} |x|^{-1} dx' (f=1) minus gas-share correction; nu = nu_L - sum_j l delta_{p_j}|x|^{-1}G + |x|^{-1}G dx
# Theta of the f=1 part: |x|^{-1} on a layer p_j: use exact 1D quadrature over |y'| (window |y'| near sqrt(r^2+n tau))
def rker(r,tau,Rn):   # P_tau(r->Rn)*measure in R^n , and mean of x'.y'
    w=np.outer(r,Rn)/tau
    lP=-0.5*n*np.log(2*np.pi*tau)-(r[:,None]**2+Rn[None,:]**2)/(2*tau)+lom+(n-1)*np.log(Rn)[None,:]+logLam(n,w)
    return np.exp(lP), r[:,None]*Rn[None,:]*ratLam(n,w)
gx,gw=np.polynomial.legendre.leggauss(40)
def fields(zp,zr,tau):
    # Theta(z,tau) and x.grad Theta at points (zp,zr) (arrays product grid: returns arrays len(zp) x len(zr))
    c=beps*tau**(eps/2)
    Th=np.zeros((len(zp),len(zr))); Dt=np.zeros_like(Th)
    # part A: full layers with density |y|^{-1}
    cen=np.sqrt(zr**2+n*tau); hw=7*np.sqrt(tau)+1e-9
    Y=(np.maximum(cen-hw,1e-6)+cen+hw)[:,None]/2+ (cen+hw-np.maximum(cen-hw,1e-6))[:,None]/2*gx[None,:]; WY=(cen+hw-np.maximum(cen-hw,1e-6))[:,None]/2*gw[None,:]
    w=zr[:,None]*Y/tau; lP=-0.5*n*np.log(2*np.pi*tau)-(zr[:,None]**2+Y**2)/(2*tau)+lom+(n-1)*np.log(Y)+logLam(n,w); PA=np.exp(lP)*WY; XY=zr[:,None]*Y*ratLam(n,w)-zr[:,None]**2
    J=np.arange(np.floor((zp.min()-7*np.sqrt(tau))/ell)-1,np.ceil((zp.max()+7*np.sqrt(tau))/ell)+2); pj=ell*(J+0.5)
    for pp in pj:
        g=ell*np.exp(-(zp-pp)**2/(2*tau))/np.sqrt(2*np.pi*tau)       # len zp
        if g.max()<1e-18: continue
        d=dens(pp,Y); a=(PA*d).sum(1); b=(PA*d*XY).sum(1)
        Th+=c*np.outer(g,a); Dt+=c*(np.outer(g,b)+np.outer(g*zp*(pp-zp),a))/tau
    # part B: -layers*G + gas*G, supported in |y|<q+6 : fixed grid R
    KR,XR=rker(zr,tau,R); KR=KR*dr; XR=XR-zr[:,None]**2
    for pts,wt,sg in ((lay,ell*np.ones(len(lay)),-1.0),(P,dp*np.ones(len(P)),1.0)):
        g=np.exp(-(zp[:,None]-pts[None,:])**2/(2*tau))/np.sqrt(2*np.pi*tau)*wt[None,:]
        d=dens(pts[:,None],R[None,:])*G(np.sqrt(pts[:,None]**2+R[None,:]**2))      # pts x R
        a=d @ KR.T; b=d @ (KR*XR).T                                                     # pts x zr
        Th+=sg*c*(g @ a); Dt+=sg*c*(g @ b+(g*(zp[:,None]*(pts[None,:]-zp[:,None]))) @ a)/tau
    return Th,Dt
taus=np.exp(np.linspace(np.log(0.012),np.log(60),44)); dl=np.log(taus[1]/taus[0])
# mu weights
def wmu(p,r,wp): 
    lg=-(p[:,None]**2+r[None,:]**2)/2+(n-1)*np.log(r)[None,:]; return lg
Rq=np.arange(q-5.5,q+5.5,dr)
lgL=wmu(lay,Rq,1); lgG=wmu(P,Rq,1); mx=max(lgL.max(),lgG.max())
muL=np.exp(lgL-mx)*ell*dr*dens(lay[:,None],Rq[None,:])*f(np.sqrt(lay[:,None]**2+Rq[None,:]**2)); muG=np.exp(lgG-mx)*dp*dr*dens(P[:,None],Rq[None,:])*G(np.sqrt(P[:,None]**2+Rq[None,:]**2))
tot=muL.sum()+muG.sum(); muL/=tot; muG/=tot
E1=muL.sum()*0+ (muL*(lay[:,None]**2)).sum()+(muG*(P[:,None]**2)).sum(); Er=(muL*Rq[None,:]**2).sum()+(muG*Rq[None,:]**2).sum()
print('E x_1^2=%.5f  E|x|^2-s=%.5f  layer share %.4f'%(E1,E1+Er-s,muL.sum()))
VL=[];VG=[]
th0=fields(np.array([0.0]),np.array([1e-3]),1.0)[0][0,0]; print('Theta(0,1)=%.6f'%th0)
for t in taus:
    ThL,DL=fields(lay,Rq,t); ThG,DG=fields(P,Rq,t); VL.append(-(muL*DL).sum()); VG.append(-(muG*DG).sum())
VL=np.array(VL);VG=np.array(VG); tot_=VL+VG
val=(tot_*np.sqrt(taus)).sum()*dl; low=2*np.sqrt(taus[0])*tot_[0]*np.exp(0) ; hi=2*tot_[-1]*np.sqrt(taus[-1])/2   # tails (small tau: constant value; large tau ~ tau^{-3/2} law)
print('trace/c by exact 2-variable quadrature: %.4f (+ small tau tail about %.4f)  /Theta0: %.4f'%(val,low,val/th0))
print('tau-profile',[(round(float(t),3),round(float(a),4)) for t,a in zip(taus[::5],tot_[::5])])
# maximum condition
best=(-1,)
for t in np.concatenate([np.exp(np.linspace(np.log(0.01),np.log(8),40)),[0.9,0.95,1.0,1.05,1.1]]):
    zp=np.concatenate([ell*np.array([0,.25,.5,1.0,1.5,2.5]),[0.3,1.7]]); zr=np.concatenate([[1e-3],np.linspace(0.5,q+7,50),q+np.linspace(-5,5,41)])
    Th,_=fields(zp,zr,t); i=np.unravel_index(Th.argmax(),Th.shape)
    if Th.max()/th0>best[0]: best=(Th.max()/th0,t,zp[i[0]],zr[i[1]])
    if Th.max()/th0>1-2e-3: print('t=%.3f max ratio %.6f at p=%.2f r=%.2f'%(t,Th.max()/th0,zp[i[0]],zr[i[1]]))
print('sup of Theta/Theta(0,1) on the grid: %.6f at t=%.3f p=%.2f r=%.2f'%best)
