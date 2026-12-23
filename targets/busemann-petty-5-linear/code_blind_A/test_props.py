# Tests of Propositions 2 and 3 (floating point, evidence only).
import numpy as np
from scipy.spatial import ConvexHull
from scipy.special import eval_gegenbauer
rng=np.random.default_rng(1)
# Proposition 2: random convex polytopes with 0 inside, NOT symmetric; spherical gradients by central differences (independent of the formulas of the proof)
worst=1e9; eq=0; tot=0
for n in (2,3,4,5):
    for rep in range(25):
        V=rng.normal(size=(int(rng.integers(n+3,40)),n)); V-=V.mean(0)*rng.uniform(0,1); H=ConvexHull(V); N=H.equations[:,:-1]; b=-H.equations[:,-1]
        if b.min()<=1e-2: continue
        h=lambda u:(V@u).max(); rho=lambda u:1/((N@u)/b).max()
        for k in range(200):
            u=rng.normal(size=n); u/=np.linalg.norm(u); T=np.linalg.svd(u[None])[2][1:]; e=1e-6; f=lambda F:np.array([(F(np.cos(e)*u+np.sin(e)*t)-F(np.cos(e)*u-np.sin(e)*t))/(2*e) for t in T])
            s=np.sort(V@u)[::-1]; r=np.sort((N@u)/b)[::-1]
            if s[0]-s[1]<1e-4 or r[0]-r[1]<1e-4: continue            # too close to a point where h or rho is not differentiable
            d=f(h)@f(rho)-rho(u)*(h(u)-rho(u)); worst=min(worst,d); tot+=1; eq+=abs(d)<1e-7
print('Proposition 2:',tot,'points; smallest value of <grad h,grad rho>-rho(h-rho):',worst,'; equality (up to 1e-7) at',eq,'points')
# Proposition 3 for ellipsoids of revolution (they satisfy (1)): both forms of the left side
x,w=np.polynomial.legendre.leggauss(400)
for n in (3,4,5,8,12):
    W=w*(1-x*x)**((n-3)/2); W/=W.sum(); al=(n-2)/2
    for z in (.6,1.5,2.5):                                            # half-axes 1,...,1,z
        rho=1/np.sqrt((1-x*x)+x*x/z**2); h=np.sqrt((1-x*x)+z*z*x*x); q=rho**(n-1); S=0; a=np.zeros_like(x)
        for l in range(0,140,2):
            P=eval_gegenbauer(l,al,x)/eval_gegenbauer(l,al,1.); nu=np.prod([-(k-1)/(n+k-3) for k in range(2,l+1,2)]) if l else 1.; c=(W@(q*P))/(W@(P*P)); a+=nu*c*P; S+=l*(l+n-2)*nu*c*c*(W@(P*P))
        dl=(n-1)*(W@(a*q*(1-rho/h))); print(f'n={n} z={z}: h*a constant up to {np.ptp(h*a)/np.mean(h*a):.1e}; sum {S:.6g}, second term {dl:.6g}, total {S+dl:.6g} <= 0:',S+dl<=1e-9)
