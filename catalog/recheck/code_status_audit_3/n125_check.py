# Curated by Paata Ivanisvili
# own test of constructor_A.md (N125): Lemma 2.1 (identity), Lemma 2.3, Lemma 2.4 and the final constants
import mpmath as mp, random, math
mp.mp.dps=60
random.seed(3)
# Lemma 2.4
w=0
for n in list(range(1,40))+[100,400,1000]:
    for q in (0,1,2,5,20,60):
        for be in (1/60,1/20,1/(2*math.e)):
            N=n+q; s=mp.mpf(0)
            for k in range(n): s+=(n-k)*mp.mpf(be*n)**(N-k)*mp.factorial(k)/mp.factorial(N)
            w=max(w,s/(4*mp.e*mp.mpf(be)**(q+1)))
print('Lemma 2.4, largest quotient left/right:',mp.nstr(w,6))
# Lemma 2.1: h(w)=p[z_1..z_N,w]=sum F_k(w)p^{(k)}(0), tested on p=e^{mu z}, mu a root (this is the content, by linearity), F_w by Lagrange interpolation of G_w(x)=(e^{x.})[z_1..z_N,w]
def dd(f,nodes):
    t=[f(z) for z in nodes]
    for i in range(1,len(nodes)): t=[(t[j+1]-t[j])/(nodes[j+i]-nodes[j]) for j in range(len(t)-1)]
    return t[0]
def cdisc(r): 
    while True:
        a,b=random.uniform(-1,1),random.uniform(-1,1)
        if a*a+b*b<=1: return mp.mpc(a*r,b*r)
err=0; smax=0
for (n,q,r) in ((5,2,.7),(8,0,.3),(10,3,1.0)):
    N=n+q; mu=[cdisc(1) for _ in range(n)]; z=[cdisc(r) for _ in range(N)]; ww=cdisc(2)
    G=[dd(lambda t,m=m:mp.exp(m*t),z+[ww]) for m in mu]
    V=mp.matrix(n,n)
    for i in range(n):
        for k in range(n): V[i,k]=mu[i]**k
    F=mp.lu_solve(V,mp.matrix(G))
    c=[cdisc(1) for _ in range(n)]
    p=lambda t:sum(c[i]*mp.exp(mu[i]*t) for i in range(n))
    lhs=dd(p,z+[ww]); rhs=sum(F[k]*sum(c[i]*mu[i]**k for i in range(n)) for k in range(n))
    err=max(err,abs(lhs-rhs)/abs(lhs))
print('Lemma 2.1, relative error:',mp.nstr(err,3))
# Lemma 2.3 by exact formula for the mean of exp over the simplex: N! * divided difference of exp at b_0..b_N
q=0
for _ in range(200):
    N=random.randint(2,12); b=[mp.mpf(random.uniform(-N/2,N/2)) for _ in range(N+1)]
    m=mp.factorial(N)*dd(mp.exp,b); R=mp.mpf(1)
    for x in b: R/=1-x/(N+1)
    q=max(q,m/R)
print('Lemma 2.3, largest quotient left/right:',mp.nstr(q,6))
# constants
print('0.182 e^0.02 e^(721/450) =',0.182*math.exp(.02+721/450),' 4e/60 =',4*math.e/60,' log60-1/4 =',math.log(60)-.25,' 64e^4 =',64*math.e**4,' slope Step 2:',.25+1/16+1/3000+.5-1.5)
