# Test of the step in Section 10.2: |f| close to b in l^2, K replaced by 1+delta.  Evidence only.
import numpy as np, math
rng=np.random.default_rng(3); mn=np.inf
for it in range(200000):
    m=rng.integers(1,8); cx=it%2; de=10**rng.uniform(-2,0); al=10**rng.uniform(-1.5,0,m); B=rng.random(m)<.6
    if not B.any(): continue
    ph=lambda: np.exp(2j*np.pi*rng.random(m)) if cx else rng.choice([-1.,1.],m)
    w=(al[B]**2).sum(); T=(1+de)*al; x=np.where(B,al*(1-10**rng.uniform(-6,0,m)),al*10**rng.uniform(-1,1,m))*ph()
    e=rng.normal(size=m); e*=de/math.sqrt(18)/np.linalg.norm(e); b=np.where(B,al,0)/math.sqrt(w); f=np.maximum(b+e,0)*np.where(b+e>0,1,0)*ph()
    h=3*math.sqrt(w)*f; D=lambda y:(np.maximum(T-np.abs(y),0)**2).sum()
    mn=min(mn,(D(x)-(D(x+h)+D(x-h))/2)/(de**2*w/2))
print('200000 random configurations: min of mean gain/(delta^2 w/2) = %.4f (>= 1 is proved)'%mn)
