# Curated by Paata Ivanisvili
# Test of formulas of Section 12: (12.1), (12.3), Proposition 12.5. Evidence only.
import mpmath as mp, random
mp.mp.dps=40; random.seed(4)
def L(f,x,lams):   # product of (d/dx - i lam) on f given as list of (coef, freq) exponentials
    return sum(c*mp.fprod([1j*(w-l) for l in lams])*mp.expj(w*x) for c,w in f)
# (12.1) on exponentials f=e^{iwx} (span dense enough: identity of operators of order 2N)
def A(M,kap,g): return lambda x: 4*mp.cos(x/2)**2*(mp.diff(g,x,2)+kap**2*g(x))-M*(M-1)*g(x)
err=0
for N in (1,2):
    for _ in range(3):
        kap=mp.mpf(random.uniform(.05,.45)); w=mp.mpf(random.uniform(-3,3)); x=mp.mpf(random.uniform(-2,2))
        g=lambda y,N=N,w=w: mp.expj(w*y)/mp.cos(y/2)**(N-1)
        for M in range(N,0,-1): g=A(M,kap,g)
        rhs=g(x)/4**N/mp.cos(x/2)**(N+1); lams=[s*kap+j-mp.mpf(N-1)/2 for s in (1,-1) for j in range(N)]
        err=max(err,abs(L([(1,w)],x,lams)-rhs)/(1+abs(rhs)))
print('(12.1): error',mp.nstr(err,3))
# Proposition 12.5 with random points
worst=10
for _ in range(400):
    n=random.randint(2,7); e=mp.mpf(random.uniform(.02,.98)); lam=sorted([mp.mpf(j) for j in range((n+1)//2)]+[j+e for j in range(n//2)])
    y=[mp.mpf(random.uniform(-2,2)) for _ in range(n)]; t=[random.randint(0,1) for _ in range(n)]
    a=mp.matrix(n,n); b=mp.matrix(n,n)
    for i in range(n):
        for j in range(n): b[i,j]=mp.exp(-lam[j]*y[i]); a[i,j]=b[i,j]*mp.expj(2*mp.pi*lam[j]*t[i])
    worst=min(worst,abs(mp.det(a))/abs(mp.det(b)))
print('Prop. 12.5: smallest quotient',mp.nstr(worst,12))
# (12.3), simple nodes
err=0
for _ in range(6):
    n=random.randint(2,6); e=mp.mpf(random.uniform(.1,.9)); r=[mp.mpf(random.uniform(.2,4)) for _ in range(n)]; F=[mp.mpf(random.uniform(-1,1)) for _ in range(n-1)]
    lhs=sum(ri**e*mp.polyval(F,ri)/mp.fprod([ri-s for s in r if s!=ri]) for ri in r)
    rhs=(-1)**n*mp.sin(mp.pi*e)/mp.pi*mp.quad(lambda t:t**e*mp.polyval(F,-t)/mp.fprod([t+s for s in r]),[0,1,10,mp.inf])
    err=max(err,abs(lhs-rhs))
print('(12.3): error',mp.nstr(err,3))
