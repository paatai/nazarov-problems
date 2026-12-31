# Curated by Paata Ivanisvili : interval bound for THREE blocks against 40-digit values (period equations, tanh-sinh), incl. very small gaps
import ctypes,random
from mpmath import mp,mpf,quad,sqrt,sin,pi,matrix,lu_solve,polyroots,asin
mp.dps=40; A=ctypes.CDLL('./libilev.so').ilev; A.restype=ctypes.c_double
def levels(L,G):
    n=len(L); a=[];b=[];x=mpf(0)
    for i in range(n): a.append(x); x+=L[i]; b.append(x); x+=G[i] if i<n-1 else 0
    def per(i,f,hi=None):
        w=b[i]-a[i]; g=lambda t:(lambda X:f(X)*2/sqrt(abs(mp.fprod((X-a[j])*(X-b[j]) for j in range(n) if j!=i))))(a[i]+w*sin(t)**2)
        T=pi/2 if hi is None else asin(sqrt((hi-a[i])/w)); pts=[mpf(0)]+[T/4**k for k in range(18,0,-1)]+[T/2]+[T-T/4**k for k in range(1,19)]+[T]; return quad(g,sorted(set(pts)))
    M=matrix(n,n);B=matrix(n,1)
    for i in range(n):
        for k in range(n): M[i,k]=per(i,lambda X,k=k:X**k)
        B[i]=-per(i,lambda X:X**n)
    c=lu_solve(M,B); r=[z.real for z in polyroots([1]+[c[k] for k in range(n-1,-1,-1)],maxsteps=200,extraprec=200)]; P=lambda X:X**n+sum(c[k]*X**k for k in range(n)); out=[]
    for i in range(n): z=[t for t in r if a[i]<t<b[i]]; assert len(z)==1; out.append(2*abs(per(i,P,z[0])))
    return out
random.seed(4); mx=-1;mn=9
for c in range(14):
    L=[mpf(10)**(-3*random.random()) for _ in range(3)]; s=sum(L); L=[mpf(float(x/s)) for x in L]; G=[mpf(float(mpf(10)**(-7*random.random()))) for _ in range(2)]; e=levels(L,G)
    for i in range(3):
        u=A(3,(ctypes.c_double*3)(*map(float,L)),(ctypes.c_double*2)(*map(float,G)),i); d=float((mpf(u)-e[i])/e[i]); mx=max(mx,d);mn=min(mn,d)
print('three blocks, 14 random sets (gaps down to 1e-7), 42 levels: (upper bound-exact)/exact between %.2e and %.2e'%(mn,mx))
