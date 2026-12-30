# Curated by Paata Ivanisvili
import numpy as np, itertools
rng=np.random.default_rng(7)
def zeta(x,t,a,c,m):
    # n=1, f = sum c_i delta_{a_i}; vectorised in x,t
    u=np.zeros_like(x); v=np.zeros_like(x)
    for idx in itertools.product(range(len(c)),repeat=m):
        idx=list(idx); z=x[:,None]-a[idx][None,:]
        r=((z**2).sum(1)+t*t)**(-(m+1)/2); w=np.prod(c[idx])
        u+=w*t*r; v+=w*z.sum(1)*r
    return u+1j*v
bad=0; mn=1e9
for m in (2,3):
    for tr in range(60):
        K=5; a=rng.uniform(-3,3,size=K); c=rng.exponential(size=K)
        for s in (.02,.1,.3):
            for eps in (1e-3,1e-1):
                x=np.linspace(-(1-s),(1-s),8001); dx=x[1]-x[0]
                Z=abs(zeta(np.array([0.]),np.array([1.]),a,c,m))[0]
                bot=np.log(abs(zeta(x,np.full_like(x,s),a,c,m)+eps*Z)/Z)
                zt=zeta(x,1-abs(x),a,c,m)+eps*Z
                top=np.log(abs(zt)/Z)+np.sign(x)*np.angle(zt)   # X_t - gamma' X_x, gamma'=-sgn x
                d=(bot-top); D=((d[1:]+d[:-1])/2).sum()*dx
                mn=min(mn,D); bad+=D<-1e-3
print("flux(bottom)-flux(top), minimum over tests (should be >=0):",mn,"violations:",bad)
# kernel signs in Section 6: K_1^{(i)} at x=c+eps v, y_l=c -> eps*kappa ; at x=c, y_l=c+eps_l v -> -eps_i*kappa
for m in (2,3):
    l=1.; kap=(1/4)*(np.sqrt(m)/4)**(-m-1)
    for eps in (1,-1):
        z=np.full(m,eps*l/4); assert np.isclose(z[0]*np.linalg.norm(z)**(-m-1),eps*kap)
    for e in itertools.product((1,-1),repeat=m):
        z=-np.array(e)*l/4
        for i in range(m): assert np.isclose(z[i]*np.linalg.norm(z)**(-m-1),-e[i]*kap)
print("kernel signs ok")
