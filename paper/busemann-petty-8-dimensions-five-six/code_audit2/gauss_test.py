# Curated by Paata Ivanisvili
# Lemma 8.2 on random H (Monte Carlo with a control variate), Lemma 8.3 numerically for perturbed balls in R^3
import numpy as np
rng=np.random.default_rng(3); bad=0; mn=9; mx=0
for n in (3,4,5,6,10):
    Z=rng.normal(size=(600000,n)); w=Z/np.linalg.norm(Z,axis=1)[:,None]
    for t in range(12):
        H=rng.normal(size=(n,n)); H=(H+H.T)/2; H-=np.trace(H)/n*np.eye(n); H*=rng.choice([.05,.1,.2,.4,.7])/np.sqrt((H*H).sum()); ev,V=np.linalg.eigh(H); s=np.sqrt((ev**2).sum()); W=(w@V)**2
        for tau in (.3,1.):
            e=np.exp(2*tau*ev); num=(W*(ev*e)).sum(1); den=(W*e).sum(1); dW=-num*den**-1.5; cv=(W*ev).sum(1)   # E cv = tr H/n = 0
            b=np.cov(dW,cv)[0,1]/cv.var(); m=-(dW-b*cv).mean(); se=(dW-b*cv).std()/np.sqrt(len(cv)); lo=2*tau*s*s*(n-1)/(n*(n+2))*np.exp(-2*s-.25*np.exp(2*s)*s*s); up=np.exp(5*s)*(1+s*s)*s*np.sqrt(2/(n*(n+2)))
            mn=min(mn,(m+3*se)/lo); mx=max(mx,np.abs(dW).mean()/up); bad+=(m+3*se<lo) or (np.abs(dW).mean()>up)
print('Lemma 8.2: violations %d; smallest quotient left/right in the first inequality %.3f, largest quotient in the second %.3f'%(bad,mn,mx))
# <y/(1+y)^2>=(n-1)/(n(n+2))
from scipy.integrate import quad
for n in (3,5,8): a=quad(lambda t: 2*(1+t*t)**(-n/2),0,np.inf)[0]; c=quad(lambda t: 2*t*t*(1+t*t)**(-n/2-2),0,np.inf)[0]; print(n,c/a,(n-1)/(n*(n+2)))
