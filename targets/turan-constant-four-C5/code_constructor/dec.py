# Curated by Paata Ivanisvili
# closing the FIRST gap: K_{Lambda,E}(0,0) grows if the first component [a1,b1] moves to the right iff |k(a1)| >= |k(b1)|, k = K(.,0).
# Short first component: criterion = |k_{E+}| decreasing on [0, min E+]. Threshold s_1(delta,m) for E+ = [1-delta,1] (first s for which |k| is not decreasing).
import numpy as np, flint, sys
from flint import acb, acb_mat, arb
def gram(lam,E):
    n=len(lam); G=acb_mat(n,n)
    for i in range(n):
        for j in range(n):
            d=arb(float(lam[j]))-arb(float(lam[i]))
            if i==j: G[i,j]=acb(sum((arb(b)-arb(a) for a,b in E),arb(0)))
            else: G[i,j]=sum((((acb(0,1)*d*arb(b)).exp()-(acb(0,1)*d*arb(a)).exp())/(acb(0,1)*d) for a,b in E),acb(0))
    return G
def dec(lam,E,xs):
    n=len(lam); one=acb_mat([[1]]*n); c=gram(lam,E).inv()*one           # k(x) = sum conj/ordering: G[i,j] = int e^{i(l_j-l_i)x}; p = sum c_j e^{i l_j x}, G c = 1
    v=[]
    for x in xs:
        x=arb(repr(float(x))); q=sum((c[j,0]*(acb(0,1)*acb(arb(lam[j])*x)).exp() for j in range(n)),acb(0)); v.append(float(abs(q).log()))
    return np.array(v)
def lists2(m):
    n=m+1; e=1e-4; j=np.arange(n); h=n//2
    yield "two atoms", np.where(j<h,0,1)+e*j/n
    a=max(1,n//4); yield "atoms 1:3", np.where(j<a,0,1)+e*j/n
    yield "progression", j/m
    q=n//3; yield "three atoms", np.where(j<q,0,np.where(j<n-q,.5,1))+e*j/n
if __name__=="__main__":
    m=int(sys.argv[1]); flint.ctx.prec=int(sys.argv[2])
    for nm,l in lists2(m):
        out=[]
        for d in (.02,.05,.1,.2,.3,.5,.7):
            xs=np.linspace(0,1-d,41); s1=None
            for s in np.arange(.8,6.3,.2):
                v=dec((l-l[0])/(l[-1]-l[0])*s*m,[(1-d,1.)],xs)
                if np.max(np.diff(v))>0: s1=s; break
            out.append("%.2f: %s"%(d,"%.1f"%s1 if s1 else ">6"))
        print("m=%d %s: s_1(delta): %s"%(m,nm," | ".join(out)),flush=True)
