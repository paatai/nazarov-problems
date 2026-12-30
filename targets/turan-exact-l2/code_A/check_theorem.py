# Curated by Paata Ivanisvili
# Numerical sanity checks (not part of the proofs) for targets/turan-exact-l2/constructor_A.md
# (1) K_{Lambda,[a,b]}(0,0) <= kappa_n(a,b) for real frequencies and for frequencies in the closed lower half plane (with multiplicities)
# (2) the discrete version (power sums |z_j|>=1, m<k<=m+N)
# (3) nondecreasing weights
import numpy as np
from flint import acb, arb, acb_mat, ctx
ctx.prec=400
I=acb(0,1)
def gl(M,cache={}):
    if M not in cache:
        cache[M]=[arb.legendre_p_root(M,k,weight=True) for k in range(M)]
    return cache[M]
def solveK(rows,rhs,w):
    n=len(rows); G=acb_mat(n,n)
    for i in range(n):
        for j in range(n):
            s=acb(0)
            for a,b,ww in zip(rows[i],rows[j],w): s+=a*b.conjugate()*ww
            G[i,j]=s
    x=G.solve(acb_mat(n,1,rhs)); r=acb(0)
    for i in range(n): r+=x[i,0]*rhs[i].conjugate()
    return r.real
def Kint(lam,mult,a,b,weight=None,M=50):
    nodes=gl(M); xs=[(arb(a)+arb(b))/2+(arb(b)-arb(a))/2*x for x,_ in nodes]; ws=[(arb(b)-arb(a))/2*w for _,w in nodes]
    if weight: ws=[w*weight(x) for x,w in zip(xs,ws)]
    rows=[];rhs=[]
    for l,m in zip(lam,mult):
        for k in range(m):
            rows.append([(I*acb(l.real,l.imag)*x).exp()*x**k for x in xs]); rhs.append(acb(1 if k==0 else 0))
    return solveK(rows,rhs,ws)
def Kdisc(z,mult,m0,N):
    rows=[];rhs=[]
    for l,m in zip(z,mult):
        for k in range(m):
            rows.append([acb(l.real,l.imag)**t*acb(t)**k for t in range(m0+1,m0+N+1)]); rhs.append(acb(1 if k==0 else 0))
    return solveK(rows,rhs,[arb(1)]*N)
def kappa(n,a,b):
    R=(arb(a)+arb(b))/(arb(b)-arb(a)); p=[arb(1),R]
    for k in range(1,n): p.append(((2*k+1)*R*p[k]-k*p[k-1])/(k+1))
    return sum((arb(2*k+1)*p[k]**2 for k in range(n)),arb(0))/(arb(b)-arb(a))
if __name__=='__main__':
    rng=np.random.default_rng(5)
    mx={'real':0,'lower half plane':0,'discrete, |z|=1':0,'discrete, |z|>=1':0,'weight t^2':0,'weight 1_{t>c}+0.1':0}
    assert abs(float((Kint([complex(0)],[4],0.3,1.7)/kappa(4,0.3,1.7)).mid())-1)<1e-12
    for tr in range(400):
        nd=int(rng.integers(2,5)); mult=[int(x) for x in rng.integers(1,3,size=nd)]; n=sum(mult)
        a=float(rng.choice([0,0.05,0.5,2,10])); b=a+1
        sc=rng.choice([0.3,1,3,10,30])/(1+a)
        lr=[complex(round(x,5),0) for x in rng.uniform(-1,1,size=nd)*sc]
        lc=[complex(x.real,-abs(round(y,5))) for x,y in zip(lr,rng.uniform(0,1,size=nd)*sc*rng.choice([0.1,1]))]
        mx['real']=max(mx['real'],float((Kint(lr,mult,a,b)/kappa(n,a,b)).mid()))
        mx['lower half plane']=max(mx['lower half plane'],float((Kint(lc,mult,a,b)/kappa(n,a,b)).mid()))
        w=lambda t:t*t
        mx['weight t^2']=max(mx['weight t^2'],float((Kint(lr,mult,a,b,w)/Kint([complex(0)],[n],a,b,w)).mid()))
        m0=int(rng.integers(0,6)); N=n+int(rng.integers(0,8))
        z=[complex(np.exp(1j*x)) for x in rng.uniform(-1,1,size=nd)*rng.choice([0.1,0.5,3.14])]
        z2=[x*float(1+rng.uniform(0,0.5)) for x in z]
        k0=Kdisc([complex(1)],[n],m0,N)
        mx['discrete, |z|=1']=max(mx['discrete, |z|=1'],float((Kdisc(z,mult,m0,N)/k0).mid()))
        mx['discrete, |z|>=1']=max(mx['discrete, |z|>=1'],float((Kdisc(z2,mult,m0,N)/k0).mid()))
    del mx['weight 1_{t>c}+0.1']
    for k,v in mx.items(): print('max ratio to the value for coinciding frequencies, %-20s %.6f'%(k,v))
