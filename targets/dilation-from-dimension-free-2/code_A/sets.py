# Curated by Paata Ivanisvili
# Evidence for constructor_A.md, section 8, item (3). Theorem 1: D=(0,u), cells r_j=u+(1-u)q^j, q=1-1/M; in each cell B is the right part with proportion beta_j=1-alpha_{d'}(r_{j+1})
import numpy as np
from scipy.stats import beta as Be
def alpha(r,u,d,n=20000):   # u^d E[1/X; X>r], X=Tu+1-T ; X>r <=> T<(1-r)/(1-u)
    c=np.clip((1-r)/(1-u),0,1); p=(np.arange(n)+.5)/n*Be.cdf(c,d,1-d); t=Be.ppf(p,d,1-d); return u**d*np.mean(1/(t*u+1-t))*Be.cdf(c,d,1-d)
def run(u,d,dp,M,J):
    q=1-1/M; r=u+(1-u)*q**np.arange(J+2); al=np.array([alpha(x,u,dp) for x in r[1:J+2]]); be=1-al; l=r[:-1]-r[1:]; lo=r[:-1]-be*l; hi=r[:-1]
    A=1-(be*l).sum()
    worst=9;arg=None
    zs=np.concatenate((r[:J:max(1,J//60)],(lo[:J:max(1,J//60)]+hi[:J:max(1,J//60)])/2,lo[:J:max(1,J//60)]))
    for z in zs:
        if z<=u: continue
        for s in np.concatenate((-np.geomspace(.01,3e4,60),[1e-9],np.geomspace(.01,3e4,60)))/(z-u):
            f=lambda a,b: np.where(b>a,(np.exp(s*(b-(z if s>0 else 0)))-np.exp(s*(a-(z if s>0 else 0))))/s,0)
            B=f(np.minimum(lo,z),np.minimum(hi,z)).sum(); D=float(f(0,u)); Z=float(f(0,z)); 
            v=np.log(max(1-B/Z,1e-300))-d*np.log(max(D/Z,1e-300)); v=v if D/Z>1e-250 else 9
            if v<worst: worst,arg=v,(z,s*(z-u),D/Z)
    print("u=%.2f delta=%.2f delta'=%.2f M=%d: |A|=%.4f, u^delta=%.4f, sharp n=1 bound %.4f; min of log nu(A) - delta log nu(D) = %.2e at z=%.3f, s(z-u)=%.1f, nu(D)=%.2e"%(u,d,dp,M,A,u**d,d*u+1-d,worst,*arg),flush=True)
run(.2,.5,.42,60,700); run(.05,.5,.42,60,700); run(.5,.3,.24,80,900); run(.02,.7,.6,60,700)
