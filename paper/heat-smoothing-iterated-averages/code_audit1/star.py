# Curated by Paata Ivanisvili
# Paper audit 1 (heat-smoothing-iterated-averages): the star graph after Corollary 7.2, and Corollary 7.2 / Lemma 3.1 of the companion paper on random functions on small cubes.
import numpy as np
from mpmath import mp, mpf
N=400; c=0.5
L=np.zeros((N+1,N+1))
for i in range(1,N+1): L[0,i]=L[i,0]=1
for i in range(N+1): L[i,i]=-L[i].sum()
h=np.array([4.8]+[1.]*200+[9.]*200)
def UY(K,L,c):
    A=L @ K/K; Kc=K**c; Ac=L @ Kc/Kc; M=K**(1+c); M/=M.sum()
    U=A-Ac; Y=c*A+Ac; return (M*U*Y).sum(), (M*Y*Y).sum()-(M*Y).sum()**2
a,b=UY(h,L,c); print('star: M UY = %.4f, Var(Y) = %.4f, (log F)\'\'(0) = %.4f'%(a,b,a+b))
# direct: F(s)=mean (e^{sL}h)^{1+c}, exact reduction to 3 classes (center, leaves1, leaves2)
Q=np.array([[-400.,200,200],[1,-1,0],[1,0,-1]]); w=np.array([1,200,200])/401; h3=np.array([4.8,1,9])
from scipy.linalg import expm
f=lambda s: np.log((w*(expm(s*Q) @ h3)**(1+c)).sum())
for e in (1e-3,3e-4): print('   finite difference one-sided at 0, step',e,(f(0)-2*f(e)+f(2*e))/e**2)
rng=np.random.default_rng(1)
def cube(n):
    m=1<<n; D=np.zeros((m,m))
    for x in range(m):
        for i in range(n): D[x,x]-=.5; D[x,x^(1<<i)]+=.5
    return D
best={}
for n in (1,2,3,4):
    Lc=cube(n)
    for cc in (.1,.3,.5,.8,1.,1.2,1.5,2.):
        mn=9e9
        for t in range(4000):
            u=np.exp(rng.normal(size=1<<n)*rng.choice([.05,.3,1,2,4]))
            v,_=UY(u,Lc,cc); s=(np.abs(Lc @ u/u)**2).max()+1e-300
            A=Lc @ u/u; M=u**(1+cc); M/=M.sum(); mn=min(mn,v/((M*A*A).sum()+1e-300))
        best[n,cc]=mn
    print('cube n=%d: min of M UY / M A^2 for c =.1,.3,.5,.8,1,1.2,1.5,2:'%n,np.round([best[n,k] for k in (.1,.3,.5,.8,1.,1.2,1.5,2.)],5))
