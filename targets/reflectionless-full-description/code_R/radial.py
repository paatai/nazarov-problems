# Curated by Paata Ivanisvili
# checks for Theorem E: kernel of concentric spheres, pair inequality, monotone ratios, uniqueness
import numpy as np
from scipy.special import hyp2f1, gamma
def kern(d,s):
    a,b,c=(s-1)/2,(s+1-d)/2,d/2; W1=gamma(c)*gamma(d-s)/(gamma(c-a)*gamma(c-b))
    f=lambda z: hyp2f1(a,b,c,z); g=lambda z: a*b/c*hyp2f1(a+1,b+1,c+1,z)
    def kap(x):
        x=np.asarray(x,float); o=np.full(x.shape,W1/2); i=x<1; e=x>1
        o[i]=f(x[i]**2)+2*x[i]**2*g(x[i]**2)/(s-1); o[e]=-2*x[e]**(-1-s)*g(x[e]**-2.0)/(s-1); return o
    return kap,W1
if __name__=="__main__":
    rng=np.random.default_rng(0)
    for d,s in ((2,1.3),(2,1.8),(3,2.5),(5,4.1)):
        kap,W1=kern(d,s); w=rng.normal(size=(200,d)); w=rng.normal(size=(400000,d)); w/=np.linalg.norm(w,axis=1)[:,None]
        for x in (0.6,1.7):
            X=-x*w; X[:,0]+=1; print("d,s",d,s,"x",x,"kap %.5f"%kap(np.array([x]))[0],"Monte Carlo %.5f"%(X[:,0]*(X**2).sum(1)**(-(s+1)/2)).mean())
        x=1+np.exp(rng.uniform(-6,3,200000)); y=1+np.exp(rng.uniform(-6,3,200000)); D=kap(y)-kap(x); E=kap(1/y)-kap(1/x)
        print("   pair inequality: min of y^{s-1}D+E = %.2e (>=0), max of x^{s-1}D+E = %.2e (<=0)"%((y**(s-1)*D+E).min(),(x**(s-1)*D+E).max()),"B in [%.3f,%.3f], W1=%.3f"%((kap(x)+kap(1/x)).min(),(kap(x)+kap(1/x)).max(),W1))
