# Curated by Paata Ivanisvili
# Proposition 7 for full instances with delta' -> 0 (n = 2): strips K' = {|h|<h0} parallel to e_1, extended to the far right (R) or far left (L).
# Only the condition for A_0 is used for the core, so the core is taken too large and the quotient q = (beta-nu(B_0))/nu(T) is a LOWER bound for the true one.
import numpy as np
from scipy.optimize import brentq
de,s=.4,.3; u=1-de+de*s; cT,rT=.5,.15; kap=1.
def shell_share(x,y):   # share of the segments [x,y] in {u<=|.|<=1}, only behind the point nearest to 0 if x is far left (the other side is outside of the cone)
    d=y-x; A=(d**2).sum(1); B=(x*d).sum(1); C0=(x**2).sum()
    def inside(R):      # parameter interval of {|.|<R}
        D=B*B-A*(C0-R*R); q=np.sqrt(np.maximum(D,0)); lo=np.clip((-B-q)/A,0,1); hi=np.clip((-B+q)/A,0,1)
        if x[0]<0: lo=np.clip(-B/A,0,1)
        return np.where(D>0,hi-lo,0.)
    return inside(1.)-inside(u)
def core_edge(h,h0,dp,typ,top):
    hh=np.linspace(-h0,h0,401)
    if typ=='R': y=np.stack([np.sqrt(u*u-hh*hh),hh],1)          # end points on the inner sphere
    else: y=np.stack([top(hh),hh],1)                             # end points on the right boundary of K'
    f=lambda X: shell_share(np.array([X if typ=='R' else -X,h]),y).max()-dp
    lo=1.2; hi=5/dp
    return brentq(f,lo,hi,xtol=1e-9) if f(lo)>0 else lo
def quotient(h0,dp,typ,cut=None):
    top=(lambda hh:np.sqrt(1-hh*hh)) if cut is None else (lambda hh:np.sqrt(u*u-hh*hh)+cut)
    hg,wg=np.polynomial.legendre.leggauss(60); h=h0*hg; w=h0*wg
    k=kap*dp; c=np.array([core_edge(x,h0,dp,typ,top) for x in h])
    half=np.sqrt(np.maximum(rT**2-h*h,0))
    if typ=='R':
        E=lambda a,b:(np.exp(-k*a)-np.exp(-k*b))/k; x0=.1; Z=(w*np.exp(-k*x0)/k).sum(); core=(w*np.exp(-k*c)/k).sum()/Z
        B=(w*E(np.sqrt(u*u-h*h),np.sqrt(1-h*h))).sum()/Z; T=(w*E(cT-half,cT+half)).sum()/Z
    else:
        E=lambda a,b:(np.exp(k*b)-np.exp(k*a))/k; Z=(w*np.exp(k*top(h))/k).sum(); core=(w*np.exp(-k*c)/k).sum()/Z
        B=(w*E(np.sqrt(u*u-h*h),top(h))).sum()/Z; T=(w*E(cT-half,cT+half)).sum()/Z
    return (1-core**dp-B)/T
dps=[.3,.1,.03,.01,.003,.001,.0003]
print('delta\' =          ',dps)
for typ,cut in (('R',None),('L',None),('L',.2)):
    for h0 in (.01,.05,.1,.15):
        print(typ,'top = K' if cut is None else 'top = A_0+%.1f'%cut,'h0=%.2f'%h0,' '.join('%.5f'%quotient(h0,d,typ,cut) for d in dps))
