# Curated by Paata Ivanisvili
# Test A (exact in the radius, Monte Carlo in x): cubes Q = [-1,1]^n, product functions f(x) = prod phi(x_i).
# M_lambda f(x) = sup_r prod_i sup_{|a_i-x_i| <= lambda r} (1/2r) int_{a_i-r}^{a_i+r} phi   (exact formula for cubes and products).
# Output: G = ||M_lambda f - f||_p / ||f||_p and R = ||M_lambda f||_p^p / ||f||_p^p; the claims are G >= c_p lambda^2 (p>=4) and R >= 1+c_p lambda^(2max(p,4)).
import numpy as np, sys
rng=np.random.default_rng(3)
def setup(kind,n):
    # phi on a grid, symmetric; the natural scale of the i-th factor is chosen so that the product is not trivial for large n
    if kind=='box':      L=1.0; g=np.linspace(-1.5,1.5,60001); ph=(np.abs(g)<=0.5).astype(float)
    elif kind=='gauss':  g=np.linspace(-9,9,60001); ph=np.exp(-g**2/2)
    elif kind=='exp':    g=np.linspace(-30,30,120001); ph=np.exp(-np.abs(g))
    elif kind=='softbox':w=1.0/n; g=np.linspace(-0.5-12*w-0.6,0.5+12*w+0.6,120001); ph=np.minimum(1,np.exp(-(np.abs(g)-0.5)/w))   # box with an exponential skirt of width 1/n
    elif kind=='cauchy': g=np.linspace(-400,400,400001); ph=(1+g**2)**(-0.5*(1+0.5))
    return g,ph
def run(kind,n,p,lam,S=1500):
    g,ph=setup(kind,n); h=g[1]-g[0]
    F=np.concatenate([[0],np.cumsum((ph[1:]+ph[:-1])/2)*h])
    prim=lambda y: np.interp(y,g,F)
    # sample x from density prop. to m(x)=prod (phi(x_i)+tail)^p with importance weights: use q_i = mixture of phi^p and a wider copy
    w=ph**p; Z=w.sum()*h
    # proposal: phi^p convolved with a window of width about 1/n-scale of phi (to see the outside); mixture weights 1-1/n, 1/n per coordinate
    scale={'box':1.0,'gauss':1.0,'exp':1.0/p,'softbox':1.0/(n*p)*1.0,'cauchy':1.0}[kind]
    q1=w/Z
    wd=max(3.0/n,4*h) if kind in('box',) else None
    if kind=='box':
        q2=np.exp(-np.maximum(np.abs(g)-0.5,0)*n*0.7); q2/=q2.sum()*h; q=q2
    else:
        q2=np.interp(g/1.15,g,ph)**p; q2/=q2.sum()*h; q=(1-0.5/n)*q1+(0.5/n)*q2 if n>1 else 0.5*q1+0.5*q2
    cdf=np.concatenate([[0],np.cumsum((q[1:]+q[:-1])/2)*h]); cdf/=cdf[-1]
    x=np.interp(rng.random((S,n)),cdf,g)
    lphi=np.log(np.maximum(np.interp(x,g,ph),1e-300)); lq=np.log(np.maximum(np.interp(x,g,q),1e-300)); lZ=n*np.log(Z)
    best=lphi.sum(1).copy(); best[~np.isfinite(best)]=-700
    ls=g[-1]
    rs=np.exp(np.linspace(np.log(2e-2/n),np.log(min(ls*0.9,60.0/n if kind!='cauchy' else ls*0.9)),30))
    for r in rs:
        # sup over |a-x|<=lam r of the average: phi symmetric decreasing, so the best centre is x moved towards 0
        a=np.sign(x)*np.maximum(np.abs(x)-lam*r,0)
        av=(prim(a+r)-prim(a-r))/(2*r)
        best=np.maximum(best,np.log(np.maximum(av,1e-300)).sum(1))
    lw=-lq.sum(1)-lZ
    M=np.exp(p*best+lw); fp=np.exp(p*np.where(lphi.min(1)<-600,-1e9,lphi.sum(1))+lw)
    f=np.where(lphi.min(1)<-600,0,np.exp(lphi.sum(1)+lw/p)); m=np.exp(best+lw/p); G=np.maximum(m-f,0)**p
    e=lambda v:(v.mean(),v.std()/np.sqrt(S))
    return e(M),e(fp),e(G)
if __name__=='__main__':
    for kind in ('box','softbox','gauss','exp'):
        for p in (4,8):
            for lam in (0.1,0.5):
                out=[]
                for n in (1,4,20,100,500):
                    (M,sM),(F,sF),(G,sG)=run(kind,n,p,lam,S=500)
                    out.append('%d: R-1=%.3g (mc norm %.2f) G/lam^2=%.3g'%(n,M/F-1,F,(G/F)**(1/p)/lam**2))
                print(kind,'p',p,'lam',lam,' | '.join(out),flush=True)
