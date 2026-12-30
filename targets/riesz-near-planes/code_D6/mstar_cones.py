# Curated by Paata Ivanisvili
# (M*) for cones over products of spheres: E={(x_1..x_m): x_i in R^{d_i}, |x_i|=a_i r}, sum a_i^2=1, homogeneous density r^{s-1}dr.
# C_i=s a_i^2/d_i.  Check Theta(z,1)<=Theta(0,1) on a grid, then compute the block components F_i=a_i R_i of the field at r=1.
import sys, numpy as np
from scipy.special import ive, gammaln
from scipy.optimize import minimize
def logPsi(d,u):                       # log of the mean of exp(u w.e) over S^{d-1}
    u=np.maximum(u,1e-12); nu=d/2-1
    if d==1: return np.logaddexp(u,-u)-np.log(2)
    v=ive(nu,u); small=(u<1e-3*max(1,nu))|(v<=1e-290)
    with np.errstate(all='ignore'):
        big=np.log(v)+u+gammaln(nu+1)-nu*np.log(u/2)
    return np.where(small,u*u/(2*d)*(1-0*u),big)
def dlogPsi(d,u): h=1e-4*(1+u); return (logPsi(d,u+h)-logPsi(d,np.maximum(u-h,0)))/(h+np.minimum(u,h))
def theta_ratio(z,a,dd,s,rg):          # log Theta(z,1)-log Theta(0,1)
    lw=(s-1)*np.log(rg)-rg**2/2; f=lw.copy()
    for zi,ai,d in zip(z,a,dd): f=f+logPsi(d,ai*rg*zi)
    M0=lw.max(); M=f.max(); return M+np.log(np.exp(f-M).sum())-M0-np.log(np.exp(lw-M0).sum())-0.5*np.sum(np.square(z))
def field(a,dd,s):                     # components int: c*(b_i - rho a_i Psi'/Psi) at b=a ; substitution rho=e^x, alpha=e^y
    x=np.linspace(-7,7,421); y=np.linspace(-11,11,221)+np.log(s); X,Y=np.meshgrid(x,y,indexing='ij'); rho=np.exp(X); al=np.exp(Y)
    lg=(s-1)/2*Y+Y*0+s*X-al*(1+rho**2)/2; g=[]
    for ai,d in zip(a,dd): u=al*rho*ai*ai; lg=lg+logPsi(d,u)
    lg=lg+0*Y; out=[]
    for ai,d in zip(a,dd): u=al*rho*ai*ai; out.append(ai*ai-rho*ai*ai*dlogPsi(d,u))   # a_i*(b_i-rho a_i psi')
    M=lg.max(); W=np.exp(lg-M+Y)          # d alpha = alpha dY ; alpha^{(s-3)/2}*alpha
    W=np.exp((s-3)/2*Y+Y+Y+s*X-al*(1+rho**2)/2+sum(logPsi(d,al*rho*ai*ai) for ai,d in zip(a,dd))-M)
    n=np.array([ (W*o).sum() for o in out]); tot=np.array([(W*np.abs(o)).sum() for o in out]); return n,tot
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T=int(sys.argv[2]); nmax=int(sys.argv[3]); res=[]
    for tr in range(T):
        m=rng.integers(2,4); dd=rng.integers(1,nmax//m+1,size=m); n=dd.sum()
        if n<3: continue
        s=rng.uniform(1.05,n-0.02) if rng.random()<0.6 else float(max(2,n-m+1)); 
        w=dd/n*np.exp(rng.normal(size=m)*0.5); a=np.sqrt(w/w.sum()); C=s*a*a/dd
        if C.max()>1: continue
        rg=np.linspace(0,np.sqrt(s)*2.5+10,400)[1:]; ok=True
        for R in np.geomspace(0.1,30,16):
            for k in range(14):
                z=np.abs(rng.normal(size=m)); z=z/np.linalg.norm(z)*R if k>3 else R*(a if k==0 else np.eye(m)[k%m])
                if theta_ratio(z,a,dd,s,rg)>1e-9: ok=False
        if not ok: continue
        F,t=field(a,dd,s); B=1+(s-1)*(1-C); res.append((float((B*F).sum()/(B*t).sum()),float(F.sum()/t.sum()),dd.tolist(),round(s,2),C.round(3).tolist(),(F/t.sum()).round(5).tolist()))
    res.sort(key=lambda r:r[0]); print("valid",len(res),"negative I[B]:",sum(r[0]<0 for r in res),"negative trace:",sum(r[1]<0 for r in res))
    for r in res[:5]: print("rel I[B] %.5f rel trace %.5f"%r[:2],"dims",r[2],"s",r[3],"C",r[4],"F",r[5])
