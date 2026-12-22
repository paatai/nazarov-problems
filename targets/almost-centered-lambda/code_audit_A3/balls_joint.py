# Curated by Paata Ivanisvili
# Test C (balls, radial functions, exact one-dimensional integrals): f(x)=(1+|x|^2)^(-alpha (n-2)/2), alpha<1, K=ball.
# quantity: sup over |x|=t, R, rho<=lambda R of the ball average of f centred at distance rho from x (towards 0), divided by f(x), minus 1.
# Expected: at most C_alpha * n lambda^2 while n lambda^2 <= 1  (auditor's remark: joint dependence on n and lambda for balls).
import numpy as np
from scipy.special import gammaln
def ball_avg(f,c,R,n,m=400):
    # average of radial f over the ball of radius R centred at distance c from 0: points c e + R u, |u|=s (density n s^(n-1)), angle cos=v (density ~ (1-v^2)^((n-3)/2))
    from numpy.polynomial.legendre import leggauss
    a,w=leggauss(m); 
    lo=max(0,1-40.0/n); s=lo+(1-lo)*(a+1)/2; ws=w*(1-lo)/2*n*s**(n-1)
    vmax=min(1,9/np.sqrt(n)); v=vmax*a; wv=w*vmax*np.exp(gammaln(n/2)-gammaln((n-1)/2))/np.sqrt(np.pi)*np.maximum(1-v*v,0)**((n-3)/2)
    S,V=np.meshgrid(s,v,indexing='ij'); r2=c*c+R*R*S*S+2*c*R*S*V
    return float((f(r2)*np.outer(ws,wv)).sum()/(np.outer(ws,wv).sum()))
al=0.8
for n in (3,10,40,160,640):
    f=lambda r2: np.exp(-al*(n-2)/2*np.log1p(r2))
    row=[]
    for lam in (0.3/np.sqrt(n)/10,0.3/np.sqrt(n)/3,0.3/np.sqrt(n),1/np.sqrt(n)):
        best=0
        for t in (0.3,1.0,3.0,10.0):
            L0=al*(n-2)/2*np.log1p(t*t)
            for R in np.exp(np.linspace(np.log(0.02),np.log(4.0),28))*np.sqrt(1+t*t)*(1 if n<10 else 1):
                best=max(best,ball_avg(lambda r2: np.exp(L0-al*(n-2)/2*np.log1p(r2)),max(t-lam*R,0),R,n,160)-1)
        row.append('n lam^2=%.2g: gain/(n lam^2)=%.3g'%(n*lam*lam,best/(n*lam*lam)))
    print('n',n,' | '.join(row),flush=True)
