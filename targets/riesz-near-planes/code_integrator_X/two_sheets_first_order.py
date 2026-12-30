# Curated by Paata Ivanisvili
"""Third reader's own check (floating point) of Theorem X.
(1) The constants of the two proofs agree: c_p(p-1) = coefficient of kappa(t) (blind), c_p=|S^p|/4=(1/2)|S^{p-1}|A (text).
(2) p=2: a plane whose disc |x|<1 is split into two sheets at the heights +-d (blind reader's example without the outer edge and without the extra mass).
    I(split)-I(plane)=int int Delta, computed directly from the full kernel K(X)=X|X|^{-3}; divided by d it must tend to -kappa(t).
    x=(r,0), y=x+w, w=rho(cos f,sin f); pairs (x,y) both in the disc: half of them on the same sheet, half on opposite sheets; exactly one in the disc: height difference d, counted twice.
(3) The density: maximum of Theta of the blind measure (0.1) for p=2 on a grid in (z,zeta,t), and I<0 there."""
import numpy as np
from math import gamma,pi,sqrt,log
from numpy.polynomial.legendre import leggauss
S=lambda m:2*pi**((m+1)/2)/gamma((m+1)/2)                 # area of the unit sphere S^m
def A(p): x,w=leggauss(200); th=(x+1)*pi/4; return float((w*pi/4*np.sin(th)**(p-1)).sum())
print('(1) p, |S^p|/4*(p-1), (1/2)|S^{p-1}|A(p-1), sqrt(pi)Gamma(p/2)/(2Gamma((p-1)/2))|S^{p-1}|')
for p in range(2,8): print('  ',p,'%.10f %.10f %.10f'%(S(p)/4*(p-1),.5*S(p-1)*A(p)*(p-1),sqrt(pi)*gamma(p/2)/(2*gamma((p-1)/2))*S(p-1)))
def nodes(ed,n): x,w=leggauss(n); ed=np.asarray(ed); h=np.diff(ed)/2; m=(ed[1:]+ed[:-1])/2; return (m[:,None]+h[:,None]*x).ravel(),(h[:,None]*w).ravel()
def diff(d,t,nr=14,nf=16,nrho=8):
    R,WR=nodes([0,.25,.5,.7,.85,.93,.97,.99,.997,1],nr); tot=0.
    P,WP=nodes(np.concatenate([[0],np.geomspace(d*1e-3,1.,34),np.geomspace(1.,2.,6)[1:],np.geomspace(2.,4e3,26)[1:]]),nrho)
    for r,wr in zip(R,WR):
        for rho,wp in zip(P,WP):
            # angles at which y crosses the circle |y|=1: split the f-integral there (f in (0,pi), factor 2)
            c=(1-r*r-rho*rho)/(2*r*rho); br=[0,pi] if abs(c)>=1 else [0,np.arccos(c),pi]
            f,wf=nodes(np.concatenate([np.linspace(a,b,3)[:-1] for a,b in zip(br[:-1],br[1:])]+[[pi]]),nf)
            y1=r+rho*np.cos(f); y2=rho*np.sin(f); q=y1*y1+y2*y2; gx=np.exp(-r*r/2/t); gy=np.exp(-q/2/t); e=np.exp(-d*d/2/t)
            N0=(r-y1)*(r*gx-y1*gy)+y2*y2*gy                      # (x-y).(x gx - y gy)
            flat=.5*N0/rho**3; inn=q<1
            same=.5*e*N0/rho**3
            opp=.5*(e*N0+2*d*(d*e*gx+d*e*gy))/(rho*rho+4*d*d)**1.5
            one=.5*((r-y1)*(r*e*gx-y1*gy)+y2*y2*gy+d*d*e*gx)/(rho*rho+d*d)**1.5
            g=np.where(inn,.5*(same+opp)-flat,2*(one-flat))
            tot+=wr*2*pi*r*wp*rho*2*(wf*g).sum()
    return tot
def kappa(t): x,w=nodes([0,1],60); return sqrt(pi)*gamma(1.)/(2*gamma(.5))*2*pi*float((w*2*pi*x*(1-x*x/t)*np.exp(-x*x/2/t)).sum())
if __name__=='__main__':
    t=2.127; print('(2) p=2, t=%.3f: -kappa=%.4f'%(t,-kappa(t)))
    for d in (.05,.02,.01,.005): print('   d=%.3f  (I(split)-I(plane))/d = %.4f'%(d,diff(d,t)/d),flush=True)
