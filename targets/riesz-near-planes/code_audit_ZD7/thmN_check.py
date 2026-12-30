# Curated by Paata Ivanisvili
# Theorem N of [D7]: checks of (a) F(a)<=3/2, (d) c_0, (e) own(t) for the truncated cone f=1{x1x2>0,|x|<R_2}, (f) cross(t). tau_2=R_2^2/s=1 here (R_2^2=s).
import numpy as np
from scipy.stats import norm
from scipy.special import gammainc
rng=np.random.default_rng(4)
p=lambda a:np.minimum(0.5*np.exp(2*a/np.pi),1)
a=rng.exponential(1.0,size=(2000000,3))*(rng.random((2000000,3))<0.7); S=a.sum(1,keepdims=True); F=(np.exp(-S+a)*p(a)).sum(1)
q=(1.5-F)/np.minimum(1,a.sum(1)+1e-300); print('(a) max F %.4f, min (3/2-F)/min(1,sum a) %.4f'%(F.max(),q[a.sum(1)>1e-9].min()))
# direct check of P_t 1_Gamma <= p(|x|^2/2t)
x=rng.normal(size=(1000000,2))*2; P=0.5+2*(norm.cdf(x[:,0])-.5)*(norm.cdf(x[:,1])-.5); print('    P_1 1_Gamma<=p:',bool(np.all(P<=p((x**2).sum(1)/2)+1e-12)))
# (d) c_0=int tau^{-1/2}E_1[1_G x.grad P_tau 1_G]dtau
def dgam(x1,x2,tau):
    r=np.sqrt(tau); return 2*(x1*norm.pdf(x1/r)/r*(norm.cdf(x2/r)-.5)+x2*norm.pdf(x2/r)/r*(norm.cdf(x1/r)-.5))
u=(np.arange(1200)+.5)/1200; g=norm.ppf(0.5+u/2); G1,G2=np.meshgrid(g,g)
L=np.arange(-14,16,0.1); c0=sum(np.exp(l/2)*0.5*np.mean(dgam(G1,G2,np.exp(l))) for l in L)*0.1
print('(d) c_0=%.5f'%c0)
def own_cross(s,t,n=400000):
    x1,x2=np.sqrt(t)*rng.normal(size=(2,n)); ok=x1*x2>0; rho2=t*rng.chisquare(s-2,n); X2=x1*x1+x2*x2+rho2; fx=ok&(X2<s)
    own=0
    for l in np.arange(-12,6,0.25):
        tau=np.exp(l); r=np.sqrt(tau); z1,z2,gg=rng.normal(size=(3,n)); c=rng.chisquare(s-3,n); v=0
        for a_ in (1,-1):
            for b_ in (1,-1):
                y1,y2=x1+a_*r*z1,x2+a_*r*z2; Y2=y1*y1+y2*y2+rho2+2*r*np.sqrt(rho2)*b_*gg+tau*(gg*gg+c)
                fy=(y1*y2>0)&(Y2<s); v=v+0.25*fy*(a_*(x1*z1+x2*z2)+b_*np.sqrt(rho2)*gg)
        own+=-np.mean(fx*v)*0.25/np.sqrt(t)
    # cross
    cr=0; X2s=X2[fx]; w=fx.mean()
    for l in np.arange(-12,8,0.1):
        tau=np.exp(l); cr+=np.exp(-l/2)*0.1*w*np.mean(X2s*np.exp(-X2s/(2*tau)))*0.5*gammainc(s/2,s/(2*tau))/np.sqrt(t) if w>0 else 0
    return own,cr
for s in (200,2000,20000):
    print('s',s,' '.join('t/tau2=e^%g: own %.3f 2cross %.3f |'%((lt,)+tuple(np.array(own_cross(s,np.exp(lt)))*[1,2])) for lt in (-8,-6,-4,-2,-1,0)),flush=True)
