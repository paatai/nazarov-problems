# Curated by Paata Ivanisvili
# Sanity checks: key lemma, Proposition 2.1, Theorem D (random examples; not used in any proof)
import numpy as np, math
rng=np.random.default_rng(1)
def key():
    worst=9
    for _ in range(300):
        m=rng.integers(1,5); pts=np.sort(rng.random(2*m)); a,b=pts[::2],pts[1::2]; d=(b-a).sum()
        N=rng.integers(1,7); c=rng.normal()*rng.choice([0,1,10,100])
        z=rng.random(N)*1.4-.2+ (1j*rng.normal(size=N)*rng.choice([0,.01,.3]))
        # integrate: x=mid+half*cos(th) on each interval
        n=4000; th=(np.arange(n)+.5)*np.pi/n; s=0; mass=0
        for i in range(m):
            x=(a[i]+b[i])/2+(b[i]-a[i])/2*np.cos(th)
            T=np.ones(n)
            for k in range(m): T=T*(x-a[k])/(x-b[k])
            G=(T+1)/(T-1); w=2/(np.pi*d*np.sqrt(np.maximum(1-G*G,1e-300)))*(b[i]-a[i])/2*np.sin(th)*np.pi/n
            q=(1/(x[:,None]-z[None,:])).sum(1); s+=(np.log(abs(q-c))*w).sum(); mass+=w.sum()
        worst=min(worst,math.log(4*N/d+2*abs(c))-s); assert abs(mass-1)<1e-3
    print("key lemma: min(rhs-lhs) =",worst)
def prop21():
    worst=0
    for _ in range(400):
        k=rng.integers(2,5); deg=k-1+rng.integers(0,4)
        F=[np.poly1d(rng.normal(size=deg+1)+1j*rng.normal(size=deg+1)) for _ in range(k)]
        # Wronskian polynomial
        from itertools import permutations
        W=np.poly1d([0])
        for p in permutations(range(k)):
            sg=np.linalg.det(np.eye(k)[list(p)]); t=np.poly1d([sg])
            for i in range(k): t=t*(F[p[i]].deriv(i) if i else F[p[i]])
            W=W+t
        co=W.coeffs; kap=co[0]; tau=np.roots(co)
        x=rng.normal(size=k)+1j*rng.normal(size=k)
        D=np.linalg.det(np.array([[f(xx) for xx in x] for f in F]))
        V=np.prod([x[j]-x[i] for i in range(k) for j in range(i+1,k)])
        fac=np.prod([math.factorial(i) for i in range(k)])
        rhs=abs(kap)*abs(V)/fac*np.prod([max(abs(x-t)) for t in tau])
        worst=max(worst,abs(D)/rhs)
    print("Prop 2.1: max(lhs/rhs) =",worst)
key(); prop21()
