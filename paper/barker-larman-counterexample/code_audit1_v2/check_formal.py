# Curated by Paata Ivanisvili
# Exact test of Lemma 11.2: trigonometric polynomials as Laurent polynomials in z = e^{i theta} with Gaussian rational
# coefficients, power series in eps, e(t) = t + k t^2 + e3 t^3 + ... with random rational coefficients. No floating point.
from fractions import Fraction as F
import random
class G:                                             # Gaussian rationals
    __slots__=('a','b')
    def __init__(s,a=0,b=0): s.a=F(a); s.b=F(b)
    def __add__(s,o): return G(s.a+o.a,s.b+o.b)
    def __mul__(s,o): return G(s.a*o.a-s.b*o.b,s.a*o.b+s.b*o.a)
    def zero(s): return s.a==0 and s.b==0
    def __eq__(s,o): return s.a==o.a and s.b==o.b
def add(p,q,c=G(1)):
    r=dict(p)
    for k,v in q.items():
        w=r.get(k,G())+c*v
        if w.zero(): r.pop(k,None)
        else: r[k]=w
    return r
def mul(p,q):
    r={}
    for k,v in p.items():
        for l,w in q.items(): r[k+l]=r.get(k+l,G())+v*w
    return {k:v for k,v in r.items() if not v.zero()}
def der(p): return {k:G(0,k)*v for k,v in p.items() if k}
def refl(p): return {-k:v*(G(1) if k%2==0 else G(-1)) for k,v in p.items()}      # theta -> pi - theta
def neg(p): return {-k:v for k,v in p.items()}                                     # theta -> -theta
def ev(p,s): return sum(((v if (k%2==0 or s==1) else G(-1)*v) for k,v in p.items()),G())   # value at 0 (s=1) or pi (s=-1)
sin={1:G(0,F(-1,2)),-1:G(0,F(1,2))}; cos={1:G(F(1,2)),-1:G(F(1,2))}
def smul(A,B,n):
    R=[{} for _ in range(n+1)]
    for i,a in enumerate(A):
        for j,b in enumerate(B):
            if i+j<=n and a and b: R[i+j]=add(R[i+j],mul(a,b))
    return R
def flow(V,n,s):                                     # T_{sV}(theta) - theta up to eps^n
    W=[{k:G(s)*v for k,v in p.items()} for p in V]; term=W; tot=W; f=1
    for j in range(2,n+1):
        term=smul(W,[der(p) for p in term],n); f*=j
        tot=[add(a,b,G(F(1,f))) for a,b in zip(tot,term)]
    return tot
def E(V,n,co):
    a=flow(V,n,1); b=[{k:G(-1)*v for k,v in p.items()} for p in flow(V,n,-1)]; R=[{} for _ in range(n+1)]
    for t,s in ((a,1),(b,-1)):
        P=t
        for j,c in enumerate(co,1):
            if j>1: P=smul(P,t,n)
            R=[add(r,p,G(s*c)) for r,p in zip(R,P)]
    return R
def divsin(p):                                       # p/sin theta, exact division
    p=dict(p); r={}
    while p:
        k=max(p); c=p[k]*G(0,2); r[k-1]=c; p=add(p,mul({k-1:c},sin),G(-1))
        if len(r)>200: raise ValueError('not divisible')
    return r
random.seed(5); M=6
for trial in range(3):
    k=F(random.randint(1,9),random.randint(1,9)); co=[F(1),k]+[F(random.randint(-9,9),random.randint(1,9)) for _ in range(M+1)]
    X=[{},sin]
    for m in range(1,M):
        n=m+2; V=X+[{}]*(n+1-len(X)); R=E(V,n,co)
        assert all(not R[j] for j in (0,1)) and R[2]==mul(sin,cos) and all(not R[j] for j in range(3,m+2)),'lower orders'
        Phi=R[m+2]; assert add(refl(Phi),Phi)=={} and ev(Phi,1).zero() and ev(Phi,-1).zero()
        assert Phi.get(0,G()).zero()
        Psi={j:v*G(0,F(-1,j)) for j,v in Phi.items()}; Psi=add(Psi,{0:G(-1)*ev(Psi,1)}); assert ev(Psi,-1).zero() and refl(Psi)==Psi
        Y={j:G(-1)*v for j,v in divsin(Psi).items()}; assert ev(Y,1).zero() and ev(Y,-1).zero() and refl(Y)==Y
        if m==1: assert Y=={j:G(F(-2,3)*k)*v for j,v in mul(sin,sin).items()}; print('X_2 = -(2k/3) sin^2 for k =',k)
        X.append(Y)
    V=X                                              # V_2 - V_1 = -V(theta) - V(-theta): coefficient of eps^2
    d=add({j:G(-1)*v for j,v in V[2].items()},neg(V[2]),G(-1)); assert d=={j:G(F(4,3)*k)*v for j,v in mul(sin,sin).items()}
    print('trial',trial,'e =',[str(c) for c in co],': X_1..X_%d exist, error O(eps^%d) for V = eps X_1 + ... + eps^%d X_%d; V_2-V_1 = (4k/3) eps^2 sin^2 + O(eps^3)'%(M,M+1,M-1,M-1))
