# Curated by Paata Ivanisvili
# Transport inequalities (5.5) and t2 with the constant of LEMMA_29_30.md for l_p balls (floating point, Monte Carlo): both hold for every symmetric convex body whose covariance is a multiple of the identity.
#  t2:  2 s b/t <= E_nu min(rho^2/t^2,1) + <max(1,h^2/t^2)>;     tr:  2 s b y0 <= <D(y/y0)> + 1 - E_nu L_*(x/y0);     b = lower bound of B at e = log(s C^(1/n))
import numpy as np
from scipy.special import gammaln
from test_lemma import bound
rng=np.random.default_rng(1)
for n in (14,41,57):
    for p in (1,1.3,3,8,np.inf):
        q=np.inf if p==1 else 1 if p==np.inf else p/(p-1); N=200000 if n<50 else 120000
        g=rng.uniform(-1,1,(N,n)) if p==np.inf else rng.gamma(1/p,1,(N,n))**(1/p)*rng.choice([-1,1],(N,n))
        nr=lambda v,r: np.abs(v).max(1) if r==np.inf else (np.abs(v)**r).sum(1)**(1/r)
        if p==np.inf: X=g/np.abs(g).max(1)[:,None]
        else: X=g/nr(g,p)[:,None]                                # cone measure on the boundary = direction law nu, rho = |X|
        rho=np.linalg.norm(X,axis=1); s=np.sqrt((rho**2).mean()); lv=n*np.log(2)+(n*gammaln(1+1/p)-gammaln(1+n/p) if p!=np.inf else 0); lb=n/2*np.log(np.pi)-gammaln(1+n/2); lC=lb-lv; e=np.log(s)+lC/n; b=max(bound(e),1-.35*e)
        w=rng.standard_normal((N,n)); w/=np.linalg.norm(w,axis=1)[:,None]; h=nr(w,q); R=h.max()*1.02; y=1/h; x=1/rho
        m2=min((np.minimum(rho**2/t**2,1).mean()+np.maximum(1,h**2/t**2).mean())/(2*s*b/t) for t in s*np.linspace(.85,1.15,31))
        def tr(y0):
            k=max(3,2*R*y0+(R*y0)**2); z=y/y0; D=1-2*(z-1)+k*(z-1)**2; v=x/y0; a=np.minimum(v-1,1/k); Ls=np.where(v>1,1-1/(v*v*(1-2*a+k*a*a)),0); return (D.mean()+1-Ls.mean())/(2*s*b*y0)
        m1=min(tr(y0) for y0 in np.linspace(.85,1.15,31)*y.mean())
        print('n=%d p=%-4s e=%.4f b=%.4f  min over t of RHS/LHS: t2 %.4f   tr %.4f  %s'%(n,p,e,b,m2,m1,'ok' if min(m1,m2)>=1 else 'VIOLATION'))
