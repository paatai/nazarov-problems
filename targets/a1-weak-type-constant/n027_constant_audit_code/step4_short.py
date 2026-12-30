# Curated by Paata Ivanisvili
# Hostile audit, N027: test of my second proof of (7). z in R, z_j outside the closure, z_- = mean of the others, z* = point of [z,z_j] on the boundary,
# lam' = weight of z* in z = lam' z* + (1-lam') z_-. Claims: lam' >= lam; lam'|x*|+(1-lam')|x_-| <= lam|x_j|+(1-lam)|x_-|;
# and (d = 1, my lattice solution) L(z,w,m) >= lam' A w - theta m (lam'|x*|+(1-lam')|x_-|).   usage: step4_short.py lower.bin Q K n B
import numpy as np, sys
rng=np.random.default_rng(3); R=2000000; c1=1.; lam=2.0**-rng.integers(1,7,R)
a=c1+rng.exponential(1,R); b=c1+rng.exponential(1,R); ang=rng.uniform(np.pi/2,np.pi,R)+np.pi*rng.integers(0,2,R); ang[:R//2]=rng.integers(0,4,R//2)*np.pi/2; r=rng.exponential(4,R); ua=r*np.cos(ang); ub=r*np.sin(ang)
ua[np.abs(ua)<1e-9]=0; ub[np.abs(ub)<1e-9]=0; k=(np.minimum(a+ua,b+ub)<c1); a,b,ua,ub,lam=a[k],b[k],ua[k],ub[k],lam[k]
with np.errstate(divide='ignore',invalid='ignore'): rho=np.minimum(np.where(ua<0,(c1-a)/ua,np.inf),np.where(ub<0,(c1-b)/ub,np.inf))
lp=lam/(lam+rho*(1-lam)); x=lambda a,b: abs(b-a)/2; f=lam/(1-lam); xj=x(a+ua,b+ub); xm=x(a-f*ua,b-f*ub); xs=x(a+rho*ua,b+rho*ub)
print('cases',k.sum(),'rho in (0,1):',rho.min()>0,rho.max()<=1,' min lam\'-lam %.2e'%(lp-lam).min(),' min of convexity slack %.2e'%(lam*xj+(1-lam)*xm-lp*xs-(1-lp)*xm).min())
Q,K,n,B=float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]); M=n+1; e=B/n; W=np.memmap(sys.argv[1],dtype='f8',mode='r',shape=(K+1,M,M)); p=1-np.arange(K+1)/K
def U(a,b,s):
    r=s-abs(a-b)/2; q=(np.minimum(a,b)>0)&(np.maximum(a,b)<B-1e-9); i=(a[q]/e).astype(int); j=(b[q]/e).astype(int); X=a[q]/e-i; Y=b[q]/e-j
    w=W[:,i,j]*(1-X)*(1-Y)+W[:,i+1,j]*X*(1-Y)+W[:,i,j+1]*(1-X)*Y+W[:,i+1,j+1]*X*Y; r[q]=np.min(w+p[:,None]*s[q],axis=0); r[(np.minimum(a,b)>0)&~q]=np.nan; return r
t=(lam==.5); t[np.flatnonzero(t)[100000:]]=False; s=rng.uniform(1,Q,t.sum()); nu=rng.uniform(.2,3,t.sum())       # L/A with theta/A = nu, m = 1
L=U(nu*(a[t]-c1),nu*(b[t]-c1),s); rhs=lp[t]*s-nu*(lp[t]*xs[t]+(1-lp[t])*xm[t]); d=L-rhs; print('L/A - lower bound: min %.5f, cases %d'%(np.nanmin(d),np.isfinite(d).sum()))
