"""Floating-point maximum over x of m(x) = x g_{d,k}'(x)/g_{d,k}(x) (Section 2.6 (ii) and Section 8; information only)."""
import numpy as np
def law(m,k,x):
    p=np.zeros(k+1); p[0]=1
    for _ in range(m):
        q=np.zeros(k+1)
        for r in range(k+1):
            q[r]+=p[r]*(x+(1-x)*r/k)
            if r<k: q[r+1]+=p[r]*(1-x)*(k-r)/k
        p=q
    return p
for d,k in ((4,3),(6,4),(5,4),(5,3),(6,3),(3,3)):
    xs=np.linspace(0.001,1,4000); m=[]
    for x in xs:
        g=law(d-1,k,x)[:k-1].sum(); m.append(x*(d-1)*2/k*law(d-2,k,x)[k-2]/g)
    m=np.array(m); i=m.argmax(); x=xs[i]; g=law(d-1,k,x)[:k-1].sum()
    print(d,k,"max m = %.4f at x=%.3f, t=%.4f"%(m[i],x,1-x/g))
