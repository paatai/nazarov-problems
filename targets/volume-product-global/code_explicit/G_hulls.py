# Curated by Paata Ivanisvili
"""Floating point test of (G) of NOTE_explicit.md for the convex hull of {rho <= exp(-eps Y)}, Y the invariant harmonic of degree 6 of the 24-cell (n = 4) or of the weights of E7 (n = 7).
usage: python3 G_hulls.py 4   (or 6, 7)"""
# (G) quotient for K = {rho <= hull of exp(f)}, f = -eps*Y, Y = degree-6 harmonic with maxima at a root system (n=4: 24-cell, n=6: E6 weights, n=7: E7 weights)
import numpy as np, sys

import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from G_caps import roots, basis, gegP, dimH, lam, D4
rng=np.random.default_rng(7)
def setup(V):
    V=V/np.linalg.norm(V,axis=1)[:,None]; V=basis(V); V=V/np.linalg.norm(V,axis=1)[:,None]
    return np.unique(np.round(V,10),axis=0)
def geg_coef(n,k):
    t=np.cos(np.pi*(np.arange(k+1)+.5)/(k+1)); P=gegP(n,k,t)[k]; return np.polyfit(t,P,k)
def run(name,V,epss,N=6000):
    V=setup(V); n=V.shape[1]
    X=rng.standard_normal((200000,n)); X/=np.linalg.norm(X,axis=1)[:,None]
    co={k:geg_coef(n,k) for k in (4,6,8,10,12)}
    def Yk(k,W): return np.polyval(co[k],W@V.T).sum(1)
    nm={}
    for k in co:
        s=np.sqrt((Yk(k,X)**2).mean()); nm[k]=s if s>1e-3*len(V)**.5 else None
    d6=np.polyder(co[6])
    def f(W,eps): return -eps*Yk(6,W)/nm[6]
    def gradf(W,eps):
        T=W@V.T; G=-eps/nm[6]*np.polyval(d6,T)@V; return G-(G*W).sum(1)[:,None]*W
    ymax=Yk(6,V[:1])[0]/nm[6]
    print(name,"n=%d, max Y=%.3f, convexity limit eps ~ (n-1)/(6(n+4) max Y) = %.4f"%(n,ymax,(n-1)/(6*(n+4)*ymax)))
    W=X[:N]
    def psi(U,eps,W0=None,it=150,step=.25):
        # maximize f(w)+log<u,w>
        best=None
        for start in range(3):
            w=U.copy() if W0 is None or start==0 else W0.copy()
            if start==2: w=U+.25*rng.standard_normal(U.shape); w/=np.linalg.norm(w,axis=1)[:,None]
            for _ in range(it):
                g=gradf(w,eps); c=(U*w).sum(1); gu=U/c[:,None]; gu=gu-(gu*w).sum(1)[:,None]*w
                w=w+step*(g+gu); w/=np.linalg.norm(w,axis=1)[:,None]
            val=f(w,eps)+np.log(np.maximum((U*w).sum(1),1e-9))
            if best is None: best,bw=val,w
            else:
                m=val>best; best=np.where(m,val,best); bw=np.where(m[:,None],w,bw)
        return best,bw
    for eps in epss:
        ps,bw=psi(W,eps)                       # log h at W
        # hull: phi(w)=min_u psi(u)-log<u,w>, gradient of psi at u: grad = component of w*(u)
        u=W.copy(); ph=None
        for _ in range(120):
            pu,wu=psi(u,eps,W0=bw,it=25)
            gp=wu/((u*wu).sum(1)[:,None]); gp=gp-(gp*u).sum(1)[:,None]*u
            c=(u*W).sum(1); gw=W/c[:,None]; gw=gw-(gw*u).sum(1)[:,None]*u
            val=pu-np.log(c); ph=val if ph is None else np.minimum(ph,val)
            u=u-.25*(gp-gw); u/=np.linalg.norm(u,axis=1)[:,None]; bw=wu
        fr=((ph-f(W,eps))>1e-4).mean()
        r=np.exp((n-1)*ph); m0=r.mean(); r/=m0
        rk={}
        for k in co:
            if nm[k] is None: rk[k]=0.; continue
            y=Yk(k,W)/nm[k]
            rk[k]=(np.cov(r,y)[0,1]/np.var(y) if k==6 else ((r*y).mean()-r.mean()*y.mean()))**2
        L=-sum(k*(k+n-2)*lam(n,k)*rk[k] for k in rk); d=ps-ph; R=(n-1)*(r*(1-np.exp(-d))).mean()
        print("  eps*maxY=%.4f (limit %.4f): flattened part %.2f, max/min rho %.3f, r_4^2=%.4f r_6^2=%.4f r_8^2=%.4f r_12^2=%.4f: L=%.4f R=%.4f quotient %.3f"%(eps*ymax,(n-1)/(6*(n+4)),fr,np.exp(ph.max()-ph.min()),rk[4],rk[6],rk[8],rk[12],L,R,L/R),flush=True)
if __name__=="__main__":
    w=sys.argv[1]
    if w=="4": run("24-cell",np.array(D4),[x/1. for x in (.004,.012,.018,.024,.035,.05)])
    if w=="6": run("E6w",roots("E6w"),[.006,.012,.02,.03],N=3000)
    if w=="7": run("E7w",roots("E7w"),[.006,.012,.02,.03],N=3000)
