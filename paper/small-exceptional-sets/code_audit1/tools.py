# Curated by Paata Ivanisvili
# Numerical attempts to refute Lemma 2.1, Cor 2.2, Lemma 2.3 (kernel k_R), Lemma 2.5, (2.7), (3.2).
import numpy as np, math
rng=np.random.default_rng(1)
# --- kernel k_R (R=1): k(v)=1/(pi) \iint_{disc} P_{|y|}(v-x) dx dy
def kR(v, nr=400, nt=720):
    rr=(np.arange(nr)+.5)/nr; th=(np.arange(nt)+.5)/nt*2*np.pi
    X=np.outer(rr,np.cos(th)); Y=np.abs(np.outer(rr,np.sin(th)))
    w=np.outer(rr,np.ones(nt))*(1/nr)*(2*np.pi/nt)/np.pi
    return float(np.sum(w*Y/(np.pi*(Y**2+(v-X)**2))))
vs=np.concatenate([np.linspace(0,2,21),np.linspace(2.05,40,80)])
kv=np.array([kR(v) for v in vs])
print('max k_1 =',kv.max(),' (claim <=1, 2/pi=%.4f)'%(2/np.pi))
print('max v^2 k_1(v), v>=2:',(vs[vs>=2]**2*kv[vs>=2]).max(),'(claim <=1)')
# integral of k_1 |v|^{1/2}, exact by Fubini
g=np.linspace(-1,1,1);
def integ(f,a,b,n=4000):
    x=a*(b/a)**((np.arange(n)+.5)/n); dx=x*math.log(b/a)/n; return sum(f(t)*d for t,d in zip(x,dx))
I=2*(integ(lambda t:kR(t,120,240)*t**.5,1e-4,1e4,1500)); print('int k_1|v|^1/2 ~',I,'(claim <=5; paper bound 3*sqrt2=4.243)')
print('int_{|v|>8} k_1 ~',2*integ(lambda t:kR(t,120,240),8,1e5,1200),'(claim<=1/4)')
# --- Lemma 2.5
def b(v):
    v=np.asarray(v,float); out=np.ones_like(v)
    for i in range(1,4000):
        a=1/(8*i*i); out*=np.sinc(a*v/np.pi)
    return out
kappa=0.9; H=2**18/kappa**2
worst=-1e9
for M in [1,1.3,1.99,2,2.5,7.2,30.7]:
    m=int(math.floor(M)); v=np.concatenate([np.linspace(0,3000,3001),np.logspace(3.5,8,1500)])
    bM=(m+1-M)*b(v/m)**m+(M-m)*b(v/(m+1))**(m+1)
    lhs=np.log(np.abs(bM)+1e-300); rhs=kappa*M/16-np.sqrt(M*v/H)
    worst=max(worst,(lhs-rhs).max())
print('Lemma 2.5: max(log|b_M| - bound) =',worst,'(claim <=0)')
# --- Lemma 2.1 / Cor 2.2 : best constant for random and confluent frequencies: |f(0)|^2 <= C ||f||_{L2(a,a+1)}^2, C = e^* G^{-1} e
import itertools
from mpmath import mp, mpf, matrix, lu_solve, exp as mexp, log as mlog, sqrt as msqrt
mp.dps=60
def bestC(om,a):
    n=len(om); G=matrix(n,n)
    for i in range(n):
        for j in range(n):
            d=om[j]-om[i]
            G[i,j]=mpf(1) if d==0 else (mexp(1j*d*(a+1))-mexp(1j*d*a))/(1j*d)
    e=matrix(n,1)
    for i in range(n): e[i]=1
    s=lu_solve(G,e); return msqrt(abs(sum(s[i] for i in range(n))))
A=2; gam=2*math.log(2*A)+4; Cs=2*math.sqrt(gam)
w=0
for n in [1,2,3,5,8]:
    for a in [0,0.01,0.1,1,3]:
        for tr in range(6):
            sc=[0.05,0.3,1,3,10,50][tr]
            om=[mpf(float(x)) for x in np.sort(rng.uniform(0,sc,n))*1.0]
            c=bestC(om,mpf(a)); bd=Cs*n**1.5*math.exp(Cs*n*math.sqrt(a)) if n*math.sqrt(a)*Cs<700 else float('inf')
            w=max(w,float(c)/bd)
print('Lemma 2.1: max best-constant/bound (A=2) =',w,'(claim <=1)')
w=0
for n in [2,4,8]:
    for tr in range(5):
        om=[mpf(float(x)) for x in rng.uniform(0,[0.05,1,5,20,80][tr],n)]
        w=max(w,float(bestC(om,mpf(0)))/(2*Cs*n**1.5)); 
print('Cor 2.2 (value at the end point): max ratio =',w)
