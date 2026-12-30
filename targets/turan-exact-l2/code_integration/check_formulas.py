# Curated by Paata Ivanisvili
# Sanity checks of formulas as they are printed in paper/turan-exact-l2 (evidence only, no proof depends on them).
import random
from mpmath import mp, mpf, mpc, matrix, legendre, binomial, factorial, quad, exp, pi, inf, cholesky, eigsy, lu_solve, sqrt, sin, cos
mp.dps = 50
random.seed(12)

def kappa(n,a,b):
    R=(b+a)/(b-a)
    return sum((2*k+1)*legendre(k,R)**2 for k in range(n))/(b-a)

def cint(z,a,b):            # int_a^b e^{zt}dt
    return (b-a) if abs(z)<mpf(10)**(-40) else (exp(z*b)-exp(z*a))/z

def best(lams,a,b):         # sup |p(0)|^2/int|p|^2 over span e^{i lam t}, distinct lam
    n=len(lams)
    G=matrix(n,n)
    for j in range(n):
        for k in range(n):
            G[j,k]=cint(mpc(0,1)*lams[j]-mpc(0,1)*mp.conj(lams[k]),a,b)
    one=matrix([1]*n)
    x=lu_solve(G,one)
    return mp.re(sum(x[j] for j in range(n)))

# Theorem 1.1
worst=0
for trial in range(200):
    n=random.randint(1,6); a=mpf(random.choice([0,0,random.random()*2])); b=a+mpf(random.random()*2+0.2)
    cx=random.random()<0.5
    lam=[mpc(random.uniform(-6,6), -random.uniform(0,2) if cx else 0) for _ in range(n)]
    r=best(lam,a,b)/kappa(n,a,b)
    worst=max(worst,r)
print("Thm 1.1 largest ratio (n>=1, single real frequency gives 1):", mp.nstr(worst,15))
worst=0
for trial in range(200):
    n=random.randint(2,6); a=mpf(random.choice([0,random.random()*2])); b=a+mpf(random.random()*2+0.2)
    lam=[mpc(random.uniform(-3,3), 0) for _ in range(n)]
    worst=max(worst,best(lam,a,b)/kappa(n,a,b))
print("Thm 1.1, n>=2, real:", mp.nstr(worst,15))
# interior point: n=2, centre of [-1,1], p=cos(pi t/2)
print("centre, n=2: polynomial value", mp.nstr(sum((k+mpf(1)/2)*legendre(k,0)**2 for k in range(2)),8), " cos(pi t/2):", mp.nstr(1/quad(lambda t: cos(pi*t/2)**2,[-1,1]),8))
# (1.10): sum (2k+1)P_k(2r-1)^2 <= 49/60 (4r)^{2(n-1)}
mx=0
for n in range(2,30):
    for r in [mpf(1),mpf('1.01'),mpf('1.3'),mpf(2),mpf(5),mpf(100),mpf(10)**6]:
        s=sum((2*k+1)*legendre(k,2*r-1)**2 for k in range(n))/(4*r)**(2*(n-1))
        mx=max(mx,s)
print("(1.10) max of sum/(4r)^{2(n-1)}:", mp.nstr(mx,10), " <= 49/60 =", mp.nstr(mpf(49)/60,10))

# Theorem 1.5 with explicit kappa from the discrete Chebyshev polynomials
def tk(k,x,N):              # k! Delta^k [C(x,k)C(x-N,k)]
    return factorial(k)*sum((-1)**(k-j)*binomial(k,j)*binomial(x+j,k)*binomial(x+j-N,k) for j in range(k+1))
def kdisc(n,m,N):
    s=mpf(0)
    for k in range(n):
        h=mpf(N)
        for i in range(1,k+1): h*= (N*N-i*i)
        h/= (2*k+1)
        s+= tk(k,mpf(-m-1),N)**2/h
    return s
def bestdisc(z,m,N):
    n=len(z)
    # S_k=sum b_j z_j^k; maximise |sum b|^2/sum|S_k|^2 ; Gram matrix
    G=matrix(n,n)
    for i in range(n):
        for j in range(n):
            G[i,j]=sum(z[i]**k*mp.conj(z[j])**k for k in range(m+1,m+N+1))
    x=lu_solve(G,matrix([1]*n))
    return mp.re(sum(x[j] for j in range(n)))
# exact polynomial value by Gram matrix of monomials
def polydisc(n,m,N):
    G=matrix(n,n)
    for i in range(n):
        for j in range(n):
            G[i,j]=sum(mpf(k)**(i+j) if (k or i+j) else mpf(1) for k in range(m+1,m+N+1))
    e=matrix([1]+[0]*(n-1))
    return lu_solve(G,e)[0]
dev=0; worst=0
for trial in range(150):
    n=random.randint(1,4); m=random.randint(-1,5); N=n+random.randint(0,5)
    k1=kdisc(n,m,N); k2=polydisc(n,m,N); dev=max(dev,abs(k1/k2-1))
    z=[exp(mpc(0,random.uniform(-3,3)))*(1 if random.random()<0.5 else random.uniform(1,1.6)) for _ in range(n)]
    worst=max(worst,bestdisc(z,m,N)/k1)
print("Thm 1.5: explicit kappa vs Gram, rel. dev.", mp.nstr(dev,3), "; largest ratio", mp.nstr(worst,12))
dev=0
for n in range(1,6):
    for N in range(n,12):
        f=mpf(0)
        for k in range(n):
            u=mpf(1); d=mpf(1)
            for i in range(1,k+1): u*= (N-i)
            for i in range(0,k+1): d*= (N+i)
            f+= (2*k+1)*u/d
        dev=max(dev,abs(f/polydisc(n,-1,N)-1))
print("m=-1 closed form, rel. dev.", mp.nstr(dev,3))
