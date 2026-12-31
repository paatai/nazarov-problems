# Curated by Paata Ivanisvili
# repeats the worst case of GN_test.py (r=0.3, N=6) with 50 digits
import sys
import numpy as np, math, cmath, random, mpmath as mp
src=open(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'GN_test.py')).read().split('rng=random.Random(4)')[0]; exec(src)
rng=random.Random(4); r=0.3; worst=(0,None)
for it in range(300):
    n=rng.randint(0,6); ps=[(rng.random()**0.4,rng.uniform(-math.pi,math.pi)) for _ in range(n)]; e=cmath.exp(1j*rng.uniform(-3,3))*rng.choice([1,1,rng.random()])
    def F(z,ps=ps,e=e):
        w=z
        for (rho,a) in ps: w=pick(w,rho,a)
        return z*(1/w+e*w)
    v=norm(F,6,r)
    if v>worst[0]: worst=(v,(ps,e))
print('double precision worst',worst[0],'number of maps',len(worst[1][0]),'rho',[round(p[0],3) for p in worst[1][0]])
mp.mp.dps=50
ps,e=worst[1]; e=mp.mpc(e); r=mp.mpf('0.3'); N=6
K=2*N+3
# power series of w=p_n o...o p_1 by exact series arithmetic
def mul(a,b): 
    c=[mp.mpc(0)]*K
    for i,x in enumerate(a):
        if x!=0:
            for j in range(K-i): c[i+j]+=x*b[j]
    return c
def inv(a):
    c=[mp.mpc(0)]*K; c[0]=1/a[0]
    for k in range(1,K): c[k]=-sum(a[i]*c[k-i] for i in range(1,k+1))/a[0]
    return c
def pickseries(rho,a,x0):
    # Taylor series of w(z) about z=x0
    rho=mp.mpf(rho); a=mp.mpf(a); u=mp.expj(a)
    def g(z):
        x=u*z; k=rho*x/(1-x)**2
        if k==0: return mp.mpc(0)
        d=mp.sqrt(4*k+1); w=(2*k+1-d)/(2*k)
        if abs(w)>1: w=(2*k+1+d)/(2*k)
        return w/u
    return g
def comp(z):
    for (rho,a) in ps: z=pickseries(rho,a,0)(z)
    return z
def taylor(fun,x0,R,m,M=512):
    vals=[fun(x0+R*mp.expjpi(mp.mpf(2)*k/M)) for k in range(M)]
    return [sum(vals[k]*mp.expjpi(-mp.mpf(2)*k*j/M) for k in range(M))/M/R**j for j in range(m)]
c=taylor(lambda z: z*(1/comp(z)+e*comp(z)),mp.mpf(0),mp.mpf('0.6'),K)
res=c[0]; c=[x/res for x in c]; a0=c[1]; f0=list(c); f0[1]=mp.mpc(0)
b=taylor(lambda z:(1/comp(z)+e*comp(z))/res-a0,r,mp.mpf('0.12'),3)
pw=[None]; cur=[mp.mpc(1)]+[mp.mpc(0)]*(K-1)
for n in range(1,N+1): cur=mul(cur,f0); pw.append(cur)
MA=mp.zeros(N+3,N)
for n in range(1,N+1):
    d=[mp.mpc(0)]*(n+1); rem=[mp.mpc(0)]*(n+1); rem[n]=mp.mpc(1)
    for k in range(n,0,-1):
        d[k]=rem[k]
        for i in range(1,k+1): rem[i]-=d[k]*pw[k][k-i]
    for l in range(1,N+1): MA[l-1,n-1]=sum(d[k]*pw[k][k+l] for k in range(1,n+1))
    const=sum(d[k]*pw[k][k] for k in range(1,n+1)); val=d1=d2=mp.mpc(0)
    for k in range(1,n+1):
        val+=d[k]*b[0]**k; d1+=d[k]*k*b[0]**(k-1)*b[1]; d2+=d[k]*(k*b[0]**(k-1)*b[2]+(mp.mpf(k*(k-1))/2*b[0]**(k-2)*b[1]**2 if k>1 else 0))
    MA[N,n-1]=val-const-r**(-n); MA[N+1,n-1]=d1+n*r**(-n-1); MA[N+2,n-1]=d2-mp.mpf(n*(n+1))/2*r**(-n-2)
L=120; V=mp.zeros(N+3,L)
for i in range(N): V[i,i]=1
for l in range(1,L+1): V[N,l-1]=r**l; V[N+1,l-1]=l*r**(l-1); V[N+2,l-1]=mp.mpf(l*(l-1))/2*r**(l-2)
GL=mp.zeros(N+3,N+3)
for i in range(N+3):
    for j in range(N+3): GL[i,j]=sum(V[i,l-1]*V[j,l-1]/(mp.pi*l) for l in range(1,L+1))
C=mp.cholesky(GL); B=mp.lu_solve(C,MA) if False else (C**-1)*MA
for n in range(N): 
    for i in range(N+3): B[i,n]/=mp.sqrt(mp.pi*(n+1))
H=B.H*B; ev=mp.eighe(H,eigvals_only=True)
print('50 digits: largest singular value',mp.nstr(mp.sqrt(max(ev)),15))
