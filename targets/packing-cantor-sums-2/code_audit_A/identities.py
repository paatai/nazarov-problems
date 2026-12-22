# exact/numerical checks of small identities used in constructor_A.md
from fractions import Fraction as Fr
import itertools, math, random
random.seed(3)
def digits(n): return itertools.product((0,1),repeat=n)
bad=0
for _ in range(20):
    a=Fr(random.randint(5,49),100); b=Fr(random.randint(5,49),100); lam=Fr(random.randint(1,500),100)
    n,m=random.randint(0,3),random.randint(0,3); lN=lam*b**m/a**n
    x=lambda u:(1-a)*sum(d*a**i for i,d in enumerate(u)); y=lambda v:(1-b)*sum(d*b**i for i,d in enumerate(v))
    phi=lambda u,v,z:a**n*z+x(u)+lam*y(v)
    for u in digits(n):
        for v in digits(m):
            z=Fr(random.randint(-5,5),7)
            for i in (0,1): bad+= phi(u,v,a*z+i*(1-a))!=a**(n+1)*z+x(u+(i,))+lam*y(v)
            bad+= phi(u,v,z+lN*(1-b))!=a**n*z+x(u)+lam*y(v+(1,))
print("composition identities of Lemma 2.2, failures:",bad)
# constants: Lemma 1.1, Lemma 2.1
w=0
for _ in range(10000):
    a,b=random.uniform(.01,.499),random.uniform(.01,.499); lam=10**random.uniform(-3,3); da,db=math.log(2)/math.log(1/a),math.log(2)/math.log(1/b); s=da+db
    r=min(1,2*lam)*10**random.uniform(-6,0); n=0
    while a**n>r/2: n+=1
    k=0
    while b**k>r/(2*lam): k+=1
    q=2.0**(-n-k)/((2*r)**s/(4**(1+s)*lam**db)); w=max(w,1/q)
print("Lemma 1.1: max of (claimed lower bound)/(2^{-n-k}) =",round(w,6),"(must be <= 1)")
# Lemma 5.1: number of admissible k versus 1+Lambda|J|, and the sum over k
import numpy as np
for (b1,b2) in ((.1,.2),(.05,.45)):
    c1=1-2*b2; m=math.ceil(4/c1); C3=3/(2*c1); R=0; R2=0
    for _ in range(200000):
        L=10**random.uniform(-2,4); h=(b2-b1)*10**random.uniform(-6,0); lo=random.uniform(b1,b2-h); hi=lo+h
        kmin=max(m,math.ceil((L-math.log(C3))/math.log(1/lo))); kmax=math.floor((L+math.log(2))/math.log(1/hi)); N=max(0,kmax-kmin+1)
        R=max(R,N/(1+L*h)); 
        if N: R2=max(R2,N/kmin/((1+L*h)/(1+L)))
    print("I=[%g,%g] m=%d: max #k/(1+Lambda|J|)=%.2f, max (sum 1/(m+k))/((1+Lambda|J|)/(1+Lambda)) <= %.2f"%(b1,b2,m,R,R2))
# version B, Theorem 3: identities (3.2), exact monotonicity of truncated normalised masses, and c*(lambda a^i b^j) = c*(lambda)
bad=bad2=0
for _ in range(12):
    a=Fr(random.randint(5,49),100); b=Fr(random.randint(5,49),100); lam=Fr(random.randint(20,300),100); N=5
    om=[random.randint(0,1) for _ in range(N+2)]; op=[random.randint(0,1) for _ in range(N+2)]
    X=lambda n:(1-a)*sum(d*a**i for i,d in enumerate(om[n:])); Y=lambda m:(1-b)*sum(d*b**i for i,d in enumerate(op[m:]))
    L=lambda n,m:lam*b**m/a**n; z=lambda n,m:X(n)+L(n,m)*Y(m)
    for n in range(3):
        for m in range(3):
            bad+= z(n,m)!=a*z(n+1,m)+om[n]*(1-a); bad+= z(n,m)!=z(n,m+1)+op[m]*L(n,m)*(1-b)
    at=lambda l,p,q:[(1-a)*sum(d*a**i for i,d in enumerate(u))+l*(1-b)*sum(d*b**i for i,d in enumerate(v)) for u in digits(p) for v in digits(q)]
    m1=at(lam,N,N); ma=at(lam/a,N-1,N); mb=at(lam*b,N,N-1)
    for _ in range(40):
        r=Fr(random.randint(1,300),1000); c=Fr(random.randint(0,1000),500); i=random.randint(0,1); C=lambda M,x,rr:sum(abs(t-x)<=rr for t in M)
        # nu^lam(B(f_i c, r)) >= (1/2) nu^{lam/a}(B(c, r/a)) and nu^lam(B(c+i lam(1-b), r)) >= (1/2) nu^{lam b}(B(c, r)), in numbers of atoms
        bad2+= C(m1,a*c+i*(1-a),r)<C(ma,c,r/a); bad2+= C(m1,c+i*lam*(1-b),r)<C(mb,c,r)
print("identities (3.2), failures:",bad,"; monotonicity of truncated masses, failures:",bad2)
