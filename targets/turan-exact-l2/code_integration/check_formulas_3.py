# Curated by Paata Ivanisvili
# Further sanity checks: Remark 5.3 (exact value for the extremal problem of Denisov, comparison with his bound (8)), Remark 5.4 (limit of the discrete constant), arcs of the circle (Section 1.6).
import random
from mpmath import mp, mpf, mpc, matrix, lu_solve, exp, pi, cos, legendre, quad
mp.dps=40
random.seed(5)
def kminus(n,N):
    s=mpf(0)
    for k in range(n):
        u=mpf(1); d=mpf(1)
        for i in range(1,k+1): u*=(N-i)
        for i in range(0,k+1): d*=(N+i)
        s+=(2*k+1)*u/d
    return s
def E2(z,M):  # 2 pi * sup |sum b|^2/sum_{k=0}^M|S_k|^2
    n=len(z); G=matrix(n,n)
    for i in range(n):
        for j in range(n): G[i,j]=sum((z[i]*mp.conj(z[j]))**k for k in range(M+1))
    x=lu_solve(G,matrix([1]*n)); return 2*pi*mp.re(sum(x[j] for j in range(n)))
for n,M in [(2,3),(3,5),(4,9),(5,20)]:
    sup=2*pi*kminus(n,M+1)
    r=max(E2([exp(mpc(0,random.uniform(-3.14,3.14))) for _ in range(n)],M)/sup for _ in range(60))
    c=E2([exp(mpc(0,mpf(j)/10**4)) for j in range(n)],M)/sup
    den=2*pi*(cos(pi*n/(2*mpf(M+n)))**(-2*(M+n))-1)
    print(n,M,"random max/sup",mp.nstr(r,8),"clustered/sup",mp.nstr(c,12),"Denisov (8)/sup",mp.nstr(den/sup,8))
n=3
for M in (10**3,10**5): print("ratio of bound (8) to exact, n=3, M=",M,mp.nstr(2*pi*(cos(pi*n/(2*mpf(M+n)))**(-2*(M+n))-1)/(2*pi*kminus(n,M+1)),8)," pi^2/4=",mp.nstr(pi**2/4,8))
# limit kappa°/eta -> kappa
def poly(n,m,N):
    G=matrix(n,n)
    for i in range(n):
        for j in range(n): G[i,j]=sum((mpf(k)/N)**(i+j) for k in range(m+1,m+N+1))
    return lu_solve(G,matrix([1]+[0]*(n-1)))[0]
def kappa(n,a,b):
    R=(b+a)/(b-a); return sum((2*k+1)*legendre(k,R)**2 for k in range(n))/(b-a)
for N in (50,400,3200):
    a=mpf('0.37'); b=a+1; eta=mpf(1)/N; m=int(a/eta)
    print("N",N,"kappa_disc/eta / kappa",mp.nstr(poly(4,m,N)/eta/kappa(4,a,b),10))
# arcs: max|g|<= (2(1+L)/L)^{n-1} max_J|g|
w=0
for tr in range(300):
    n=random.randint(2,5); L=random.uniform(0.05,0.9); ms=random.sample(range(-12,13),n); c=[complex(random.gauss(0,1),random.gauss(0,1)) for _ in range(n)]
    import cmath
    g=lambda t: abs(sum(ci*cmath.exp(2j*cmath.pi*mi*t) for ci,mi in zip(c,ms)))
    M1=max(g(k/600) for k in range(600)); M2=max(g(L*k/300) for k in range(301))
    w=max(w,M1/M2/((2*(1+L)/L)**(n-1)))
print("arcs: max ratio",w)
