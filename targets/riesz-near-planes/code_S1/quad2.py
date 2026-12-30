# Curated by Paata Ivanisvili
# M orthogonal s-planes, density 1 on A={x_1 x_2>0} cut to s R1 <= |x|^2 <= s R2 ; trace V(t)/c at all scales t, scale invariant normalization, Theta measured with density 1 = flat plane
import numpy as np, sys
from bess import logLam
from scipy.special import gammaln
def stabS(al): a=1-al/np.pi; return a*a+(1-a)**2      # P(y in A | x in A) for the angle al (exact as s->oo; error O(1/s))
xa,wa=np.polynomial.legendre.leggauss(48)
def angavg(s,w):
    # averages over the angle with density exp(w cos a) sin^{s-2} a : returns E[S], E[cos*S]  (w array)
    # peak: w sin a = (s-2) cot a -> cos a = lam ; use grid around the peak in a
    w=np.asarray(w); n=s-2.0
    c=(-n+np.sqrt(n*n+4*w*w))/(2*w); a0=np.arccos(c); curv=w*c+n/np.sin(a0)**2; sd=1/np.sqrt(curv)
    lo=np.maximum(a0-9*sd,1e-12); hi=np.minimum(a0+9*sd,np.pi-1e-12)
    a=(hi-lo)[...,None]/2*xa+(hi+lo)[...,None]/2
    lg=w[...,None]*np.cos(a)+n*np.log(np.sin(a)); lg-=lg.max(-1,keepdims=True); W=np.exp(lg)*wa
    Z=W.sum(-1); S=stabS(a)
    return (W*S).sum(-1)/Z,(W*S*np.cos(a)).sum(-1)/Z
def V(s,R1,R2,ts,M=2,nr=260,full=False):
    out=[]
    theta=0.5
    vs=np.concatenate([np.linspace(0.02,0.3,8),np.linspace(0.36,1.2,10),np.linspace(1.35,4,10),np.linspace(4.6,14,12)]) 
    # tau=t v^2 ; trapezoid in v
    for t in ts:
        sd=np.sqrt(t/2); r0=np.sqrt(s*t); lo=max(np.sqrt(s*R1),r0-6*np.sqrt(t)); hi=min(np.sqrt(s*R2),r0+6*np.sqrt(t))
        if lo>=hi: out.append((t,np.nan,np.nan,np.nan)); continue
        x,wx=np.polynomial.legendre.leggauss(60); r=(hi-lo)/2*x+(hi+lo)/2; lw=(s-1)*np.log(r)-r*r/(2*t); 
        logZ=(s/2-1)*np.log(2)+gammaln(s/2)+s/2*np.log(t)
        mu=np.exp(lw-logZ)*wx*(hi-lo)/2; Ph=mu.sum()             # P(|sqrt t N| in range within the window)
        own=[];oth=[]
        for v in vs:
            tau=t*v*v; st=np.sqrt(tau)
            # r' range
            rc=np.sqrt(r*r+s*tau); a=np.maximum(np.sqrt(s*R1),rc-7*st); b=np.minimum(np.sqrt(s*R2),rc+7*st)
            ok=b>a; val=np.zeros_like(r)
            y=(b-a)[:,None]/2*x[None,:]+(b+a)[:,None]/2; wy=wx[None,:]*(b-a)[:,None]/2
            y=np.where(ok[:,None],y,1.0); w=r[:,None]*y/tau
            lP=-0.5*s*np.log(2*np.pi*tau)-(r[:,None]**2+y**2)/(2*tau)+np.log(2)+0.5*s*np.log(np.pi)-gammaln(s/2)+(s-1)*np.log(y)+logLam(s,w)
            P=np.exp(lP)*wy; ES,EcS=angavg(s,w)
            val=(P*((r[:,None]*y*EcS-r[:,None]**2*ES)/tau)).sum(1); val=np.where(ok,val,0)
            own.append(-(mu*val).sum()/Ph)                          # -E_mu[x.grad P_tau f]
            # other planes: Theta_j(x,tau)=e^{-|x|^2/2tau} theta P(|sqrt tau N| in range)
            from scipy.stats import chi2
            pr=chi2.cdf(s*R2/tau,s)-chi2.cdf(s*R1/tau,s)
            oth.append((M-1)*theta*pr*(mu*(r*r/tau)*np.exp(-r*r/(2*tau))).sum()/Ph)
        own=np.array(own);oth=np.array(oth); f=lambda g: np.trapezoid(np.concatenate([[g[0]*0],2*g]),np.concatenate([[0],vs]))
        out.append((t,f(own),f(oth),M*theta*Ph))
    return out
if __name__=="__main__":
    s=float(sys.argv[1]); R1=float(sys.argv[2]); R2=float(sys.argv[3]); lt=np.linspace(np.log(R1)-0.1,np.log(R2)+0.1,15)
    for t,o,c,th in V(s,R1,R2,np.exp(lt)): print('s=%g log t=%.2f own=%.4f other=%.4f sum=%.4f Theta(0,t)=%.4f'%(s,np.log(t),o,c,o+c,th),flush=True)
