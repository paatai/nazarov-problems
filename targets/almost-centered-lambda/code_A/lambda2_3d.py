# Curated by Paata Ivanisvili
# Balls in R^3: f(x) = (1+|x|^2)^{-alpha/2}, 0<alpha<1 (superharmonic; in L^p for p>3/alpha). max_x (M_lambda f/f - 1)/lambda^2 stays bounded.
import numpy as np
def avg(alpha,rho,r,m=4000):   # average of f over the ball centre at distance rho, radius r, by shells
    lo=abs(rho-r) if r<rho else 0.0; s=np.linspace(0,1,m+1); s=lo+(rho+r-lo)*(s[:-1]+s[1:])/2; ds=(rho+r-lo)/m
    c=np.clip((s**2+rho**2-r**2)/(2*s*rho+1e-300),-1,1) if rho>0 else np.where(s<r,-1.0,1.0)
    return 3/r**3*np.sum((1+s**2)**(-alpha/2)*s**2*(1-c)/2)*ds
for alpha in [0.3,0.6,0.9]:
    for lam in [0.3,0.1,0.03,0.01]:
        best=-9
        for x in np.concatenate([np.linspace(0,3,16),[5,10,30]]):
            fx=(1+x*x)**(-alpha/2)
            for r in np.concatenate([lam*np.logspace(-1,1.5,40)*(1+x),np.logspace(-0.5,1,10)*(1+x)]):
                y=max(x-lam*r,0.0)
                best=max(best,(avg(alpha,y,r)/fx-1)/lam**2)
        print("alpha",alpha,"lambda",lam,"max (M f/f-1)/lambda^2 = %.3f"%best,flush=True)
