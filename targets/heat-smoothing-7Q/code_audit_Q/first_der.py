# Curated by Paata Ivanisvili
# check of -b'(0+) = 2q E theta + q(1+L) Lam E|grad log g|^2 , Lam = sum_j lambda^j (q-r^j), (density g^q) against finite differences of log F
import sys; sys.argv=['x','4']; exec(open('props12.py').read().split('if __name__')[0])
for (n,m,r,N,lam) in ((1,1,1.7,60,1.3),(1,2,1.6,44,2.5),(2,1,1.75,22,3.0)):
    D=4 if n==1 else 3; L=1.7; rho=[(1+L)*lam**j for j in range(m+1)]; q=r**(m+1); t1,T1=.1,.4
    c={k:rng.normal(size=2)/sqrt(np.prod([factorial(i) for i in k])) for k in itertools.product(range(D+1),repeat=n) if 1<=sum(k)<=D}
    f=Poly(c,n); h=4e-4; v=[run(f,n,D,m,r,rho,L,t1,T1,k*h,N,False) for k in range(5)]
    fdv=(-25/12*v[0]+4*v[1]-3*v[2]+4/3*v[3]-1/4*v[4])/h
    g,G,N2=setup(f,n,D,t1,T1); X,w=grid(N*(3 if n==1 else 2),n); gg=g.ev(X)[...,0]; dg=np.stack([g.ev(X,(i,))[...,0] for i in range(n)],-1); th=G.ev(X)[...,0]/gg
    P=w*gg**q; P/=P.sum(); Lam=sum(lam**j*(q-r**j) for j in range(m+1))
    print(n,m,"-b'(0+) fd",-fdv,"formula",2*q*(P @ th)+q*(1+L)*Lam*(P @ ((dg**2).sum(-1)/gg**2)), " |grad log g|^2<=4 theta:",bool(np.all((dg**2).sum(-1)/gg**2<=4*th+1e-9)))
